---
access_model:
  confidence: high
  label: Enterprise - public contracts, gated credentials
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://tech.sofi.com/lp/request-access/
  - plans/sofi-technologies-plans-pricing.yml
  trial: true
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
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 169
  human_in_the_loop: 8
  name: SoFi Technologies Agentic Access
  operation_count: 258
  slug: sofi-technologies-agentic-access
  summary_line: 258 operations · 169 acting · 8 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Account Events Webhook API from SoFi Technologies — 1 operation(s) for account events webhook.
  name: SoFi Technologies Account Events Webhook API
  phrasing_intents:
  - id: webhook_account_event_post
    intent: Receive an account event webhook from Galileo
    question: How do I get notified when a card is activated, updated or shipped on an account?
  phrasing_ops: 1
  slug: sofi-technologies-account-events-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Account-Level Controls API from SoFi Technologies — 9 operation(s) for account-level controls.
  name: SoFi Technologies Account-Level Controls API
  phrasing_intents:
  - id: post_setaccountlevelauthcontrol
    intent: Set an account-level velocity control
    question: How do I cap the number of transactions per day for an account?
  - id: post_getauthcontrol
    intent: Get an account-level velocity control
    question: What transaction limit is set on an account-level velocity control?
  - id: post_getmcccontrols
    intent: List an account's MCC controls
    question: Which merchant categories are blocked or allowed for an account?
  - id: post_getmerchantcontrols
    intent: List an account's merchant ID controls
    question: Which merchant IDs are blocked or allowed for an account?
  - id: post_setaccountlevelmcccontrols
    intent: Set account-level MCC controls
    question: How do I block a merchant category range for an account?
  - id: post_setaccountlevelmerchantcontrol
    intent: Set account-level merchant ID controls
    question: How do I block a specific merchant ID for an account?
  - id: post_deleteaccountlevelauthcontrol
    intent: Delete an account-level velocity control
    question: How do I remove a velocity control from an account?
  - id: post_deleteaccountlevelmcccontrol
    intent: Delete an account-level MCC control
    question: How do I remove an MCC range control from an account?
  phrasing_ops: 9
  slug: sofi-technologies-account-level-controls-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Accounts and Cards API from SoFi Technologies — 47 operation(s) for accounts and cards.
  name: SoFi Technologies Accounts and Cards API
  phrasing_intents:
  - id: post_getbalance
    intent: Get an account's balance
    question: How much money is in a customer's account?
  - id: post_createaccount
    intent: Open a new customer account
    question: How do I open a new account for a customer with a card and funds loaded?
  - id: post_getaccountcards
    intent: Get a customer's accounts and cards
    question: Which accounts and cards belong to a customer, no matter their status?
  - id: post_modifystatus
    intent: Change an account or card status
    question: How do I freeze a card for a set period?
  - id: post_addaccount
    intent: Add a secondary account to a customer
    question: How do I add a savings account to an existing customer?
  - id: post_updateaccount
    intent: Update a customer's profile
    question: How do I change a customer's address or phone number in an existing account?
  - id: post_getcard
    intent: Get card details for an account
    question: What card number and expiry are on a customer's account?
  - id: post_getaccesstoken
    intent: Get a link to view a card
    question: How do I send a customer a link to view their card?
  phrasing_ops: 47
  slug: sofi-technologies-accounts-and-cards-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The ACH Debit Webhook API from SoFi Technologies — 1 operation(s) for ach debit webhook.
  name: SoFi Technologies ACH Debit Webhook API
  phrasing_intents:
  - id: webhook_ach_debit_post
    intent: Approve or deny an incoming ACH debit
    question: How do I approve an ACH debit that's coming in?
  phrasing_ops: 1
  slug: sofi-technologies-ach-debit-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Alerts API from SoFi Technologies — 7 operation(s) for alerts.
  name: SoFi Technologies Alerts API
  phrasing_intents:
  - id: post_getalerts
    intent: List a customer's alert preferences
    question: Which alert types can a customer choose to receive?
  - id: post_getalertsblackout
    intent: Get customer alert blackout preferences
    question: When are customers' alerts turned off for a mortgage account?
  - id: post_getcarrierlist
    intent: List mobile carriers for alerts
    question: Which mobile carriers can alert messages be sent to?
  - id: post_modifyondemandalertstatus
    intent: Register or unregister on-demand alerts
    question: How do I register a customer for on-demand alerts?
  - id: post_setalerts
    intent: Set an account's alert preferences
    question: How do I enable specific alert types for an account?
  - id: post_setalertsblackout
    intent: Set an account's alert blackout hours
    question: How do I stop alerts from being sent during certain hours?
  - id: post_verifyondemandalertstatus
    intent: Check on-demand alert eligibility
    question: Can a customer use on-demand alerts?
  phrasing_ops: 7
  slug: sofi-technologies-alerts-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Attachments API from SoFi Technologies — 1 operation(s) for attachments.
  name: SoFi Technologies Attachments API
  phrasing_intents:
  - id: postClaimAttachmentsAdd
    intent: Add attachments to a dispute claim
    question: How do I attach proof documents to an existing dispute claim?
  phrasing_ops: 1
  slug: sofi-technologies-attachments-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Auth API Webhook API from SoFi Technologies — 2 operation(s) for auth api webhook.
  name: SoFi Technologies Auth API Webhook API
  phrasing_intents:
  - id: webhook_authorization_post_2
    intent: Respond to an authorization request (v2.0)
    question: How do I approve or decline an authorization request sent to my v2.0 webhook?
  - id: webhook_authorization_post_3
    intent: Respond to an authorization request (v3.0)
    question: How do I decide whether to approve a card transaction in my v3.0 webhook?
  phrasing_ops: 2
  slug: sofi-technologies-auth-api-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Authorization Events Webhook API from SoFi Technologies — 1 operation(s) for authorization events webhook.
  name: SoFi Technologies Authorization Events Webhook API
  phrasing_intents:
  - id: webhook_authorization_event_post
    intent: Receive card authorization events
    question: How does Galileo notify me when a card authorization is denied?
  phrasing_ops: 1
  slug: sofi-technologies-authorization-events-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Billpay Webhook API from SoFi Technologies — 1 operation(s) for billpay webhook.
  name: SoFi Technologies Billpay Webhook API
  phrasing_intents:
  - id: webhook_billpay_post
    intent: Approve or deny a billpay transaction
    question: How do I approve a bill payment through the billpay webhook?
  phrasing_ops: 1
  slug: sofi-technologies-billpay-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Claim API from SoFi Technologies — 4 operation(s) for claim.
  name: SoFi Technologies Claim API
  phrasing_intents:
  - id: postClaimReopenRequest
    intent: Request a claim be reopened
    question: How do I ask to reopen a claim that was closed?
  - id: postClaimWithdrawRequest
    intent: Request a claim be withdrawn
    question: Can I withdraw a claim I opened?
  - id: postClaimList
    intent: List claims
    question: Which claims have been opened on a cardholder's account?
  - id: postClaimDetailsRetrieve
    intent: Get claim details
    question: What are the details of a specific claim?
  phrasing_ops: 4
  slug: sofi-technologies-claim-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Configuration API from SoFi Technologies — 1 operation(s) for configuration.
  name: SoFi Technologies Configuration API
  phrasing_intents:
  - id: pubconfig_post_getproductconfig
    intent: Get a product configuration section
    question: What does a particular section of a product's configuration contain?
  phrasing_ops: 1
  slug: sofi-technologies-configuration-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Corporate Credit and RTF API from SoFi Technologies — 8 operation(s) for corporate credit and rtf.
  name: SoFi Technologies Corporate Credit and RTF API
  phrasing_intents:
  - id: post_getrtfaccountrelationship
    intent: Find the funding account for an RTF spending account
    question: Which Real-Time Funding account funds a particular RTF spending account?
  - id: post_getcorporatecreditchangehistory
    intent: Get the credit limit change history for a funding account
    question: How has the credit limit on my corporate credit funding account changed over time?
  - id: post_getcorporatecreditsummary
    intent: Get a funding account's credit limit and available balance
    question: What is the current credit limit and how much is still available on my funding account?
  - id: post_setcorporatecreditlimit
    intent: Set the credit limit on a funding account
    question: How do I raise or lower the credit limit on a corporate credit funding account?
  - id: post_iscorpcreditfundingaccount
    intent: Check if an account is a corporate credit funding account
    question: Is a given account a corporate credit funding account?
  - id: post_iscorpcreditspendingaccount
    intent: Check if an account is a corporate credit spending account
    question: Is a given account a corporate credit spending account?
  - id: post_isrtffundingaccount
    intent: Check if an RTF spending account is a funding account
    question: Does an RTF spending account have funding account status?
  - id: post_isrtfspendingaccount
    intent: Verify an account is an RTF spending account
    question: Is this account number an RTF spending account under Real-Time Funding?
  phrasing_ops: 8
  slug: sofi-technologies-corporate-credit-and-rtf-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Corporate Hierarchy API from SoFi Technologies — 9 operation(s) for corporate hierarchy.
  name: SoFi Technologies Corporate Hierarchy API
  phrasing_intents:
  - id: post_creategroup
    intent: Create a root or non-root group
    question: How do I create a root group with a business profile?
  - id: post_updategroup
    intent: Update a group's details
    question: Can I change the phone number on a group?
  - id: post_getrootgroups
    intent: List root groups
    question: Which root groups exist in my core?
  - id: post_getgroupsinfo
    intent: Get information about groups
    question: What are the details of several groups?
  - id: post_setaccountgrouprelationships
    intent: Link accounts to a group
    question: How do I assign accounts to a group?
  - id: post_removeaccountgrouprelationship
    intent: Remove accounts from a group
    question: How do I unlink accounts from a group?
  - id: post_getgrouphierarchy
    intent: Get a group's hierarchy
    question: What subgroups sit under a group?
  - id: post_getaccountgrouprelationships
    intent: List accounts in a group
    question: Which accounts belong to a group?
  phrasing_ops: 9
  slug: sofi-technologies-corporate-hierarchy-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Credit API from SoFi Technologies — 8 operation(s) for credit.
  name: SoFi Technologies Credit API
  phrasing_intents:
  - id: post_getcreditlimitchangehistory
    intent: List credit limit change history
    question: What has my credit limit been changed to over time?
  - id: post_setcreditlimit
    intent: Set a credit limit
    question: How do I raise or lower a cardholder's credit limit?
  - id: post_getcreditsummary
    intent: Get a credit account's summary
    question: What is the most recent bill balance and available credit on a credit account?
  - id: post_setautopayplan
    intent: Set or update autopay
    question: How do I enroll a credit account in autopay?
  - id: post_setautopayattempt
    intent: Set autopay retry attempts
    question: How many times will an autopay retry if the first attempt fails?
  - id: post_getautopayhistory
    intent: Get autopay transaction history
    question: Which autopay transactions went through for an account last month?
  - id: post_getautopayplan
    intent: Get an account's autopay plan
    question: Is autopay enabled on this credit account and when is the next payment?
  - id: post_getauthorizedusers
    intent: List authorized users on an account
    question: Who are the authorized users on a credit account?
  phrasing_ops: 8
  slug: sofi-technologies-credit-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Dispute Management API from SoFi Technologies — 7 operation(s) for dispute management.
  name: SoFi Technologies Dispute Management API
  phrasing_intents:
  - id: dispute_post_getcaseconfirmation
    intent: Get the confirmation number and PDF for a submitted dispute
    question: How do I get the confirmation number and PDF after I submit a dispute claim?
  - id: dispute_post_addattachments
    intent: Attach documents to a dispute
    question: How do I attach receipts and screenshots to a dispute?
  - id: dispute_post_ping
    intent: Test dispute API connectivity and permissions
    question: How do I test that my dispute API credentials work?
  - id: dispute_post_gettransactionslist
    intent: List transactions disputed in a case
    question: Which transactions are included in a particular dispute?
  - id: dispute_post_getcaselist
    intent: List submitted disputes
    question: What disputes have I submitted recently?
  - id: dispute_post_getrequirements
    intent: Get the documents required for a dispute
    question: What documents does the issuer require for my dispute?
  - id: dispute_post_adddocument
    intent: Submit a required document to a dispute
    question: How do I submit the documents the issuer asked for?
  phrasing_ops: 7
  slug: sofi-technologies-dispute-management-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Disputed Transactions API from SoFi Technologies — 1 operation(s) for disputed transactions.
  name: SoFi Technologies Disputed Transactions API
  phrasing_intents:
  - id: postTransactionsList
    intent: List transactions on a claim
    question: Which transactions are on a given claim?
  phrasing_ops: 1
  slug: sofi-technologies-disputed-transactions-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Documents API from SoFi Technologies — 2 operation(s) for documents.
  name: SoFi Technologies Documents API
  phrasing_intents:
  - id: postRetrieveRequirements
    intent: List documents needed for a claim
    question: What documents are still missing for a cardholder's dispute claim?
  - id: postClaimDocumentsAdd
    intent: Upload documents to a claim
    question: How do I upload proof documents to a dispute claim?
  phrasing_ops: 2
  slug: sofi-technologies-documents-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The External Account Links API from SoFi Technologies — 7 operation(s) for external account links.
  name: SoFi Technologies External Account Links API
  phrasing_intents:
  - id: paymenthub_post_createexternalaccountlink
    intent: Link an external bank account
    question: How do I link a user's external bank account to their caller account?
  - id: paymenthub_post_loadexternalaccountlinks
    intent: Link external accounts from a partner integration
    question: How do I link external accounts through a third-party integration like Finicity?
  - id: paymenthub_post_modifyexternalaccountlink
    intent: Update an existing external account link
    question: How do I rename an external account link I already created?
  - id: paymenthub_post_getexternalaccountlink
    intent: Get an external account link
    question: What are the details of one external account link?
  - id: paymenthub_post_listexternalaccountlinks
    intent: List external account links
    question: Which external accounts are linked to my caller account?
  - id: paymenthub_post_removeexternalaccountlink
    intent: Remove an external account link
    question: How do I unlink an external account?
  - id: paymenthub_post_getexternalaccountlinkaccess
    intent: Start a secure session to link an external account
    question: How do I start a secure session for a user to link their external account?
  phrasing_ops: 7
  slug: sofi-technologies-external-account-links-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Federal Benefit Enrollment API from SoFi Technologies — 4 operation(s) for federal benefit enrollment.
  name: SoFi Technologies Federal Benefit Enrollment API
  phrasing_intents:
  - id: post_createfbenrollment
    intent: Enroll a beneficiary for federal benefits
    question: How do I get a client's federal benefit payments deposited by ACH?
  - id: post_updatefbenrollment
    intent: Update an existing federal benefits enrollment
    question: Can I fix a name or SSN on a federal benefits enrollment before resubmitting it?
  - id: post_getfbenrollments
    intent: Look up federal benefit enrollments
    question: Has a beneficiary already enrolled for federal benefits on a given account?
  - id: post_resubmitfbenrollment
    intent: Resubmit an amended federal benefits enrollment
    question: How do I correct a name or SSN on a benefits enrollment and send it again?
  phrasing_ops: 4
  slug: sofi-technologies-federal-benefit-enrollment-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Instant Issue API from SoFi Technologies — 7 operation(s) for instant issue.
  name: SoFi Technologies Instant Issue API
  phrasing_intents:
  - id: post_voidcreateaccount
    intent: Void an instant-issue card account
    question: How do I cancel an instant-issue card account I created?
  - id: post_verifyinstantissuecard
    intent: Look up an instant-issue card
    question: What data is stored on a prepaid card I issued?
  - id: post_movecard
    intent: Move an instant-issue card to a location
    question: How do I move a prepaid card to a different store location?
  - id: post_getbulkcardorder
    intent: Get a bulk card order
    question: What are the details of a bulk order I placed for instant-issue cards?
  - id: post_createbulkcardorder
    intent: Order a bulk shipment of instant-issue cards
    question: How do I order a batch of prepaid cards to ship to my store?
  - id: post_movecardinventory
    intent: Reallocate card inventory
    question: How do I move a batch of prepaid cards to another location?
  - id: post_getloadlocations
    intent: Find load locations near a postal code
    question: Where can I load prepaid cards near a given postal code?
  phrasing_ops: 7
  slug: sofi-technologies-instant-issue-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Intake API from SoFi Technologies — 17 operation(s) for intake.
  name: SoFi Technologies Intake API
  phrasing_intents:
  - id: postClaimCreate
    intent: Create a dispute claim
    question: How do I start a chargeback claim for a cardholder?
  - id: postRetrieveReasons
    intent: Get the claim reason questionnaire
    question: What questions does the dispute system ask to classify a claim?
  - id: postClaimReasonsAdd
    intent: Submit claim reason answers
    question: How do I answer the claim type and reason questions?
  - id: postRetrieveTransactions
    intent: Find transactions to add to a claim
    question: Which transactions can I add to a claim?
  - id: postClaimTransactionsAdd
    intent: Add transactions to a claim
    question: How do I add disputed transactions to a claim?
  - id: postRetrieveQuestionnaire
    intent: Get the claim questionnaire
    question: What questions does the dispute claim intake form ask?
  - id: postRetrieveOtherAccounts
    intent: List other accounts for a claim
    question: Which other accounts does a cardholder have for a duplicate transaction claim?
  - id: postRetrieveCreditTransactions
    intent: List credit transactions for a claim
    question: Which credit transactions were issued on the account in a given date range?
  phrasing_ops: 17
  slug: sofi-technologies-intake-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Intake Flow API from SoFi Technologies — 15 operation(s) for intake flow.
  name: SoFi Technologies Intake Flow API
  phrasing_intents:
  - id: dispute_post_submitcase
    intent: Submit a dispute case for final review
    question: How do I finalize a dispute once the account holder presses submit?
  - id: dispute_post_createcase
    intent: Start a new dispute claim
    question: How do I open a new dispute claim for a cardholder?
  - id: dispute_post_getcasereasons
    intent: Get dispute reason questions
    question: What reason questions does the cardholder answer when disputing a transaction?
  - id: dispute_post_addcasereasons
    intent: Answer dispute reason questions
    question: How do I record the cardholder's reason for disputing a transaction?
  - id: dispute_post_gettransactions
    intent: List transactions eligible for dispute
    question: Which transactions on the cardholder's account can be disputed?
  - id: dispute_post_getquestionnaire
    intent: Get follow-up questions for a dispute
    question: What follow-up questions does the cardholder answer after choosing a dispute reason?
  - id: dispute_post_addquestionnaire
    intent: Answer follow-up questions for a dispute
    question: How do I submit the cardholder's answers to follow-up dispute questions?
  - id: dispute_post_getdocrequirements
    intent: Get documents required for a dispute
    question: What documents does the cardholder need to fill out for a dispute?
  phrasing_ops: 15
  slug: sofi-technologies-intake-flow-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The IVR API from SoFi Technologies — 3 operation(s) for ivr.
  name: SoFi Technologies IVR API
  phrasing_intents:
  - id: post_getivrcallstatus
    intent: Check the status of an outbound IVR call
    question: Has the IVR PIN-setting call I placed gone through?
  - id: post_createivrcall
    intent: Place an outbound IVR call to set a PIN
    question: How do I call a cardholder to set their PIN over IVR?
  - id: post_getivrcallidentifier
    intent: Find the call ID for an inbound IVR call
    question: Which IVR call record is linked to a customer's phone number?
  phrasing_ops: 3
  slug: sofi-technologies-ivr-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The IVS API from SoFi Technologies — 6 operation(s) for ivs.
  name: SoFi Technologies IVS API
  phrasing_intents:
  - id: risk2_post_ivs-2-0-verifycustomer
    intent: Verify a customer's identity
    question: How do I verify a person's identity with IVS?
  - id: risk2_post_ivs-2-0-getapplicationstatus
    intent: Check an application's status
    question: Is an existing application still pending a decision?
  - id: risk2_post_ivs-2-0-closeapplication
    intent: Close an application
    question: How do I close an application that is no longer needed?
  - id: risk2_post_ivs-2-0-getcustomerstatus
    intent: Get a customer's verification standing
    question: Has a customer's verification been approved or declined?
  - id: risk2_post_ivs-2-0-closecustomer
    intent: Close a customer account
    question: How do I close a customer's account and stop verification?
  - id: risk2_post_ivs-2-0-getverificationdocuments
    intent: List documents in a verification journey
    question: Which documents were submitted in a verification journey?
  phrasing_ops: 6
  slug: sofi-technologies-ivs-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: Loan management endpoints.
  name: SoFi Technologies Loan API
  phrasing_intents:
  - id: lending_post_updateLoanStatus
    intent: Charge off a loan
    question: How do I mark a customer's loan as charged off?
  - id: lending_post_simulateLoan
    intent: Simulate loan terms for a customer
    question: What APR and term would a customer get on a loan simulation?
  - id: lending_post_getLoanTransactionHistory
    intent: Get a loan's transaction history
    question: When was a loan created and when were fees assessed or waived?
  - id: lending_post_getLoanStatus
    intent: Get a loan's current status
    question: Is a customer's loan current, delinquent or charged off?
  - id: lending_post_getLoanPaymentSchedule
    intent: Get a loan's payment schedule
    question: What are the due dates and amounts for a loan's installments?
  - id: lending_post_getLoanInstallmentStatuses
    intent: Get each installment's status
    question: Which installments of a loan have been paid and which are still due?
  - id: lending_post_createSMBLoan
    intent: Create a small business loan
    question: How do I create an installment loan for a small business customer?
  - id: lending_post_createLoan
    intent: Create a consumer loan
    question: How do I create an installment loan for an individual customer?
  phrasing_ops: 10
  slug: sofi-technologies-loan-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Location Management API from SoFi Technologies — 5 operation(s) for location management.
  name: SoFi Technologies Location Management API
  phrasing_intents:
  - id: post_createlocation
    intent: Create a new store location
    question: How do I add a new store location under a parent location?
  - id: post_modifylocation
    intent: Update a store location's details
    question: Can I change the phone number on an existing store location?
  - id: post_getlocations
    intent: Search store locations
    question: Which store locations match a partial name or address?
  - id: post_createlocationfee
    intent: Create a fee assessed at a location
    question: How do I charge a flat fee at a store location?
  - id: post_modifylocationfee
    intent: Modify or deactivate a location fee
    question: Can I raise an existing location fee?
  phrasing_ops: 5
  slug: sofi-technologies-location-management-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Miscellaneous API from SoFi Technologies — 5 operation(s) for miscellaneous.
  name: SoFi Technologies Miscellaneous API
  phrasing_intents:
  - id: post_ping
    intent: Ping the API to test connectivity
    question: How do I test that my API access credentials actually work?
  - id: post_getpromontorybanklist
    intent: Get Promontory Bank balances
    question: What balances does Promontory Bank hold for a given account?
  - id: post_getingocustomerid
    intent: Get an Ingo customer ID
    question: How do I find the Ingo Money customer ID for a cardholder's device?
  - id: post_getcallstatus
    intent: Check the status of a past API call
    question: Did a previous API call succeed, and what was its response code?
  - id: post_getproductinfo
    intent: Search product configurations
    question: What configurations are set on a product by its ID or name?
  phrasing_ops: 5
  slug: sofi-technologies-miscellaneous-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Overdraft API from SoFi Technologies — 3 operation(s) for overdraft.
  name: SoFi Technologies Overdraft API
  phrasing_intents:
  - id: post_getoverdraftbalance
    intent: Get an account's overdraft balance
    question: How much overdraft limit is left on an account?
  - id: post_setoverdraftlimit
    intent: Change an account's overdraft limit
    question: Can I raise the overdraft limit on an account?
  - id: post_getoverdraftlimitchangehistory
    intent: List an account's overdraft limit changes
    question: When was the overdraft limit changed on an account?
  phrasing_ops: 3
  slug: sofi-technologies-overdraft-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Risk API from SoFi Technologies — 3 operation(s) for risk.
  name: SoFi Technologies Risk API
  phrasing_intents:
  - id: risk_post_prp-1-0-getcardtransactionfraud
    intent: Evaluate a card transaction for fraud
    question: How do I check whether a card transaction is fraudulent?
  - id: risk_post_prp-1-0-getinstantverification
    intent: Verify an external bank account
    question: How do I confirm an external bank account belongs to the person who claims it?
  - id: risk_post_prp-1-0-getmoneymovementfraud
    intent: Evaluate a money movement for fraud
    question: Is a wire or ACH payment I'm processing actually fraudulent?
  phrasing_ops: 3
  slug: sofi-technologies-risk-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Settlement Events Webhook API from SoFi Technologies — 1 operation(s) for settlement events webhook.
  name: SoFi Technologies Settlement Events Webhook API
  phrasing_intents:
  - id: webhook_settlement_event_post
    intent: Receive card settlement events
    question: How do I get notified when a card transaction settles?
  phrasing_ops: 1
  slug: sofi-technologies-settlement-events-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Status API from SoFi Technologies — 1 operation(s) for status.
  name: SoFi Technologies Status API
  phrasing_intents:
  - id: postClaimRetrieve
    intent: Get a dispute claim's status
    question: What is the current status of a cardholder's dispute claim?
  phrasing_ops: 1
  slug: sofi-technologies-status-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Tasks API from SoFi Technologies — 4 operation(s) for tasks.
  name: SoFi Technologies Tasks API
  phrasing_intents:
  - id: postTaskSummary
    intent: Count a client's tasks
    question: How many tasks are open for a client?
  - id: postTaskList
    intent: List dispute tasks
    question: What tasks are open on my claims?
  - id: postTaskDetailsList
    intent: List details of tasks on a claim
    question: What details are available for tasks on a claim?
  - id: postTaskAction
    intent: Perform actions on tasks
    question: How do I complete a set of tasks in one request?
  phrasing_ops: 4
  slug: sofi-technologies-tasks-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Transaction Events Webhook API from SoFi Technologies — 1 operation(s) for transaction events webhook.
  name: SoFi Technologies Transaction Events Webhook API
  phrasing_intents:
  - id: webhook_transaction_event_post
    intent: Receive a Galileo transaction event webhook
    question: How does Galileo notify my system about account transactions like fees, payments or adjustments that don't go through an association?
  phrasing_ops: 1
  slug: sofi-technologies-transaction-events-webhook-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Transaction Simulation API from SoFi Technologies — 6 operation(s) for transaction simulation.
  name: SoFi Technologies Transaction Simulation API
  phrasing_intents:
  - id: post_createsimulatedcardauth
    intent: Simulate a card authorization
    question: How do I simulate a card authorization in the test environment?
  - id: post_createsimulatedcardsettle
    intent: Settle a simulated card authorization
    question: How do I settle a card authorization I simulated earlier?
  - id: post_createsimulatedachtransaction
    intent: Simulate an incoming ACH transaction
    question: How do I simulate a pending incoming ACH transaction?
  - id: post_cancelsimulatedachtransaction
    intent: Cancel a simulated incoming ACH transaction
    question: How do I cancel a simulated incoming ACH transaction before it is processed?
  - id: post_getsimulatedachtransaction
    intent: Get a simulated incoming ACH transaction
    question: What are the details of one simulated incoming ACH transaction?
  - id: post_getallsimulatedachtransactions
    intent: List pending simulated incoming ACH transactions
    question: What incoming ACH credit simulations are waiting to be processed?
  phrasing_ops: 6
  slug: sofi-technologies-transaction-simulation-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Transactions API from SoFi Technologies — 46 operation(s) for transactions.
  name: SoFi Technologies Transactions API
  phrasing_intents:
  - id: post_gettranshistory
    intent: Get posted transactions for a date range
    question: How do I pull a customer's settled transactions and fees for a date range?
  - id: post_getauthhistory
    intent: Get authorization history
    question: Which pending authorizations are still open on a card?
  - id: post_getaccountoverview
    intent: Get a customer's account overview
    question: What is the combined account overview for a customer's landing page?
  - id: post_createachtransaction
    intent: Move funds with an ACH transaction
    question: How do I send money from a customer account to a linked bank account by ACH?
  - id: post_addpaperbiller
    intent: Schedule a paper check bill payment
    question: How do I set up a recurring paper check payment to a biller?
  - id: post_modifypaperbiller
    intent: Change a paper biller's schedule
    question: How do I change the amount or frequency of an existing paper bill payment?
  - id: post_addrppsbiller
    intent: Schedule an electronic bill payment
    question: How do I set up an electronic bill payment to a company from the biller directory?
  - id: post_cancelbillpayment
    intent: Cancel a scheduled bill payment
    question: How do I stop a paper or electronic bill payment that hasn't gone out yet?
  phrasing_ops: 46
  slug: sofi-technologies-transactions-api
