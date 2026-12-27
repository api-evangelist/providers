---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 231
  human_in_the_loop: 1
  name: Payrix Agentic Access
  operation_count: 491
  slug: payrix-agentic-access
  summary_line: 491 operations · 231 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Accounts deals with payment account details for merchant boarding and entity funding. Ultimately, all the business performed within Payrix Pro (be it merchant transactions, vendor income, or facilitat
  name: Payrix Accounts API
  phrasing_intents:
  - id: getAccountsId
    intent: Get a bank account linked to an entity
    question: Which bank account does an entity have linked to it?
  - id: putAccountsId
    intent: Update a bank account on an entity
    question: How do I change the name or type of an account entity has?
  - id: deleteAccountsId
    intent: Delete a bank account from an entity
    question: Can I remove a bank account an entity no longer uses?
  - id: getAccounts
    intent: List bank accounts linked to an entity
    question: What bank accounts has an entity linked?
  - id: postAccounts
    intent: Add a bank account to an entity
    question: How do I link a new bank account to an entity?
  phrasing_ops: 5
  slug: payrix-accounts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Accounts Verification represents an attempt to verify the ownership of a particular bank account by verifying a known deposit amount or credential.
  name: Payrix Accounts Verifications API
  phrasing_intents:
  - id: getAccountVerificationsId
    intent: Get one bank account verification
    question: How do I look up a single bank account verification by ID?
  - id: getAccountVerifications
    intent: List bank account verifications
    question: Which bank account verifications have been attempted?
  phrasing_ops: 2
  slug: payrix-accounts-verifications-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A way to make monetary adjustments to an entity's funds.
  name: Payrix Adjustments API
  phrasing_intents:
  - id: getAdjustmentsId
    intent: Get a fund adjustment
    question: How do I look up one adjustment and its details?
  - id: getAdjustments
    intent: List fund adjustments
    question: Which adjustments have been made to an entity's funds?
  phrasing_ops: 2
  slug: payrix-adjustments-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Aggregation Result Groups Holds data regarding a processed aggregation.
  name: Payrix Aggregation Result Groups API
  phrasing_intents:
  - id: getAggregationResultGroupsId
    intent: Get an aggregation result group
    question: What data does a processed aggregation hold?
  - id: deleteAggregationResultGroupsId
    intent: Delete an aggregation result group
    question: Can I delete an aggregation result group?
  - id: getAggregationResultGroups
    intent: List aggregation result groups
    question: Which processed aggregations have result groups?
  phrasing_ops: 3
  slug: payrix-aggregation-result-groups-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Aggregation Results Holds a field totals calculated when processing an aggregation.
  name: Payrix Aggregation Results API
  phrasing_intents:
  - id: getAggregationResultsId
    intent: Get one aggregation result
    question: How do I read the totals a field aggregation calculated?
  - id: deleteAggregationResultsId
    intent: Delete an aggregation result
    question: Can I delete an aggregation result that holds calculated totals?
  - id: getAggregationResults
    intent: List aggregation results
    question: Which aggregation results hold field totals from my aggregations?
  phrasing_ops: 3
  slug: payrix-aggregation-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Aggregations acts as a scheduler that contains the needed parameters to properly generate results containing the calculated totals and keep such records in the aggregation results resource.
  name: Payrix Aggregations API
  phrasing_intents:
  - id: getAggregationsId
    intent: Get an aggregation definition
    question: What does a particular aggregation resource contain?
  - id: putAggregationsId
    intent: Update an aggregation
    question: Can I change the search or totals of an existing aggregation?
  - id: deleteAggregationsId
    intent: Delete an aggregation
    question: Can I delete an aggregation I no longer need?
  - id: getAggregations
    intent: List aggregations
    question: Which aggregations are defined in my account?
  - id: postAggregations
    intent: Create an aggregation
    question: How do I create a new aggregation that runs on a schedule?
  phrasing_ops: 5
  slug: payrix-aggregations-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Alert Actions deals with specific action that occurs following a triggered web alert.
  name: Payrix Alert Actions API
  phrasing_intents:
  - id: getAlertActionsId
    intent: Get one alert action
    question: How do I look up a single alert action by ID?
  - id: putAlertActionsId
    intent: Update an alert action
    question: Can I change the email address an alert action sends to?
  - id: deleteAlertActionsId
    intent: Delete an alert action
    question: How do I stop an alert action from being sent?
  - id: getAlertActions
    intent: List alert actions
    question: Which alert actions are set up for my alerts?
  - id: postAlertActions
    intent: Create an alert action
    question: How do I get an alert sent to an email address?
  phrasing_ops: 5
  slug: payrix-alert-actions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Alert Trigger deals with triggers associated with web alerts
  name: Payrix Alert Triggers API
  phrasing_intents:
  - id: getAlertTriggersId
    intent: Get one alert trigger
    question: What event and alert does a specific alert trigger fire?
  - id: putAlertTriggersId
    intent: Update an alert trigger
    question: How do I change which event fires an alert trigger?
  - id: deleteAlertTriggersId
    intent: Delete an alert trigger
    question: Can I stop an alert trigger from firing by deleting it?
  - id: getAlertTriggers
    intent: List alert triggers
    question: Which alert triggers are set up on my account?
  - id: postAlertTriggers
    intent: Create an alert trigger
    question: How do I get an alert sent when a fee is levied?
  phrasing_ops: 5
  slug: payrix-alert-triggers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Web alerts, also known as webhooks, are automated notifications sent from the API server when triggered by a specific action that occurs in your portfolio. You can configure the actions that trigger t
  name: Payrix Alerts API
  phrasing_intents:
  - id: getAlertsId
    intent: Get an alert notification
    question: How do I look up one alert notification by its ID?
  - id: putAlertsId
    intent: Update an alert notification
    question: Can I rename an existing alert notification?
  - id: deleteAlertsId
    intent: Delete an alert notification
    question: How do I delete an alert notification?
  - id: getAlerts
    intent: List alert notifications
    question: Which alert notifications have been sent to me?
  - id: postAlerts
    intent: Create an alert notification
    question: How do I create a new alert notification?
  phrasing_ops: 5
  slug: payrix-alerts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Interaction with the API requires authentication. For application integration and persistent authentication, an API key is required.
  name: Payrix API Keys API
  phrasing_intents:
  - id: getApikeysId
    intent: Look up one API key
    question: Is a particular API key still active?
  - id: putApikeysId
    intent: Rename or deactivate an API key
    question: How do I rename an API key?
  - id: deleteApikeysId
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: getApikeys
    intent: List API keys
    question: Which API keys exist on my account?
  - id: postApikeys
    intent: Create an API key
    question: How do I generate a new API key?
  phrasing_ops: 5
  slug: payrix-api-keys-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An Apple Domains resource represents the status of Apple Pay registration for a specific merchant and domain.
  name: Payrix Apple Domains API
  phrasing_intents:
  - id: getAppleDomainsId
    intent: Get an Apple Pay domain
    question: How do I look up one Apple Pay domain by ID?
  - id: getAppleDomains
    intent: List Apple Pay domains
    question: Which domains are registered for Apple Pay?
  phrasing_ops: 2
  slug: payrix-apple-domains-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An Apple Domains Mass Enablement resource represents the bulk registration of multiple merchants, each associated with a respective domain, to enable the Apple Pay service.
  name: Payrix Apple Domains Mass Enablement API
  phrasing_intents:
  - id: postApplePayForCsv
    intent: Register Apple Pay domains for many merchants from a CSV
    question: How do I register Apple Pay domains for a batch of merchants at once?
  - id: postApplePayForMerchantList
    intent: Register Apple Pay domains for a list of merchants
    question: Can I register Apple Pay domains for several merchants in one request?
  - id: postApplePayForMerchantListDisable
    intent: Unregister Apple Pay domains for a list of merchants
    question: How do I remove Apple Pay from a list of merchants?
  - id: postUpdateApplePayDomain
    intent: Verify a merchant's Apple Pay configuration file
    question: How do I check that a merchant's Apple Pay configuration file is accessible?
  phrasing_ops: 4
  slug: payrix-apple-domains-mass-enablement-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Assessments represents a record of fees charged by processors or other third-parties to Entities or Orgs. These can represent either charges that are levied on a one-off, regularly scheduled, or event
  name: Payrix Assessments API
  phrasing_intents:
  - id: getAssessmentsId
    intent: Get one assessment record
    question: What fees were charged to an entity or organization in a single assessment?
  - id: getAssessments
    intent: List assessments of fees charged
    question: Which fees have been charged to my entities or organizations?
  phrasing_ops: 2
  slug: payrix-assessments-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Tokens provide the means through which to safely and securely store payment methods (e.g. credit cards or bank accounts) for later use. A transaction may be initiated for a customer by providing the t
  name: Payrix Authentication Tokens API
  phrasing_intents:
  - id: getAuthTokensId
    intent: Get one authentication token
    question: What login and customer does a given auth token belong to?
  - id: putAuthTokensId
    intent: Update an authentication token
    question: Can I deactivate or freeze an auth token?
  - id: deleteAuthTokensId
    intent: Delete an authentication token
    question: Can I revoke an auth token I no longer trust?
  - id: getAuthTokens
    intent: List authentication tokens
    question: Which auth tokens have been used recently?
  - id: postAuthTokens
    intent: Create an authentication token
    question: How do I add an extra layer of security for my API keys?
  phrasing_ops: 5
  slug: payrix-authentication-tokens-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Batches are a container for transactions that enables batch processing to the processor for a merchant (to settle customer sales). Processing transactions for settlement to the processor is done in ba
  name: Payrix Batches (Settlements) API
  phrasing_intents:
  - id: getBatchesId
    intent: Get a settlement batch
    question: What transactions are in a particular settlement batch?
  - id: putBatchesId
    intent: Update a settlement batch
    question: Can I change the status of a settlement batch?
  - id: getBatches
    intent: List settlement batches
    question: Which settlement batches have been created?
  - id: postBatches
    intent: Create a settlement batch
    question: How do I group transactions into a settlement batch?
  phrasing_ops: 4
  slug: payrix-batches-settlements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: The billing deals with billing configuration for an entity, org, division or partition. A billing configuration determines how an entity is billed for their payables within Payrix Pro.
  name: Payrix Billing API
  phrasing_intents:
  - id: getBillingsId
    intent: Get a billing
    question: How do I look up one billing by ID?
  - id: putBillingsId
    intent: Update a billing
    question: How do I change the schedule or collection of an existing billing?
  - id: deleteBillingsId
    intent: Delete a billing
    question: How do I delete a billing?
  - id: getBillings
    intent: List billings
    question: Which billings are set up in my account?
  - id: postBillings
    intent: Create a billing
    question: How do I create a billing to invoice fees monthly?
  phrasing_ops: 5
  slug: payrix-billing-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A conditional logic that determines the events that will be billed and the configuration for each event.
  name: Payrix Billing Events API
  phrasing_intents:
  - id: getBillingEventsId
    intent: Get a billing event
    question: How do I look up one billing event by its ID?
  - id: putBillingEventsId
    intent: Update a billing event
    question: Can I deactivate or freeze an existing billing event?
  - id: deleteBillingEventsId
    intent: Delete a billing event
    question: How do I remove a billing event I no longer need?
  - id: getBillingEvents
    intent: List billing events
    question: Which billing events are scheduled for a customer?
  - id: postBillingEvents
    intent: Create a billing event
    question: How do I schedule a new billing event for a customer?
  phrasing_ops: 5
  slug: payrix-billing-events-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Billing Modifiers means to change the total amount of the billing or whoever will pay it.
  name: Payrix Billing Modifiers API
  phrasing_intents:
  - id: getBillingModifiersId
    intent: Look up one billing modifier
    question: How do I see the details of a single billing modifier?
  - id: putBillingModifiersId
    intent: Update a billing modifier
    question: How do I change the amount or payer of an existing billing modifier?
  - id: deleteBillingModifiersId
    intent: Delete a billing modifier
    question: How do I remove a billing modifier?
  - id: getBillingModifiers
    intent: List billing modifiers
    question: Which billing modifiers exist in my account?
  - id: postBillingModifiers
    intent: Create a billing modifier
    question: How do I apply a markup to a billing?
  phrasing_ops: 5
  slug: payrix-billing-modifiers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Bins Holds information about the issuer of a card. (Bank Issuer Number).
  name: Payrix Bins API
  phrasing_intents:
  - id: getBinsId
    intent: Look up a card BIN and its issuer
    question: Which bank issued a particular card number?
  - id: getBins
    intent: List card BINs
    question: Which BINs have been configured for card processing?
  phrasing_ops: 2
  slug: payrix-bins-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Change Requests Accounts Verification deals with payment account details for merchant boarding and entity funding. Ultimately, all the business performed within Payrix Pro (be it merchant transactions
  name: Payrix Change Requests API
  phrasing_intents:
  - id: getChangeRequestsId
    intent: Get one change request
    question: What is the status of a specific change request?
  - id: deleteChangeRequestsId
    intent: Delete a change request
    question: How do I cancel a change request?
  - id: getChangeRequests
    intent: List change requests
    question: Which change requests are waiting on my approval?
  phrasing_ops: 3
  slug: payrix-change-requests-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents a file related to the Chargeback.
  name: Payrix Chargeback Documents API
  phrasing_intents:
  - id: getChargebackDocumentsId
    intent: Get one chargeback document
    question: How do I fetch a single file attached to a chargeback?
  - id: putChargebackDocumentsId
    intent: Update a chargeback document
    question: How do I rename or relabel a file attached to a chargeback?
  - id: deleteChargebackDocumentsId
    intent: Delete a chargeback document
    question: How do I remove a file from a chargeback?
  - id: getChargebackDocuments
    intent: List chargeback documents
    question: Which files are attached to a chargeback?
  - id: postChargebackDocuments
    intent: Attach a file to a chargeback
    question: How do I upload a document to support a chargeback?
  phrasing_ops: 5
  slug: payrix-chargeback-documents-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Chargeback Message Results represents a message that is received from the processor in relation to a Chargeback message.
  name: Payrix Chargeback Message Results API
  phrasing_intents:
  - id: getChargebackMessageResultsId
    intent: Get a chargeback message result
    question: What did the processor say about a specific chargeback message?
  - id: getChargebackMessageResults
    intent: List chargeback message results
    question: Which messages has the processor sent about chargebacks?
  phrasing_ops: 2
  slug: payrix-chargeback-message-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources that deal with chargebacks. A chargeback is a dispute of a purchase that has already been charged to an account that can result in a return of funds.
  name: Payrix Chargeback Messages API
  phrasing_intents:
  - id: getChargebackMessagesId
    intent: Get a chargeback message
    question: What did the bank or processor say in a particular chargeback message?
  - id: getChargebackMessages
    intent: List chargeback messages
    question: What messages have been sent about chargebacks on my account?
  - id: postChargebackMessages
    intent: Send a chargeback message
    question: How do I send a message to the processor about a chargeback?
  phrasing_ops: 3
  slug: payrix-chargeback-messages-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: The logged status changes of a Chargeback.
  name: Payrix Chargeback Statuses API
  phrasing_intents:
  - id: getChargebackStatusesId
    intent: Get one chargeback status change
    question: What happened in a specific chargeback status change?
  - id: getChargebackStatuses
    intent: List chargeback status changes
    question: Which status changes have been logged on a chargeback?
  phrasing_ops: 2
  slug: payrix-chargeback-statuses-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources that deal with chargebacks. A chargeback is a dispute of a purchase that has already been charged to an account that can result in a return of funds.
  name: Payrix Chargebacks API
  phrasing_intents:
  - id: getChargebacksId
    intent: Get a chargeback
    question: What happened when a cardholder disputed a transaction and charged it back?
  - id: getChargebacks
    intent: List chargebacks
    question: Which transactions have been charged back?
  phrasing_ops: 2
  slug: payrix-chargebacks-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Represents a unique confirmation code issued to an email address, either when a user indicates that they have forgotten their password, or when the system needs to verify the email address associated '
  name: Payrix Confirmation Codes API
  phrasing_intents:
  - id: getConfirmCodesId
    intent: Look up one confirmation code
    question: Can I check whether a particular password reset code was used?
  - id: deleteConfirmCodesId
    intent: Delete a confirmation code
    question: Can I invalidate a forgotten-password confirmation code?
  - id: getConfirmCodes
    intent: List confirmation codes
    question: Which email verification codes have been issued?
  - id: postConfirmCodes
    intent: Issue a confirmation code
    question: How do I send a user a password reset code?
  phrasing_ops: 4
  slug: payrix-confirmation-codes-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A contact reflects a known, valid individual registered as a contact for the entity. It is purely informational and not a required record.
  name: Payrix Contacts API
  phrasing_intents:
  - id: getContactsId
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: putContactsId
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: deleteContactsId
    intent: Delete a contact
    question: How do I remove a contact?
  - id: getContacts
    intent: List contacts
    question: Which contacts are on file for my entity?
  - id: postContacts
    intent: Create a contact
    question: How do I add a new contact for an entity?
  phrasing_ops: 5
  slug: payrix-contacts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents an authorization that a given Entity has to connect to an integration to perform a particular action, such as send Transactions to the processor, or board a Merchant with the processor.
  name: Payrix Credentials API
  phrasing_intents:
  - id: getCredentialsId
    intent: Get a credential
    question: What username and password does a credential hold?
  - id: putCredentialsId
    intent: Update a credential
    question: Can I rotate the password on an existing credential?
  - id: deleteCredentialsId
    intent: Delete a credential
    question: How do I remove a credential I no longer use?
  - id: getCredentials
    intent: List credentials
    question: Which credentials have I set up for my integrations?
  - id: postCredentials
    intent: Create a credential
    question: How do I create a credential for a new integration?
  phrasing_ops: 5
  slug: payrix-credentials-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Customers deals with merchant customer information. Customers may be associated with tokens to create a stored method of payment or with invoices for billing.
  name: Payrix Customers API
  phrasing_intents:
  - id: getCustomersId
    intent: Get a customer record
    question: How do I look up a customer's profile by ID?
  - id: putCustomersId
    intent: Update a customer record
    question: How do I change a customer's email or phone number?
  - id: deleteCustomersId
    intent: Delete a customer record
    question: How do I remove a customer record?
  - id: getCustomers
    intent: List customers
    question: Which customers have been added to my merchant?
  - id: postCustomers
    intent: Create a customer record
    question: How do I create a customer record for a new customer?
  phrasing_ops: 5
  slug: payrix-customers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A piece of conditional logic that makes a Verification Result change the application and the decision action in certain circumstance.
  name: Payrix Decision Actions API
  phrasing_intents:
  - id: getDecisionActionsId
    intent: Get a decision action
    question: How do I read one verification decision action by its ID?
  - id: putDecisionActionsId
    intent: Update a decision action
    question: Can I change the conditions of an existing decision action?
  - id: deleteDecisionActionsId
    intent: Delete a decision action
    question: How do I remove a decision action I no longer use?
  - id: getDecisionActions
    intent: List decision actions
    question: Which decision actions are defined for a verification decision?
  - id: postDecisionActions
    intent: Create a decision action
    question: How do I add a new decision action to a verification decision?
  phrasing_ops: 5
  slug: payrix-decision-actions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A piece of conditional logic that makes a Decision apply only in certain circumstances.
  name: Payrix Decision Rules API
  phrasing_intents:
  - id: getDecisionRulesId
    intent: Get one decision rule
    question: How do I look up a single decision rule by its ID?
  - id: putDecisionRulesId
    intent: Update a decision rule
    question: Can I change the condition or value of an existing decision rule?
  - id: deleteDecisionRulesId
    intent: Delete a decision rule
    question: How do I remove a decision rule I no longer need?
  - id: getDecisionRules
    intent: List decision rules
    question: Which decision rules are configured for my account?
  - id: postDecisionRules
    intent: Create a decision rule
    question: How do I create a decision rule that applies a decision under certain conditions?
  phrasing_ops: 5
  slug: payrix-decision-rules-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Decisions deal with the schedule and rules for a check done on Transactions.
  name: Payrix Decisions API
  phrasing_intents:
  - id: getDecisionsId
    intent: Get a decision rule
    question: How do I look up one decision's schedule and rules?
  - id: putDecisionsId
    intent: Update a decision rule
    question: Can I change the amount or schedule of an existing decision?
  - id: deleteDecisionsId
    intent: Delete a decision rule
    question: How do I remove a decision rule?
  - id: getDecisions
    intent: List decision rules
    question: Which decision rules are set up for my login?
  - id: postDecisions
    intent: Create a decision rule
    question: How do I create a decision rule that checks transactions?
  phrasing_ops: 5
  slug: payrix-decisions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A record of disbursement amount come from.
  name: Payrix Disbursement Entries API
  phrasing_intents:
  - id: getDisbursementEntriesId
    intent: Get one disbursement entry
    question: Where did a particular disbursement amount come from?
  - id: getDisbursementEntries
    intent: List disbursement entries
    question: Which transactions feed each disbursement?
  phrasing_ops: 2
  slug: payrix-disbursement-entries-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Disbursement Reference Represents a reference code issued by the Payout facilitator when a Disbursement is paid.
  name: Payrix Disbursement Reference API
  phrasing_intents:
  - id: getDisbursementRefsId
    intent: Look up a disbursement reference
    question: What reference code was issued for a disbursement payment?
  - id: getDisbursementRefs
    intent: List disbursement references
    question: Which disbursement references have been issued?
  phrasing_ops: 2
  slug: payrix-disbursement-reference-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Disbursement Results Represents the results of a Disbursement and and any follow-ups actions (confirmations, returns, etc.).
  name: Payrix Disbursement Results API
  phrasing_intents:
  - id: getDisbursementResultsId
    intent: Get one disbursement result
    question: What reference code did my disbursement get when it paid?
  - id: getDisbursementResults
    intent: List disbursement results
    question: Which disbursements have been paid and what reference codes did they get?
  phrasing_ops: 2
  slug: payrix-disbursement-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A disbursement represents a movement of funds in an entity's payment account. Records of an occasion where money is either paid to a bank account or received from a bank account.
  name: Payrix Disbursements API
  phrasing_intents:
  - id: getDisbursementsId
    intent: Get a disbursement
    question: How do I look up one disbursement record?
  - id: getDisbursements
    intent: List disbursements
    question: Which disbursements have been recorded?
  phrasing_ops: 2
  slug: payrix-disbursements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Divisions contains a list of user divisions associated with an account. It allows for an additional and optional layer of separation within a partition.
  name: Payrix Divisions API
  phrasing_intents:
  - id: getDivisionsId
    intent: Get a division
    question: How do I look up one division by its ID?
  - id: putDivisionsId
    intent: Update a division
    question: How do I rename a division or change its email?
  - id: getDivisions
    intent: List divisions
    question: Which divisions exist in my account?
  - id: postDivisions
    intent: Create a division
    question: How do I create a new division for a white-label login?
  phrasing_ops: 4
  slug: payrix-divisions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Embedded Finance stores information related to the activation of the resource for an entity. EmbeddedFinance's Valued Added Service provides access to new products and services related to Embedded Fin
  name: Payrix Embedded Finance API
  phrasing_intents:
  - id: getEmbeddedFinanceId
    intent: Get an embedded finance account
    question: How do I look up one embedded finance account by ID?
  - id: putEmbeddedFinanceId
    intent: Update an embedded finance account
    question: How do I change the product contract on an existing embedded finance account?
  - id: getEmbeddedFinance
    intent: List embedded finance accounts
    question: Which embedded finance accounts exist for my entity?
  - id: postEmbeddedFinance
    intent: Create an embedded finance account
    question: How do I create an embedded finance account for a partner's merchants?
  phrasing_ops: 4
  slug: payrix-embedded-finance-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Entities are portion of a single facilitator, vendor or merchant. Common business-related details for each type of entity are stored here (like name and address) as well as management details (like wh
  name: Payrix Entities API
  phrasing_intents:
  - id: getEntities
    intent: List businesses (entities)
    question: Which merchants, partners or facilitators are set up in Payrix?
  - id: postEntities
    intent: Create a merchant, partner or facilitator
    question: How do I onboard a new merchant as a partner?
  - id: getEntitiesId
    intent: Get one entity
    question: What details are stored for a single entity?
  - id: putEntitiesId
    intent: Update an entity
    question: How do I change a merchant's phone number or email?
  - id: deleteEntitiesId
    intent: Delete a business entity
    question: Can I delete a Merchant, Partner or Facilitator entity?
  phrasing_ops: 5
  slug: payrix-entities-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: the Entity Custom Fields feature, designed to empower partners to send identifiers and Risk-requested items using unlimited custom fields. By leveraging this feature, partners can ensure that their so
  name: Payrix Entities Custom Fields API
  phrasing_intents:
  - id: getEntityCustomFieldsId
    intent: Get one custom field on an entity
    question: What key and value does a specific custom field on an entity hold?
  - id: putEntityCustomFieldsId
    intent: Update a custom field on an entity
    question: How do I change the value of a custom field on an entity?
  - id: deleteEntityCustomFieldsId
    intent: Delete a custom field on an entity
    question: How do I remove a custom field from an entity?
  - id: getEntityCustomFields
    intent: List an entity's custom fields
    question: What custom fields are set on an entity?
  - id: postEntityCustomFields
    intent: Add a custom field to an entity
    question: How do I add a custom field to an entity?
  phrasing_ops: 5
  slug: payrix-entitiescustomfields-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Entity Debts represents a record of a debt between entities or an entity and the System.
  name: Payrix Entity Debts API
  phrasing_intents:
  - id: getEntityDebtsId
    intent: Get one entity debt
    question: What does a single debt between two entities look like?
  - id: getEntityDebts
    intent: List entity debts
    question: Which debts exist between entities or between an entity and the system?
  phrasing_ops: 2
  slug: payrix-entity-debts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Entity Reserves Represents funds held by an Entity in reserve. The funds are held separately from amounts in any entity Funds.
  name: Payrix Entity Reserves API
  phrasing_intents:
  - id: getEntityReservesId
    intent: Get an entity reserve
    question: How much money is held in a particular entity reserve?
  - id: putEntityReservesId
    intent: Update an entity reserve
    question: Can I change the amount held in an entity reserve?
  - id: getEntityReserves
    intent: List entity reserves
    question: Which funds are held in reserve for my entity?
  - id: postEntityReserves
    intent: Create an entity reserve
    question: How do I set up a reserve for funds held separately from entity funds?
  phrasing_ops: 4
  slug: payrix-entity-reserves-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents an ACH transaction or disbursement that has been rejected. The Entity Return will block ACH creations or send out related to its entity and payment.
  name: Payrix Entity Returns API
  phrasing_intents:
  - id: getEntityReturnsId
    intent: Get one rejected ACH return
    question: What blocked the ACH creation or send for a rejected disbursement?
  - id: getEntityReturns
    intent: List rejected ACH returns
    question: Which ACH disbursements were rejected and blocked?
  phrasing_ops: 2
  slug: payrix-entity-returns-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: EntityTerms resource represent the different agreed terms and condition agreed to by merchants during the signup.
  name: Payrix Entity Terms API
  phrasing_intents:
  - id: getEntityTermsId
    intent: Get an entity's terms acceptance
    question: Has a particular entity accepted the terms of service?
  - id: getEntityTerms
    intent: List entity terms records
    question: Which entities have accepted the terms?
  - id: postEntityTerms
    intent: Record an entity's terms acceptance
    question: How do I record that an entity accepted the terms?
  phrasing_ops: 3
  slug: payrix-entity-terms-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An entityData record is used to store a signature image for an entity's acceptance of terms and conditions. This is stored in a separate table so as not to bloat the entities table with signature imag
  name: Payrix Entity Data API
  phrasing_intents:
  - id: getEntityDatasId
    intent: Get an entity's data record
    question: Where can I see the terms and conditions signature on file for an entity?
  - id: getEntityDatas
    intent: List entity data records
    question: Which entities have signed the terms and conditions?
  - id: postEntityDatas
    intent: Create an entity data record
    question: How do I record an entity's signature for the terms and conditions?
  phrasing_ops: 3
  slug: payrix-entitydata-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An entityRef may be used to store referential IDs for merchants, facilitators and even vendors. For a merchant, at least a mid and funding entityRef is required for proper transacting and funding. For
  name: Payrix Entity Refs API
  phrasing_intents:
  - id: getEntityRefsId
    intent: Look up one entity reference
    question: What does a single entity reference code point to?
  - id: getEntityRefs
    intent: List entity reference codes
    question: Which entity reference codes have been issued?
  phrasing_ops: 2
  slug: payrix-entityrefs-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An entry record represents a credit or debit of funds for an entity, possibly part of a transfer of funds between two entities. Any monetary change for an entity in Payrix Pro is recorded in an entry.
  name: Payrix Entries API
  phrasing_intents:
  - id: getEntriesId
    intent: Get a single transaction entry
    question: How do I look up one transaction entry by its ID?
  - id: getEntries
    intent: List transaction entries
    question: How do I list all the transaction entries on an account?
  phrasing_ops: 2
  slug: payrix-entries-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Entry Origin represents a record of sources for funded activity.
  name: Payrix Entry Origin API
  phrasing_intents:
  - id: getEntryOriginsId
    intent: Get an entry origin
    question: What details are stored for one entry origin?
  - id: getEntryOrigins
    intent: List entry origins
    question: Which entry origins exist in my account?
  phrasing_ops: 2
  slug: payrix-entry-origin-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Fee Modifiers means to change the total amount of the fee or whoever will pay it.
  name: Payrix Fee Modifiers API
  phrasing_intents:
  - id: getFeeModifiersId
    intent: Get a fee modifier
    question: How do I look up one fee modifier that changes a fee's total or payer?
  - id: putFeeModifiersId
    intent: Update a fee modifier
    question: How do I change the markup on a fee modifier?
  - id: deleteFeeModifiersId
    intent: Delete a fee modifier
    question: How do I remove a fee modifier that changes a fee's total or payer?
  - id: getFeeModifiers
    intent: List fee modifiers
    question: Which fee modifiers change the total amount of a fee or who pays it?
  - id: postFeeModifiers
    intent: Create a fee modifier
    question: How do I apply a markup to a fee for a specific entity?
  phrasing_ops: 5
  slug: payrix-fee-modifiers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Fee Refund is a way to reverse a fee that has been charged to another entity incorrectly.
  name: Payrix Fee Refunds API
  phrasing_intents:
  - id: getRefundsId
    intent: Get a fee refund
    question: How do I look up one refund by its ID?
  - id: getRefunds
    intent: List fee refunds
    question: Which fee refunds have been processed?
  - id: postRefunds
    intent: Refund a fee
    question: How do I refund a fee that was charged?
  phrasing_ops: 3
  slug: payrix-fee-refunds-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A piece of conditional logic that makes a Fee apply only in certain circumstances.
  name: Payrix Fee Rules API
  phrasing_intents:
  - id: getFeeRulesId
    intent: Get a fee rule
    question: How do I look up one fee rule that applies a fee under certain conditions?
  - id: putFeeRulesId
    intent: Update a fee rule
    question: How do I change the value or type of an existing fee rule?
  - id: deleteFeeRulesId
    intent: Delete a fee rule
    question: How do I remove a fee rule that makes a fee apply only in certain circumstances?
  - id: getFeeRules
    intent: List fee rules
    question: Which fee rules are set up to apply fees under certain conditions?
  - id: postFeeRules
    intent: Create a conditional fee rule
    question: How do I create a fee rule that only applies a fee if a payment is under a certain amount?
  phrasing_ops: 5
  slug: payrix-fee-rules-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Fees are costs for specific timeframes elapsing, such as weekly, or monthly; or as actions taking place, such as a transaction authorization, Merchant onboarding, or chargeback management. These fees '
  name: Payrix Fees API
  phrasing_intents:
  - id: getFeesId
    intent: Get a fee
    question: What does a specific fee charge and when does it run?
  - id: putFeesId
    intent: Update a fee
    question: How do I change the amount or schedule of an existing fee?
  - id: deleteFeesId
    intent: Delete a fee
    question: How do I remove a fee I no longer charge?
  - id: getFees
    intent: List fees
    question: Which fees are set up for my account?
  - id: postFees
    intent: Create a fee
    question: How do I charge a fee on a schedule or after an event?
  phrasing_ops: 5
  slug: payrix-fees-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Monitor and control entity-level access to the FraudSight service, a comprehensive fraud prevention solution for card-present and card-not-present transactions. Track when entities are enabled or disa
  name: Payrix FraudSight Enablements API
  phrasing_intents:
  - id: getFraudSightEnablementsId
    intent: Get a FraudSight enablement
    question: How do I look up one FraudSight enablement by ID?
  - id: putFraudSightEnablementsId
    intent: Update a FraudSight enablement
    question: Can I change the group name or description of an existing FraudSight enablement?
  - id: deleteFraudSightEnablementsId
    intent: Delete a FraudSight enablement
    question: How do I remove a FraudSight enablement?
  - id: getFraudSightEnablements
    intent: List FraudSight enablements
    question: Which FraudSight enablements are configured?
  - id: postFraudSightEnablements
    intent: Enable FraudSight for an entity
    question: How do I turn FraudSight on for a merchant or organization?
  - id: getFraudSightAvailableRuleGroupsById
    intent: List FraudSight rule groups for an entity
    question: Which FraudSight rule groups can I choose from for a merchant or organization?
  phrasing_ops: 6
  slug: payrix-fraudsight-enablements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Query fraudSightResults to retrieve information about fraud detection results from the FraudSight service.
  name: Payrix FraudSight Results API
  phrasing_intents:
  - id: getFraudSightResultsId
    intent: Look up one Fraud Sight result
    question: What did Fraud Sight score a particular transaction?
  - id: getFraudSightResults
    intent: List Fraud Sight results
    question: Which transactions did Fraud Sight flag?
  phrasing_ops: 2
  slug: payrix-fraudsight-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Each fundOrigin represents the sourced amounts of available funds, which are always traceable to a processor and merchant. This ensures accurate recording and compliance with funding rules. The table '
  name: Payrix Fund Origins API
  phrasing_intents:
  - id: getFundOriginsId
    intent: Get a fund origin
    question: How do I look up one fund origin by its ID?
  - id: getFundOrigins
    intent: List fund origins
    question: Which fund origins have been set up for my account?
  phrasing_ops: 2
  slug: payrix-fund-origins-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Funds deal with aggregate funding amount records. A funds record is a snapshot for funding activity, per entity and currency, and is used to determine available funds for an entity.
  name: Payrix Funds API
  phrasing_intents:
  - id: getFundsId
    intent: Get a fund
    question: How much money is in a fund, and how much is reserved?
  - id: getFunds
    intent: List funds
    question: Which funds does an entity hold?
  phrasing_ops: 2
  slug: payrix-funds-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A host themes retrieves the active theme color associated with a specific host.
  name: Payrix Host Themes API
  phrasing_intents:
  - id: getHostThemesId
    intent: Get one host theme
    question: How do I look up a single host theme by ID?
  - id: getHostThemes
    intent: List host themes
    question: Which host themes are configured for my account?
  phrasing_ops: 2
  slug: payrix-host-themes-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Provides visibility into how a transaction''s interchange classification changes after settlement. Use this endpoint to track **post-settlement reclassifications**, including updates that may occur up '
  name: Payrix Interchange Histories API
  phrasing_intents:
  - id: getInterchangeHistoriesId
    intent: Get a transaction's interchange history
    question: How did a transaction's interchange classification change over time?
  - id: getInterchangeHistories
    intent: List interchange history records
    question: Which transactions had their interchange reclassified after settlement?
  phrasing_ops: 2
  slug: payrix-interchange-histories-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A resource that stores line item details for an invoice.
  name: Payrix Invoice Items API
  phrasing_intents:
  - id: getInvoiceItemsId
    intent: Get an invoice item
    question: How do I look up one line item on an invoice?
  - id: putInvoiceItemsId
    intent: Update an invoice item
    question: How do I change the price or description of an invoice line item?
  - id: deleteInvoiceItemsId
    intent: Delete an invoice item
    question: How do I remove a line item from an invoice?
  - id: getInvoiceItems
    intent: List invoice items
    question: What line items are on my invoices?
  - id: postInvoiceItems
    intent: Create an invoice item
    question: How do I add a new line item to an invoice?
  phrasing_ops: 5
  slug: payrix-invoice-items-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A resource that relates an invoice item with an invoice. It holds information such as quantity, and price each item.
  name: Payrix Invoice Line Items API
  phrasing_intents:
  - id: getInvoiceLineItemsId
    intent: Get one invoice line item
    question: Can I look up a single item on an invoice?
  - id: putInvoiceLineItemsId
    intent: Update an invoice line item
    question: How do I change the quantity on an invoice line item?
  - id: deleteInvoiceLineItemsId
    intent: Delete an invoice line item
    question: How do I remove a line item from an invoice?
  - id: getInvoiceLineItems
    intent: List invoice line items
    question: Which line items belong to a given invoice?
  - id: postInvoiceLineItems
    intent: Add a line item to an invoice
    question: How do I add a line item to an invoice?
  phrasing_ops: 5
  slug: payrix-invoice-line-items-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Invoice Parameters holds a certain configuration used for creating an invoice such as dba, address, API Key.
  name: Payrix Invoice Parameters API
  phrasing_intents:
  - id: getInvoiceParametersId
    intent: Get an invoice parameter
    question: How do I look up one invoice parameter by ID?
  - id: putInvoiceParametersId
    intent: Update an invoice parameter
    question: How do I change the value of an existing invoice parameter?
  - id: deleteInvoiceParametersId
    intent: Delete an invoice parameter
    question: How do I remove an invoice parameter I no longer use?
  - id: getInvoiceParameters
    intent: Get an invoice parameter resource
    question: What configuration is used to create invoices in Payrix?
  - id: postInvoiceParameters
    intent: Create an invoice parameter
    question: How do I add a new invoice parameter for a login?
  phrasing_ops: 5
  slug: payrix-invoice-parameters-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Invoice Results represents the result of an invoice processing. In other words, when the customer pays for an invoice it will then generate an invoice result.
  name: Payrix Invoice Results API
  phrasing_intents:
  - id: getInvoiceResultsId
    intent: Get one invoice result
    question: What did a customer pay for on a given invoice?
  - id: getInvoiceResults
    intent: List invoice results
    question: Which invoices have been paid?
  - id: postInvoiceResults
    intent: Record an invoice payment result
    question: How do I record that a customer paid an invoice?
  phrasing_ops: 3
  slug: payrix-invoice-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Invoices deals with customer invoice details allowing for presenting charges to a customer and for payments to be made related to certain products or services.
  name: Payrix Invoices API
  phrasing_intents:
  - id: getInvoicesId
    intent: Get an invoice
    question: How do I look up one invoice by ID?
  - id: putInvoicesId
    intent: Update an invoice
    question: How do I change an invoice's due date or amount?
  - id: deleteInvoicesId
    intent: Delete an invoice
    question: How do I delete an invoice I no longer need?
  - id: getInvoices
    intent: List invoices
    question: Which invoices have I sent to a customer?
  - id: postInvoices
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  phrasing_ops: 5
  slug: payrix-invoices-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'An iplist represents a whitelisted or blacklisted IP address or range. As an additional security measure, it may be useful for users to set specific, known IP addresses to be the only allowed IPs for '
  name: Payrix IP Address Lists API
  phrasing_intents:
  - id: getIplistsId
    intent: Get an IP address list
    question: What IP addresses are in a given IP list?
  - id: putIplistsId
    intent: Update an IP address list
    question: How do I change the IP range in an existing IP list?
  - id: deleteIplistsId
    intent: Delete an IP address list
    question: How do I remove a range of allowed IP addresses from an IP address list?
  - id: getIplists
    intent: List IP address lists
    question: Which IP address lists exist for my login?
  - id: postIplists
    intent: Create an IP address list
    question: How do I create a list of allowed IP addresses?
  phrasing_ops: 5
  slug: payrix-ip-address-lists-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Logins resources deal with individual user details like name and email as well as management details like which partition and division the user belongs to.
  name: Payrix Logins API
  phrasing_intents:
  - id: getLoginsId
    intent: Get a login user
    question: How do I look up a single login user by ID?
  - id: putLoginsId
    intent: Update a login user
    question: How do I change a login's password or roles?
  - id: deleteLoginsId
    intent: Delete a login user
    question: How do I remove a login user?
  - id: getLogins
    intent: List login users
    question: Which login users exist in my partition?
  - id: postLogins
    intent: Create a login user
    question: How do I create a new login user with a password?
  phrasing_ops: 5
  slug: payrix-logins-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: To view and manage utilities that assist with login-related actions such as password resets.
  name: Payrix Logins Helpers API
  phrasing_intents:
  - id: getLoginsHelpersId
    intent: Get a login helper
    question: What does a particular login helper contain?
  - id: putLoginsHelpersId
    intent: Enable login-as for a helper
    question: How do I let a helper log in as another user?
  - id: getLoginsHelpers
    intent: List login helpers
    question: Which login helpers exist?
  phrasing_ops: 3
  slug: payrix-logins-helpers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Mappings enable the re-mapping of fields in the API for either in or out, using a set of JSON field mappings. For example, if your system uses a different format for out data that it will send to the '
  name: Payrix Mappings API
  phrasing_intents:
  - id: getMappingsId
    intent: Get a field mapping
    question: How do I look up one field mapping by ID?
  - id: putMappingsId
    intent: Update a field mapping
    question: How do I change the input or output of an existing field mapping?
  - id: deleteMappingsId
    intent: Delete a field mapping
    question: How do I remove a field mapping I no longer use?
  - id: getMappings
    intent: List field mappings
    question: Which field mappings exist in my account?
  - id: postMappings
    intent: Create a field mapping
    question: How do I create a new field mapping to reformat input or output?
  phrasing_ops: 5
  slug: payrix-mappings-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A member represents a control or beneficiary member of the entity. At least one primary member record is required for merchant boarding.
  name: Payrix Members API
  phrasing_intents:
  - id: getMembersId
    intent: Get a merchant member
    question: How do I look up one person who is a member of a merchant?
  - id: putMembersId
    intent: Update a merchant member
    question: How do I change a member's ownership share or email?
  - id: deleteMembersId
    intent: Delete a merchant member
    question: How do I remove a person from a merchant?
  - id: getMembers
    intent: List merchant members
    question: Which people are members of a merchant?
  - id: postMembers
    intent: Add a merchant member
    question: How do I add a new owner to a merchant?
  phrasing_ops: 5
  slug: payrix-members-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Merchant Platform Statuses provides access to view the status of a merchant's onboarding process to Payrix Pro, including the activation of individual value-added services.
  name: Payrix Merchant Platform Statuses API
  phrasing_intents:
  - id: getMerchantPlatformStatusesId
    intent: Get one merchant platform status
    question: What does a single merchant platform status record contain?
  - id: getMerchantPlatformStatuses
    intent: List merchant platform statuses
    question: Which statuses are merchants in on the platform?
  phrasing_ops: 2
  slug: payrix-merchant-platform-statuses-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Result created after an oboarding attempt, it will contain important information related to the boarding and attempt.
  name: Payrix Merchant Results API
  phrasing_intents:
  - id: getMerchantResultsId
    intent: Get one merchant result by ID
    question: How do I look up a single boarding result by its merchant result ID?
  - id: getMerchantResults
    intent: List merchant results
    question: Which merchant results came back from a boarding attempt?
  phrasing_ops: 2
  slug: payrix-merchant-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Merchant details for transaction processing entities. Together with the entities table, this table defines a merchant. A merchant is primarily an entity that accepts payments and transacts with custom
  name: Payrix Merchants API
  phrasing_intents:
  - id: getMerchants
    intent: List merchants
    question: Which merchants are set up in Payrix?
  - id: postMerchants
    intent: Create a merchant
    question: How do I create a new merchant?
  - id: getMerchantsId
    intent: Get a merchant
    question: What details are stored for one merchant?
  - id: putMerchantsId
    intent: Update a merchant
    question: How do I change a merchant's MCC or annual sales?
  - id: deleteMerchantsId
    intent: Delete a merchant
    question: How do I delete a merchant?
  phrasing_ops: 5
  slug: payrix-merchants-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents the sender, receiver, and subject of the Messages resources.
  name: Payrix Message Threads API
  phrasing_intents:
  - id: getMessageThreadsId
    intent: Get a message thread
    question: How do I read the sender, receiver and subject of a message thread?
  - id: putMessageThreadsId
    intent: Update a message thread
    question: How do I change the sender or subject of a message thread?
  - id: getMessageThreads
    intent: List message threads
    question: Which message threads exist between two logins?
  phrasing_ops: 3
  slug: payrix-message-threads-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents a message within a Message Thread.
  name: Payrix Messages API
  phrasing_intents:
  - id: getMessagesId
    intent: Get a message in a message thread
    question: How do I read one message from a message thread?
  - id: putMessagesId
    intent: Update a message in a message thread
    question: How do I edit a message that was already sent in a message thread?
  - id: getMessages
    intent: List messages in a message thread
    question: What messages have been sent in a message thread?
  - id: postMessages
    intent: Send a message to a message thread
    question: How do I post a new message to a message thread?
  phrasing_ops: 4
  slug: payrix-messages-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Note Documents represents a file that is related to a specific note record.
  name: Payrix Note Documents API
  phrasing_intents:
  - id: getNoteDocumentsId
    intent: Get a note document file
    question: How do I fetch the file attached to a note record?
  - id: putNoteDocumentsId
    intent: Update a note document
    question: How do I rename or relabel a file attached to a note?
  - id: deleteNoteDocumentsId
    intent: Delete a note document file
    question: Can I delete a file attached to a note record?
  - id: getNoteDocuments
    intent: List note documents
    question: Which files are attached to note records across the account?
  - id: postNoteDocuments
    intent: Attach a file to a note record
    question: How do I upload a file to a note record?
  phrasing_ops: 5
  slug: payrix-note-documents-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Notes handles risk management notes, reviews and releases for a Hold, Transaction and Entity specific data.
  name: Payrix Notes API
  phrasing_intents:
  - id: getNotesId
    intent: Get a risk management note
    question: What does a specific risk management note say?
  - id: putNotesId
    intent: Update a risk management note
    question: Can I edit the message on a risk management note?
  - id: deleteNotesId
    intent: Delete a risk management note
    question: Can I remove a risk management note?
  - id: getNotes
    intent: List risk notes for Holds, transactions and entities
    question: What holds or transactions have risk notes attached to them?
  - id: postNotes
    intent: Create a risk management note
    question: How do I add a risk management note to a transaction?
  phrasing_ops: 5
  slug: payrix-notes-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: OmniTokens stores information related to the activation of the resource for an entity. OmniToken's Valued Added Service helps protect transactions and reduce transaction risk.
  name: Payrix Omni Tokens API
  phrasing_intents:
  - id: getOmniTokensId
    intent: Look up an omniToken
    question: How do I check the status of one omniToken?
  - id: putOmniTokensId
    intent: Update an omniToken
    question: How do I freeze or unfreeze an omniToken?
  - id: getOmniTokens
    intent: List omniTokens
    question: Which omniTokens are currently frozen?
  - id: postOmniTokens
    intent: Create an omniToken
    question: How do I create a new omniToken for a platform?
  phrasing_ops: 4
  slug: payrix-omnitokens-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Opt Outs provides the ability to disable merchants or entities from participating in specific Value Added Services, such as FraudSight.
  name: Payrix Opt Outs API
  phrasing_intents:
  - id: postOptouts
    intent: Opt a merchant or entity out of a VAS
    question: How do I stop a merchant from using FraudSight?
  phrasing_ops: 1
  slug: payrix-opt-outs-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A record of an association between a particular Org and a particular Entity. You can associate Entities with an Org by creating Org Entity resources. One Org can contain and be associated with many En
  name: Payrix Org Entities API
  phrasing_intents:
  - id: getOrgEntitiesId
    intent: Get an org entity
    question: Which org is a given org entity linked to?
  - id: putOrgEntitiesId
    intent: Update an org entity
    question: Can I change which org an org entity points to?
  - id: deleteOrgEntitiesId
    intent: Delete an org entity
    question: How do I unlink an entity from an org?
  - id: getOrgEntities
    intent: List org entities
    question: Which entities are associated with a given org?
  - id: postOrgEntities
    intent: Create an org entity
    question: How do I associate an entity with an org?
  phrasing_ops: 5
  slug: payrix-org-entities-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Org Flow Actions means to add an Entity defined in the associated Org Flow to an Org, or remove an Entity identified in the same way from an Org.
  name: Payrix Org Flow Actions API
  phrasing_intents:
  - id: getOrgFlowActionsId
    intent: Get an org flow action
    question: What does a specific org flow action do?
  - id: putOrgFlowActionsId
    intent: Update an org flow action
    question: How do I change an existing org flow action?
  - id: deleteOrgFlowActionsId
    intent: Delete an org flow action
    question: How do I remove an org flow action?
  - id: getOrgFlowActions
    intent: List org flow actions
    question: Which org flow actions exist?
  - id: postOrgFlowActions
    intent: Create an org flow action
    question: How do I add an entity to an org using an org flow?
  phrasing_ops: 5
  slug: payrix-org-flow-actions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Org Flow Rules Provides access to manage workflows that add or remove merchants from a group based on specific criteria.
  name: Payrix Org Flow Rules API
  phrasing_intents:
  - id: getOrgFlowRulesId
    intent: Get an org flow rule
    question: What does a single org flow rule contain?
  - id: putOrgFlowRulesId
    intent: Update an org flow rule
    question: How do I change the value of an org flow rule?
  - id: deleteOrgFlowRulesId
    intent: Delete an org flow rule
    question: How do I remove an org flow rule?
  - id: getOrgFlowRules
    intent: List org flow rules
    question: Which org flow rules exist?
  - id: postOrgFlowRules
    intent: Create an org flow rule
    question: How do I create a new org flow rule?
  phrasing_ops: 5
  slug: payrix-org-flow-rules-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Org Flows represents a way to trigger the addition or removal of the Merchants associated with a Login to a particular Org.
  name: Payrix Org Flows API
  phrasing_intents:
  - id: getOrgFlowsId
    intent: Get an org flow
    question: How do I look up one org flow that adds or removes merchants from an org?
  - id: putOrgFlowsId
    intent: Update an org flow
    question: How do I change the trigger on an existing org flow?
  - id: deleteOrgFlowsId
    intent: Delete an org flow
    question: How do I remove an org flow that adds or removes merchants?
  - id: getOrgFlows
    intent: List org flows
    question: Which org flows exist that add or remove merchants from an org?
  - id: postOrgFlows
    intent: Create an org flow
    question: How do I create an org flow that adds or removes merchants from an org?
  phrasing_ops: 5
  slug: payrix-org-flows-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resource that deals with records of all orgs. An org is an arbitrary grouping of entity records that can be attached to other resources as a unit for shared functionality.
  name: Payrix Orgs API
  phrasing_intents:
  - id: getOrgsId
    intent: Get an organization
    question: How do I look up one organization by its ID?
  - id: putOrgsId
    intent: Update an organization
    question: Can I rename an organization?
  - id: deleteOrgsId
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getOrgs
    intent: List organizations
    question: Which organizations exist in my account?
  - id: postOrgs
    intent: Create an organization
    question: How do I create a new organization?
  phrasing_ops: 5
  slug: payrix-orgs-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: OrgsVASEfeProducts is a way to automatically enable an entity with the default parameters to embeddedFinance.
  name: Payrix Orgs VAS EfeProducts API
  phrasing_intents:
  - id: getOrgsVASEfeProductsId
    intent: Get an embedded finance product
    question: How do I look up one embedded finance product by ID?
  - id: putOrgsVASEfeProductsId
    intent: Update an embedded finance product
    question: How do I deactivate an embedded finance product?
  - id: deleteOrgsVASEfeProductsId
    intent: Delete an embedded finance product
    question: How do I remove an embedded finance product?
  - id: getOrgsVASEfeProducts
    intent: List embedded finance products
    question: Which embedded finance products does my organization have?
  - id: postOrgsVASEfeProducts
    intent: Create an embedded finance product
    question: How do I add a new embedded finance product?
  phrasing_ops: 5
  slug: payrix-orgs-vas-efeproducts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Orgs VAS fraudSightEnablements provides access to manage automatic enrollments for merchants within the specified group for the FraudSight fraud prevention Value Added Service.
  name: Payrix Orgs VAS fraudSightEnablements API
  phrasing_intents:
  - id: getOrgsVASFraudSightEnablementsId
    intent: Get a fraud sight enablement
    question: Is FraudSight enabled for my organization?
  - id: deleteOrgsVASFraudSightEnablementsId
    intent: Delete a fraud sight enablement
    question: How do I remove a fraud sight enablement from an organization?
  - id: getOrgsVASFraudSightEnablements
    intent: List fraud sight enablements for an org
    question: Which fraud sight enablements are configured for an organization?
  - id: postOrgsVASFraudSightEnablements
    intent: Enable fraud sight for a group
    question: How do I enable fraud sight for a group of an organization?
  phrasing_ops: 4
  slug: payrix-orgs-vas-fraudsightenablements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Orgs VAS OmniTokens provides access to manage automatic enrollments for merchants within the specified group for the Omnitoken Value Added Service.
  name: Payrix Orgs VAS OmniTokens API
  phrasing_intents:
  - id: getOrgsVASOmniTokensId
    intent: Get an OmniToken
    question: How do I look up one OmniToken by ID?
  - id: putOrgsVASOmniTokensId
    intent: Update an OmniToken
    question: Can I deactivate or freeze an OmniToken?
  - id: deleteOrgsVASOmniTokensId
    intent: Delete an OmniToken
    question: How do I delete an OmniToken?
  - id: getOrgsVASOmniTokens
    intent: List OmniTokens
    question: Which OmniTokens exist for my org?
  - id: postOrgsVASOmniTokens
    intent: Create an OmniToken
    question: How do I create a new OmniToken?
  phrasing_ops: 5
  slug: payrix-orgs-vas-omnitokens-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Orgs VAS Pinless Debit Conversion is a new Value-Added Service (VAS) in the Payrix system. This feature is designed to generate additional revenue and will follow the same merchant enablement process '
  name: Payrix Orgs VAS PinlessDebitConversions API
  phrasing_intents:
  - id: getOrgsVASPinlessDebitConversionsId
    intent: Get a pinless debit conversion
    question: What is the status of a pinless debit conversion?
  - id: putOrgsVASPinlessDebitConversionsId
    intent: Update a pinless debit conversion
    question: Can I deactivate a pinless debit conversion?
  - id: getOrgsVASPinlessDebitConversions
    intent: List pinless debit conversions
    question: Which pinless debit conversions exist for my organization?
  - id: postOrgsVASPinlessDebitConversions
    intent: Create a pinless debit conversion
    question: How do I enable pinless debit conversions for an organization?
  phrasing_ops: 4
  slug: payrix-orgs-vas-pinlessdebitconversions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: OrgsVasNetworkPaymentManager is a way to automatically enroll an entity associated with a specific org in the networkPaymentManager service.
  name: Payrix Orgs VAS RevenueBoosts API
  phrasing_intents:
  - id: getOrgsVASRevenueBoostsId
    intent: Get an OrgsVasNetworkPaymentManager
    question: How do I look up a merchant's revenue boost manager?
  - id: getOrgsVASRevenueBoosts
    intent: List OrgsVasNetworkPaymentManager settings
    question: Which orgs have revenue boost settings configured for their network payment managers?
  - id: postOrgsVASRevenueBoosts
    intent: Create an OrgsVasNetworkPaymentManager
    question: How do I set up a revenue boost for a network payment manager?
  phrasing_ops: 3
  slug: payrix-orgs-vas-revenueboosts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Orgs VAS SaferPayments provides access to manage automatic enrollments for merchants within the specified group for the Safer Payments Value Added Service.
  name: Payrix Orgs VAS SaferPayments API
  phrasing_intents:
  - id: getOrgsVASSaferPaymentsId
    intent: Get an org's Safer Payments settings
    question: What program and status does a specific org have for Safer Payments?
  - id: putOrgsVASSaferPaymentsId
    intent: Update an org's Safer Payments settings
    question: How do I change the default program for an org's Safer Payments?
  - id: deleteOrgsVASSaferPaymentsId
    intent: Delete a Safer Payments profile
    question: How do I remove a Safer Payments profile from an account?
  - id: getOrgsVASSaferPayments
    intent: List orgs with Safer Payments settings
    question: Which organizations have Safer Payments configured?
  - id: postOrgsVASSaferPayments
    intent: Create Safer Payments for an org
    question: How do I enable Safer Payments for an organization?
  phrasing_ops: 5
  slug: payrix-orgs-vas-saferpayments-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Orgs VAS SaferPayments Non-compliance provides access to manage automatic enrollments for fees billing on non-compliant merchants within the specified group for the Safer Payments Value Added Service.
  name: Payrix Orgs VAS SaferPayments Non-compliance API
  phrasing_intents:
  - id: getOrgsVASSaferPaymentsNonComplianceId
    intent: Get a VAS safer payments non-compliance record
    question: What does a specific VAS safer payments non-compliance record contain?
  - id: deleteOrgsVASSaferPaymentsNonComplianceId
    intent: Delete a VAS safer payments non-compliance record
    question: Can I remove a VAS safer payments non-compliance record?
  - id: getOrgsVASSaferPaymentsNonCompliance
    intent: List VAS safer payments non-compliance records
    question: Which of my organizations have VAS safer payments non-compliance?
  - id: postOrgsVASSaferPaymentsNonCompliance
    intent: Create a VAS safer payments non-compliance record
    question: How do I add a VAS safer payments non-compliance for an organization?
  phrasing_ops: 4
  slug: payrix-orgs-vas-saferpayments-non-compliance-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A collection of Payment Updates owned by the merchant's entity.
  name: Payrix Payment Update Groups API
  phrasing_intents:
  - id: getPaymentUpdateGroupsId
    intent: Get a payment update group
    question: How do I look up one payment update group by its ID?
  - id: getPaymentUpdateGroups
    intent: List payment update groups
    question: Which payment update groups does my merchant entity own?
  phrasing_ops: 2
  slug: payrix-payment-update-groups-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Payment Updates Holds information about the payment update - updating a payment method or account. The Payment Update will be related to a Payment, Subscription Token or Account, and owned by a Paymen
  name: Payrix Payment Updates API
  phrasing_intents:
  - id: getPaymentUpdatesId
    intent: Get a payment update
    question: Can I read one payment update by its ID?
  - id: getPaymentUpdates
    intent: List payment updates
    question: Which payment updates exist for my account?
  phrasing_ops: 2
  slug: payrix-payment-updates-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Payout Flows means to set up a Payouts resource automatically for an Entity or Org when it is boarded, or when a bank account is associated.
  name: Payrix Payout Flows API
  phrasing_intents:
  - id: getPayoutFlowsId
    intent: Get a payout flow (beta)
    question: What schedule and amount does one payout flow set up for payouts?
  - id: putPayoutFlowsId
    intent: Update a payout flow
    question: Can I change the schedule or amount of an existing payout flow?
  - id: deletePayoutFlowsId
    intent: Delete a payout flow
    question: How do I stop a payout flow from creating payouts by deleting it?
  - id: getPayoutFlows
    intent: List payout flows (beta)
    question: Which payout flows are set up to auto-create payouts when a customer is boarded?
  - id: postPayoutFlows
    intent: Create a payout flow
    question: How do I set up a payout flow that auto-creates payouts when an entity is boarded?
  phrasing_ops: 5
  slug: payrix-payout-flows-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resource that tracks details that allow a Disbursement to be paid or debited.
  name: Payrix Payouts API
  phrasing_intents:
  - id: getPayoutsId
    intent: Get a payout
    question: What beneficiary account and amount does a payout pay?
  - id: putPayoutsId
    intent: Update a payout
    question: Can I change the amount or schedule of an existing payout?
  - id: deletePayoutsId
    intent: Delete a payout
    question: Can I delete a payout I no longer need?
  - id: getPayouts
    intent: List payouts
    question: Which payouts are set up to pay my beneficiaries?
  - id: postPayouts
    intent: Create a payout
    question: How do I set up a recurring payout to my beneficiary?
  phrasing_ops: 5
  slug: payrix-payouts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Pending Entry represents a record of amounts moving in or out of the funds held by an Entity.
  name: Payrix Pending Entry API
  phrasing_intents:
  - id: getPendingEntriesId
    intent: Get one pending entry
    question: How do I look up a single pending entry by ID?
  - id: getPendingEntries
    intent: List pending entries
    question: What pending entries are sitting in my account?
  phrasing_ops: 2
  slug: payrix-pending-entry-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Pinless Debit Conversion is a new Value-Added Service (VAS) in the Payrix system. This feature is designed to generate additional revenue and will follow the same merchant enablement process as value-
  name: Payrix Pinless Debit Conversions API
  phrasing_intents:
  - id: getPinlessDebitConversionsId
    intent: Get a pinless debit conversion
    question: How do I look up one pinless debit conversion by ID?
  - id: putPinlessDebitConversionsId
    intent: Update a pinless debit conversion
    question: Can I change the enablement date of a pinless debit conversion?
  - id: getPinlessDebitConversions
    intent: List pinless debit conversions
    question: Which pinless debit conversions exist for my organization?
  - id: postPinlessDebitConversions
    intent: Create a pinless debit conversion
    question: How do I create a new pinless debit conversion for a platform?
  phrasing_ops: 4
  slug: payrix-pinless-debit-conversions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resource that represents a recurring type of payment that charges a certain amount on a weekly, monthly, quarterly, or annual basis.
  name: Payrix Plans API
  phrasing_intents:
  - id: getPlansId
    intent: Get a payment plan
    question: What does a particular subscription plan charge and how often?
  - id: putPlansId
    intent: Update a payment plan
    question: Can I change how often a plan charges or its amount?
  - id: deletePlansId
    intent: Delete a payment plan
    question: How do I remove a plan that's no longer used?
  - id: getPlans
    intent: List payment plans
    question: Which recurring plans are set up for subscriptions?
  - id: postPlans
    intent: Create a payment plan
    question: How do I set up a plan that charges a customer regularly?
  phrasing_ops: 5
  slug: payrix-plans-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Profit Share Results Holds a message regarding a failed Profit Share process.
  name: Payrix Profit Share Results API
  phrasing_intents:
  - id: getProfitShareResultsId
    intent: Get a profit share result
    question: What happened when a profit share failed?
  - id: getProfitShareResults
    intent: List profit share results
    question: Which profit share results failed?
  phrasing_ops: 2
  slug: payrix-profit-share-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A piece of conditional logic that makes a Profit Share apply only in certain circumstances.
  name: Payrix Profit Share Rules API
  phrasing_intents:
  - id: getProfitShareRulesId
    intent: Get a profit share rule
    question: How do I read one profit share rule?
  - id: putProfitShareRulesId
    intent: Update a profit share rule
    question: Can I change the condition of an existing profit share rule?
  - id: deleteProfitShareRulesId
    intent: Delete a profit share rule
    question: How do I delete a profit share rule?
  - id: getProfitShareRules
    intent: List profit share rules
    question: Which profit share rules are configured?
  - id: postProfitShareRules
    intent: Create a profit share rule
    question: How do I add a profit share rule?
  phrasing_ops: 5
  slug: payrix-profit-share-rules-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Profit Shares means for an entity to have its earnings expenses shared with another entity.
  name: Payrix Profit Shares API
  phrasing_intents:
  - id: getProfitSharesId
    intent: Get a profit share
    question: Which entity receives a profit share?
  - id: putProfitSharesId
    intent: Update a profit share
    question: Can I change the percentage of a profit share?
  - id: deleteProfitSharesId
    intent: Delete a profit share
    question: How do I stop a profit share?
  - id: getProfitShares
    intent: List profit shares
    question: Which profit shares exist?
  - id: postProfitShares
    intent: Create a profit share
    question: How do I share an entity's earnings with another entity?
  phrasing_ops: 5
  slug: payrix-profit-shares-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Reserve Entry represents a record of funds moving in or out of reserve. It can be associated with either a Transaction, a Reserve, an Entity Reserve, or another Reserve Entry resource.
  name: Payrix Reserve Entry API
  phrasing_intents:
  - id: getReserveEntriesId
    intent: Get a reserve entry
    question: How do I look up one record of funds moving in or out of reserve?
  - id: getReserveEntries
    intent: List reserve entries
    question: Which funds have moved into or out of reserve for my account?
  - id: postReserveEntries
    intent: Record a reserve entry
    question: How do I record a hold of funds moving into reserve?
  phrasing_ops: 3
  slug: payrix-reserve-entry-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources that deals with reserve activity. Reserving means to withhold funds from an entity by removing the ability to extract the funds from the control of the financial institution.
  name: Payrix Reserves API
  phrasing_intents:
  - id: getReservesId
    intent: Get a reserve
    question: How do I look up one reserve that holds funds from an entity automatically?
  - id: putReservesId
    intent: Update a reserve
    question: How do I change the percentage or maximum amount of a reserve?
  - id: deleteReservesId
    intent: Delete a funds reserve
    question: How do I delete a reserve that holds funds for a schedule?
  - id: getReserves
    intent: List reserves
    question: Which reserves are set up to hold funds automatically?
  - id: postReserves
    intent: Create a reserve
    question: How do I set up a reserve that holds a percentage of funds automatically?
  phrasing_ops: 5
  slug: payrix-reserves-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Rev Share Schedules table records the rules for income sharing, detailing who receives and who pays, along with the start and end dates of these rules. It also identifies the partners involved in reve
  name: Payrix Rev Share Schedules API
  phrasing_intents:
  - id: getRevShareSchedulesId
    intent: Get a revenue share schedule
    question: What percentage and dates does a revenue share schedule cover?
  - id: putRevShareSchedulesId
    intent: Update a revenue share schedule
    question: How do I change the share percentage on an existing rev share schedule?
  - id: deleteRevShareSchedulesId
    intent: Delete a revenue share schedule
    question: How do I remove a revenue share schedule?
  - id: getRevShareSchedules
    intent: List revenue share schedules
    question: Which revenue share schedules exist?
  - id: postRevShareSchedules
    intent: Create a revenue share schedule
    question: How do I set up a revenue share schedule for an event?
  phrasing_ops: 5
  slug: payrix-rev-share-schedules-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Rev Share Statements table stores the final calculated revenue share entries that are billed to partners. It applies the revenue sharing schedule to a month's worth of transactions, resulting in the a
  name: Payrix Rev Share Statements API
  phrasing_intents:
  - id: getRevShareStatementsId
    intent: Get one royalty share statement
    question: How do I look up a single royalty share statement?
  - id: getRevShareStatements
    intent: List royalty share statements
    question: Which royalty share statements have been generated?
  phrasing_ops: 2
  slug: payrix-rev-share-statements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: It captures the entities when they are enabled/disabled/re-enabled with networkPaymentManager
  name: Payrix Revenue Boosts API
  phrasing_intents:
  - id: getRevenueBoostsId
    intent: Get a revenue boost
    question: How do I look up one revenue boost by ID?
  - id: getRevenueBoosts
    intent: List revenue boosts
    question: Which revenue boosts are set up for my platform?
  - id: postRevenueBoosts
    intent: Create a revenue boost
    question: How do I create a revenue boost for a network payment manager?
  phrasing_ops: 3
  slug: payrix-revenue-boosts-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Safer Payments provides access to create, view, and update SaferPayments Value Added Service records.
  name: Payrix Safer Payments API
  phrasing_intents:
  - id: getSaferPaymentsId
    intent: Get a Safer Payment
    question: How do I look up one Safer Payment by ID?
  - id: putSaferPaymentsId
    intent: Update a Safer Payment
    question: How do I change the status of a Safer Payment?
  - id: getSaferPayments
    intent: List Safer Payments
    question: Which entities have Safer Payments enabled?
  - id: postSaferPayments
    intent: Create a Safer Payment
    question: How do I enable Safer Payments for an entity?
  phrasing_ops: 4
  slug: payrix-safer-payments-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Keys used to decrypt data or an indicator of which key to be used to decrypt data
  name: Payrix Secrets API
  phrasing_intents:
  - id: getSecretsId
    intent: Get a secret
    question: What key or key indicator does a particular secret hold?
  - id: putSecretsId
    intent: Update a secret
    question: Can I change the key or name of an existing secret?
  - id: deleteSecretsId
    intent: Delete a secret
    question: Can I delete a secret I no longer need?
  - id: getSecrets
    intent: List secrets
    question: Which secrets are stored in my vault?
  - id: postSecrets
    intent: Create a secret
    question: How do I store a new key in the vault?
  phrasing_ops: 5
  slug: payrix-secrets-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources that deals with secret (private) and public (publishable) user session keys for authentication in API interactions.
  name: Payrix Sessions API
  phrasing_intents:
  - id: getSessionsId
    intent: Get a third-party session
    question: How do I look up a session used by a referral platform?
  - id: deleteSessionsId
    intent: Delete a third-party session
    question: How do I revoke a session a referral platform used?
  - id: getSessions
    intent: List third-party sessions
    question: Which sessions have referral platforms used?
  - id: postSessions
    intent: Create a third-party session
    question: How do I create a session for a referral platform?
  phrasing_ops: 4
  slug: payrix-sessions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Statement Entry represents a record of funds owed for a billing schedule.
  name: Payrix Statement Entry API
  phrasing_intents:
  - id: getStatementEntriesId
    intent: Get one billing statement entry
    question: How do I look up a single statement entry by ID?
  - id: getStatementEntries
    intent: List billing statement entries
    question: Which scheduled fees or event-based charges are on a customer's statement?
  phrasing_ops: 2
  slug: payrix-statement-entry-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources for dealing with billing statements for entities. Statements are generated from billing configurations and represent the amount billed for a given period of time.
  name: Payrix Statements API
  phrasing_intents:
  - id: getStatementsId
    intent: Get a billing statement
    question: How do I see the total funds owed for one billing period?
  - id: getStatements
    intent: List billing statements
    question: Which billing periods have statements available?
  phrasing_ops: 2
  slug: payrix-statements-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents an association between a Subscription and a means of payment (Token) for that Subscription.
  name: Payrix Subscription Tokens API
  phrasing_intents:
  - id: getSubscriptionTokensId
    intent: Look up a subscription payment token
    question: Which payment token is attached to a given subscription?
  - id: putSubscriptionTokensId
    intent: Update a subscription payment token
    question: Can I change the payment token on a subscription?
  - id: deleteSubscriptionTokensId
    intent: Delete a subscription payment token
    question: How do I remove a payment token from a subscription?
  - id: getSubscriptionTokens
    intent: List subscription payment tokens
    question: Which payment tokens are attached to my subscriptions?
  - id: postSubscriptionTokens
    intent: Attach a payment token to a subscription
    question: How do I attach a card token to a subscription?
  phrasing_ops: 5
  slug: payrix-subscription-tokens-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources that deal with customer subscriptions to a plan. Customers are subscribed to plans to allow for recurring payments to be made from that customer.
  name: Payrix Subscriptions API
  phrasing_intents:
  - id: getSubscriptionsId
    intent: Get a subscription
    question: What are the start and end dates of a subscription?
  - id: putSubscriptionsId
    intent: Change a subscription's dates or plan
    question: Can I move a subscription's start date?
  - id: deleteSubscriptionsId
    intent: Delete a subscription
    question: How do I cancel a subscription?
  - id: getSubscriptions
    intent: List subscriptions
    question: Which subscriptions are set up for a customer?
  - id: postSubscriptions
    intent: Create a subscription
    question: How do I set up a subscription that starts on a given date?
  phrasing_ops: 5
  slug: payrix-subscriptions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Tax Form Requests provides access to create and view requests for tax documents, returning the PDF of the requested tax document.
  name: Payrix Tax Form Requests API
  phrasing_intents:
  - id: getTaxFormRequestsId
    intent: Get a tax form request
    question: How do I look up one tax form request by ID?
  - id: getTaxFormRequests
    intent: List tax form requests
    question: Which merchants have tax form requests on file?
  - id: postTaxFormRequests
    intent: Request a tax form for a merchant
    question: How do I request a tax form for a merchant?
  phrasing_ops: 3
  slug: payrix-tax-form-requests-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents the link between a Login and a Team as well as the Login's rights on the Team. The Login resource identified in its login field is considered part of the Team.
  name: Payrix Team Logins API
  phrasing_intents:
  - id: getTeamLoginsId
    intent: Get a team login
    question: What rights does a particular team login grant?
  - id: putTeamLoginsId
    intent: Update a team login
    question: How do I change the rights a team login has?
  - id: deleteTeamLoginsId
    intent: Delete a team login
    question: How do I remove a login from a team?
  - id: getTeamLogins
    intent: List team logins
    question: Which logins are part of a team?
  - id: postTeamLogins
    intent: Add a login to a team
    question: How do I add a login to a team?
  phrasing_ops: 5
  slug: payrix-team-logins-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A team is an arbitrary grouping of user records that may have access provisioned on each other and can be attached to other resources as a unit for shared functionality.
  name: Payrix Teams API
  phrasing_intents:
  - id: getTeamsId
    intent: Get a team
    question: How do I look up one team by ID?
  - id: putTeamsId
    intent: Update a team
    question: How do I rename or deactivate a team?
  - id: deleteTeamsId
    intent: Delete a team
    question: How do I delete a team?
  - id: getTeams
    intent: List teams
    question: Which teams exist in my account?
  - id: postTeams
    intent: Create a team
    question: How do I create a team for a group of logins?
  phrasing_ops: 5
  slug: payrix-teams-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Terminal Transaction Reference represents a reference code issued by the Processor in relation to a particular Transaction.
  name: Payrix Terminal Transaction Reference API
  phrasing_intents:
  - id: postTerminalTxnRefs
    intent: Record a processor reference for a terminal transaction
    question: How do I record a reference code the processor gave for a terminal transaction?
  phrasing_ops: 1
  slug: payrix-terminal-transaction-reference-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Represents the result of a Transaction from a processor, which can be approved, declined, or raise an error.
  name: Payrix Terminal Transaction Results API
  phrasing_intents:
  - id: getTerminalTxnResultsId
    intent: Get a terminal transaction result
    question: Did the card terminal transaction go through, or was it declined?
  - id: getTerminalTxnResults
    intent: List terminal transaction results
    question: Which card terminal transactions were approved, declined or errored?
  phrasing_ops: 2
  slug: payrix-terminal-transaction-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Holds all of the information to a related final transaction and is used to reconcile with the actual, final transaction.
  name: Payrix Terminal Transactions API
  phrasing_intents:
  - id: getTerminalTxnsById
    intent: Get a terminal transaction
    question: How do I look up one terminal transaction by ID?
  - id: updateTerminalTxnsById
    intent: Update a terminal transaction
    question: Can I change the amount or status of a terminal transaction?
  - id: deleteTerminalTxnsById
    intent: Delete a terminal transaction
    question: How do I delete a terminal transaction?
  - id: getTerminalTxns
    intent: List terminal transactions
    question: Which terminal transactions have been processed?
  - id: postTerminalTxns
    intent: Create a terminal transaction
    question: How do I record a terminal transaction?
  phrasing_ops: 5
  slug: payrix-terminal-transactions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: The terminal_txn_datas database table stores signature data for a terminal activation request. A terminalTxnData represents a signature image for a customer’s acceptance of terms and conditions for th
  name: Payrix Terminal Transactions Datas API
  phrasing_intents:
  - id: getTerminalTxnsDatasId
    intent: Get a terminal transaction data record
    question: How do I look up a terminal transaction by its data ID?
  - id: getTerminalTxnsDatas
    intent: List terminal transaction data records
    question: Which terminal transaction data records exist?
  - id: postTerminalTxnsDatas
    intent: Record a signature for a terminal transaction
    question: How do I store a signature captured on a terminal?
  phrasing_ops: 3
  slug: payrix-terminal-transactions-datas-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Terminal Transactions Metadatas Represents data from an EMV Transaction and/or returned by the credit card network associated with a Transaction.
  name: Payrix Terminal Transactions Metadatas API
  phrasing_intents:
  - id: getTerminalTxnsMetadatasId
    intent: Get a terminal transaction metadata record
    question: How do I read the EMV or network data attached to a terminal transaction?
  - id: getTerminalTxnsMetadatas
    intent: List terminal transaction metadata records
    question: Which terminal transactions have metadata attached to them?
  - id: postTerminalTxnsMetadatas
    intent: Add metadata to a terminal transaction
    question: How do I store extra data on a terminal transaction?
  phrasing_ops: 3
  slug: payrix-terminal-transactions-metadatas-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources for dealing with transaction that occur on physical terminals, such as a table or register.
  name: Payrix Terminals API
  phrasing_intents:
  - id: getTerminalsId
    intent: Get a terminal
    question: What is the status of a specific terminal?
  - id: putTerminalsId
    intent: Update a terminal
    question: How do I change a terminal's status?
  - id: deleteTerminalsId
    intent: Delete a terminal
    question: How do I remove a terminal I no longer use?
  - id: getTerminals
    intent: List terminals
    question: Which terminals are set up on my account?
  - id: postTerminals
    intent: Create a terminal
    question: How do I add a new terminal?
  phrasing_ops: 5
  slug: payrix-terminals-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Token Results represent events that occur during the transaction process, specifically related to the usage or creation of tokens. These events are derived from the processor's response and are crucia
  name: Payrix Token Results API
  phrasing_intents:
  - id: getTokenResultsId
    intent: Get a token result
    question: How do I look up one token result by ID?
  - id: getTokenResults
    intent: List token results
    question: Which token results were created in a given time range?
  phrasing_ops: 2
  slug: payrix-token-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Tokens provide the means through which to safely and securely store payment methods (e.g. credit cards or bank accounts) for later use.
  name: Payrix Tokens API
  phrasing_intents:
  - id: getTokensId
    intent: Get a stored card token
    question: How do I look up the card details stored in a token?
  - id: putTokensId
    intent: Update a stored card token
    question: Can I change the name or description on a token?
  - id: deleteTokensId
    intent: Delete a stored card token
    question: How do I remove a stored card token?
  - id: getTokens
    intent: List stored card tokens
    question: Which stored card tokens do I have?
  - id: postTokens
    intent: Create a stored card token
    question: How do I store a card so I can run transactions with it?
  phrasing_ops: 5
  slug: payrix-tokens-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Transactions Datas represents data associated with a Transaction - in particular, a Base64 encoded image of a signature captured at the time of entering the Transaction.
  name: Payrix Transaction Datas API
  phrasing_intents:
  - id: getTxnDatasId
    intent: Get a transaction signature data record
    question: Can I fetch the signature data record for one transaction?
  - id: getTxnDatas
    intent: List transaction signature data records
    question: Which transactions have signature data attached?
  - id: postTxnDatas
    intent: Attach a signature to a transaction
    question: How do I attach a signature image to a transaction?
  phrasing_ops: 3
  slug: payrix-transaction-datas-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: A holds resource represents a reviewable action taken on a Transaction.
  name: Payrix Transaction Holds API
  phrasing_intents:
  - id: getHoldsId
    intent: Get a transaction hold
    question: What is the status of a specific hold on a transaction?
  - id: putHoldsId
    intent: Update a transaction hold
    question: Can I mark a hold as released or reviewed?
  - id: getHolds
    intent: List transaction holds
    question: Which holds are on transactions right now?
  - id: postHolds
    intent: Create a transaction hold
    question: How do I place a hold on a transaction?
  phrasing_ops: 4
  slug: payrix-transaction-holds-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: An Item is a line item that is associated with a particular Transaction. It allows you to describe the cost, quantity and other details of each line in the Transaction.
  name: Payrix Transaction Items API
  phrasing_intents:
  - id: getItemsId
    intent: Get a line item on a transaction
    question: How do I see one line item's quantity and price on a transaction?
  - id: putItemsId
    intent: Update a line item on a transaction
    question: How do I change the quantity or price of a line item on a transaction?
  - id: deleteItemsId
    intent: Delete a line item from a transaction
    question: How do I remove a line item from a transaction?
  - id: getItems
    intent: List transaction line items
    question: How do I see all the line items across my transactions?
  - id: postItems
    intent: Add a line item to a transaction
    question: How do I add a product line to a transaction?
  phrasing_ops: 5
  slug: payrix-transaction-items-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Transaction Metadatas represents data from an EMV Transaction and/or returned by the credit card network associated with a Transaction.
  name: Payrix Transaction Metadatas API
  phrasing_intents:
  - id: getTxnMetadatasId
    intent: Get one transaction metadata record
    question: How do I read the EMV or network data attached to a transaction?
  - id: getTxnMetadatas
    intent: List transaction metadata records
    question: Where do I find the EMV and card network data for transactions?
  phrasing_ops: 2
  slug: payrix-transaction-metadatas-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Transactions Results represents the result of a Transaction from a processor. For example, the Transaction may be approved, declined, or raise an error.
  name: Payrix Transactions Results API
  phrasing_intents:
  - id: getTxnResultsId
    intent: Get one transaction result
    question: What happened with a specific transaction from the processor?
  - id: getTxnResults
    intent: List transaction results
    question: Which transactions did the processor approve, decline or error?
  phrasing_ops: 2
  slug: payrix-transactions-results-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Resources for dealing with information relating to a particular credit card transaction, including the merchant, token, subscription, customer and card information.
  name: Payrix Transactions (Txns) API
  phrasing_intents:
  - id: getTxnsId
    intent: Get a transaction
    question: How do I look up one credit card transaction by ID?
  - id: putTxnsId
    intent: Update a credit card transaction
    question: Can I change the currency or fee on an existing transaction?
  - id: getTxns
    intent: List transactions
    question: Which transactions have been processed in a batch?
  - id: postTxns
    intent: Create a transaction
    question: How do I charge a card for a purchase?
  phrasing_ops: 4
  slug: payrix-transactions-txns-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: The txnSessionKey is designed to securely handle transactions within Payrix Pro PayFields/PayFrame integrations. This key aims to prevent misuse by third parties, as it is hosted on the front-end side
  name: Payrix Txn Sessions API
  phrasing_intents:
  - id: getTxnSessionsId
    intent: Look up a transaction session
    question: How do I check the details of one transaction session?
  - id: deleteTxnSessionsId
    intent: Delete a transaction session
    question: How do I revoke a transaction session early?
  - id: getTxnSessions
    intent: List transaction sessions
    question: Which transaction sessions have been created?
  - id: postTxnSessions
    intent: Create a transaction session
    question: How do I create a temporary session for a merchant?
  phrasing_ops: 4
  slug: payrix-txn-sessions-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: Value Added Services is a collection of additional services and features beyond the core payment processing functionality that provide additional value to the user.
  name: Payrix Value Added Services API
  phrasing_intents:
  - id: getValueAddedServicesEnablementStatusTargetId
    intent: Check a merchant's VAS enablement status
    question: Is FraudSight enabled for a specific merchant?
  phrasing_ops: 1
  slug: payrix-value-added-services-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: VAS EfeOffer Updates provides Access to view Embedded Finance offer updates for Referrers. It holds historic data on an offer through the offer life cycle.
  name: Payrix VAS EfeOffer Updates API
  phrasing_intents:
  - id: getVasEfeOfferUpdatesId
    intent: Get one EFE offer update
    question: How do I look up a single EFE offer update by ID?
  - id: getVasEfeOfferUpdates
    intent: List EFE offer updates
    question: Which EFE offer updates have been sent to my merchants?
  phrasing_ops: 2
  slug: payrix-vas-efeoffer-updates-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: VAS EfeOffers provides Access to view Embedded Finance offers for Referrers and Merchants, including terms, eligibility and application details.
  name: Payrix VAS EfeOffers API
  phrasing_intents:
  - id: getVasEfeOffersId
    intent: Get one EFE offer
    question: Can I look up a single EFE offer by ID?
  - id: getVasEfeOffers
    intent: List EFE offers
    question: Which EFE offers are set up for our EFE program?
  phrasing_ops: 2
  slug: payrix-vas-efeoffers-api
- baseURL: https://api.payrix.com
  baseurl_source: declared
  description: 'Resources that deal with third-party entities (non-facilitators and non-merchants) that are involved with the merchant processing and provide a service (or set of services) to the merchant, for which '
  name: Payrix Vendors API
  phrasing_intents:
  - id: getVendorsId
    intent: Get a third-party vendor
    question: How do I look up a referral platform vendor by ID?
  - id: putVendorsId
    intent: Update a third-party vendor
    question: How do I deactivate or freeze a vendor?
  - id: deleteVendorsId
    intent: Delete a third-party vendor
    question: How do I remove a vendor that is no longer used?
  - id: getVendors
    intent: List third-party vendors
    question: Which referral platforms are set up as vendors?
  phrasing_ops: 4
  slug: payrix-vendors-api
artifact_total: 206
asyncapis:
- description: ''
  name: Payrix Webhooks
  slug: payrix-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/payrix/plans/payrix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payrix-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/payrix/capabilities/payrix-capability-edges.yml
  title: Payrix Business Capability Map
  type: CapabilityMap
  url: capabilities/payrix-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/payrix/rules/payrix-rules.yml
  title: ''
  type: Spectral
  url: rules/payrix-rules.yml
- group: design
  href: https://artifacts.apis.io/payrix/json-ld/payrix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payrix-context.jsonld
- group: design
  href: https://artifacts.apis.io/payrix/vocabulary/payrix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payrix-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/payrix/well-known/payrix-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payrix-status-security.txt
- group: agent
  href: https://artifacts.apis.io/payrix/well-known/payrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payrix-well-known.yml
- group: agent
  href: https://artifacts.apis.io/payrix/agentic-access/payrix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payrix-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/payrix/rate-limits/payrix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payrix-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/payrix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payrix/asyncapi/payrix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/payrix-webhooks.yml
- group: design
  href: https://artifacts.apis.io/payrix/data-model/payrix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payrix-data-model.yml
- group: design
  href: https://artifacts.apis.io/payrix/components/payrix-components.yml
  title: ''
  type: Components
  url: components/payrix-components.yml
- group: operate
  href: https://artifacts.apis.io/payrix/changelog/payrix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/payrix-changelog.yml
- group: design
  href: https://artifacts.apis.io/payrix/conventions/payrix-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payrix-conventions.yml
- group: design
  href: https://artifacts.apis.io/payrix/conventions/payrix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payrix-conventions.yml
- group: start
  href: https://artifacts.apis.io/payrix/sandbox/payrix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payrix-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payrix.com/
- group: design
  href: https://artifacts.apis.io/payrix/lifecycle/payrix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payrix-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/payrix/errors/payrix-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/payrix-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/payrix/errors/payrix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payrix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payrix/conformance/payrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payrix-conformance.yml
- group: other
  href: https://artifacts.apis.io/payrix/overlays/payrix-merchant-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payrix-merchant-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/payrix/llms/payrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payrix-llms.txt
- group: build
  href: https://artifacts.apis.io/payrix/packages/payrix-packages.yml
  title: ''
  type: SDKs
  url: packages/payrix-packages.yml
- group: build
  href: https://artifacts.apis.io/payrix/packages/payrix-packages.yml
  title: ''
  type: Packages
  url: packages/payrix-packages.yml
- group: auth
  href: https://artifacts.apis.io/payrix/authentication/payrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payrix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/payrix/security/payrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payrix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.worldpay.com/apis/payrix
- group: docs
  title: ''
  type: Documentation
  url: https://resource.payrix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.worldpay.com/api-specification/payrix/partner
- group: start
  title: ''
  type: GettingStarted
  url: https://resource.payrix.com/docs/get-started-with-payrix-pro
- group: operate
  title: ''
  type: Support
  url: https://resource.payrix.com/docs/partner-support-guide
- group: company
  title: ''
  type: Blog
  url: https://platforms.worldpay.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payrix
- group: operate
  title: ''
  type: ChangeLog
  url: https://resource.payrix.com/docs/release-notes
- group: start
  title: ''
  type: SignUp
  url: https://test-portal.payrix.com/signup/payrixsandbox
- group: start
  title: ''
  type: Login
  url: https://portal.payrix.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worldpay.com/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.worldpay.com/policies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worldpay-for-platforms/
created: '2026-09-20'
description: 'Payrix, now operating as Worldpay for Platforms, is an embedded payments provider for vertical SaaS platforms. Its Payrix Pro product is a white-label payment facilitation platform: a REST API and portal for merchant boarding and underwriting, card and eCheck transaction processing, tokenization, recurring billing, fees, disbursements and payouts, chargebacks, risk decisions, embedded finance and reporting, plus hosted PayFields and PayFrame checkout components and mobile/terminal SDKs. Payrix was acquired by FIS/Worldpay, and its API reference and OpenAPI specifications are now published on the Worldpay Developer Hub while api.payrix.com remains the production API host.'
image: https://platforms.worldpay.com/wp-content/uploads/2025/03/Website-Hero-Image-Option-2.png
json_schemas:
- name: accountVerificationsResponseResult
  property_count: 1
  slug: payrix-account-verifications-response-result
- name: accountsPostRequest
  property_count: 14
  slug: payrix-accounts-post-request
- name: accountsPutRequest
  property_count: 10
  slug: payrix-accounts-put-request
- name: accountsResponseResult
  property_count: 1
  slug: payrix-accounts-response-result
- name: adjustmentsResponseResult
  property_count: 1
  slug: payrix-adjustments-response-result
- name: aggregationResultsGroupsResponseResult
  property_count: 1
  slug: payrix-aggregation-results-groups-response-result
- name: aggregationResultsResponseResult
  property_count: 1
  slug: payrix-aggregation-results-response-result
- name: aggregationsPostRequest
  property_count: 22
  slug: payrix-aggregations-post-request
- name: aggregationsPutRequest
  property_count: 22
  slug: payrix-aggregations-put-request
- name: aggregationsResponseResult
  property_count: 1
  slug: payrix-aggregations-response-result
- name: alertActionsPostRequest
  property_count: 10
  slug: payrix-alert-actions-post-request
- name: alertActionsPutRequest
  property_count: 9
  slug: payrix-alert-actions-put-request
- name: alertActionsResponseResult
  property_count: 1
  slug: payrix-alert-actions-response-result
- name: alertTriggersPostRequest
  property_count: 7
  slug: payrix-alert-triggers-post-request
- name: alertTriggersPutRequest
  property_count: 7
  slug: payrix-alert-triggers-put-request
- name: alertTriggersResponseResult
  property_count: 1
  slug: payrix-alert-triggers-response-result
- name: alertsPostRequest
  property_count: 11
  slug: payrix-alerts-post-request
- name: alertsPutRequest
  property_count: 9
  slug: payrix-alerts-put-request
- name: alertsResponseResult
  property_count: 1
  slug: payrix-alerts-response-result
- name: apiKeysPostRequest
  property_count: 7
  slug: payrix-api-keys-post-request
- name: apiKeysPutRequest
  property_count: 5
  slug: payrix-api-keys-put-request
- name: apikeysResponseResult
  property_count: 1
  slug: payrix-apikeys-response-result
- name: appleDomainsMassEnablementCsvResponseResult
  property_count: 1
  slug: payrix-apple-domains-mass-enablement-csv-response-result
- name: appleDomainsMassEnablementForMerchantList
  property_count: 1
  slug: payrix-apple-domains-mass-enablement-for-merchant-list
- name: appleDomainsResponseResult
  property_count: 1
  slug: payrix-apple-domains-response-result
- name: applePayForMerchantListPostRequest
  property_count: 1
  slug: payrix-apple-pay-for-merchant-list-post-request
- name: assessmentsResponseResult
  property_count: 1
  slug: payrix-assessments-response-result
- name: authTokensPostRequest
  property_count: 5
  slug: payrix-auth-tokens-post-request
- name: authTokensPutRequest
  property_count: 3
  slug: payrix-auth-tokens-put-request
- name: authTokensResponseResult
  property_count: 1
  slug: payrix-auth-tokens-response-result
- name: batchesPostRequest
  property_count: 8
  slug: payrix-batches-post-request
- name: batchesPutRequest
  property_count: 6
  slug: payrix-batches-put-request
- name: batchesResponseResult
  property_count: 1
  slug: payrix-batches-response-result
- name: billingEventsPostRequest
  property_count: 6
  slug: payrix-billing-events-post-request
- name: billingEventsPutRequest
  property_count: 6
  slug: payrix-billing-events-put-request
- name: billingEventsResponseResult
  property_count: 1
  slug: payrix-billing-events-response-result
- name: billingModifiersPostRequest
  property_count: 8
  slug: payrix-billing-modifiers-post-request
- name: billingModifiersPutRequest
  property_count: 8
  slug: payrix-billing-modifiers-put-request
- name: billingModifiersResponseResult
  property_count: 1
  slug: payrix-billing-modifiers-response-result
- name: billingsPostRequest
  property_count: 20
  slug: payrix-billings-post-request
- name: billingsPutRequest
  property_count: 18
  slug: payrix-billings-put-request
- name: billingsResponseResult
  property_count: 1
  slug: payrix-billings-response-result
- name: binsResponseResult
  property_count: 1
  slug: payrix-bins-response-result
- name: changeRequestsResponseResult
  property_count: 1
  slug: payrix-change-requests-response-result
- name: chargebackDocumentsPostRequest
  property_count: 8
  slug: payrix-chargeback-documents-post-request
- name: chargebackDocumentsResponseResult
  property_count: 1
  slug: payrix-chargeback-documents-response-result
- name: chargebackMessagePostRequest
  property_count: 13
  slug: payrix-chargeback-message-post-request
- name: chargebackMessageResultsResponseResult
  property_count: 1
  slug: payrix-chargeback-message-results-response-result
- name: chargebackMessagesResponseResult
  property_count: 1
  slug: payrix-chargeback-messages-response-result
- name: chargebackStatusesResponseResult
  property_count: 1
  slug: payrix-chargeback-statuses-response-result
- name: chargebacksDocumentsPutRequest
  property_count: 7
  slug: payrix-chargebacks-documents-put-request
- name: chargebacksResponseResult
  property_count: 1
  slug: payrix-chargebacks-response-result
- name: confirmCodesPostRequest
  property_count: 6
  slug: payrix-confirm-codes-post-request
- name: confirmCodesResponseResult
  property_count: 1
  slug: payrix-confirm-codes-response-result
- name: contactsPostRequest
  property_count: 16
  slug: payrix-contacts-post-request
- name: contactsPutRequest
  property_count: 16
  slug: payrix-contacts-put-request
- name: contactsResponseResult
  property_count: 1
  slug: payrix-contacts-response-result
- name: credentialsPostRequest
  property_count: 12
  slug: payrix-credentials-post-request
- name: updateApplePayDomainPostRequest
  property_count: 1
  slug: payrix-update-apple-pay-domain-post-request
- name: updateApplePayDomainResponseResult
  property_count: 1
  slug: payrix-update-apple-pay-domain-response-result
jsonld:
- class_count: 120
  name: Payrix Context
  property_count: 362
  slug: payrix-context
layout: provider
modified: '2026-09-20'
name: Payrix
nav: Providers
network: true
overview: 'Payrix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 133 APIs, including Accounts API, Accounts Verifications API, Adjustments API, and 130 more. Tagged areas include Company, Payments, Embedded Payments, Payment Facilitation, and Merchant Onboarding.


  The Payrix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Payrix''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Payrix Plans Pricing
  plan_count: 0
  slug: payrix-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Payrix Rate Limits
  slug: payrix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Payrix API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: payrix-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.5
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 133
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payrix/payrix-2026-10-11T191327.png
security:
- kind: authentication
  name: Payrix Authentication
  slug: payrix-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Payrix Domain Security
  slug: payrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: payrix-board-merchant
  slug: payrix-board-merchant
  url: https://artifacts.apis.io/payrix/skills/payrix-board-merchant.md
- name: payrix-process-payment
  slug: payrix-process-payment
  url: https://artifacts.apis.io/payrix/skills/payrix-process-payment.md
- name: payrix-recurring-billing
  slug: payrix-recurring-billing
  url: https://artifacts.apis.io/payrix/skills/payrix-recurring-billing.md
- name: payrix-reverse-or-refund
  slug: payrix-reverse-or-refund
  url: https://artifacts.apis.io/payrix/skills/payrix-reverse-or-refund.md
- name: payrix-subscribe-webhooks
  slug: payrix-subscribe-webhooks
  url: https://artifacts.apis.io/payrix/skills/payrix-subscribe-webhooks.md
slug: payrix
tags:
- Company
- Payments
- Embedded Payments
- Payment Facilitation
- Merchant Onboarding
- Fintech
- Payouts
- Chargebacks
- Subscription
website: https://payrix.com/
---