- baseURL: https://api-{corename}.{env}.gpsrv.com/intserv/4.0/
  baseurl_source: declared
  description: The Transfers API from SoFi Technologies — 4 operation(s) for transfers.
  name: SoFi Technologies Transfers API
  phrasing_intents:
  - id: paymenthub_post_createtransfer
    intent: Move funds between accounts
    question: How do I send money from one of my accounts to another?
  - id: paymenthub_post_listtransfers
    intent: List incoming and outgoing transfers
    question: What transfers have been sent or received on an account?
  - id: paymenthub_post_gettransfer
    intent: Get an outgoing transfer
    question: What is the status of a transfer I sent?
  - id: paymenthub_post_canceltransfer
    intent: Cancel an outgoing transfer
    question: Can I cancel a transfer that hasn't posted yet?
  phrasing_ops: 4
  slug: sofi-technologies-transfers-api
artifact_total: 49
asyncapis:
- description: ''
  name: Sofi Technologies Webhooks
  slug: sofi-technologies-webhooks
common:
- group: design
  href: https://artifacts.apis.io/sofi-technologies/rules/sofi-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/sofi-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/vocabulary/sofi-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sofi-technologies-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/sofi-technologies/hosts/sofi-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sofi-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/sofi-technologies/vendors/sofi-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sofi-technologies-vendors.yml
- group: other
  href: https://artifacts.apis.io/sofi-technologies/capabilities/sofi-technologies-capability-edges.yml
  title: SoFi Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/sofi-technologies-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-open-card-account.md
  title: ''
  type: AgentSkill
  url: skills/sofi-technologies-open-card-account.md
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-ach-money-movement.md
  title: ''
  type: AgentSkill
  url: skills/sofi-technologies-ach-money-movement.md
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-file-dispute-claim.md
  title: ''
  type: AgentSkill
  url: skills/sofi-technologies-file-dispute-claim.md
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/agentic-access/sofi-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sofi-technologies-agentic-access.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sofi.com/sofi-plus/
- group: operate
  title: ''
  type: StatusPage
  url: https://sofi.statuspage.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/SoFi
- group: design
  href: https://artifacts.apis.io/sofi-technologies/asyncapi/sofi-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sofi-technologies-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/mcp/sofi-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sofi-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/llms/sofi-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sofi-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/sofi-technologies/well-known/sofi-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sofi-technologies-well-known.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/conventions/sofi-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sofi-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/conventions/sofi-technologies-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sofi-technologies-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sofi-technologies/authentication/sofi-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sofi-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/errors/sofi-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sofi-technologies-problem-types.yml
- group: build
  href: https://artifacts.apis.io/sofi-technologies/errors/sofi-technologies-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/sofi-technologies-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/lifecycle/sofi-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sofi-technologies-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sofi-technologies/lifecycle/sofi-technologies-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sofi-technologies-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sofi-technologies/changelog/sofi-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sofi-technologies-changelog.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/conformance/sofi-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sofi-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/sofi-technologies/data-model/sofi-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sofi-technologies-data-model.yml
- group: start
  href: https://artifacts.apis.io/sofi-technologies/sandbox/sofi-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sofi-technologies-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/sofi-technologies/plans/sofi-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sofi-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sofi-technologies/rate-limits/sofi-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sofi-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sofi-technologies/finops/sofi-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/sofi-technologies-finops.yml
- group: auth
  href: https://artifacts.apis.io/sofi-technologies/security/sofi-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sofi-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sofi-technologies/security/sofi-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sofi-technologies-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/sofi-1
- group: other
  href: https://artifacts.apis.io/sofi-technologies/overlays/sofi-technologies-program-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sofi-technologies-program-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.sofi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tech.sofi.com/pro/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tech.sofi.com/pro/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tech.sofi.com/pro/reference/program-api-intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tech.sofi.com/pro/docs/quickstart
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/galileo-ft/workspace
- group: start
  title: ''
  type: SignUp
  url: https://tech.sofi.com/lp/request-access/
- group: operate
  title: ''
  type: Support
  url: https://tech.sofi.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://tech.sofi.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://tech.sofi.com/news/
- group: company
  title: ''
  type: About
  url: https://tech.sofi.com/about/
- group: company
  title: ''
  type: Careers
  url: https://tech.sofi.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sofi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sofi.com/privacy-policies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sofi-technologies
- group: commercial
  href: https://artifacts.apis.io/sofi-technologies/terms/sofi-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sofi-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sofi-technologies/eligibility/sofi-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sofi-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sofi-technologies/ai-preferences/sofi-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sofi-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sofi-technologies/data-license/sofi-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sofi-technologies-data-license.yml
created: '2026-04-19'
description: 'SoFi Technologies, Inc. (NASDAQ: SOFI) is a US member-centric digital financial services company and federally chartered bank holding company. Alongside its consumer banking, lending and investing business it operates SoFi Tech Solutions - the B2B financial technology platform formed from its acquisitions of Galileo Financial Technologies and Technisys, and rebranded under the SoFi name in 2026. SoFi Tech Solutions is the API business: a card issuer-processor and banking-as-a-service platform whose public developer hub at docs.tech.sofi.com publishes eleven OpenAPI definitions covering 258 operations - the 167-operation Program API for accounts, cards, authorizations, ACH and bill pay, plus Payment Hub, Dispute, Loan, Risk and Public Config APIs and three client-hosted webhook contracts. The platform declares ISO 20022, ISO 8583, Nacha ACH, EMV and 3-D Secure in its own contracts, and discovery runs through a real RFC 9727 api-catalog linkset.'
finops:
- has_sources: true
  method: derived
  name: SoFi Technologies Finops
  primary_unit: ''
  service_category: ''
  slug: sofi-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sofi-technologies.png
layout: provider
mcp_servers:
- description: A remote Model Context Protocol endpoint is live on the SoFi Tech Solutions developer hub at https://docs.tech.sofi.com/mcp. It answers a JSON-RPC POST with a well-formed MCP error envelope ({"jsonrpc
  name: SoFi Tech Solutions Documentation MCP
  slug: sofi-tech-solutions-documentation-mcp
modified: '2026-09-06'
name: SoFi Technologies
nav: Providers
network: true
overview: 'SoFi Technologies publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Account Events Webhook API, Account-Level Controls API, Accounts and Cards API, and 33 more. Tagged areas include Fintech, Payments, Banking, Card Issuing, and Banking as a Service.


  The SoFi Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SoFi Technologies'' developer surface includes pricing, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 47 more developer resources.'
plans:
- name: SoFi Technologies Plans Pricing
  plan_count: 0
  slug: sofi-technologies-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: SoFi Technologies Rate Limits
  slug: sofi-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: SoFi Technologies API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: sofi-technologies-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.64
  coverage:
    artifact_dirs: 39
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 54.4
    developer_ergonomics: 59.9
    discoverability: 91.7
    operational_transparency: 81.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.6
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/sofi-technologies/sofi-technologies-2026-06-20T194126.png
security:
- kind: authentication
  name: SoFi Technologies Authentication
  slug: sofi-technologies-authentication
  summary_line: body-parameter/http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: SoFi Technologies Domain Security
  slug: sofi-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SoFi Technologies Vulnerability Disclosure
  slug: sofi-technologies-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: sofi-technologies-ach-money-movement
  slug: sofi-technologies-ach-money-movement
  url: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-ach-money-movement.md
- name: sofi-technologies-file-dispute-claim
  slug: sofi-technologies-file-dispute-claim
  url: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-file-dispute-claim.md
- name: sofi-technologies-open-card-account
  slug: sofi-technologies-open-card-account
  url: https://artifacts.apis.io/sofi-technologies/skills/sofi-technologies-open-card-account.md
slug: sofi-technologies
tags:
- Fintech
- Payments
- Banking
- Card Issuing
- Banking as a Service
- Personal Finance
- Lending
- ACH
- ISO 20022
- Disputes
- Identity Verification
- Webhook
- Consumer Banking
website: https://www.sofi.com
---
