---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 415
  human_in_the_loop: 0
  name: Unified.to Agentic Access
  operation_count: 673
  slug: unified-to-agentic-access
  summary_line: 673 operations · 415 acting
api_count: 12
apis:
- description: Unified APIs for HR, ATS, CRM & Authentication. One API to access 360+ integrations across 22 categories with real-time pass-through architecture.
  name: Unified.to
  slug: unified-to
- description: Unified authentication API supporting OAuth 2 OpenID with 140+ identity provider integrations for adding user logins and signups.
  name: Unified.to Authentication API
  slug: auth-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The accounting API from Unified.to — 38 operation(s) for accounting.
  name: Unified.to Accounting API
  phrasing_intents:
  - id: listAccountingAccounts
    intent: List chart of accounts
    question: What accounts are in my chart of accounts?
  - id: createAccountingAccount
    intent: Create an account
    question: How do I add a new bank account to the chart of accounts?
  - id: removeAccountingAccount
    intent: Delete an account
    question: How do I remove an account from the chart of accounts?
  - id: getAccountingAccount
    intent: Retrieve an account
    question: What is the balance of a specific account?
  - id: patchAccountingAccount
    intent: Update an account
    question: Can I mark an account as payable?
  - id: updateAccountingAccount
    intent: Replace an account
    question: How do I rename an existing account?
  - id: listAccountingBalancesheets
    intent: List balance sheets
    question: What balance sheets exist for a connection?
  - id: getAccountingBalancesheet
    intent: Retrieve a balance sheet
    question: What does a specific balance sheet contain?
  phrasing_ops: 90
  slug: unified-to-accounting-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The ads API from Unified.to — 17 operation(s) for ads.
  name: Unified.to Ads API
  phrasing_intents:
  - id: listAdsAds
    intent: List ads on a connection
    question: Which ads are running on my connection?
  - id: createAdsAd
    intent: Create an ad
    question: How do I create a new ad on a connection?
  - id: removeAdsAd
    intent: Delete an ad
    question: How do I delete an ad from a connection?
  - id: getAdsAd
    intent: Retrieve an ad
    question: What headline and status does a particular ad have?
  - id: patchAdsAd
    intent: Change some fields of an ad
    question: Can I change just an ad's headline without resending everything?
  - id: updateAdsAd
    intent: Replace an ad's details
    question: How do I overwrite an ad's headline and final URL?
  - id: listAdsCampaigns
    intent: List campaigns on a connection
    question: Which campaigns are running on my connection?
  - id: createAdsCampaign
    intent: Create a campaign
    question: How do I create a new campaign on a connection?
  phrasing_ops: 41
  slug: unified-to-ads-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The assessment API from Unified.to — 3 operation(s) for assessment.
  name: Unified.to Assessment API
  phrasing_intents:
  - id: patchAssessmentOrder
    intent: Update an assessment order
    question: Can I change just the status of an assessment order?
  - id: updateAssessmentOrder
    intent: Replace an assessment order's answers
    question: How do I overwrite all the answers on an assessment order?
  - id: listAssessmentPackages
    intent: List assessment packages
    question: What assessment packages are available for a connection?
  - id: createAssessmentPackage
    intent: Create an assessment package
    question: How do I add a new background check package?
  - id: removeAssessmentPackage
    intent: Delete an assessment package
    question: How do I remove a background check package?
  - id: getAssessmentPackage
    intent: Get an assessment package
    question: What questions does a particular assessment package ask?
  - id: patchAssessmentPackage
    intent: Update an assessment package
    question: Can I change just the description of an assessment package?
  - id: updateAssessmentPackage
    intent: Replace an assessment package
    question: How do I overwrite an entire assessment package?
  phrasing_ops: 8
  slug: unified-to-assessment-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The ats API from Unified.to — 17 operation(s) for ats.
  name: Unified.to Ats API
  phrasing_intents:
  - id: listAtsActivities
    intent: List activities on an ATS connection
    question: What happened in the applicant tracking system for a connection?
  - id: createAtsActivity
    intent: Create an activity on an ATS connection
    question: How do I log an interview note in the ATS?
  - id: removeAtsActivity
    intent: Delete an activity on an ATS connection
    question: How do I remove an activity from the ATS?
  - id: getAtsActivity
    intent: Retrieve an activity on an ATS connection
    question: What details are stored on one activity?
  - id: patchAtsActivity
    intent: Partially update an activity on an ATS connection
    question: Can I change just the notes on an activity without resending it?
  - id: updateAtsActivity
    intent: Replace an activity on an ATS connection
    question: How do I overwrite an existing activity's details?
  - id: listAtsApplications
    intent: List applications on an ATS connection
    question: Which applications have been submitted to a job in the ATS?
  - id: createAtsApplication
    intent: Create an application on an ATS connection
    question: How do I submit a new application to a job in the ATS?
  phrasing_ops: 49
  slug: unified-to-ats-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The auth API from Unified.to — 2 operation(s) for auth.
  name: Unified.to Auth API
  phrasing_intents:
  - id: getUnifiedIntegrationLogin
    intent: Get a login URL for an integration
    question: How do I get a sign-in link for a user to connect an integration to their workspace?
  phrasing_ops: 1
  slug: unified-to-auth-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The calendar API from Unified.to — 11 operation(s) for calendar.
  name: Unified.to Calendar API
  phrasing_intents:
  - id: listCalendarBusies
    intent: List busy times on a calendar
    question: Which times are busy on a user's calendar?
  - id: listCalendarCalendars
    intent: List calendars on a connection
    question: What calendars are connected to my account?
  - id: createCalendarCalendar
    intent: Create a calendar
    question: How do I create a new calendar on a connection?
  - id: removeCalendarCalendar
    intent: Delete a calendar
    question: How do I delete a calendar?
  - id: getCalendarCalendar
    intent: Retrieve a calendar
    question: What are the details of one calendar?
  - id: patchCalendarCalendar
    intent: Update a calendar
    question: Can I rename a calendar without replacing it?
  - id: updateCalendarCalendar
    intent: Replace a calendar's details
    question: How do I overwrite a calendar's name and timezone?
  - id: listCalendarEvents
    intent: List events on a calendar
    question: What events are on a user's calendar?
  phrasing_ops: 27
  slug: unified-to-calendar-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The commerce API from Unified.to — 17 operation(s) for commerce.
  name: Unified.to Commerce API
  phrasing_intents:
  - id: listCommerceAvailabilities
    intent: List availability slots for a connection
    question: Which availability slots are set up for a connection?
  - id: listCommerceCollections
    intent: List collections for a connection
    question: What collections exist for a connection?
  - id: createCommerceCollection
    intent: Create a collection for a connection
    question: How do I create a new collection on a connection?
  - id: removeCommerceCollection
    intent: Delete a collection
    question: How do I delete a collection?
  - id: getCommerceCollection
    intent: Retrieve a collection
    question: What are the details of a single collection?
  - id: patchCommerceCollection
    intent: Update a collection
    question: Can I change just the name of a collection?
  - id: updateCommerceCollection
    intent: Replace a collection
    question: How do I overwrite a collection's details?
  - id: listCommerceInventories
    intent: List inventory for a connection
    question: What inventory is held at a connection's locations?
  phrasing_ops: 49
  slug: unified-to-commerce-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The crm API from Unified.to — 12 operation(s) for crm.
  name: Unified.to CRM API
  phrasing_intents:
  - id: listCrmCompanies
    intent: List companies in a CRM connection
    question: Which companies are in my CRM connection?
  - id: createCrmCompany
    intent: Create a company
    question: How do I add a new company to my CRM?
  - id: removeCrmCompany
    intent: Delete a company
    question: How do I remove a company from my CRM?
  - id: getCrmCompany
    intent: Retrieve a company
    question: What are the details of a specific company?
  - id: patchCrmCompany
    intent: Update a company's fields
    question: Can I change just a company's website without resending everything?
  - id: updateCrmCompany
    intent: Replace a company's details
    question: How do I overwrite a company's industry and website?
  - id: listCrmContacts
    intent: List contacts in a CRM connection
    question: Who are the contacts in my CRM connection?
  - id: createCrmContact
    intent: Create a contact
    question: How do I add a new contact to my CRM?
  phrasing_ops: 36
  slug: unified-to-crm-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The enrich API from Unified.to — 2 operation(s) for enrich.
  name: Unified.to Enrich API
  phrasing_intents:
  - id: listEnrichCompanies
    intent: Enrich a company's profile
    question: How do I get company data like employees and funding from a domain?
  - id: listEnrichPeople
    intent: Enrich a person's profile
    question: How do I get a person's job title and company from their email?
  phrasing_ops: 2
  slug: unified-to-enrich-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The forms API from Unified.to — 4 operation(s) for forms.
  name: Unified.to Forms API
  phrasing_intents:
  - id: listFormsForms
    intent: List forms on a connection
    question: Which forms exist on a given connection?
  - id: createFormsForm
    intent: Create a form on a connection
    question: How do I create a new form on a connection?
  - id: removeFormsForm
    intent: Delete a form on a connection
    question: How do I delete a form from a connection?
  - id: getFormsForm
    intent: Retrieve a form on a connection
    question: What are the fields and settings of one form?
  - id: patchFormsForm
    intent: Update a form's fields
    question: How do I change just one field of a form?
  - id: updateFormsForm
    intent: Replace a form's fields
    question: How do I overwrite a form's fields entirely?
  - id: listFormsSubmissions
    intent: List form submissions on a connection
    question: Which submissions have been sent to a form?
  - id: getFormsSubmission
    intent: Retrieve a form submission
    question: What did a respondent answer in a submission?
  phrasing_ops: 8
  slug: unified-to-forms-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The genai API from Unified.to — 4 operation(s) for genai.
  name: Unified.to Genai API
  phrasing_intents:
  - id: createGenaiEmbedding
    intent: Create an embedding for text
    question: How do I turn a piece of text into vector embeddings?
  - id: listGenaiModels
    intent: List models available for GenAI
    question: Which large language models can I use for GenAI?
  - id: getGenaiModel
    intent: Retrieve a GenAI model
    question: What are the details of one specific model?
  - id: createGenaiPrompt
    intent: Send a prompt to a GenAI model
    question: How do I send a chat prompt to a large language model?
  phrasing_ops: 4
  slug: unified-to-genai-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The hris API from Unified.to — 22 operation(s) for hris.
  name: Unified.to Hris API
  phrasing_intents:
  - id: listHrisBankaccounts
    intent: List bank accounts on a payroll connection
    question: Which bank accounts are set up on my payroll connection?
  - id: createHrisBankaccount
    intent: Add a bank account to a payroll connection
    question: How do I add an employee's bank account to a payroll connection?
  - id: removeHrisBankaccount
    intent: Remove a bank account from a payroll connection
    question: How do I remove a bank account from a payroll connection?
  - id: getHrisBankaccount
    intent: Get a bank account on a payroll connection
    question: What routing number and bank name does a specific bank account have?
  - id: patchHrisBankaccount
    intent: Update a bank account on file
    question: How do I correct the routing number on an employee's bank account?
  - id: updateHrisBankaccount
    intent: Replace a bank account on a payroll connection
    question: How do I overwrite a bank account's routing number on a payroll connection?
  - id: listHrisBenefits
    intent: List benefits on a payroll connection
    question: Which benefits are set up on my payroll connection?
  - id: createHrisBenefit
    intent: Add a benefit to a payroll connection
    question: How do I add a health insurance benefit to a payroll connection?
  phrasing_ops: 62
  slug: unified-to-hris-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The kms API from Unified.to — 6 operation(s) for kms.
  name: Unified.to Kms API
  phrasing_intents:
  - id: listKmsComments
    intent: List comments on a knowledge base connection
    question: How do I read the comments on a knowledge base connection?
  - id: createKmsComment
    intent: Add a comment to a knowledge base connection
    question: How do I post a comment on a knowledge base connection?
  - id: removeKmsComment
    intent: Delete a comment from a knowledge base connection
    question: How do I delete a comment from a knowledge base connection?
  - id: getKmsComment
    intent: Retrieve a comment on a knowledge base connection
    question: How do I read one comment on a knowledge base connection?
  - id: patchKmsComment
    intent: Edit a comment on a knowledge base connection
    question: How do I edit just the content of a comment on a knowledge base connection?
  - id: updateKmsComment
    intent: Replace a comment on a knowledge base connection
    question: How do I overwrite a comment on a knowledge base connection?
  - id: listKmsPages
    intent: List pages in a knowledge base connection
    question: How do I list the pages in a knowledge base connection?
  - id: createKmsPage
    intent: Create a page in a knowledge base connection
    question: How do I create a page in a knowledge base connection?
  phrasing_ops: 18
  slug: unified-to-kms-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The lms API from Unified.to — 14 operation(s) for lms.
  name: Unified.to Lms API
  phrasing_intents:
  - id: listLmsActivities
    intent: List learning activities
    question: What has a student done in a course?
  - id: createLmsActivity
    intent: Record a learning activity
    question: How do I mark a student's course content as completed?
  - id: removeLmsActivity
    intent: Delete a learning activity
    question: How do I remove a student's activity record?
  - id: getLmsActivity
    intent: Get one activity in an LMS connection
    question: How do I read a single activity from a learning management connection?
  - id: patchLmsActivity
    intent: Update a learning activity
    question: Can I change just the progress percentage on an activity?
  - id: updateLmsActivity
    intent: Replace a learning activity
    question: How do I overwrite a learning activity record?
  - id: listLmsClasses
    intent: List classes in an LMS connection
    question: Which classes are in a learning management connection?
  - id: createLmsClass
    intent: Create a class
    question: How do I add a new class to a course?
  phrasing_ops: 42
  slug: unified-to-lms-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The martech API from Unified.to — 7 operation(s) for martech.
  name: Unified.to Martech API
  phrasing_intents:
  - id: listMartechCampaigns
    intent: List email campaigns
    question: Which email campaigns exist on my martech connection?
  - id: createMartechCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: removeMartechCampaign
    intent: Delete an email campaign
    question: How do I delete an email campaign?
  - id: getMartechCampaign
    intent: Retrieve an email campaign
    question: What are the details of one email campaign?
  - id: patchMartechCampaign
    intent: Change part of an email campaign
    question: Can I change just the subject line of a campaign?
  - id: updateMartechCampaign
    intent: Replace an email campaign
    question: How do I overwrite an existing email campaign?
  - id: listMartechLists
    intent: List email lists
    question: Which email lists are set up on my connection?
  - id: createMartechList
    intent: Create an email list
    question: How do I create a new email list?
  phrasing_ops: 19
  slug: unified-to-martech-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The messaging API from Unified.to — 5 operation(s) for messaging.
  name: Unified.to Messaging API
  phrasing_intents:
  - id: listMessagingChannels
    intent: List channels on a messaging connection
    question: What channels exist on my messaging connection?
  - id: getMessagingChannel
    intent: Get one messaging channel
    question: What are the details of a single channel on a connection?
  - id: patchMessagingEvent
    intent: Edit a messaging event
    question: Can I edit just the message text of an event without replacing it?
  - id: updateMessagingEvent
    intent: Replace a messaging event
    question: How do I overwrite a message event entirely with a new message?
  - id: listMessagingMessages
    intent: List messages on a messaging connection
    question: What messages have been sent on my messaging connection?
  - id: createMessagingMessage
    intent: Send a message on a messaging connection
    question: How do I post a message to a channel on a messaging connection?
  - id: removeMessagingMessage
    intent: Delete a messaging message
    question: How do I delete a message from a messaging connection?
  - id: getMessagingMessage
    intent: Get one messaging message
    question: What are the details of a single message on a connection?
  phrasing_ops: 10
  slug: unified-to-messaging-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The metadata API from Unified.to — 2 operation(s) for metadata.
  name: Unified.to Metadata API
  phrasing_intents:
  - id: listMetadataMetadatas
    intent: List metadata fields on a connection
    question: What metadata fields are defined on a connection?
  - id: createMetadataMetadata
    intent: Create a metadata field on a connection
    question: How do I add a new metadata field to a connection?
  - id: removeMetadataMetadata
    intent: Delete a metadata field
    question: How do I remove a metadata field from a connection?
  - id: getMetadataMetadata
    intent: Retrieve a metadata field
    question: What type and options does a specific metadata field have?
  - id: patchMetadataMetadata
    intent: Update part of a metadata field
    question: Can I change just the name or options of an existing metadata field without redefining it?
  - id: updateMetadataMetadata
    intent: Replace a metadata field
    question: How do I overwrite a metadata field's type and options?
  phrasing_ops: 6
  slug: unified-to-metadata-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The passthrough API from Unified.to — 1 operation(s) for passthrough.
  name: Unified.to Passthrough API
  phrasing_intents:
  - id: removePassthrough
    intent: Delete a passthrough endpoint
    question: How do I delete a passthrough endpoint?
  - id: listPassthroughs
    intent: Read a passthrough endpoint
    question: How do I read the passthrough endpoint for a connection?
  - id: patchPassthrough
    intent: Update a passthrough endpoint
    question: How do I partially update a passthrough endpoint?
  - id: createPassthrough
    intent: Create a passthrough endpoint
    question: How do I add a passthrough endpoint to a connection?
  - id: updatePassthrough
    intent: Replace a passthrough endpoint
    question: How do I overwrite a passthrough endpoint?
  phrasing_ops: 5
  slug: unified-to-passthrough-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The payment API from Unified.to — 10 operation(s) for payment.
  name: Unified.to Payment API
  phrasing_intents:
  - id: listPaymentLinks
    intent: List payment links
    question: Which payment links have been created on a connection?
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I send a customer a link to pay?
  - id: removePaymentLink
    intent: Delete a payment link
    question: How do I delete a payment link?
  - id: getPaymentLink
    intent: Get a payment link
    question: What is the amount and status of a payment link?
  - id: patchPaymentLink
    intent: Partially update a payment link
    question: Can I change just the amount of a payment link without resending it?
  - id: updatePaymentLink
    intent: Replace a payment link
    question: How do I change the amount on an existing payment link?
  - id: listPaymentPayments
    intent: List payments
    question: Which payments have been made on a connection?
  - id: createPaymentPayment
    intent: Record a payment
    question: How do I record a payment received from a customer?
  phrasing_ops: 22
  slug: unified-to-payment-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The repo API from Unified.to — 10 operation(s) for repo.
  name: Unified.to Repo API
  phrasing_intents:
  - id: listRepoBranches
    intent: List branches in a repo connection
    question: Which branches exist in a repo connection?
  - id: createRepoBranch
    intent: Create a branch in a repo connection
    question: How do I create a new branch in a repo connection?
  - id: removeRepoBranch
    intent: Delete a branch in a repo connection
    question: How do I delete a branch from a repo connection?
  - id: getRepoBranch
    intent: Get a branch in a repo connection
    question: What are the details of one branch in a repo connection?
  - id: patchRepoBranch
    intent: Rename a branch in a repo connection
    question: How do I rename an existing branch in a repo connection?
  - id: updateRepoBranch
    intent: Replace a branch in a repo connection
    question: How do I overwrite a branch's name and repo in a repo connection?
  - id: listRepoCommits
    intent: List commits in a repo connection
    question: Which commits have been pushed to a repo connection?
  - id: createRepoCommit
    intent: Create a commit in a repo connection
    question: How do I add a new commit to a repo connection?
  phrasing_ops: 30
  slug: unified-to-repo-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The scim API from Unified.to — 4 operation(s) for scim.
  name: Unified.to SCIM API
  phrasing_intents:
  - id: listScimGroups
    intent: List SCIM groups in a connection
    question: Which user groups exist in my SCIM connection?
  - id: createScimGroups
    intent: Create a SCIM group
    question: How do I create a new group in a SCIM connection?
  - id: removeScimGroups
    intent: Delete a SCIM group
    question: How do I delete a group from a SCIM connection?
  - id: getScimGroups
    intent: Get a SCIM group
    question: What are the details of one group in a SCIM connection?
  - id: patchScimGroups
    intent: Patch a SCIM group
    question: How do I change just a group's name in a SCIM connection?
  - id: updateScimGroups
    intent: Replace a SCIM group
    question: How do I overwrite a group's name and members in a SCIM connection?
  - id: listScimUsers
    intent: List SCIM users in a connection
    question: Which users are provisioned in my SCIM connection?
  - id: createScimUsers
    intent: Create a SCIM user
    question: How do I provision a new user into a SCIM connection?
  phrasing_ops: 12
  slug: unified-to-scim-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The shipping API from Unified.to — 8 operation(s) for shipping.
  name: Unified.to Shipping API
  phrasing_intents:
  - id: listShippingCarriers
    intent: List shipping carriers
    question: Which shipping carriers are available on my connection?
  - id: getShippingCarrier
    intent: Get a shipping carrier
    question: What details are stored for one carrier?
  - id: listShippingLabels
    intent: List shipping labels
    question: Which labels have been created for a shipment?
  - id: createShippingLabel
    intent: Create a shipping label
    question: How do I create a label for a shipment?
  - id: removeShippingLabel
    intent: Delete a shipping label
    question: How do I void a label?
  - id: getShippingLabel
    intent: Get a shipping label
    question: How do I fetch the tracking label for a shipment?
  - id: patchShippingLabel
    intent: Change a shipping label
    question: Can I change just the tracking number on a label?
  - id: updateShippingLabel
    intent: Replace a shipping label
    question: How do I overwrite a label's tracking number?
  phrasing_ops: 16
  slug: unified-to-shipping-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The signing API from Unified.to — 6 operation(s) for signing.
  name: Unified.to Signing API
  phrasing_intents:
  - id: listSigningDocuments
    intent: List documents in a signing connection
    question: Which documents are waiting for signature in my signing connection?
  - id: createSigningDocument
    intent: Create a document for a signing connection
    question: How do I create a new document to send for signature in a signing connection?
  - id: removeSigningDocument
    intent: Delete a document from a signing connection
    question: How do I remove a document from a signing connection?
  - id: getSigningDocument
    intent: Retrieve a document in a signing connection
    question: What is the status of a specific document in my signing connection?
  - id: patchSigningDocument
    intent: Change a document's status or fields
    question: Can I change just the status of a document without resending it?
  - id: updateSigningDocument
    intent: Replace a document's details
    question: How do I overwrite a document's name or description in a signing connection?
  - id: listSigningSignatories
    intent: List signatories on documents
    question: Who are the signatories on a document in my signing connection?
  - id: createSigningSignatory
    intent: Add a signatory to a document
    question: How do I add someone to a document as a signatory?
  phrasing_ops: 14
  slug: unified-to-signing-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The storage API from Unified.to — 2 operation(s) for storage.
  name: Unified.to Storage API
  phrasing_intents:
  - id: listStorageFiles
    intent: List files in a storage connection
    question: Which files are stored in my connection?
  - id: createStorageFile
    intent: Create a file in a storage connection
    question: How do I upload a new file to a storage connection?
  - id: removeStorageFile
    intent: Delete a file from a storage connection
    question: How do I delete a file from a storage connection?
  - id: getStorageFile
    intent: Retrieve a file from a storage connection
    question: What are the details of one file in my storage connection?
  - id: patchStorageFile
    intent: Update a file in a storage connection
    question: How do I rename a file in a storage connection?
  - id: updateStorageFile
    intent: Replace a file in a storage connection
    question: How do I overwrite a file's metadata in a storage connection?
  phrasing_ops: 6
  slug: unified-to-storage-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The task API from Unified.to — 8 operation(s) for task.
  name: Unified.to Task API
  phrasing_intents:
  - id: listTaskChanges
    intent: List changes made to tasks
    question: What changes have been made to tasks on a connection?
  - id: getTaskChange
    intent: Retrieve one task change
    question: How do I read a single change made to a task?
  - id: listTaskComments
    intent: List comments on tasks
    question: What comments have been left on tasks?
  - id: createTaskComment
    intent: Add a comment to a task
    question: How do I comment on a task?
  - id: removeTaskComment
    intent: Delete a task comment
    question: How do I delete a comment from a task?
  - id: getTaskComment
    intent: Retrieve one task comment
    question: How do I read a single comment on a task?
  - id: patchTaskComment
    intent: Edit part of a task comment
    question: How do I edit just the text of a task comment?
  - id: updateTaskComment
    intent: Replace a task comment
    question: How do I overwrite a task comment entirely?
  phrasing_ops: 20
  slug: unified-to-task-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The ticketing API from Unified.to — 8 operation(s) for ticketing.
  name: Unified.to Ticketing API
  phrasing_intents:
  - id: listTicketingCategories
    intent: List ticket categories
    question: What categories exist for a ticketing connection?
  - id: createTicketingCategory
    intent: Create a ticket category
    question: How do I add a new category to a ticketing connection?
  - id: removeTicketingCategory
    intent: Delete a ticket category
    question: How do I delete a category from a ticketing connection?
  - id: getTicketingCategory
    intent: Retrieve a ticket category
    question: How do I look up one category by ID?
  - id: patchTicketingCategory
    intent: Update a ticket category
    question: How do I rename just one category?
  - id: updateTicketingCategory
    intent: Replace a ticket category
    question: How do I overwrite a category's name and parent?
  - id: listTicketingCustomers
    intent: List ticket customers
    question: Who are the customers in my ticketing connection?
  - id: createTicketingCustomer
    intent: Create a ticket customer
    question: How do I add a new customer to a ticketing connection?
  phrasing_ops: 24
  slug: unified-to-ticketing-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The uc API from Unified.to — 8 operation(s) for uc.
  name: Unified.to Uc API
  phrasing_intents:
  - id: listUcCalls
    intent: List calls on a Unified.to connection
    question: Which calls were made on my Unified.to connection?
  - id: getUcCall
    intent: Get one call on a connection
    question: What were the details of a specific call on my connection?
  - id: listUcComments
    intent: List comments on a connection
    question: Which comments have been left on my connection?
  - id: createUcComment
    intent: Post a comment on a call
    question: How do I add a comment to a call in my contact center?
  - id: removeUcComment
    intent: Delete a comment
    question: How do I delete a comment?
  - id: getUcComment
    intent: Get one comment on a connection
    question: What does a specific comment on my connection say?
  - id: patchUcComment
    intent: Edit part of a comment
    question: Can I change just the text of a comment without resending the rest?
  - id: updateUcComment
    intent: Replace a comment
    question: How do I overwrite an existing comment?
  phrasing_ops: 20
  slug: unified-to-uc-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The unified API from Unified.to — 14 operation(s) for unified.
  name: Unified.to Unified API
  phrasing_intents:
  - id: listUnifiedApicalls
    intent: List API calls made through Unified
    question: What API calls has Unified made on my behalf?
  - id: getUnifiedApicall
    intent: Get one API call
    question: How do I see the details of a single API call?
  - id: listUnifiedConnections
    intent: List all integration connections
    question: Which integrations have I connected through Unified?
  - id: createUnifiedConnection
    intent: Import an existing integration connection
    question: How do I import an existing customer's credentials as a connection?
  - id: removeUnifiedConnection
    intent: Remove an integration connection
    question: How do I disconnect an integration from my workspace?
  - id: getUnifiedConnection
    intent: Get a connection to an integration
    question: How do I see the details of one integration connection?
  - id: patchUnifiedConnection
    intent: Pause or resume an integration connection
    question: How do I pause a connection without deleting it?
  - id: updateUnifiedConnection
    intent: Replace an integration connection
    question: How do I overwrite an existing connection's credentials?
  phrasing_ops: 24
  slug: unified-to-unified-api
- baseURL: https://api.unified.to
  baseurl_source: spec
  description: The verification API from Unified.to — 4 operation(s) for verification.
  name: Unified.to Verification API
  phrasing_intents:
  - id: listVerificationPackages
    intent: List verification packages
    question: What KYC packages are available for a connection?
  - id: getVerificationPackage
    intent: Get a verification package
    question: What does one verification package contain?
  - id: listVerificationRequests
    intent: List verification requests
    question: Which verification requests have been made?
  - id: createVerificationRequest
    intent: Start a verification request
    question: How do I start a KYC verification for a candidate?
  - id: removeVerificationRequest
    intent: Delete a verification request
    question: How do I delete a verification request?
  - id: getVerificationRequest
    intent: Get a verification request
    question: What is the status of a verification request?
  - id: patchVerificationRequest
    intent: Partially update a verification request
    question: Can I change just the status of a verification request?
  - id: updateVerificationRequest
    intent: Replace a verification request
    question: How do I overwrite a verification request's details?
  phrasing_ops: 8
  slug: unified-to-verification-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The affiliate API from Unified.to, for affiliate.
  name: Unified.to Affiliate API
  slug: unified-to-affiliate-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The analytics API from Unified.to, for analytics.
  name: Unified.to Analytics API
  slug: unified-to-analytics-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The cdp API from Unified.to, for cdp.
  name: Unified.to Cdp API
  slug: unified-to-cdp-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The clubs API from Unified.to, for clubs.
  name: Unified.to Clubs API
  slug: unified-to-clubs-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The compute API from Unified.to, for compute.
  name: Unified.to Compute API
  slug: unified-to-compute-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The datastore API from Unified.to, for datastore.
  name: Unified.to Datastore API
  slug: unified-to-datastore-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The dms API from Unified.to, for dms.
  name: Unified.to Dms API
  slug: unified-to-dms-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The fhir API from Unified.to, for fhir.
  name: Unified.to Fhir API
  slug: unified-to-fhir-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The healthcare API from Unified.to, for healthcare.
  name: Unified.to Healthcare API
  slug: unified-to-healthcare-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The legal API from Unified.to, for legal.
  name: Unified.to Legal API
  slug: unified-to-legal-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The performance API from Unified.to, for performance.
  name: Unified.to Performance API
  slug: unified-to-performance-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The plm API from Unified.to, for plm.
  name: Unified.to Plm API
  slug: unified-to-plm-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The printing API from Unified.to, for printing.
  name: Unified.to Printing API
  slug: unified-to-printing-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The property API from Unified.to, for property.
  name: Unified.to Property API
  slug: unified-to-property-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The qms API from Unified.to, for qms.
  name: Unified.to Qms API
  slug: unified-to-qms-api
- baseURL: https://api.unified.to
  baseurl_source: declared
  description: The social API from Unified.to, for social.
  name: Unified.to Social API
  slug: unified-to-social-api
arazzos:
- description: Create an accounting contact (customer), bill them with an invoice, and read the invoice back.
  name: Unified.to Accounting Invoice From Contact
  slug: unified-to-accounting-invoice-workflow
- description: Create an ATS candidate, submit their application to a job, and list applications for that candidate.
  name: Unified.to ATS Candidate Application
  slug: unified-to-ats-candidate-application-workflow
- description: Open a new ATS job, retrieve it, then review the applications attached to it.
  name: Unified.to ATS Job Pipeline
  slug: unified-to-ats-job-pipeline-workflow
- description: Create a commerce item, set its stock level at a location, then list inventory for that location.
  name: Unified.to Commerce Item And Inventory
  slug: unified-to-commerce-item-inventory-workflow
- description: Import a connection, verify it is healthy, subscribe a webhook to an object, then confirm the subscription.
  name: Unified.to Connection And Webhook Provisioning
  slug: unified-to-connection-webhook-provisioning-workflow
- description: Create a CRM contact on a connection, retrieve it, then confirm it appears in the contact list.
  name: Unified.to CRM Contact Lifecycle
  slug: unified-to-crm-contact-lifecycle-workflow
- description: Create a CRM company, open a deal tied to it, and confirm the deal in the pipeline list.
  name: Unified.to CRM Deal With Company
  slug: unified-to-crm-deal-with-company-workflow
- description: Add a new HRIS employee, read the record back, then confirm they appear in the employee directory.
  name: Unified.to HRIS Employee Onboarding
  slug: unified-to-hris-employee-onboarding-workflow
- description: Look up an employee, file a time-off request for them, then list their time-off records.
  name: Unified.to HRIS Time-Off Request
  slug: unified-to-hris-timeoff-request-workflow
artifact_total: 1586
asyncapis:
- description: ''
  name: Unified To Webhooks
  slug: unified-to-webhooks
collections:
- collection_type: postman
  name: Unified.to account API
  slug: postman-unified-to-account-api
- collection_type: postman
  name: Unified.to account accounting API
  slug: postman-unified-to-accounting-api
- collection_type: postman
  name: Unified.to account activity API
  slug: postman-unified-to-activity-api
- collection_type: postman
  name: Unified.to account ad API
  slug: postman-unified-to-ad-api
- collection_type: postman
  name: Unified.to account ads API
  slug: postman-unified-to-ads-api
- collection_type: postman
  name: Unified.to account apicall API
  slug: postman-unified-to-apicall-api
- collection_type: postman
  name: Unified.to account application API
  slug: postman-unified-to-application-api
- collection_type: postman
  name: Unified.to account applicationstatus API
  slug: postman-unified-to-applicationstatus-api
- collection_type: postman
  name: Unified.to account assessment API
  slug: postman-unified-to-assessment-api
- collection_type: postman
  name: Unified.to account ats API
  slug: postman-unified-to-ats-api
- collection_type: postman
  name: Unified.to account auth API
  slug: postman-unified-to-auth-api
- collection_type: postman
  name: Unified.to account availability API
  slug: postman-unified-to-availability-api
- collection_type: postman
  name: Unified.to account balancesheet API
  slug: postman-unified-to-balancesheet-api
- collection_type: postman
  name: Unified.to account bankaccount API
  slug: postman-unified-to-bankaccount-api
- collection_type: postman
  name: Unified.to account benefit API
  slug: postman-unified-to-benefit-api
- collection_type: postman
  name: Unified.to account bill API
  slug: postman-unified-to-bill-api
- collection_type: postman
  name: Unified.to account branch API
  slug: postman-unified-to-branch-api
- collection_type: postman
  name: Unified.to account busy API
  slug: postman-unified-to-busy-api
- collection_type: postman
  name: Unified.to account calendar API
  slug: postman-unified-to-calendar-api
- collection_type: postman
  name: Unified.to account call API
  slug: postman-unified-to-call-api
- collection_type: postman
  name: Unified.to account campaign API
  slug: postman-unified-to-campaign-api
- collection_type: postman
  name: Unified.to account candidate API
  slug: postman-unified-to-candidate-api
- collection_type: postman
  name: Unified.to account carrier API
  slug: postman-unified-to-carrier-api
- collection_type: postman
  name: Unified.to account cashflow API
  slug: postman-unified-to-cashflow-api
- collection_type: postman
  name: Unified.to account category API
  slug: postman-unified-to-category-api
- collection_type: postman
  name: Unified.to account change API
  slug: postman-unified-to-change-api
- collection_type: postman
  name: Unified.to account channel API
  slug: postman-unified-to-channel-api
- collection_type: postman
  name: Unified.to account class API
  slug: postman-unified-to-class-api
- collection_type: postman
  name: Unified.to account collection API
  slug: postman-unified-to-collection-api
- collection_type: postman
  name: Unified.to account comment API
  slug: postman-unified-to-comment-api
- collection_type: postman
  name: Unified.to account commerce API
  slug: postman-unified-to-commerce-api
- collection_type: postman
  name: Unified.to account commit API
  slug: postman-unified-to-commit-api
- collection_type: postman
  name: Unified.to account company API
  slug: postman-unified-to-company-api
- collection_type: postman
  name: Unified.to account connection API
  slug: postman-unified-to-connection-api
- collection_type: postman
  name: Unified.to account contact API
  slug: postman-unified-to-contact-api
- collection_type: postman
  name: Unified.to account content API
  slug: postman-unified-to-content-api
- collection_type: postman
  name: Unified.to account course API
  slug: postman-unified-to-course-api
- collection_type: postman
  name: Unified.to account creative API
  slug: postman-unified-to-creative-api
- collection_type: postman
  name: Unified.to account creditmemo API
  slug: postman-unified-to-creditmemo-api
- collection_type: postman
  name: Unified.to account crm API
  slug: postman-unified-to-crm-api
- collection_type: postman
  name: Unified.to account customer API
  slug: postman-unified-to-customer-api
- collection_type: postman
  name: Unified.to account deal API
  slug: postman-unified-to-deal-api
- collection_type: postman
  name: Unified.to account deduction API
  slug: postman-unified-to-deduction-api
- collection_type: postman
  name: Unified.to account device API
  slug: postman-unified-to-device-api
- collection_type: postman
  name: Unified.to account document API
  slug: postman-unified-to-document-api
- collection_type: postman
  name: Unified.to account embedding API
  slug: postman-unified-to-embedding-api
- collection_type: postman
  name: Unified.to account employee API
  slug: postman-unified-to-employee-api
- collection_type: postman
  name: Unified.to account enrich API
  slug: postman-unified-to-enrich-api
- collection_type: postman
  name: Unified.to account environment API
  slug: postman-unified-to-environment-api
- collection_type: postman
  name: Unified.to account event API
  slug: postman-unified-to-event-api
- collection_type: postman
  name: Unified.to account expense API
  slug: postman-unified-to-expense-api
- collection_type: postman
  name: Unified.to account file API
  slug: postman-unified-to-file-api
- collection_type: postman
  name: Unified.to account form API
  slug: postman-unified-to-form-api
- collection_type: postman
  name: Unified.to account forms API
  slug: postman-unified-to-forms-api
- collection_type: postman
  name: Unified.to account genai API
  slug: postman-unified-to-genai-api
- collection_type: postman
  name: Unified.to account group API
  slug: postman-unified-to-group-api
- collection_type: postman
  name: Unified.to account hris API
  slug: postman-unified-to-hris-api
- collection_type: postman
  name: Unified.to account insertionorder API
  slug: postman-unified-to-insertionorder-api
- collection_type: postman
  name: Unified.to account instructor API
  slug: postman-unified-to-instructor-api
- collection_type: postman
  name: Unified.to account integration API
  slug: postman-unified-to-integration-api
- collection_type: postman
  name: Unified.to account interview API
  slug: postman-unified-to-interview-api
- collection_type: postman
  name: Unified.to account inventory API
  slug: postman-unified-to-inventory-api
- collection_type: postman
  name: Unified.to account invoice API
  slug: postman-unified-to-invoice-api
- collection_type: postman
  name: Unified.to account issue API
  slug: postman-unified-to-issue-api
- collection_type: postman
  name: Unified.to account item API
  slug: postman-unified-to-item-api
- collection_type: postman
  name: Unified.to account itemvariant API
  slug: postman-unified-to-itemvariant-api
- collection_type: postman
  name: Unified.to account job API
  slug: postman-unified-to-job-api
- collection_type: postman
  name: Unified.to account journal API
  slug: postman-unified-to-journal-api
- collection_type: postman
  name: Unified.to account kms API
  slug: postman-unified-to-kms-api
- collection_type: postman
  name: Unified.to account label API
  slug: postman-unified-to-label-api
- collection_type: postman
  name: Unified.to account lead API
  slug: postman-unified-to-lead-api
- collection_type: postman
  name: Unified.to account link API
  slug: postman-unified-to-link-api
- collection_type: postman
  name: Unified.to account list API
  slug: postman-unified-to-list-api
- collection_type: postman
  name: Unified.to account lms API
  slug: postman-unified-to-lms-api
- collection_type: postman
  name: Unified.to account location API
  slug: postman-unified-to-location-api
- collection_type: postman
  name: Unified.to account login API
  slug: postman-unified-to-login-api
- collection_type: postman
  name: Unified.to account martech API
  slug: postman-unified-to-martech-api
- collection_type: postman
  name: Unified.to account member API
  slug: postman-unified-to-member-api
- collection_type: postman
  name: Unified.to account message API
  slug: postman-unified-to-message-api
- collection_type: postman
  name: Unified.to account messaging API
  slug: postman-unified-to-messaging-api
- collection_type: postman
  name: Unified.to account metadata API
  slug: postman-unified-to-metadata-api
- collection_type: postman
  name: Unified.to account model API
  slug: postman-unified-to-model-api
- collection_type: postman
  name: Unified.to account note API
  slug: postman-unified-to-note-api
- collection_type: postman
  name: Unified.to account order API
  slug: postman-unified-to-order-api
- collection_type: postman
  name: Unified.to account organization API
  slug: postman-unified-to-organization-api
- collection_type: postman
  name: Unified.to account package API
  slug: postman-unified-to-package-api
- collection_type: postman
  name: Unified.to account page API
  slug: postman-unified-to-page-api
- collection_type: postman
  name: Unified.to account passthrough API
  slug: postman-unified-to-passthrough-api
- collection_type: postman
  name: Unified.to account payment API
  slug: postman-unified-to-payment-api
- collection_type: postman
  name: Unified.to account payout API
  slug: postman-unified-to-payout-api
- collection_type: postman
  name: Unified.to account payslip API
  slug: postman-unified-to-payslip-api
- collection_type: postman
  name: Unified.to account person API
  slug: postman-unified-to-person-api
- collection_type: postman
  name: Unified.to account pipeline API
  slug: postman-unified-to-pipeline-api
- collection_type: postman
  name: Unified.to account profitloss API
  slug: postman-unified-to-profitloss-api
- collection_type: postman
  name: Unified.to account project API
  slug: postman-unified-to-project-api
- collection_type: postman
  name: Unified.to account promoted API
  slug: postman-unified-to-promoted-api
- collection_type: postman
  name: Unified.to account prompt API
  slug: postman-unified-to-prompt-api
- collection_type: postman
  name: Unified.to account pullrequest API
  slug: postman-unified-to-pullrequest-api
- collection_type: postman
  name: Unified.to account purchaseorder API
  slug: postman-unified-to-purchaseorder-api
- collection_type: postman
  name: Unified.to account rate API
  slug: postman-unified-to-rate-api
- collection_type: postman
  name: Unified.to account recording API
  slug: postman-unified-to-recording-api
- collection_type: postman
  name: Unified.to account refund API
  slug: postman-unified-to-refund-api
- collection_type: postman
  name: Unified.to account repo API
  slug: postman-unified-to-repo-api
- collection_type: postman
  name: Unified.to account report API
  slug: postman-unified-to-report-api
- collection_type: postman
  name: Unified.to account repository API
  slug: postman-unified-to-repository-api
- collection_type: postman
  name: Unified.to account request API
  slug: postman-unified-to-request-api
- collection_type: postman
  name: Unified.to account reservation API
  slug: postman-unified-to-reservation-api
- collection_type: postman
  name: Unified.to account review API
  slug: postman-unified-to-review-api
- collection_type: postman
  name: Unified.to account saleschannel API
  slug: postman-unified-to-saleschannel-api
- collection_type: postman
  name: Unified.to account salesorder API
  slug: postman-unified-to-salesorder-api
- collection_type: postman
  name: Unified.to account scim API
  slug: postman-unified-to-scim-api
- collection_type: postman
  name: Unified.to account scorecard API
  slug: postman-unified-to-scorecard-api
- collection_type: postman
  name: Unified.to account shipment API
  slug: postman-unified-to-shipment-api
- collection_type: postman
  name: Unified.to account shipping API
  slug: postman-unified-to-shipping-api
- collection_type: postman
  name: Unified.to account signatory API
  slug: postman-unified-to-signatory-api
- collection_type: postman
  name: Unified.to account signing API
  slug: postman-unified-to-signing-api
- collection_type: postman
  name: Unified.to account space API
  slug: postman-unified-to-space-api
- collection_type: postman
  name: Unified.to account storage API
  slug: postman-unified-to-storage-api
- collection_type: postman
  name: Unified.to account student API
  slug: postman-unified-to-student-api
- collection_type: postman
  name: Unified.to account submission API
  slug: postman-unified-to-submission-api
- collection_type: postman
  name: Unified.to account subscription API
  slug: postman-unified-to-subscription-api
- collection_type: postman
  name: Unified.to account target API
  slug: postman-unified-to-target-api
- collection_type: postman
  name: Unified.to account task API
  slug: postman-unified-to-task-api
- collection_type: postman
  name: Unified.to account taxrate API
  slug: postman-unified-to-taxrate-api
- collection_type: postman
  name: Unified.to account template API
  slug: postman-unified-to-template-api
- collection_type: postman
  name: Unified.to account ticket API
  slug: postman-unified-to-ticket-api
- collection_type: postman
  name: Unified.to account ticketing API
  slug: postman-unified-to-ticketing-api
- collection_type: postman
  name: Unified.to account timeoff API
  slug: postman-unified-to-timeoff-api
- collection_type: postman
  name: Unified.to account timeshift API
  slug: postman-unified-to-timeshift-api
- collection_type: postman
  name: Unified.to account tracking API
  slug: postman-unified-to-tracking-api
- collection_type: postman
  name: Unified.to account transaction API
  slug: postman-unified-to-transaction-api
- collection_type: postman
  name: Unified.to account trialbalance API
  slug: postman-unified-to-trialbalance-api
- collection_type: postman
  name: Unified.to account uc API
  slug: postman-unified-to-uc-api
- collection_type: postman
  name: .to account unified API
  slug: postman-unified-to-unified-api
- collection_type: postman
  name: Unified.to account user API
  slug: postman-unified-to-user-api
- collection_type: postman
  name: Unified.to account verification API
  slug: postman-unified-to-verification-api
- collection_type: postman
  name: Unified.to account webhook API
  slug: postman-unified-to-webhook-api
- collection_type: postman
  name: Unified.to account webinar API
  slug: postman-unified-to-webinar-api
- collection_type: open
  name: Unified.to account API
  slug: open-unified-to-account-api
- collection_type: open
  name: Unified.to account accounting API
  slug: open-unified-to-accounting-api
- collection_type: open
  name: Unified.to account activity API
  slug: open-unified-to-activity-api
- collection_type: open
  name: Unified.to account ad API
  slug: open-unified-to-ad-api
- collection_type: open
  name: Unified.to account ads API
  slug: open-unified-to-ads-api
- collection_type: open
  name: Unified.to account apicall API
  slug: open-unified-to-apicall-api
- collection_type: open
  name: Unified.to account application API
  slug: open-unified-to-application-api
- collection_type: open
  name: Unified.to account applicationstatus API
  slug: open-unified-to-applicationstatus-api
- collection_type: open
  name: Unified.to account assessment API
  slug: open-unified-to-assessment-api
- collection_type: open
  name: Unified.to account ats API
  slug: open-unified-to-ats-api
- collection_type: open
  name: Unified.to account auth API
  slug: open-unified-to-auth-api
- collection_type: open
  name: Unified.to account availability API
  slug: open-unified-to-availability-api
- collection_type: open
  name: Unified.to account balancesheet API
  slug: open-unified-to-balancesheet-api
- collection_type: open
  name: Unified.to account bankaccount API
  slug: open-unified-to-bankaccount-api
- collection_type: open
  name: Unified.to account benefit API
  slug: open-unified-to-benefit-api
- collection_type: open
  name: Unified.to account bill API
  slug: open-unified-to-bill-api
- collection_type: open
  name: Unified.to account branch API
  slug: open-unified-to-branch-api
- collection_type: open
  name: Unified.to account busy API
  slug: open-unified-to-busy-api
- collection_type: open
  name: Unified.to account calendar API
  slug: open-unified-to-calendar-api
- collection_type: open
  name: Unified.to account call API
  slug: open-unified-to-call-api
- collection_type: open
  name: Unified.to account campaign API
  slug: open-unified-to-campaign-api
- collection_type: open
  name: Unified.to account candidate API
  slug: open-unified-to-candidate-api
- collection_type: open
  name: Unified.to account carrier API
  slug: open-unified-to-carrier-api
- collection_type: open
  name: Unified.to account cashflow API
  slug: open-unified-to-cashflow-api
- collection_type: open
  name: Unified.to account category API
  slug: open-unified-to-category-api
- collection_type: open
  name: Unified.to account change API
  slug: open-unified-to-change-api
- collection_type: open
  name: Unified.to account channel API
  slug: open-unified-to-channel-api
- collection_type: open
  name: Unified.to account class API
  slug: open-unified-to-class-api
- collection_type: open
  name: Unified.to account collection API
  slug: open-unified-to-collection-api
- collection_type: open
  name: Unified.to account comment API
  slug: open-unified-to-comment-api
- collection_type: open
  name: Unified.to account commerce API
  slug: open-unified-to-commerce-api
- collection_type: open
  name: Unified.to account commit API
  slug: open-unified-to-commit-api
- collection_type: open
  name: Unified.to account company API
  slug: open-unified-to-company-api
- collection_type: open
  name: Unified.to account connection API
  slug: open-unified-to-connection-api
- collection_type: open
  name: Unified.to account contact API
  slug: open-unified-to-contact-api
- collection_type: open
  name: Unified.to account content API
  slug: open-unified-to-content-api
- collection_type: open
  name: Unified.to account course API
  slug: open-unified-to-course-api
- collection_type: open
  name: Unified.to account creative API
  slug: open-unified-to-creative-api
- collection_type: open
  name: Unified.to account creditmemo API
  slug: open-unified-to-creditmemo-api
- collection_type: open
  name: Unified.to account crm API
  slug: open-unified-to-crm-api
- collection_type: open
  name: Unified.to account customer API
  slug: open-unified-to-customer-api
- collection_type: open
  name: Unified.to account deal API
  slug: open-unified-to-deal-api
- collection_type: open
  name: Unified.to account deduction API
  slug: open-unified-to-deduction-api
- collection_type: open
  name: Unified.to account device API
  slug: open-unified-to-device-api
- collection_type: open
  name: Unified.to account document API
  slug: open-unified-to-document-api
- collection_type: open
  name: Unified.to account embedding API
  slug: open-unified-to-embedding-api
- collection_type: open
  name: Unified.to account employee API
  slug: open-unified-to-employee-api
- collection_type: open
  name: Unified.to account enrich API
  slug: open-unified-to-enrich-api
- collection_type: open
  name: Unified.to account environment API
  slug: open-unified-to-environment-api
- collection_type: open
  name: Unified.to account event API
  slug: open-unified-to-event-api
- collection_type: open
  name: Unified.to account expense API
  slug: open-unified-to-expense-api
- collection_type: open
  name: Unified.to account file API
  slug: open-unified-to-file-api
- collection_type: open
  name: Unified.to account form API
  slug: open-unified-to-form-api
- collection_type: open
  name: Unified.to account forms API
  slug: open-unified-to-forms-api
- collection_type: open
  name: Unified.to account genai API
  slug: open-unified-to-genai-api
- collection_type: open
  name: Unified.to account group API
  slug: open-unified-to-group-api
- collection_type: open
  name: Unified.to account hris API
  slug: open-unified-to-hris-api
- collection_type: open
  name: Unified.to account insertionorder API
  slug: open-unified-to-insertionorder-api
- collection_type: open
  name: Unified.to account instructor API
  slug: open-unified-to-instructor-api
- collection_type: open
  name: Unified.to account integration API
  slug: open-unified-to-integration-api
- collection_type: open
  name: Unified.to account interview API
  slug: open-unified-to-interview-api
- collection_type: open
  name: Unified.to account inventory API
  slug: open-unified-to-inventory-api
- collection_type: open
  name: Unified.to account invoice API
  slug: open-unified-to-invoice-api
- collection_type: open
  name: Unified.to account issue API
  slug: open-unified-to-issue-api
- collection_type: open
  name: Unified.to account item API
  slug: open-unified-to-item-api
- collection_type: open
  name: Unified.to account itemvariant API
  slug: open-unified-to-itemvariant-api
- collection_type: open
  name: Unified.to account job API
  slug: open-unified-to-job-api
- collection_type: open
  name: Unified.to account journal API
  slug: open-unified-to-journal-api
- collection_type: open
  name: Unified.to account kms API
  slug: open-unified-to-kms-api
- collection_type: open
  name: Unified.to account label API
  slug: open-unified-to-label-api
- collection_type: open
  name: Unified.to account lead API
  slug: open-unified-to-lead-api
- collection_type: open
  name: Unified.to account link API
  slug: open-unified-to-link-api
- collection_type: open
  name: Unified.to account list API
  slug: open-unified-to-list-api
- collection_type: open
  name: Unified.to account lms API
  slug: open-unified-to-lms-api
- collection_type: open
  name: Unified.to account location API
  slug: open-unified-to-location-api
- collection_type: open
  name: Unified.to account login API
  slug: open-unified-to-login-api
- collection_type: open
  name: Unified.to account martech API
  slug: open-unified-to-martech-api
- collection_type: open
  name: Unified.to account member API
  slug: open-unified-to-member-api
- collection_type: open
  name: Unified.to account message API
  slug: open-unified-to-message-api
- collection_type: open
  name: Unified.to account messaging API
  slug: open-unified-to-messaging-api
- collection_type: open
  name: Unified.to account metadata API
  slug: open-unified-to-metadata-api
- collection_type: open
  name: Unified.to account model API
  slug: open-unified-to-model-api
- collection_type: open
  name: Unified.to account note API
  slug: open-unified-to-note-api
- collection_type: open
  name: Unified.to account order API
  slug: open-unified-to-order-api
- collection_type: open
  name: Unified.to account organization API
  slug: open-unified-to-organization-api
- collection_type: open
  name: Unified.to account package API
  slug: open-unified-to-package-api
- collection_type: open
  name: Unified.to account page API
  slug: open-unified-to-page-api
- collection_type: open
  name: Unified.to account passthrough API
  slug: open-unified-to-passthrough-api
- collection_type: open
  name: Unified.to account payment API
  slug: open-unified-to-payment-api
- collection_type: open
  name: Unified.to account payout API
  slug: open-unified-to-payout-api
- collection_type: open
  name: Unified.to account payslip API
  slug: open-unified-to-payslip-api
- collection_type: open
  name: Unified.to account person API
  slug: open-unified-to-person-api
- collection_type: open
  name: Unified.to account pipeline API
  slug: open-unified-to-pipeline-api
- collection_type: open
  name: Unified.to account profitloss API
  slug: open-unified-to-profitloss-api
- collection_type: open
  name: Unified.to account project API
  slug: open-unified-to-project-api
- collection_type: open
  name: Unified.to account promoted API
  slug: open-unified-to-promoted-api
- collection_type: open
  name: Unified.to account prompt API
  slug: open-unified-to-prompt-api
- collection_type: open
  name: Unified.to account pullrequest API
  slug: open-unified-to-pullrequest-api
- collection_type: open
  name: Unified.to account purchaseorder API
  slug: open-unified-to-purchaseorder-api
- collection_type: open
  name: Unified.to account rate API
  slug: open-unified-to-rate-api
- collection_type: open
  name: Unified.to account recording API
  slug: open-unified-to-recording-api
- collection_type: open
  name: Unified.to account refund API
  slug: open-unified-to-refund-api
- collection_type: open
  name: Unified.to account repo API
  slug: open-unified-to-repo-api
- collection_type: open
  name: Unified.to account report API
  slug: open-unified-to-report-api
- collection_type: open
  name: Unified.to account repository API
  slug: open-unified-to-repository-api
- collection_type: open
  name: Unified.to account request API
  slug: open-unified-to-request-api
- collection_type: open
  name: Unified.to account reservation API
  slug: open-unified-to-reservation-api
- collection_type: open
  name: Unified.to account saleschannel API
  slug: open-unified-to-saleschannel-api
- collection_type: open
  name: Unified.to account salesorder API
  slug: open-unified-to-salesorder-api
- collection_type: open
  name: Unified.to account scim API
  slug: open-unified-to-scim-api
- collection_type: open
  name: Unified.to account scorecard API
  slug: open-unified-to-scorecard-api
- collection_type: open
  name: Unified.to account shipment API
  slug: open-unified-to-shipment-api
- collection_type: open
  name: Unified.to account shipping API
  slug: open-unified-to-shipping-api
- collection_type: open
  name: Unified.to account signatory API
  slug: open-unified-to-signatory-api
- collection_type: open
  name: Unified.to account signing API
  slug: open-unified-to-signing-api
- collection_type: open
  name: Unified.to account space API
  slug: open-unified-to-space-api
- collection_type: open
  name: Unified.to account storage API
  slug: open-unified-to-storage-api
- collection_type: open
  name: Unified.to account student API
  slug: open-unified-to-student-api
- collection_type: open
  name: Unified.to account submission API
  slug: open-unified-to-submission-api
- collection_type: open
  name: Unified.to account subscription API
  slug: open-unified-to-subscription-api
- collection_type: open
  name: Unified.to account target API
  slug: open-unified-to-target-api
- collection_type: open
  name: Unified.to account task API
  slug: open-unified-to-task-api
- collection_type: open
  name: Unified.to account taxrate API
  slug: open-unified-to-taxrate-api
- collection_type: open
  name: Unified.to account template API
  slug: open-unified-to-template-api
- collection_type: open
  name: Unified.to account ticket API
  slug: open-unified-to-ticket-api
- collection_type: open
  name: Unified.to account ticketing API
  slug: open-unified-to-ticketing-api
- collection_type: open
  name: Unified.to account timeoff API
  slug: open-unified-to-timeoff-api
- collection_type: open
  name: Unified.to account timeshift API
  slug: open-unified-to-timeshift-api
- collection_type: open
  name: Unified.to account tracking API
  slug: open-unified-to-tracking-api
- collection_type: open
  name: Unified.to account transaction API
  slug: open-unified-to-transaction-api
- collection_type: open
  name: Unified.to account trialbalance API
  slug: open-unified-to-trialbalance-api
- collection_type: open
  name: Unified.to account uc API
  slug: open-unified-to-uc-api
- collection_type: open
  name: .to account unified API
  slug: open-unified-to-unified-api
- collection_type: open
  name: Unified.to account user API
  slug: open-unified-to-user-api
- collection_type: open
  name: Unified.to account verification API
  slug: open-unified-to-verification-api
- collection_type: open
  name: Unified.to account webhook API
  slug: open-unified-to-webhook-api
- collection_type: open
  name: Unified.to account webinar API
  slug: open-unified-to-webinar-api
common:
- group: design
  href: https://artifacts.apis.io/unified-to/rules/unified-to-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unified-to-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unified-to/rules/unified-to-rules.yml
  title: ''
  type: Spectral
  url: rules/unified-to-rules.yml
- group: design
  href: https://artifacts.apis.io/unified-to/rules/unified-to-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unified-to-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unified-to/json-ld/unified-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unified-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/unified-to/vocabulary/unified-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unified-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unified-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unified-to/asyncapi/unified-to-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unified-to-webhooks.yml
- group: design
  href: https://artifacts.apis.io/unified-to/data-model/unified-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unified-to-data-model.yml
- group: operate
  href: https://artifacts.apis.io/unified-to/changelog/unified-to-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unified-to-changelog.yml
- group: design
  href: https://artifacts.apis.io/unified-to/conventions/unified-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unified-to-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://unified.to/security
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.unified.to/reference/deprecations
- group: design
  href: https://artifacts.apis.io/unified-to/lifecycle/unified-to-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unified-to-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unified-to/errors/unified-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unified-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unified-to/conformance/unified-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unified-to-conformance.yml
- group: other
  href: https://artifacts.apis.io/unified-to/overlays/unified-to-accounting-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unified-to-accounting-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unified-to/llms/unified-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unified-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/unified-to/well-known/unified-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unified-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/unified-to/hosts/unified-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unified-to-hosts.yml
- group: build
  href: https://artifacts.apis.io/unified-to/integrations/unified-to-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/unified-to-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unified-to/vendors/unified-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unified-to-vendors.yml
- group: build
  href: https://artifacts.apis.io/unified-to/packages/unified-to-packages.yml
  title: ''
  type: Packages
  url: packages/unified-to-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://unified.to/playground
- group: commercial
  href: https://artifacts.apis.io/unified-to/plans/unified-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unified-to-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unified-to/rate-limits/unified-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unified-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unified-to/finops/unified-to-finops.yml
  title: ''
  type: FinOps
  url: finops/unified-to-finops.yml
- group: other
  href: https://artifacts.apis.io/unified-to/capabilities/unified-to-capability-edges.yml
  title: Unified.to Business Capability Map
  type: CapabilityMap
  url: capabilities/unified-to-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unifiedto/overview
- group: agent
  href: https://artifacts.apis.io/unified-to/agentic-access/unified-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unified-to-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unified-to/security/unified-to-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unified-to-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unified-to/security/unified-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unified-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unified-to/security/unified-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unified-to-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unified-to/authentication/unified-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unified-to-authentication.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-accounting-invoice-workflow.yml
  title: Unified.to Accounting Invoice From Contact
  type: Arazzo
  url: arazzo/unified-to-accounting-invoice-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-ats-candidate-application-workflow.yml
  title: Unified.to ATS Candidate Application
  type: Arazzo
  url: arazzo/unified-to-ats-candidate-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-ats-job-pipeline-workflow.yml
  title: Unified.to ATS Job Pipeline
  type: Arazzo
  url: arazzo/unified-to-ats-job-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-commerce-item-inventory-workflow.yml
  title: Unified.to Commerce Item And Inventory
  type: Arazzo
  url: arazzo/unified-to-commerce-item-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-connection-webhook-provisioning-workflow.yml
  title: Unified.to Connection And Webhook Provisioning
  type: Arazzo
  url: arazzo/unified-to-connection-webhook-provisioning-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-crm-contact-lifecycle-workflow.yml
  title: Unified.to CRM Contact Lifecycle
  type: Arazzo
  url: arazzo/unified-to-crm-contact-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-crm-deal-with-company-workflow.yml
  title: Unified.to CRM Deal With Company
  type: Arazzo
  url: arazzo/unified-to-crm-deal-with-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-hris-employee-onboarding-workflow.yml
  title: Unified.to HRIS Employee Onboarding
  type: Arazzo
  url: arazzo/unified-to-hris-employee-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/unified-to/arazzo/unified-to-hris-timeoff-request-workflow.yml
  title: Unified.to HRIS Time-Off Request
  type: Arazzo
  url: arazzo/unified-to-hris-timeoff-request-workflow.yml
- group: company
  title: Unified.to — Unified APIs for HR, ATS, CRM & Authentication
  type: Website
  url: https://unified.to/
- group: company
  title: Blog | Unified.to
  type: Blog
  url: https://unified.to/blog
- group: auth
  title: Unified.to Security
  type: Security
  url: https://unified.to/security
- group: operate
  title: Changelog | Unified.to
  type: ChangeLog
  url: https://unified.to/changelog
- group: commercial
  title: Pricing | Unified.to
  type: Pricing
  url: https://unified.to/pricing
- group: docs
  title: Unified.to Documentation
  type: Documentation
  url: https://docs.unified.to/intro
- group: company
  title: About Unified.to
  type: About
  url: https://unified.to/about
- group: start
  title: Unified.to Getting Started
  type: GettingStarted
  url: https://docs.unified.to/quick-start
- group: docs
  title: Unified.to How-to Guides
  type: Guides
  url: https://docs.unified.to/guides
- group: start
  title: Unified.to Login
  type: Login
  url: https://app.unified.to/login
- group: start
  title: Unified.to Sign Up
  type: Signup
  url: https://app.unified.to
- group: build
  title: Unified.to Integrations
  type: Integrations
  url: https://unified.to/integrations
- group: operate
  title: Unified.to Status Page
  type: StatusPage
  url: https://status.unified.to
- group: commercial
  title: Unified.to Privacy Policy
  type: PrivacyPolicy
  url: https://unified.to/privacy
- group: commercial
  title: Unified.to Terms of Service
  type: TermsOfService
  url: https://unified.to/tos
- group: operate
  title: Unified.to Support
  type: Support
  url: https://unified.to/support
- group: auth
  title: Unified.to Trust Center
  type: TrustCenter
  url: https://app.mycroft.io/trust/unified-to
- group: docs
  title: Unified.to Full OpenAPI Specification (YAML)
  type: OpenAPI
  url: https://api.unified.to/openapi.yaml
- group: docs
  title: Unified.to Full OpenAPI Specification (JSON)
  type: OpenAPI
  url: https://api.unified.to/openapi.json
- group: docs
  title: Unified.to Swagger 2.0 Specification
  type: Swagger
  url: https://api.unified.to/swagger.json
- group: build
  title: Unified.to Postman Collection
  type: PostmanCollection
  url: https://api.unified.to/collection.json
- group: build
  title: Unified.to TypeScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@unified-api/typescript-sdk
- group: build
  title: Unified.to Python SDK
  type: SDKs
  url: https://github.com/unified-to/unified-python-sdk
- group: build
  title: Unified.to PHP SDK
  type: SDKs
  url: https://github.com/unified-to/unified-php-sdk
- group: build
  title: Unified.to Java SDK
  type: SDKs
  url: https://central.sonatype.com/artifact/to.unified/unified-java-sdk
- group: build
  title: Unified.to Go SDK
  type: SDKs
  url: https://github.com/unified-to/unified-go-sdk
- group: build
  title: Unified.to C# SDK
  type: SDKs
  url: https://www.nuget.org/packages/UnifiedTo
- group: build
  title: Unified.to Ruby SDK
  type: SDKs
  url: https://github.com/unified-to/unified-ruby-sdk
- group: build
  title: Unified.to GitHub Organization
  type: GitHubOrganization
  url: https://github.com/unified-to
- group: operate
  title: Unified.to Discord Community
  type: Discord
  url: https://discord.gg/85z7HF7JbD
- group: company
  title: Unified.to LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/unified-to/
- group: learn
  title: Unified.to YouTube Channel
  type: YouTube
  url: https://www.youtube.com/@unified_api
- group: agent
  title: Unified.to MCP Server
  type: MCPServer
  url: https://unified.to/mcp
- group: build
  title: Unified.to CLI
  type: CLI
  url: https://github.com/unified-to/unified-cli
- group: design
  title: Unified.to Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/unified-to/refs/heads/main/rules/unified-to-spectral-rules.yml
- group: design
  title: Unified.to Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/unified-to/refs/heads/main/vocabulary/unified-to-vocabulary.yaml
- group: design
  title: Unified.to JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/unified-to/refs/heads/main/json-ld/unified-to-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.unified.to/llms.txt
- group: commercial
  href: https://artifacts.apis.io/unified-to/terms/unified-to-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unified-to-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unified-to/privacy/unified-to-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unified-to-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unified-to/compliance/unified-to-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unified-to-compliance.yml
- group: other
  href: https://artifacts.apis.io/unified-to/eligibility/unified-to-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unified-to-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unified-to/data-license/unified-to-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unified-to-data-license.yml
created: '2026-01-02'
description: Unified is a real-time unified API platform that provides access to over 360 integrations across 22 categories for B2B SaaS and AI-native products. Unlike traditional integration platforms that cache or sync data periodically, Unified operates with a pass-through architecture where every request hits the source API live, ensuring no stale data and eliminating the need for storage of customer information.
examples:
- key_count: 2
  name: Unified.to Create Hris Employee Example
  slug: unified-to-create-hris-employee-example
- key_count: 2
  name: Unified.to List Ats Jobs Example
  slug: unified-to-list-ats-jobs-example
- key_count: 2
  name: Unified.to List Crm Contacts Example
  slug: unified-to-list-crm-contacts-example
features:
- 'Grow $750/mo: 750K API calls, unlimited customer connections'
- 'Pro $1,250/mo: 1.25M API calls, SAML SSO, secrets manager'
- 'Scale $3,000/mo: 6M API calls, $0.50/1K overages, 24/7 support, HIPAA BAA'
- 'Enterprise custom: single-tenant / private cloud'
- 445+ integrations across 26+ unified APIs
- Virtual webhooks + database sync
- 'Categories: HRIS, ATS, CRM, Accounting, Storage, Ticketing, Commerce, Marketing, Auth, Email, Calendar, Messaging, etc.'
- 'REST API: 100 req/sec/workspace'
- 'Webhook deliveries: 50 req/sec/endpoint'
- 'Bulk: 100 items/request'
- 365+ day log retention on Scale
- API CNAME (Grow+) and Auth CNAME (Pro+)
- OAuth handled per integration
- Bearer token + workspace API keys
- SOC 2 Type 2
- Self-hosted option (Enterprise)
finops:
- has_sources: true
  method: derived
  name: Unified.to Finops
  primary_unit: subscription
  service_category: ''
  slug: unified-to-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unified-to.png
integrations:
- description: CRM integration for contacts, companies, and deals via unified CRM API
  name: Salesforce
- description: CRM and marketing automation integration
  name: HubSpot
- description: HRIS integration for employee and organizational data
  name: Workday
- description: HR management platform integration
  name: BambooHR
- description: ATS integration for jobs, candidates, and applications
  name: Greenhouse
- description: Accounting integration for invoices, transactions, and chart of accounts
  name: QuickBooks
- description: Accounting integration for financial management
  name: Xero
- description: E-commerce integration for orders, products, and inventory
  name: Shopify
json_schemas:
- name: AccountingAccount
  property_count: 19
  slug: unified-to-accounting-account
- name: AccountingContact
  property_count: 23
  slug: unified-to-accounting-contact
- name: AccountingInvoice
  property_count: 29
  slug: unified-to-accounting-invoice
- name: AccountingTransaction
  property_count: 19
  slug: unified-to-accounting-transaction
- name: AccountingAccount
  property_count: 19
  slug: unified-to-accountingaccount
- name: AccountingAccounts
  property_count: 0
  slug: unified-to-accountingaccounts
- name: AccountingAccountTaxonomy
  property_count: 3
  slug: unified-to-accountingaccounttaxonomy
- name: AccountingAssociatedContact
  property_count: 3
  slug: unified-to-accountingassociatedcontact
- name: AccountingAttachment
  property_count: 4
  slug: unified-to-accountingattachment
- name: AccountingBalancesheet
  property_count: 12
  slug: unified-to-accountingbalancesheet
- name: AccountingBalancesheetItem
  property_count: 4
  slug: unified-to-accountingbalancesheetitem
- name: AccountingBalancesheets
  property_count: 0
  slug: unified-to-accountingbalancesheets
- name: AccountingBill
  property_count: 27
  slug: unified-to-accountingbill
- name: AccountingBills
  property_count: 0
  slug: unified-to-accountingbills
- name: AccountingCashflow
  property_count: 16
  slug: unified-to-accountingcashflow
- name: AccountingCashflowItem
  property_count: 5
  slug: unified-to-accountingcashflowitem
- name: AccountingCashflows
  property_count: 0
  slug: unified-to-accountingcashflows
- name: AccountingCashflowSection
  property_count: 3
  slug: unified-to-accountingcashflowsection
- name: AccountingCategories
  property_count: 0
  slug: unified-to-accountingcategories
- name: AccountingCategory
  property_count: 8
  slug: unified-to-accountingcategory
- name: AccountingContact
  property_count: 23
  slug: unified-to-accountingcontact
- name: AccountingContactPaymentMethod
  property_count: 4
  slug: unified-to-accountingcontactpaymentmethod
- name: AccountingContacts
  property_count: 0
  slug: unified-to-accountingcontacts
- name: AccountingCreditmemo
  property_count: 27
  slug: unified-to-accountingcreditmemo
- name: AccountingCreditmemoes
  property_count: 0
  slug: unified-to-accountingcreditmemoes
- name: AccountingEmail
  property_count: 2
  slug: unified-to-accountingemail
- name: AccountingExpense
  property_count: 19
  slug: unified-to-accountingexpense
- name: AccountingExpenses
  property_count: 0
  slug: unified-to-accountingexpenses
- name: AccountingInvoice
  property_count: 29
  slug: unified-to-accountinginvoice
- name: AccountingInvoices
  property_count: 0
  slug: unified-to-accountinginvoices
- name: AccountingJournal
  property_count: 13
  slug: unified-to-accountingjournal
- name: AccountingJournalLineitem
  property_count: 14
  slug: unified-to-accountingjournallineitem
- name: AccountingJournals
  property_count: 0
  slug: unified-to-accountingjournals
- name: AccountingLineitem
  property_count: 20
  slug: unified-to-accountinglineitem
- name: AccountingOrder
  property_count: 14
  slug: unified-to-accountingorder
- name: AccountingOrders
  property_count: 0
  slug: unified-to-accountingorders
- name: AccountingOrganization
  property_count: 14
  slug: unified-to-accountingorganization
- name: AccountingOrganizations
  property_count: 0
  slug: unified-to-accountingorganizations
- name: AccountingProfitloss
  property_count: 21
  slug: unified-to-accountingprofitloss
- name: AccountingProfitlossAccount
  property_count: 4
  slug: unified-to-accountingprofitlossaccount
- name: AccountingProfitlossCategory
  property_count: 3
  slug: unified-to-accountingprofitlosscategory
- name: AccountingProfitlosses
  property_count: 0
  slug: unified-to-accountingprofitlosses
- name: AccountingProfitlossSection
  property_count: 4
  slug: unified-to-accountingprofitlosssection
- name: AccountingProfitlossSubcategory
  property_count: 3
  slug: unified-to-accountingprofitlosssubcategory
- name: AccountingPurchaseorder
  property_count: 14
  slug: unified-to-accountingpurchaseorder
- name: AccountingPurchaseorders
  property_count: 0
  slug: unified-to-accountingpurchaseorders
- name: AccountingReference
  property_count: 2
  slug: unified-to-accountingreference
- name: AccountingReport
  property_count: 12
  slug: unified-to-accountingreport
- name: AccountingReports
  property_count: 0
  slug: unified-to-accountingreports
- name: AccountingSalesorder
  property_count: 15
  slug: unified-to-accountingsalesorder
- name: AccountingSalesorders
  property_count: 0
  slug: unified-to-accountingsalesorders
- name: AccountingTaxrate
  property_count: 9
  slug: unified-to-accountingtaxrate
- name: AccountingTaxrates
  property_count: 0
  slug: unified-to-accountingtaxrates
- name: AccountingTelephone
  property_count: 2
  slug: unified-to-accountingtelephone
- name: AccountingTransaction
  property_count: 19
  slug: unified-to-accountingtransaction
- name: AccountingTransactionContact
  property_count: 3
  slug: unified-to-accountingtransactioncontact
- name: AccountingTransactionLineItem
  property_count: 8
  slug: unified-to-accountingtransactionlineitem
- name: AccountingTransactions
  property_count: 0
  slug: unified-to-accountingtransactions
- name: AccountingTrialbalance
  property_count: 11
  slug: unified-to-accountingtrialbalance
- name: AccountingTrialbalances
  property_count: 0
  slug: unified-to-accountingtrialbalances
- name: AccountingTrialbalanceSubItem
  property_count: 3
  slug: unified-to-accountingtrialbalancesubitem
- name: AdsAd
  property_count: 21
  slug: unified-to-adsad
- name: AdsAds
  property_count: 0
  slug: unified-to-adsads
- name: AdsCampaign
  property_count: 21
  slug: unified-to-adscampaign
- name: AdsCampaigns
  property_count: 0
  slug: unified-to-adscampaigns
- name: AdSchedule
  property_count: 6
  slug: unified-to-adschedule
- name: AdsCreative
  property_count: 27
  slug: unified-to-adscreative
- name: AdsCreatives
  property_count: 0
  slug: unified-to-adscreatives
- name: AdsGroup
  property_count: 29
  slug: unified-to-adsgroup
- name: AdsGroups
  property_count: 0
  slug: unified-to-adsgroups
- name: AdsInsertionorder
  property_count: 15
  slug: unified-to-adsinsertionorder
- name: AdsInsertionorderBudgetSegment
  property_count: 4
  slug: unified-to-adsinsertionorderbudgetsegment
- name: AdsInsertionorders
  property_count: 0
  slug: unified-to-adsinsertionorders
- name: AdsKeyword
  property_count: 2
  slug: unified-to-adskeyword
- name: AdsOrganization
  property_count: 8
  slug: unified-to-adsorganization
- name: AdsOrganizations
  property_count: 0
  slug: unified-to-adsorganizations
- name: AdsPromoted
  property_count: 4
  slug: unified-to-adspromoted
- name: AdsPromoteds
  property_count: 0
  slug: unified-to-adspromoteds
- name: AdsReport
  property_count: 9
  slug: unified-to-adsreport
- name: AdsReportMetrics
  property_count: 5
  slug: unified-to-adsreportmetrics
- name: AdsReports
  property_count: 0
  slug: unified-to-adsreports
- name: AdsTarget
  property_count: 6
  slug: unified-to-adstarget
- name: AdsTargets
  property_count: 0
  slug: unified-to-adstargets
- name: AffiliateConversion
  property_count: 24
  slug: unified-to-affiliate-conversion
- name: AffiliateConversions
  property_count: 0
  slug: unified-to-affiliate-conversions
- name: AffiliatePartner
  property_count: 12
  slug: unified-to-affiliate-partner
- name: AffiliatePartners
  property_count: 0
  slug: unified-to-affiliate-partners
- name: AffiliateProgram
  property_count: 16
  slug: unified-to-affiliate-program
- name: AffiliatePrograms
  property_count: 0
  slug: unified-to-affiliate-programs
- name: AnalyticsEvent
  property_count: 27
  slug: unified-to-analytics-event
- name: AnalyticsProperties
  property_count: 0
  slug: unified-to-analytics-properties
- name: AnalyticsProperty
  property_count: 10
  slug: unified-to-analytics-property
- name: AnalyticsSession
  property_count: 24
  slug: unified-to-analytics-session
- name: AnalyticsSessions
  property_count: 0
  slug: unified-to-analytics-sessions
- name: AnalyticsVisitor
  property_count: 22
  slug: unified-to-analytics-visitor
- name: ApiCall
  property_count: 20
  slug: unified-to-apicall
- name: ApiCalls
  property_count: 0
  slug: unified-to-apicalls
- name: AssessmentAddress
  property_count: 8
  slug: unified-to-assessmentaddress
- name: AssessmentAttribute
  property_count: 7
  slug: unified-to-assessmentattribute
- name: AssessmentOrder
  property_count: 41
  slug: unified-to-assessmentorder
- name: AssessmentPackage
  property_count: 19
  slug: unified-to-assessmentpackage
- name: AssessmentPackageRegion
  property_count: 4
  slug: unified-to-assessmentpackageregion
- name: AssessmentPackages
  property_count: 0
  slug: unified-to-assessmentpackages
- name: AssessmentParameter
  property_count: 8
  slug: unified-to-assessmentparameter
- name: AssessmentParameterInput
  property_count: 3
  slug: unified-to-assessmentparameterinput
- name: AssessmentResponseDetail
  property_count: 6
  slug: unified-to-assessmentresponsedetail
- name: AtsApplication
  property_count: 17
  slug: unified-to-ats-application
- name: AtsCandidate
  property_count: 26
  slug: unified-to-ats-candidate
- name: AtsInterview
  property_count: 13
  slug: unified-to-ats-interview
- name: AtsJob
  property_count: 27
  slug: unified-to-ats-job
- name: AtsActivities
  property_count: 0
  slug: unified-to-atsactivities
- name: AtsActivity
  property_count: 19
  slug: unified-to-atsactivity
- name: AtsAddress
  property_count: 8
  slug: unified-to-atsaddress
- name: AtsApplication
  property_count: 17
  slug: unified-to-atsapplication
- name: AtsApplicationAnswer
  property_count: 3
  slug: unified-to-atsapplicationanswer
- name: AtsApplications
  property_count: 0
  slug: unified-to-atsapplications
- name: AtsCandidate
  property_count: 26
  slug: unified-to-atscandidate
- name: AtsCandidateEducation
  property_count: 6
  slug: unified-to-atscandidateeducation
- name: AtsCandidateExperience
  property_count: 4
  slug: unified-to-atscandidateexperience
- name: AtsCandidates
  property_count: 0
  slug: unified-to-atscandidates
- name: AtsCompanies
  property_count: 0
  slug: unified-to-atscompanies
- name: AtsCompany
  property_count: 11
  slug: unified-to-atscompany
- name: AtsCompensation
  property_count: 5
  slug: unified-to-atscompensation
- name: AtsDocument
  property_count: 12
  slug: unified-to-atsdocument
- name: AtsDocuments
  property_count: 0
  slug: unified-to-atsdocuments
- name: AtsEmail
  property_count: 3
  slug: unified-to-atsemail
- name: AtsGroup
  property_count: 3
  slug: unified-to-atsgroup
- name: AtsInterview
  property_count: 13
  slug: unified-to-atsinterview
- name: AtsInterviews
  property_count: 0
  slug: unified-to-atsinterviews
- name: AtsJob
  property_count: 27
  slug: unified-to-atsjob
- name: AtsJobOpening
  property_count: 5
  slug: unified-to-atsjobopening
- name: AtsJobPosting
  property_count: 9
  slug: unified-to-atsjobposting
- name: AtsJobQuestion
  property_count: 7
  slug: unified-to-atsjobquestion
- name: AtsJobs
  property_count: 0
  slug: unified-to-atsjobs
- name: AtsMetadata
  property_count: 6
  slug: unified-to-atsmetadata
- name: AtsOffer
  property_count: 12
  slug: unified-to-atsoffer
- name: AtsReference
  property_count: 2
  slug: unified-to-atsreference
- name: AtsScorecard
  property_count: 12
  slug: unified-to-atsscorecard
- name: AtsScorecardQuestion
  property_count: 3
  slug: unified-to-atsscorecardquestion
- name: AtsScorecards
  property_count: 0
  slug: unified-to-atsscorecards
- name: AtsStatus
  property_count: 5
  slug: unified-to-atsstatus
- name: AtsStatuses
  property_count: 0
  slug: unified-to-atsstatuses
- name: AtsTelephone
  property_count: 2
  slug: unified-to-atstelephone
- name: AudienceCombination
  property_count: 4
  slug: unified-to-audiencecombination
- name: AudienceSegment
  property_count: 2
  slug: unified-to-audiencesegment
- name: CalendarEvent
  property_count: 24
  slug: unified-to-calendar-event
- name: CalendarAttachment
  property_count: 4
  slug: unified-to-calendarattachment
- name: CalendarAttendee
  property_count: 6
  slug: unified-to-calendarattendee
- name: CalendarBusies
  property_count: 0
  slug: unified-to-calendarbusies
- name: CalendarBusy
  property_count: 6
  slug: unified-to-calendarbusy
- name: CalendarCalendar
  property_count: 8
  slug: unified-to-calendarcalendar
- name: CalendarCalendars
  property_count: 0
  slug: unified-to-calendarcalendars
- name: CalendarConference
  property_count: 9
  slug: unified-to-calendarconference
- name: CalendarEvent
  property_count: 24
  slug: unified-to-calendarevent
- name: CalendarEventRecurrence
  property_count: 13
  slug: unified-to-calendareventrecurrence
- name: CalendarEvents
  property_count: 0
  slug: unified-to-calendarevents
- name: CalendarLink
  property_count: 11
  slug: unified-to-calendarlink
- name: CalendarLinks
  property_count: 0
  slug: unified-to-calendarlinks
- name: CalendarRecording
  property_count: 10
  slug: unified-to-calendarrecording
- name: CalendarRecordingMedia
  property_count: 7
  slug: unified-to-calendarrecordingmedia
- name: CalendarRecordings
  property_count: 0
  slug: unified-to-calendarrecordings
- name: CalendarRecordingTranscript
  property_count: 5
  slug: unified-to-calendarrecordingtranscript
- name: CalendarWebinar
  property_count: 34
  slug: unified-to-calendarwebinar
- name: CalendarWebinarPanelist
  property_count: 6
  slug: unified-to-calendarwebinarpanelist
- name: CalendarWebinarRegistrant
  property_count: 5
  slug: unified-to-calendarwebinarregistrant
- name: CalendarWebinars
  property_count: 0
  slug: unified-to-calendarwebinars
- name: CdpActivation
  property_count: 13
  slug: unified-to-cdp-activation
- name: CdpDestination
  property_count: 10
  slug: unified-to-cdp-destination
- name: CdpEvent
  property_count: 11
  slug: unified-to-cdp-event
- name: CdpProfile
  property_count: 20
  slug: unified-to-cdp-profile
- name: CdpSegment
  property_count: 14
  slug: unified-to-cdp-segment
- name: CdpSource
  property_count: 10
  slug: unified-to-cdp-source
- name: CityTarget
  property_count: 4
  slug: unified-to-citytarget
- name: ClubsActivities
  property_count: 0
  slug: unified-to-clubs-activities
- name: ClubsActivity
  property_count: 44
  slug: unified-to-clubs-activity
- name: ClubsEvent
  property_count: 26
  slug: unified-to-clubs-event
- name: ClubsGroup
  property_count: 23
  slug: unified-to-clubs-group
- name: ClubsLocation
  property_count: 12
  slug: unified-to-clubs-location
- name: ClubsMember
  property_count: 12
  slug: unified-to-clubs-member
- name: CommerceCollection
  property_count: 17
  slug: unified-to-commerce-collection
- name: CommerceItem
  property_count: 32
  slug: unified-to-commerce-item
- name: CommerceReview
  property_count: 25
  slug: unified-to-commerce-review
- name: CommerceAvailabilities
  property_count: 0
  slug: unified-to-commerceavailabilities
- name: CommerceAvailability
  property_count: 7
  slug: unified-to-commerceavailability
- name: CommerceCollection
  property_count: 17
  slug: unified-to-commercecollection
- name: CommerceCollections
  property_count: 0
  slug: unified-to-commercecollections
- name: CommerceInventories
  property_count: 0
  slug: unified-to-commerceinventories
- name: CommerceInventory
  property_count: 8
  slug: unified-to-commerceinventory
- name: CommerceItem
  property_count: 32
  slug: unified-to-commerceitem
- name: CommerceItemMedia
  property_count: 8
  slug: unified-to-commerceitemmedia
- name: CommerceItemOption
  property_count: 4
  slug: unified-to-commerceitemoption
- name: CommerceItemPrice
  property_count: 3
  slug: unified-to-commerceitemprice
- name: CommerceItems
  property_count: 0
  slug: unified-to-commerceitems
- name: CommerceItemvariant
  property_count: 28
  slug: unified-to-commerceitemvariant
- name: CommerceItemvariants
  property_count: 0
  slug: unified-to-commerceitemvariants
- name: CommerceLocation
  property_count: 22
  slug: unified-to-commercelocation
- name: CommerceLocations
  property_count: 0
  slug: unified-to-commercelocations
- name: CommerceMetadata
  property_count: 8
  slug: unified-to-commercemetadata
- name: CommerceReference
  property_count: 3
  slug: unified-to-commercereference
- name: CommerceReservation
  property_count: 18
  slug: unified-to-commercereservation
- name: CommerceReservations
  property_count: 0
  slug: unified-to-commercereservations
- name: CommerceReview
  property_count: 25
  slug: unified-to-commercereview
- name: CommerceReviewComment
  property_count: 15
  slug: unified-to-commercereviewcomment
- name: CommerceReviews
  property_count: 0
  slug: unified-to-commercereviews
- name: CommerceSaleschannel
  property_count: 8
  slug: unified-to-commercesaleschannel
- name: CommerceSaleschannels
  property_count: 0
  slug: unified-to-commercesaleschannels
- name: CommerceTelephone
  property_count: 2
  slug: unified-to-commercetelephone
- name: ComputeDeployment
  property_count: 17
  slug: unified-to-compute-deployment
- name: ComputeGputype
  property_count: 17
  slug: unified-to-compute-gputype
- name: ComputeInstance
  property_count: 41
  slug: unified-to-compute-instance
- name: ComputeKey
  property_count: 15
  slug: unified-to-compute-key
- name: ComputeService
  property_count: 23
  slug: unified-to-compute-service
- name: ComputeTemplate
  property_count: 20
  slug: unified-to-compute-template
- name: Connection
  property_count: 18
  slug: unified-to-connection
- name: Connections
  property_count: 0
  slug: unified-to-connections
- name: CrmCompany
  property_count: 21
  slug: unified-to-crm-company
- name: CrmContact
  property_count: 19
  slug: unified-to-crm-contact
- name: CrmDeal
  property_count: 24
  slug: unified-to-crm-deal
- name: CrmEvent
  property_count: 18
  slug: unified-to-crm-event
- name: CrmPipeline
  property_count: 9
  slug: unified-to-crm-pipeline
- name: CrmCompanies
  property_count: 0
  slug: unified-to-crmcompanies
- name: CrmCompany
  property_count: 21
  slug: unified-to-crmcompany
- name: CrmContact
  property_count: 19
  slug: unified-to-crmcontact
- name: CrmContacts
  property_count: 0
  slug: unified-to-crmcontacts
- name: CrmDeal
  property_count: 24
  slug: unified-to-crmdeal
- name: CrmDeals
  property_count: 0
  slug: unified-to-crmdeals
- name: CrmEmail
  property_count: 2
  slug: unified-to-crmemail
- name: CrmEvent
  property_count: 18
  slug: unified-to-crmevent
- name: CrmEventFormField
  property_count: 4
  slug: unified-to-crmeventformfield
- name: CrmEventFormOption
  property_count: 2
  slug: unified-to-crmeventformoption
- name: CrmEvents
  property_count: 0
  slug: unified-to-crmevents
- name: CrmLead
  property_count: 20
  slug: unified-to-crmlead
- name: CrmLeads
  property_count: 0
  slug: unified-to-crmleads
- name: CrmMetadata
  property_count: 6
  slug: unified-to-crmmetadata
- name: CrmPipeline
  property_count: 9
  slug: unified-to-crmpipeline
- name: CrmPipelines
  property_count: 0
  slug: unified-to-crmpipelines
- name: CrmReference
  property_count: 3
  slug: unified-to-crmreference
- name: CrmStage
  property_count: 8
  slug: unified-to-crmstage
- name: CrmTelephone
  property_count: 2
  slug: unified-to-crmtelephone
- name: DatastoreDatabase
  property_count: 11
  slug: unified-to-datastore-database
- name: DatastoreDatabases
  property_count: 0
  slug: unified-to-datastore-databases
- name: DatastoreQuery
  property_count: 6
  slug: unified-to-datastore-query
- name: DatastoreRecord
  property_count: 9
  slug: unified-to-datastore-record
- name: DatastoreRecords
  property_count: 0
  slug: unified-to-datastore-records
- name: DatastoreTable
  property_count: 12
  slug: unified-to-datastore-table
- name: DmsAppointment
  property_count: 20
  slug: unified-to-dms-appointment
- name: DmsPart
  property_count: 26
  slug: unified-to-dms-part
- name: DmsPartsale
  property_count: 25
  slug: unified-to-dms-partsale
- name: DmsRepairorder
  property_count: 41
  slug: unified-to-dms-repairorder
- name: DmsVehicle
  property_count: 44
  slug: unified-to-dms-vehicle
- name: DmsVehiclesale
  property_count: 33
  slug: unified-to-dms-vehiclesale
- name: EnrichCompany
  property_count: 27
  slug: unified-to-enrichcompany
- name: EnrichEmail
  property_count: 3
  slug: unified-to-enrichemail
- name: EnrichPerson
  property_count: 26
  slug: unified-to-enrichperson
- name: EnrichPersonWorkHistory
  property_count: 7
  slug: unified-to-enrichpersonworkhistory
- name: EnrichTelephone
  property_count: 2
  slug: unified-to-enrichtelephone
- name: Environments
  property_count: 0
  slug: unified-to-environments
- name: FhirAppointment
  property_count: 17
  slug: unified-to-fhir-appointment
- name: FhirCarePlan
  property_count: 16
  slug: unified-to-fhir-care-plan
- name: FhirMedicationRequest
  property_count: 13
  slug: unified-to-fhir-medication-request
- name: FhirObservation
  property_count: 18
  slug: unified-to-fhir-observation
- name: FhirPatient
  property_count: 17
  slug: unified-to-fhir-patient
- name: FhirProcedure
  property_count: 15
  slug: unified-to-fhir-procedure
- name: FormAnswer
  property_count: 4
  slug: unified-to-formanswer
- name: FormField
  property_count: 16
  slug: unified-to-formfield
- name: FormsForm
  property_count: 15
  slug: unified-to-formsform
- name: FormsForms
  property_count: 0
  slug: unified-to-formsforms
- name: FormsSubmission
  property_count: 8
  slug: unified-to-formssubmission
- name: FormsSubmissions
  property_count: 0
  slug: unified-to-formssubmissions
- name: GenaiModel
  property_count: 7
  slug: unified-to-genai-model
- name: GenaiPrompt
  property_count: 10
  slug: unified-to-genai-prompt
- name: GenaiContent
  property_count: 2
  slug: unified-to-genaicontent
- name: GenaiEmbedding
  property_count: 10
  slug: unified-to-genaiembedding
- name: GenaiEmbeddingContent
  property_count: 1
  slug: unified-to-genaiembeddingcontent
- name: GenaiModel
  property_count: 7
  slug: unified-to-genaimodel
- name: GenaiModels
  property_count: 0
  slug: unified-to-genaimodels
- name: GenaiPrompt
  property_count: 10
  slug: unified-to-genaiprompt
- name: HealthcareAppointment
  property_count: 19
  slug: unified-to-healthcare-appointment
- name: HealthcareDocument
  property_count: 20
  slug: unified-to-healthcare-document
- name: HealthcareMedication
  property_count: 20
  slug: unified-to-healthcare-medication
- name: HealthcareObservation
  property_count: 21
  slug: unified-to-healthcare-observation
- name: HealthcarePatient
  property_count: 24
  slug: unified-to-healthcare-patient
- name: HealthcarePractitioner
  property_count: 21
  slug: unified-to-healthcare-practitioner
- name: HrisEmployee
  property_count: 42
  slug: unified-to-hris-employee
- name: HrisGroup
  property_count: 12
  slug: unified-to-hris-group
- name: HrisPayslip
  property_count: 15
  slug: unified-to-hris-payslip
- name: HrisBankaccount
  property_count: 13
  slug: unified-to-hrisbankaccount
- name: HrisBankaccounts
  property_count: 0
  slug: unified-to-hrisbankaccounts
- name: HrisBenefit
  property_count: 16
  slug: unified-to-hrisbenefit
- name: HrisBenefits
  property_count: 0
  slug: unified-to-hrisbenefits
- name: HrisCompanies
  property_count: 0
  slug: unified-to-hriscompanies
- name: HrisCompany
  property_count: 7
  slug: unified-to-hriscompany
- name: HrisCompensation
  property_count: 6
  slug: unified-to-hriscompensation
- name: HrisDeduction
  property_count: 15
  slug: unified-to-hrisdeduction
- name: HrisDeductions
  property_count: 0
  slug: unified-to-hrisdeductions
- name: HrisDevice
  property_count: 20
  slug: unified-to-hrisdevice
- name: HrisDevices
  property_count: 0
  slug: unified-to-hrisdevices
- name: HrisEmail
  property_count: 2
  slug: unified-to-hrisemail
- name: HrisEmployee
  property_count: 42
  slug: unified-to-hrisemployee
- name: HrisEmployeerelationship
  property_count: 11
  slug: unified-to-hrisemployeerelationship
- name: HrisEmployees
  property_count: 0
  slug: unified-to-hrisemployees
- name: HrisGroup
  property_count: 12
  slug: unified-to-hrisgroup
- name: HrisGroups
  property_count: 0
  slug: unified-to-hrisgroups
- name: HrisLocation
  property_count: 16
  slug: unified-to-hrislocation
- name: HrisLocations
  property_count: 0
  slug: unified-to-hrislocations
- name: HrisMetadata
  property_count: 6
  slug: unified-to-hrismetadata
- name: HrisPayslip
  property_count: 15
  slug: unified-to-hrispayslip
- name: HrisPayslipDetail
  property_count: 6
  slug: unified-to-hrispayslipdetail
- name: HrisPayslips
  property_count: 0
  slug: unified-to-hrispayslips
- name: HrisTelephone
  property_count: 2
  slug: unified-to-hristelephone
- name: HrisTimeoff
  property_count: 14
  slug: unified-to-hristimeoff
- name: HrisTimeoffs
  property_count: 0
  slug: unified-to-hristimeoffs
- name: HrisTimeshift
  property_count: 15
  slug: unified-to-hristimeshift
- name: HrisTimeshifts
  property_count: 0
  slug: unified-to-hristimeshifts
- name: Integration
  property_count: 28
  slug: unified-to-integration
- name: Integrations
  property_count: 0
  slug: unified-to-integrations
- name: IntegrationSupport
  property_count: 164
  slug: unified-to-integrationsupport
- name: Issue
  property_count: 12
  slug: unified-to-issue
- name: Issues
  property_count: 0
  slug: unified-to-issues
- name: KmsComment
  property_count: 10
  slug: unified-to-kmscomment
- name: KmsComments
  property_count: 0
  slug: unified-to-kmscomments
- name: KmsPage
  property_count: 14
  slug: unified-to-kmspage
- name: KmsPageMetadata
  property_count: 6
  slug: unified-to-kmspagemetadata
- name: KmsPages
  property_count: 0
  slug: unified-to-kmspages
- name: KmsSpace
  property_count: 10
  slug: unified-to-kmsspace
- name: KmsSpaces
  property_count: 0
  slug: unified-to-kmsspaces
- name: LegalExpense
  property_count: 19
  slug: unified-to-legal-expense
- name: LegalMatter
  property_count: 25
  slug: unified-to-legal-matter
- name: LegalPracticearea
  property_count: 9
  slug: unified-to-legal-practicearea
- name: LegalPracticeareas
  property_count: 0
  slug: unified-to-legal-practiceareas
- name: LegalTimeentries
  property_count: 0
  slug: unified-to-legal-timeentries
- name: LegalTimeentry
  property_count: 19
  slug: unified-to-legal-timeentry
- name: LmsActivities
  property_count: 0
  slug: unified-to-lmsactivities
- name: LmsActivity
  property_count: 13
  slug: unified-to-lmsactivity
- name: LmsClass
  property_count: 11
  slug: unified-to-lmsclass
- name: LmsClasses
  property_count: 0
  slug: unified-to-lmsclasses
- name: LmsCollection
  property_count: 9
  slug: unified-to-lmscollection
- name: LmsCollections
  property_count: 0
  slug: unified-to-lmscollections
- name: LmsContent
  property_count: 20
  slug: unified-to-lmscontent
- name: LmsContentLocalization
  property_count: 3
  slug: unified-to-lmscontentlocalization
- name: LmsContents
  property_count: 0
  slug: unified-to-lmscontents
- name: LmsCourse
  property_count: 23
  slug: unified-to-lmscourse
- name: LmsCourses
  property_count: 0
  slug: unified-to-lmscourses
- name: LmsEmail
  property_count: 0
  slug: unified-to-lmsemail
- name: LmsInstructor
  property_count: 11
  slug: unified-to-lmsinstructor
- name: LmsInstructors
  property_count: 0
  slug: unified-to-lmsinstructors
- name: LmsMedia
  property_count: 7
  slug: unified-to-lmsmedia
- name: LmsStudent
  property_count: 11
  slug: unified-to-lmsstudent
- name: LmsStudents
  property_count: 0
  slug: unified-to-lmsstudents
- name: LmsTelephone
  property_count: 2
  slug: unified-to-lmstelephone
- name: LookalikeAudience
  property_count: 4
  slug: unified-to-lookalikeaudience
- name: MarketingCampaign
  property_count: 14
  slug: unified-to-marketingcampaign
- name: MarketingCampaigns
  property_count: 0
  slug: unified-to-marketingcampaigns
- name: MarketingEmail
  property_count: 2
  slug: unified-to-marketingemail
- name: MarketingList
  property_count: 17
  slug: unified-to-marketinglist
- name: MarketingLists
  property_count: 0
  slug: unified-to-marketinglists
- name: MarketingMember
  property_count: 11
  slug: unified-to-marketingmember
- name: MarketingMembers
  property_count: 0
  slug: unified-to-marketingmembers
- name: MarketingReport
  property_count: 25
  slug: unified-to-marketingreport
- name: MarketingReportLink
  property_count: 6
  slug: unified-to-marketingreportlink
- name: MarketingReports
  property_count: 0
  slug: unified-to-marketingreports
- name: MessagingChannel
  property_count: 12
  slug: unified-to-messaging-channel
- name: MessagingMessage
  property_count: 25
  slug: unified-to-messaging-message
- name: MessagingAttachment
  property_count: 6
  slug: unified-to-messagingattachment
- name: MessagingButton
  property_count: 3
  slug: unified-to-messagingbutton
- name: MessagingChannel
  property_count: 12
  slug: unified-to-messagingchannel
- name: MessagingChannels
  property_count: 0
  slug: unified-to-messagingchannels
- name: MessagingEvent
  property_count: 9
  slug: unified-to-messagingevent
- name: MessagingMember
  property_count: 4
  slug: unified-to-messagingmember
- name: MessagingMessage
  property_count: 25
  slug: unified-to-messagingmessage
- name: MessagingMessages
  property_count: 0
  slug: unified-to-messagingmessages
- name: MessagingReaction
  property_count: 2
  slug: unified-to-messagingreaction
- name: MessagingReference
  property_count: 2
  slug: unified-to-messagingreference
- name: MetadataMetadata
  property_count: 12
  slug: unified-to-metadatametadata
- name: MetadataMetadatas
  property_count: 0
  slug: unified-to-metadatametadatas
- name: PaymentPayment
  property_count: 14
  slug: unified-to-payment-payment
- name: PaymentSubscription
  property_count: 20
  slug: unified-to-payment-subscription
- name: PaymentLineitem
  property_count: 17
  slug: unified-to-paymentlineitem
- name: PaymentLink
  property_count: 13
  slug: unified-to-paymentlink
- name: PaymentLinks
  property_count: 0
  slug: unified-to-paymentlinks
- name: PaymentPayment
  property_count: 14
  slug: unified-to-paymentpayment
- name: PaymentPayments
  property_count: 0
  slug: unified-to-paymentpayments
- name: PaymentPayout
  property_count: 8
  slug: unified-to-paymentpayout
- name: PaymentPayouts
  property_count: 0
  slug: unified-to-paymentpayouts
- name: PaymentRefund
  property_count: 10
  slug: unified-to-paymentrefund
- name: PaymentRefunds
  property_count: 0
  slug: unified-to-paymentrefunds
- name: PaymentSubscription
  property_count: 20
  slug: unified-to-paymentsubscription
- name: PaymentSubscriptions
  property_count: 0
  slug: unified-to-paymentsubscriptions
- name: PerformanceCycle
  property_count: 12
  slug: unified-to-performance-cycle
- name: PerformanceFeedback
  property_count: 11
  slug: unified-to-performance-feedback
- name: PerformanceFeedbacks
  property_count: 0
  slug: unified-to-performance-feedbacks
- name: PerformanceGoal
  property_count: 19
  slug: unified-to-performance-goal
- name: PerformanceReview
  property_count: 19
  slug: unified-to-performance-review
- name: PerformanceReviews
  property_count: 0
  slug: unified-to-performance-reviews
- name: PlmBomline
  property_count: 14
  slug: unified-to-plm-bomline
- name: PlmCategories
  property_count: 0
  slug: unified-to-plm-categories
- name: PlmCategory
  property_count: 10
  slug: unified-to-plm-category
- name: PlmChange
  property_count: 19
  slug: unified-to-plm-change
- name: PlmDocument
  property_count: 19
  slug: unified-to-plm-document
- name: PlmPart
  property_count: 22
  slug: unified-to-plm-part
- name: PrintingFile
  property_count: 14
  slug: unified-to-printing-file
- name: PrintingOrder
  property_count: 18
  slug: unified-to-printing-order
- name: PrintingProduct
  property_count: 17
  slug: unified-to-printing-product
- name: PrintingQuote
  property_count: 15
  slug: unified-to-printing-quote
- name: PrintingTemplate
  property_count: 11
  slug: unified-to-printing-template
- name: PrintingTemplates
  property_count: 0
  slug: unified-to-printing-templates
- name: property_AccountingAccount_taxonomy
  property_count: 0
  slug: unified-to-property-accountingaccount-taxonomy
- name: property_AccountingAssociatedContact_emails
  property_count: 0
  slug: unified-to-property-accountingassociatedcontact-emails
- name: property_AccountingBalancesheet_assets
  property_count: 0
  slug: unified-to-property-accountingbalancesheet-assets
- name: property_AccountingBalancesheet_equity
  property_count: 0
  slug: unified-to-property-accountingbalancesheet-equity
- name: property_AccountingBalancesheet_liabilities
  property_count: 0
  slug: unified-to-property-accountingbalancesheet-liabilities
- name: property_AccountingBalancesheetItem_sub_items
  property_count: 0
  slug: unified-to-property-accountingbalancesheetitem-sub-items
- name: property_AccountingBill_attachments
  property_count: 0
  slug: unified-to-property-accountingbill-attachments
- name: property_AccountingBill_lineitems
  property_count: 0
  slug: unified-to-property-accountingbill-lineitems
- name: property_AccountingCashflow_category_ids
  property_count: 0
  slug: unified-to-property-accountingcashflow-category-ids
- name: property_AccountingCashflow_financing_sections
  property_count: 0
  slug: unified-to-property-accountingcashflow-financing-sections
- name: property_AccountingCashflow_investing_sections
  property_count: 0
  slug: unified-to-property-accountingcashflow-investing-sections
- name: property_AccountingCashflow_operating_sections
  property_count: 0
  slug: unified-to-property-accountingcashflow-operating-sections
- name: property_AccountingCashflowItem_sub_items
  property_count: 0
  slug: unified-to-property-accountingcashflowitem-sub-items
- name: property_AccountingCashflowItem_transaction_ids
  property_count: 0
  slug: unified-to-property-accountingcashflowitem-transaction-ids
- name: property_AccountingCashflowSection_items
  property_count: 0
  slug: unified-to-property-accountingcashflowsection-items
- name: property_AccountingContact_associated_contacts
  property_count: 0
  slug: unified-to-property-accountingcontact-associated-contacts
- name: property_AccountingContact_billing_address
  property_count: 8
  slug: unified-to-property-accountingcontact-billing-address
- name: property_AccountingContact_emails
  property_count: 0
  slug: unified-to-property-accountingcontact-emails
- name: property_AccountingContact_payment_methods
  property_count: 0
  slug: unified-to-property-accountingcontact-payment-methods
- name: property_AccountingContact_shipping_address
  property_count: 8
  slug: unified-to-property-accountingcontact-shipping-address
- name: property_AccountingContact_telephones
  property_count: 0
  slug: unified-to-property-accountingcontact-telephones
- name: property_AccountingCreditmemo_attachments
  property_count: 0
  slug: unified-to-property-accountingcreditmemo-attachments
- name: property_AccountingCreditmemo_lineitems
  property_count: 0
  slug: unified-to-property-accountingcreditmemo-lineitems
- name: property_AccountingExpense_lineitems
  property_count: 0
  slug: unified-to-property-accountingexpense-lineitems
- name: property_AccountingInvoice_attachments
  property_count: 0
  slug: unified-to-property-accountinginvoice-attachments
- name: property_AccountingInvoice_lineitems
  property_count: 0
  slug: unified-to-property-accountinginvoice-lineitems
- name: property_AccountingJournal_lineitems
  property_count: 0
  slug: unified-to-property-accountingjournal-lineitems
- name: property_AccountingJournalLineitem_category_ids
  property_count: 0
  slug: unified-to-property-accountingjournallineitem-category-ids
- name: property_AccountingLineitem_category_ids
  property_count: 0
  slug: unified-to-property-accountinglineitem-category-ids
- name: property_AccountingLineitem_item_variants
  property_count: 0
  slug: unified-to-property-accountinglineitem-item-variants
- name: property_AccountingLineitem_locations
  property_count: 0
  slug: unified-to-property-accountinglineitem-locations
- name: property_AccountingOrder_billing_address
  property_count: 8
  slug: unified-to-property-accountingorder-billing-address
- name: property_AccountingOrder_lineitems
  property_count: 0
  slug: unified-to-property-accountingorder-lineitems
- name: property_AccountingOrder_shipping_address
  property_count: 8
  slug: unified-to-property-accountingorder-shipping-address
- name: property_AccountingOrganization_address
  property_count: 8
  slug: unified-to-property-accountingorganization-address
- name: property_AccountingProfitloss_category_ids
  property_count: 0
  slug: unified-to-property-accountingprofitloss-category-ids
- name: property_AccountingProfitloss_cost_of_goods_sold
  property_count: 0
  slug: unified-to-property-accountingprofitloss-cost-of-goods-sold
- name: property_AccountingProfitloss_cost_of_goods_sold_sections
  property_count: 0
  slug: unified-to-property-accountingprofitloss-cost-of-goods-sold-sections
- name: property_AccountingProfitloss_expenses
  property_count: 0
  slug: unified-to-property-accountingprofitloss-expenses
- name: property_AccountingProfitloss_expenses_sections
  property_count: 0
  slug: unified-to-property-accountingprofitloss-expenses-sections
- name: property_AccountingProfitloss_income
  property_count: 0
  slug: unified-to-property-accountingprofitloss-income
- name: property_AccountingProfitloss_income_sections
  property_count: 0
  slug: unified-to-property-accountingprofitloss-income-sections
- name: property_AccountingProfitlossAccount_transaction_ids
  property_count: 0
  slug: unified-to-property-accountingprofitlossaccount-transaction-ids
- name: property_AccountingProfitlossCategory_sub_items
  property_count: 0
  slug: unified-to-property-accountingprofitlosscategory-sub-items
- name: property_AccountingProfitlossSection_accounts
  property_count: 0
  slug: unified-to-property-accountingprofitlosssection-accounts
- name: property_AccountingProfitlossSubcategory_transaction_ids
  property_count: 0
  slug: unified-to-property-accountingprofitlosssubcategory-transaction-ids
- name: property_AccountingPurchaseorder_billing_address
  property_count: 8
  slug: unified-to-property-accountingpurchaseorder-billing-address
- name: property_AccountingPurchaseorder_lineitems
  property_count: 0
  slug: unified-to-property-accountingpurchaseorder-lineitems
- name: property_AccountingPurchaseorder_shipping_address
  property_count: 8
  slug: unified-to-property-accountingpurchaseorder-shipping-address
- name: property_AccountingReport_balance_sheet_assets
  property_count: 0
  slug: unified-to-property-accountingreport-balance-sheet-assets
- name: property_AccountingReport_balance_sheet_equity
  property_count: 0
  slug: unified-to-property-accountingreport-balance-sheet-equity
- name: property_AccountingReport_balance_sheet_liabilities
  property_count: 0
  slug: unified-to-property-accountingreport-balance-sheet-liabilities
- name: property_AccountingReport_balance_sheet
  property_count: 12
  slug: unified-to-property-accountingreport-balance-sheet
- name: property_AccountingReport_profit_and_loss_category_ids
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-category-ids
- name: property_AccountingReport_profit_and_loss_cost_of_goods_sold
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-cost-of-goods-sold
- name: property_AccountingReport_profit_and_loss_expenses
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-expenses
- name: property_AccountingReport_profit_and_loss_expenses_sections
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-expenses-sections
- name: property_AccountingReport_profit_and_loss_income
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-income
- name: property_AccountingReport_profit_and_loss_income_sections
  property_count: 0
  slug: unified-to-property-accountingreport-profit-and-loss-income-sections
- name: property_AccountingReport_profit_and_loss
  property_count: 21
  slug: unified-to-property-accountingreport-profit-and-loss
- name: property_AccountingReport_trial_balance
  property_count: 11
  slug: unified-to-property-accountingreport-trial-balance
- name: property_AccountingReport_trial_balance_sub_items
  property_count: 0
  slug: unified-to-property-accountingreport-trial-balance-sub-items
- name: property_AccountingSalesorder_billing_address
  property_count: 8
  slug: unified-to-property-accountingsalesorder-billing-address
- name: property_AccountingSalesorder_lineitems
  property_count: 0
  slug: unified-to-property-accountingsalesorder-lineitems
- name: property_AccountingSalesorder_shipping_address
  property_count: 8
  slug: unified-to-property-accountingsalesorder-shipping-address
- name: property_AccountingTransaction_contacts
  property_count: 0
  slug: unified-to-property-accountingtransaction-contacts
- name: property_AccountingTransaction_lineitems
  property_count: 0
  slug: unified-to-property-accountingtransaction-lineitems
- name: property_AccountingTrialbalance_sub_items
  property_count: 0
  slug: unified-to-property-accountingtrialbalance-sub-items
- name: property_AdsAd_creative_ids
  property_count: 0
  slug: unified-to-property-adsad-creative-ids
- name: property_AdsAd_promoted
  property_count: 0
  slug: unified-to-property-adsad-promoted
- name: property_AdsCampaign_frequency_cap
  property_count: 5
  slug: unified-to-property-adscampaign-frequency-cap
- name: property_AdsCampaign_targeting_audience_behaviors
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-behaviors
- name: property_AdsCampaign_targeting_audience_combination_spec
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-combination-spec
- name: property_AdsCampaign_targeting_audience_custom_audiences
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-custom-audiences
- name: property_AdsCampaign_targeting_audience_excluded_behaviors
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-excluded-behaviors
- name: property_AdsCampaign_targeting_audience_excluded_custom_audiences
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-excluded-custom-audi
- name: property_AdsCampaign_targeting_audience_excluded_interests
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-excluded-interests
- name: property_AdsCampaign_targeting_audience_interests
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-interests
- name: property_AdsCampaign_targeting_audience_lookalike_audiences
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-audience-lookalike-audiences
- name: property_AdsCampaign_targeting_audience
  property_count: 8
  slug: unified-to-property-adscampaign-targeting-audience
- name: property_AdsCampaign_targeting_brand_safety_block_list_ids
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-brand-safety-block-list-ids
- name: property_AdsCampaign_targeting_brand_safety_brand_safety_content_filter_levels
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-brand-safety-brand-safety-con
- name: property_AdsCampaign_targeting_brand_safety_excluded_content_labels
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-brand-safety-excluded-content
- name: property_AdsCampaign_targeting_brand_safety_excluded_publisher_categories
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-brand-safety-excluded-publish
- name: property_AdsCampaign_targeting_brand_safety_publisher_visibility_categories
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-brand-safety-publisher-visibi
- name: property_AdsCampaign_targeting_brand_safety
  property_count: 5
  slug: unified-to-property-adscampaign-targeting-brand-safety
- name: property_AdsCampaign_targeting_content_excluded_keywords
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-excluded-keywords
- name: property_AdsCampaign_targeting_content_excluded_topics
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-excluded-topics
- name: property_AdsCampaign_targeting_content_excluded_urls
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-excluded-urls
- name: property_AdsCampaign_targeting_content_keywords
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-keywords
- name: property_AdsCampaign_targeting_content
  property_count: 7
  slug: unified-to-property-adscampaign-targeting-content
- name: property_AdsCampaign_targeting_content_topics
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-topics
- name: property_AdsCampaign_targeting_content_urls
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-urls
- name: property_AdsCampaign_targeting_content_video_durations
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-durations
- name: property_AdsCampaign_targeting_content_video_excluded_youtube_channels
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-excluded-youtub
- name: property_AdsCampaign_targeting_content_video_player_sizes
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-player-sizes
- name: property_AdsCampaign_targeting_content_video_positions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-positions
- name: property_AdsCampaign_targeting_content_video
  property_count: 7
  slug: unified-to-property-adscampaign-targeting-content-video
- name: property_AdsCampaign_targeting_content_video_youtube_channels
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-youtube-channel
- name: property_AdsCampaign_targeting_content_video_youtube_videos
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-content-video-youtube-videos
- name: property_AdsCampaign_targeting_demographic
  property_count: 4
  slug: unified-to-property-adscampaign-targeting-demographic
- name: property_AdsCampaign_targeting_device_carriers
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-device-carriers
- name: property_AdsCampaign_targeting_device
  property_count: 4
  slug: unified-to-property-adscampaign-targeting-device
- name: property_AdsCampaign_targeting_device_types
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-device-types
- name: property_AdsCampaign_targeting_device_user_device
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-device-user-device
- name: property_AdsCampaign_targeting_device_user_os
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-device-user-os
- name: property_AdsCampaign_targeting_geographic_cities
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-cities
- name: property_AdsCampaign_targeting_geographic_countries
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-countries
- name: property_AdsCampaign_targeting_geographic_excluded_cities
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-excluded-cities
- name: property_AdsCampaign_targeting_geographic_excluded_countries
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-excluded-countries
- name: property_AdsCampaign_targeting_geographic_excluded_postal_codes
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-excluded-postal-co
- name: property_AdsCampaign_targeting_geographic_excluded_regions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-excluded-regions
- name: property_AdsCampaign_targeting_geographic_excluded_us_dmas
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-excluded-us-dmas
- name: property_AdsCampaign_targeting_geographic_location_types
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-location-types
- name: property_AdsCampaign_targeting_geographic_postal_codes
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-postal-codes
- name: property_AdsCampaign_targeting_geographic_regions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-regions
- name: property_AdsCampaign_targeting_geographic
  property_count: 12
  slug: unified-to-property-adscampaign-targeting-geographic
- name: property_AdsCampaign_targeting_geographic_us_dmas
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-geographic-us-dmas
- name: property_AdsCampaign_targeting_language_codes
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-language-codes
- name: property_AdsCampaign_targeting_language_locale_ids
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-language-locale-ids
- name: property_AdsCampaign_targeting_language
  property_count: 2
  slug: unified-to-property-adscampaign-targeting-language
- name: property_AdsCampaign_targeting_optimization
  property_count: 4
  slug: unified-to-property-adscampaign-targeting-optimization
- name: property_AdsCampaign_targeting_placement_audience_network_positions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-placement-audience-network-po
- name: property_AdsCampaign_targeting_placement_facebook_positions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-placement-facebook-positions
- name: property_AdsCampaign_targeting_placement_instagram_positions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-placement-instagram-positions
- name: property_AdsCampaign_targeting_placement_messenger_positions
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-placement-messenger-positions
- name: property_AdsCampaign_targeting_placement_platforms
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-placement-platforms
- name: property_AdsCampaign_targeting_placement
  property_count: 5
  slug: unified-to-property-adscampaign-targeting-placement
- name: property_AdsCampaign_targeting_schedule
  property_count: 0
  slug: unified-to-property-adscampaign-targeting-schedule
- name: property_AdsCampaign_targeting
  property_count: 10
  slug: unified-to-property-adscampaign-targeting
- name: property_AdsCreative_asset_urls
  property_count: 0
  slug: unified-to-property-adscreative-asset-urls
- name: property_AdsCreative_promoted
  property_count: 0
  slug: unified-to-property-adscreative-promoted
- name: property_AdsGroup_bid_strategy
  property_count: 10
  slug: unified-to-property-adsgroup-bid-strategy
- name: property_AdsGroup_creative_ids
  property_count: 0
  slug: unified-to-property-adsgroup-creative-ids
- name: property_AdsGroup_frequency_cap
  property_count: 5
  slug: unified-to-property-adsgroup-frequency-cap
- name: property_AdsGroup_pacing
  property_count: 4
  slug: unified-to-property-adsgroup-pacing
- name: property_AdsGroup_promoted
  property_count: 0
  slug: unified-to-property-adsgroup-promoted
- name: property_AdsGroup_targeting_audience_behaviors
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-behaviors
- name: property_AdsGroup_targeting_audience_combination_spec
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-combination-spec
- name: property_AdsGroup_targeting_audience_custom_audiences
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-custom-audiences
- name: property_AdsGroup_targeting_audience_excluded_behaviors
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-excluded-behaviors
- name: property_AdsGroup_targeting_audience_excluded_custom_audiences
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-excluded-custom-audienc
- name: property_AdsGroup_targeting_audience_excluded_interests
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-excluded-interests
- name: property_AdsGroup_targeting_audience_interests
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-interests
- name: property_AdsGroup_targeting_audience_lookalike_audiences
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-audience-lookalike-audiences
- name: property_AdsGroup_targeting_audience
  property_count: 8
  slug: unified-to-property-adsgroup-targeting-audience
- name: property_AdsGroup_targeting_brand_safety_block_list_ids
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-brand-safety-block-list-ids
- name: property_AdsGroup_targeting_brand_safety_brand_safety_content_filter_levels
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-brand-safety-brand-safety-conten
- name: property_AdsGroup_targeting_brand_safety_excluded_content_labels
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-brand-safety-excluded-content-la
- name: property_AdsGroup_targeting_brand_safety_excluded_publisher_categories
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-brand-safety-excluded-publisher-
- name: property_AdsGroup_targeting_brand_safety_publisher_visibility_categories
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-brand-safety-publisher-visibilit
- name: property_AdsGroup_targeting_brand_safety
  property_count: 5
  slug: unified-to-property-adsgroup-targeting-brand-safety
- name: property_AdsGroup_targeting_content_excluded_keywords
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-excluded-keywords
- name: property_AdsGroup_targeting_content_excluded_topics
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-excluded-topics
- name: property_AdsGroup_targeting_content_excluded_urls
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-excluded-urls
- name: property_AdsGroup_targeting_content_keywords
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-keywords
- name: property_AdsGroup_targeting_content
  property_count: 7
  slug: unified-to-property-adsgroup-targeting-content
- name: property_AdsGroup_targeting_content_topics
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-topics
- name: property_AdsGroup_targeting_content_urls
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-urls
- name: property_AdsGroup_targeting_content_video_durations
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-durations
- name: property_AdsGroup_targeting_content_video_excluded_youtube_channels
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-excluded-youtube-c
- name: property_AdsGroup_targeting_content_video_excluded_youtube_videos
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-excluded-youtube-v
- name: property_AdsGroup_targeting_content_video_player_sizes
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-player-sizes
- name: property_AdsGroup_targeting_content_video_positions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-positions
- name: property_AdsGroup_targeting_content_video
  property_count: 7
  slug: unified-to-property-adsgroup-targeting-content-video
- name: property_AdsGroup_targeting_content_video_youtube_channels
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-youtube-channels
- name: property_AdsGroup_targeting_content_video_youtube_videos
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-content-video-youtube-videos
- name: property_AdsGroup_targeting_demographic
  property_count: 4
  slug: unified-to-property-adsgroup-targeting-demographic
- name: property_AdsGroup_targeting_device_carriers
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-device-carriers
- name: property_AdsGroup_targeting_device
  property_count: 4
  slug: unified-to-property-adsgroup-targeting-device
- name: property_AdsGroup_targeting_device_types
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-device-types
- name: property_AdsGroup_targeting_device_user_device
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-device-user-device
- name: property_AdsGroup_targeting_device_user_os
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-device-user-os
- name: property_AdsGroup_targeting_geographic_cities
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-cities
- name: property_AdsGroup_targeting_geographic_countries
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-countries
- name: property_AdsGroup_targeting_geographic_excluded_cities
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-excluded-cities
- name: property_AdsGroup_targeting_geographic_excluded_countries
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-excluded-countries
- name: property_AdsGroup_targeting_geographic_excluded_postal_codes
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-excluded-postal-codes
- name: property_AdsGroup_targeting_geographic_excluded_regions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-excluded-regions
- name: property_AdsGroup_targeting_geographic_excluded_us_dmas
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-excluded-us-dmas
- name: property_AdsGroup_targeting_geographic_location_types
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-location-types
- name: property_AdsGroup_targeting_geographic_postal_codes
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-postal-codes
- name: property_AdsGroup_targeting_geographic_regions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-regions
- name: property_AdsGroup_targeting_geographic
  property_count: 12
  slug: unified-to-property-adsgroup-targeting-geographic
- name: property_AdsGroup_targeting_geographic_us_dmas
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-geographic-us-dmas
- name: property_AdsGroup_targeting_language_codes
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-language-codes
- name: property_AdsGroup_targeting_language_locale_ids
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-language-locale-ids
- name: property_AdsGroup_targeting_language
  property_count: 2
  slug: unified-to-property-adsgroup-targeting-language
- name: property_AdsGroup_targeting_optimization
  property_count: 4
  slug: unified-to-property-adsgroup-targeting-optimization
- name: property_AdsGroup_targeting_placement_audience_network_positions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-placement-audience-network-posit
- name: property_AdsGroup_targeting_placement_facebook_positions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-placement-facebook-positions
- name: property_AdsGroup_targeting_placement_instagram_positions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-placement-instagram-positions
- name: property_AdsGroup_targeting_placement_messenger_positions
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-placement-messenger-positions
- name: property_AdsGroup_targeting_placement_platforms
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-placement-platforms
- name: property_AdsGroup_targeting_placement
  property_count: 5
  slug: unified-to-property-adsgroup-targeting-placement
- name: property_AdsGroup_targeting_schedule
  property_count: 0
  slug: unified-to-property-adsgroup-targeting-schedule
- name: property_AdsGroup_targeting
  property_count: 10
  slug: unified-to-property-adsgroup-targeting
- name: property_AdsInsertionorder_bid_strategy
  property_count: 10
  slug: unified-to-property-adsinsertionorder-bid-strategy
- name: property_AdsInsertionorder_budget_segments
  property_count: 0
  slug: unified-to-property-adsinsertionorder-budget-segments
- name: property_AdsInsertionorder_frequency_cap
  property_count: 5
  slug: unified-to-property-adsinsertionorder-frequency-cap
- name: property_AdsInsertionorder_kpi
  property_count: 5
  slug: unified-to-property-adsinsertionorder-kpi
- name: property_AdsInsertionorder_pacing
  property_count: 4
  slug: unified-to-property-adsinsertionorder-pacing
- name: property_AdsReport_metrics
  property_count: 0
  slug: unified-to-property-adsreport-metrics
- name: property_AdsReportMetrics_ad_creative_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-ad-creative-ids
- name: property_AdsReportMetrics_ad_promoted
  property_count: 0
  slug: unified-to-property-adsreportmetrics-ad-promoted
- name: property_AdsReportMetrics_ad
  property_count: 21
  slug: unified-to-property-adsreportmetrics-ad
- name: property_AdsReportMetrics_campaign_frequency_cap
  property_count: 5
  slug: unified-to-property-adsreportmetrics-campaign-frequency-cap
- name: property_AdsReportMetrics_campaign
  property_count: 21
  slug: unified-to-property-adsreportmetrics-campaign
- name: property_AdsReportMetrics_campaign_targeting_audience_behaviors
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-behavi
- name: property_AdsReportMetrics_campaign_targeting_audience_combination_spec
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-combin
- name: property_AdsReportMetrics_campaign_targeting_audience_custom_audiences
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-custom
- name: property_AdsReportMetrics_campaign_targeting_audience_excluded_behaviors
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-exclud
- name: property_AdsReportMetrics_campaign_targeting_audience_interests
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-intere
- name: property_AdsReportMetrics_campaign_targeting_audience_lookalike_audiences
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience-lookal
- name: property_AdsReportMetrics_campaign_targeting_audience
  property_count: 8
  slug: unified-to-property-adsreportmetrics-campaign-targeting-audience
- name: property_AdsReportMetrics_campaign_targeting_brand_safety_block_list_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-brand-safety-bl
- name: property_AdsReportMetrics_campaign_targeting_brand_safety_brand_safety_content_filter_levels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-brand-safety-br
- name: property_AdsReportMetrics_campaign_targeting_brand_safety_excluded_content_labels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-brand-safety-ex
- name: property_AdsReportMetrics_campaign_targeting_brand_safety_publisher_visibility_categories
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-brand-safety-pu
- name: property_AdsReportMetrics_campaign_targeting_brand_safety
  property_count: 5
  slug: unified-to-property-adsreportmetrics-campaign-targeting-brand-safety
- name: property_AdsReportMetrics_campaign_targeting_content_excluded_keywords
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-exclude
- name: property_AdsReportMetrics_campaign_targeting_content_keywords
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-keyword
- name: property_AdsReportMetrics_campaign_targeting_content
  property_count: 7
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content
- name: property_AdsReportMetrics_campaign_targeting_content_topics
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-topics
- name: property_AdsReportMetrics_campaign_targeting_content_urls
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-urls
- name: property_AdsReportMetrics_campaign_targeting_content_video_durations
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-video-d
- name: property_AdsReportMetrics_campaign_targeting_content_video_excluded_youtube_channels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-video-e
- name: property_AdsReportMetrics_campaign_targeting_content_video_player_sizes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-video-p
- name: property_AdsReportMetrics_campaign_targeting_content_video
  property_count: 7
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-video
- name: property_AdsReportMetrics_campaign_targeting_content_video_youtube_channels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-content-video-y
- name: property_AdsReportMetrics_campaign_targeting_demographic
  property_count: 4
  slug: unified-to-property-adsreportmetrics-campaign-targeting-demographic
- name: property_AdsReportMetrics_campaign_targeting_device_carriers
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-device-carriers
- name: property_AdsReportMetrics_campaign_targeting_device
  property_count: 4
  slug: unified-to-property-adsreportmetrics-campaign-targeting-device
- name: property_AdsReportMetrics_campaign_targeting_device_types
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-device-types
- name: property_AdsReportMetrics_campaign_targeting_device_user_device
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-device-user-dev
- name: property_AdsReportMetrics_campaign_targeting_device_user_os
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-device-user-os
- name: property_AdsReportMetrics_campaign_targeting_geographic_cities
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-citi
- name: property_AdsReportMetrics_campaign_targeting_geographic_countries
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-coun
- name: property_AdsReportMetrics_campaign_targeting_geographic_excluded_cities
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-excl
- name: property_AdsReportMetrics_campaign_targeting_geographic_location_types
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-loca
- name: property_AdsReportMetrics_campaign_targeting_geographic_postal_codes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-post
- name: property_AdsReportMetrics_campaign_targeting_geographic_regions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-regi
- name: property_AdsReportMetrics_campaign_targeting_geographic
  property_count: 12
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic
- name: property_AdsReportMetrics_campaign_targeting_geographic_us_dmas
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-geographic-us-d
- name: property_AdsReportMetrics_campaign_targeting_language_codes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-language-codes
- name: property_AdsReportMetrics_campaign_targeting_language_locale_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-language-locale
- name: property_AdsReportMetrics_campaign_targeting_language
  property_count: 2
  slug: unified-to-property-adsreportmetrics-campaign-targeting-language
- name: property_AdsReportMetrics_campaign_targeting_optimization
  property_count: 4
  slug: unified-to-property-adsreportmetrics-campaign-targeting-optimization
- name: property_AdsReportMetrics_campaign_targeting_placement_audience_network_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement-audie
- name: property_AdsReportMetrics_campaign_targeting_placement_facebook_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement-faceb
- name: property_AdsReportMetrics_campaign_targeting_placement_instagram_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement-insta
- name: property_AdsReportMetrics_campaign_targeting_placement_messenger_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement-messe
- name: property_AdsReportMetrics_campaign_targeting_placement_platforms
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement-platf
- name: property_AdsReportMetrics_campaign_targeting_placement
  property_count: 5
  slug: unified-to-property-adsreportmetrics-campaign-targeting-placement
- name: property_AdsReportMetrics_campaign_targeting_schedule
  property_count: 0
  slug: unified-to-property-adsreportmetrics-campaign-targeting-schedule
- name: property_AdsReportMetrics_campaign_targeting
  property_count: 10
  slug: unified-to-property-adsreportmetrics-campaign-targeting
- name: property_AdsReportMetrics_group_bid_strategy
  property_count: 10
  slug: unified-to-property-adsreportmetrics-group-bid-strategy
- name: property_AdsReportMetrics_group_creative_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-creative-ids
- name: property_AdsReportMetrics_group_frequency_cap
  property_count: 5
  slug: unified-to-property-adsreportmetrics-group-frequency-cap
- name: property_AdsReportMetrics_group_pacing
  property_count: 4
  slug: unified-to-property-adsreportmetrics-group-pacing
- name: property_AdsReportMetrics_group_promoted
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-promoted
- name: property_AdsReportMetrics_group
  property_count: 29
  slug: unified-to-property-adsreportmetrics-group
- name: property_AdsReportMetrics_group_targeting_audience_behaviors
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-behaviors
- name: property_AdsReportMetrics_group_targeting_audience_combination_spec
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-combinati
- name: property_AdsReportMetrics_group_targeting_audience_custom_audiences
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-custom-au
- name: property_AdsReportMetrics_group_targeting_audience_excluded_behaviors
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-excluded-
- name: property_AdsReportMetrics_group_targeting_audience_interests
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-interests
- name: property_AdsReportMetrics_group_targeting_audience_lookalike_audiences
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-audience-lookalike
- name: property_AdsReportMetrics_group_targeting_audience
  property_count: 8
  slug: unified-to-property-adsreportmetrics-group-targeting-audience
- name: property_AdsReportMetrics_group_targeting_brand_safety_block_list_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-brand-safety-block
- name: property_AdsReportMetrics_group_targeting_brand_safety_brand_safety_content_filter_levels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-brand-safety-brand
- name: property_AdsReportMetrics_group_targeting_brand_safety_excluded_content_labels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-brand-safety-exclu
- name: property_AdsReportMetrics_group_targeting_brand_safety_publisher_visibility_categories
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-brand-safety-publi
- name: property_AdsReportMetrics_group_targeting_brand_safety
  property_count: 5
  slug: unified-to-property-adsreportmetrics-group-targeting-brand-safety
- name: property_AdsReportMetrics_group_targeting_content_excluded_keywords
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-excluded-k
- name: property_AdsReportMetrics_group_targeting_content_excluded_topics
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-excluded-t
- name: property_AdsReportMetrics_group_targeting_content_excluded_urls
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-excluded-u
- name: property_AdsReportMetrics_group_targeting_content_keywords
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-keywords
- name: property_AdsReportMetrics_group_targeting_content
  property_count: 7
  slug: unified-to-property-adsreportmetrics-group-targeting-content
- name: property_AdsReportMetrics_group_targeting_content_topics
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-topics
- name: property_AdsReportMetrics_group_targeting_content_urls
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-urls
- name: property_AdsReportMetrics_group_targeting_content_video_durations
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video-dura
- name: property_AdsReportMetrics_group_targeting_content_video_excluded_youtube_channels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video-excl
- name: property_AdsReportMetrics_group_targeting_content_video_player_sizes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video-play
- name: property_AdsReportMetrics_group_targeting_content_video_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video-posi
- name: property_AdsReportMetrics_group_targeting_content_video
  property_count: 7
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video
- name: property_AdsReportMetrics_group_targeting_content_video_youtube_channels
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-content-video-yout
- name: property_AdsReportMetrics_group_targeting_demographic
  property_count: 4
  slug: unified-to-property-adsreportmetrics-group-targeting-demographic
- name: property_AdsReportMetrics_group_targeting_device_carriers
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-device-carriers
- name: property_AdsReportMetrics_group_targeting_device
  property_count: 4
  slug: unified-to-property-adsreportmetrics-group-targeting-device
- name: property_AdsReportMetrics_group_targeting_device_types
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-device-types
- name: property_AdsReportMetrics_group_targeting_device_user_device
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-device-user-device
- name: property_AdsReportMetrics_group_targeting_device_user_os
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-device-user-os
- name: property_AdsReportMetrics_group_targeting_geographic_cities
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-cities
- name: property_AdsReportMetrics_group_targeting_geographic_countries
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-countri
- name: property_AdsReportMetrics_group_targeting_geographic_excluded_cities
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-exclude
- name: property_AdsReportMetrics_group_targeting_geographic_location_types
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-locatio
- name: property_AdsReportMetrics_group_targeting_geographic_postal_codes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-postal-
- name: property_AdsReportMetrics_group_targeting_geographic_regions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-regions
- name: property_AdsReportMetrics_group_targeting_geographic
  property_count: 12
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic
- name: property_AdsReportMetrics_group_targeting_geographic_us_dmas
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-geographic-us-dmas
- name: property_AdsReportMetrics_group_targeting_language_codes
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-language-codes
- name: property_AdsReportMetrics_group_targeting_language_locale_ids
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-language-locale-id
- name: property_AdsReportMetrics_group_targeting_language
  property_count: 2
  slug: unified-to-property-adsreportmetrics-group-targeting-language
- name: property_AdsReportMetrics_group_targeting_optimization
  property_count: 4
  slug: unified-to-property-adsreportmetrics-group-targeting-optimization
- name: property_AdsReportMetrics_group_targeting_placement_audience_network_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-placement-audience
- name: property_AdsReportMetrics_group_targeting_placement_facebook_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-placement-facebook
- name: property_AdsReportMetrics_group_targeting_placement_instagram_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-placement-instagra
- name: property_AdsReportMetrics_group_targeting_placement_messenger_positions
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-placement-messenge
- name: property_AdsReportMetrics_group_targeting_placement_platforms
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-placement-platform
- name: property_AdsReportMetrics_group_targeting_placement
  property_count: 5
  slug: unified-to-property-adsreportmetrics-group-targeting-placement
- name: property_AdsReportMetrics_group_targeting_schedule
  property_count: 0
  slug: unified-to-property-adsreportmetrics-group-targeting-schedule
- name: property_AdsReportMetrics_group_targeting
  property_count: 10
  slug: unified-to-property-adsreportmetrics-group-targeting
- name: property_AssessmentOrder_parameters
  property_count: 0
  slug: unified-to-property-assessmentorder-parameters
- name: property_AssessmentOrder_profile_addresses
  property_count: 0
  slug: unified-to-property-assessmentorder-profile-addresses
- name: property_AssessmentOrder_profile_emails
  property_count: 0
  slug: unified-to-property-assessmentorder-profile-emails
- name: property_AssessmentOrder_profile_social_media_urls
  property_count: 0
  slug: unified-to-property-assessmentorder-profile-social-media-urls
- name: property_AssessmentOrder_profile_telephones
  property_count: 0
  slug: unified-to-property-assessmentorder-profile-telephones
- name: property_AssessmentOrder_response_attributes
  property_count: 0
  slug: unified-to-property-assessmentorder-response-attributes
- name: property_AssessmentOrder_response_details
  property_count: 0
  slug: unified-to-property-assessmentorder-response-details
- name: property_AssessmentOrder_response_download_urls
  property_count: 0
  slug: unified-to-property-assessmentorder-response-download-urls
- name: property_AssessmentPackage_aliases
  property_count: 0
  slug: unified-to-property-assessmentpackage-aliases
- name: property_AssessmentPackage_integration_types
  property_count: 0
  slug: unified-to-property-assessmentpackage-integration-types
- name: property_AssessmentPackage_parameters
  property_count: 0
  slug: unified-to-property-assessmentpackage-parameters
- name: property_AssessmentPackage_regions
  property_count: 0
  slug: unified-to-property-assessmentpackage-regions
- name: property_AssessmentPackage_tags
  property_count: 0
  slug: unified-to-property-assessmentpackage-tags
- name: property_AssessmentPackageRegion_regions
  property_count: 0
  slug: unified-to-property-assessmentpackageregion-regions
- name: property_AssessmentParameter_file_types
  property_count: 0
  slug: unified-to-property-assessmentparameter-file-types
- name: property_AssessmentParameter_options
  property_count: 0
  slug: unified-to-property-assessmentparameter-options
- name: property_AssessmentParameter_valid_regions
  property_count: 0
  slug: unified-to-property-assessmentparameter-valid-regions
- name: property_AssessmentParameterInput_inputs
  property_count: 0
  slug: unified-to-property-assessmentparameterinput-inputs
- name: property_AtsActivity_bcc
  property_count: 0
  slug: unified-to-property-atsactivity-bcc
- name: property_AtsActivity_cc
  property_count: 0
  slug: unified-to-property-atsactivity-cc
- name: property_AtsActivity_document_ids
  property_count: 0
  slug: unified-to-property-atsactivity-document-ids
- name: property_AtsActivity_from
  property_count: 3
  slug: unified-to-property-atsactivity-from
- name: property_AtsActivity_to
  property_count: 0
  slug: unified-to-property-atsactivity-to
- name: property_AtsActivity_user_ids
  property_count: 0
  slug: unified-to-property-atsactivity-user-ids
- name: property_AtsApplication_answers
  property_count: 0
  slug: unified-to-property-atsapplication-answers
- name: property_AtsApplication_metadata
  property_count: 0
  slug: unified-to-property-atsapplication-metadata
- name: property_AtsApplication_offers
  property_count: 0
  slug: unified-to-property-atsapplication-offers
- name: property_AtsApplicationAnswer_answers
  property_count: 0
  slug: unified-to-property-atsapplicationanswer-answers
- name: property_AtsCandidate_address
  property_count: 8
  slug: unified-to-property-atscandidate-address
- name: property_AtsCandidate_education
  property_count: 0
  slug: unified-to-property-atscandidate-education
- name: property_AtsCandidate_emails
  property_count: 0
  slug: unified-to-property-atscandidate-emails
- name: property_AtsCandidate_experiences
  property_count: 0
  slug: unified-to-property-atscandidate-experiences
- name: property_AtsCandidate_link_urls
  property_count: 0
  slug: unified-to-property-atscandidate-link-urls
- name: property_AtsCandidate_metadata
  property_count: 0
  slug: unified-to-property-atscandidate-metadata
- name: property_AtsCandidate_skills
  property_count: 0
  slug: unified-to-property-atscandidate-skills
- name: property_AtsCandidate_sources
  property_count: 0
  slug: unified-to-property-atscandidate-sources
- name: property_AtsCandidate_tags
  property_count: 0
  slug: unified-to-property-atscandidate-tags
- name: property_AtsCandidate_telephones
  property_count: 0
  slug: unified-to-property-atscandidate-telephones
- name: property_AtsCompany_address
  property_count: 8
  slug: unified-to-property-atscompany-address
- name: property_AtsCompany_metadata
  property_count: 0
  slug: unified-to-property-atscompany-metadata
- name: property_AtsCompany_recruiter_ids
  property_count: 0
  slug: unified-to-property-atscompany-recruiter-ids
- name: property_AtsInterview_user_ids
  property_count: 0
  slug: unified-to-property-atsinterview-user-ids
- name: property_AtsJob_addresses
  property_count: 0
  slug: unified-to-property-atsjob-addresses
- name: property_AtsJob_compensation
  property_count: 0
  slug: unified-to-property-atsjob-compensation
- name: property_AtsJob_groups
  property_count: 0
  slug: unified-to-property-atsjob-groups
- name: property_AtsJob_hiring_manager_ids
  property_count: 0
  slug: unified-to-property-atsjob-hiring-manager-ids
- name: property_AtsJob_hiring_managers
  property_count: 0
  slug: unified-to-property-atsjob-hiring-managers
- name: property_AtsJob_metadata
  property_count: 0
  slug: unified-to-property-atsjob-metadata
- name: property_AtsJob_openings
  property_count: 0
  slug: unified-to-property-atsjob-openings
- name: property_AtsJob_postings
  property_count: 0
  slug: unified-to-property-atsjob-postings
- name: property_AtsJob_public_job_urls
  property_count: 0
  slug: unified-to-property-atsjob-public-job-urls
- name: property_AtsJob_questions
  property_count: 0
  slug: unified-to-property-atsjob-questions
- name: property_AtsJob_recruiter_ids
  property_count: 0
  slug: unified-to-property-atsjob-recruiter-ids
- name: property_AtsJob_skills
  property_count: 0
  slug: unified-to-property-atsjob-skills
- name: property_AtsJobPosting_address
  property_count: 8
  slug: unified-to-property-atsjobposting-address
- name: property_AtsJobQuestion_options
  property_count: 0
  slug: unified-to-property-atsjobquestion-options
- name: property_AtsOffer_compensation
  property_count: 0
  slug: unified-to-property-atsoffer-compensation
- name: property_AtsScorecard_questions
  property_count: 0
  slug: unified-to-property-atsscorecard-questions
- name: property_AudienceCombination_behaviors
  property_count: 0
  slug: unified-to-property-audiencecombination-behaviors
- name: property_AudienceCombination_demographics
  property_count: 0
  slug: unified-to-property-audiencecombination-demographics
- name: property_AudienceCombination_interests
  property_count: 0
  slug: unified-to-property-audiencecombination-interests
- name: property_AudienceCombination_life_events
  property_count: 0
  slug: unified-to-property-audiencecombination-life-events
- name: property_CalendarEvent_attachments
  property_count: 0
  slug: unified-to-property-calendarevent-attachments
- name: property_CalendarEvent_attendees
  property_count: 0
  slug: unified-to-property-calendarevent-attendees
- name: property_CalendarEvent_conference
  property_count: 0
  slug: unified-to-property-calendarevent-conference
- name: property_CalendarEvent_organizer
  property_count: 6
  slug: unified-to-property-calendarevent-organizer
- name: property_CalendarEvent_recurrence
  property_count: 0
  slug: unified-to-property-calendarevent-recurrence
- name: property_CalendarEventRecurrence_excluded_dates
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-excluded-dates
- name: property_CalendarEventRecurrence_included_dates
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-included-dates
- name: property_CalendarEventRecurrence_on_days
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-on-days
- name: property_CalendarEventRecurrence_on_month_days
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-on-month-days
- name: property_CalendarEventRecurrence_on_months
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-on-months
- name: property_CalendarEventRecurrence_on_weeks
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-on-weeks
- name: property_CalendarEventRecurrence_on_year_days
  property_count: 0
  slug: unified-to-property-calendareventrecurrence-on-year-days
- name: property_CalendarRecording_media
  property_count: 0
  slug: unified-to-property-calendarrecording-media
- name: property_CalendarRecordingMedia_attendees
  property_count: 0
  slug: unified-to-property-calendarrecordingmedia-attendees
- name: property_CalendarRecordingMedia_transcripts
  property_count: 0
  slug: unified-to-property-calendarrecordingmedia-transcripts
- name: property_CalendarRecordingTranscript_attendee
  property_count: 6
  slug: unified-to-property-calendarrecordingtranscript-attendee
- name: property_CalendarWebinar_conference
  property_count: 0
  slug: unified-to-property-calendarwebinar-conference
- name: property_CalendarWebinar_organizer
  property_count: 6
  slug: unified-to-property-calendarwebinar-organizer
- name: property_CalendarWebinar_panelists
  property_count: 0
  slug: unified-to-property-calendarwebinar-panelists
- name: property_CalendarWebinar_recurrence
  property_count: 0
  slug: unified-to-property-calendarwebinar-recurrence
- name: property_CalendarWebinar_registrants
  property_count: 0
  slug: unified-to-property-calendarwebinar-registrants
- name: property_CommerceCollection_item_metadata
  property_count: 0
  slug: unified-to-property-commercecollection-item-metadata
- name: property_CommerceCollection_media
  property_count: 0
  slug: unified-to-property-commercecollection-media
- name: property_CommerceCollection_metadata
  property_count: 0
  slug: unified-to-property-commercecollection-metadata
- name: property_CommerceCollection_tags
  property_count: 0
  slug: unified-to-property-commercecollection-tags
- name: property_CommerceItem_collection_ids
  property_count: 0
  slug: unified-to-property-commerceitem-collection-ids
- name: property_CommerceItem_collections
  property_count: 0
  slug: unified-to-property-commerceitem-collections
- name: property_CommerceItem_media
  property_count: 0
  slug: unified-to-property-commerceitem-media
- name: property_CommerceItem_metadata
  property_count: 0
  slug: unified-to-property-commerceitem-metadata
- name: property_CommerceItem_prices
  property_count: 0
  slug: unified-to-property-commerceitem-prices
- name: property_CommerceItem_tags
  property_count: 0
  slug: unified-to-property-commerceitem-tags
- name: property_CommerceItem_variants
  property_count: 0
  slug: unified-to-property-commerceitem-variants
- name: property_CommerceItemMedia_metadata
  property_count: 0
  slug: unified-to-property-commerceitemmedia-metadata
- name: property_CommerceItemOption_values
  property_count: 0
  slug: unified-to-property-commerceitemoption-values
- name: property_CommerceItemvariant_items
  property_count: 0
  slug: unified-to-property-commerceitemvariant-items
- name: property_CommerceItemvariant_media
  property_count: 0
  slug: unified-to-property-commerceitemvariant-media
- name: property_CommerceItemvariant_metadata
  property_count: 0
  slug: unified-to-property-commerceitemvariant-metadata
- name: property_CommerceItemvariant_options
  property_count: 0
  slug: unified-to-property-commerceitemvariant-options
- name: property_CommerceItemvariant_prices
  property_count: 0
  slug: unified-to-property-commerceitemvariant-prices
- name: property_CommerceItemvariant_tags
  property_count: 0
  slug: unified-to-property-commerceitemvariant-tags
- name: property_CommerceLocation_address
  property_count: 8
  slug: unified-to-property-commercelocation-address
- name: property_CommerceLocation_categories
  property_count: 0
  slug: unified-to-property-commercelocation-categories
- name: property_CommerceLocation_media
  property_count: 0
  slug: unified-to-property-commercelocation-media
- name: property_CommerceLocation_telephones
  property_count: 0
  slug: unified-to-property-commercelocation-telephones
- name: property_CommerceReview_comments
  property_count: 0
  slug: unified-to-property-commercereview-comments
- name: property_CommerceReview_media
  property_count: 0
  slug: unified-to-property-commercereview-media
- name: property_CommerceReview_metadata
  property_count: 0
  slug: unified-to-property-commercereview-metadata
- name: property_CommerceReviewComment_metadata
  property_count: 0
  slug: unified-to-property-commercereviewcomment-metadata
- name: property_CommerceSaleschannel_collections
  property_count: 0
  slug: unified-to-property-commercesaleschannel-collections
- name: property_Connection_auth_emails
  property_count: 0
  slug: unified-to-property-connection-auth-emails
- name: property_Connection_auth_other_auth_info
  property_count: 0
  slug: unified-to-property-connection-auth-other-auth-info
- name: property_Connection_auth
  property_count: 26
  slug: unified-to-property-connection-auth
- name: property_Connection_categories
  property_count: 0
  slug: unified-to-property-connection-categories
- name: property_Connection_permissions
  property_count: 0
  slug: unified-to-property-connection-permissions
- name: property_CrmCompany_address
  property_count: 8
  slug: unified-to-property-crmcompany-address
- name: property_CrmCompany_contact_ids
  property_count: 0
  slug: unified-to-property-crmcompany-contact-ids
- name: property_CrmCompany_deal_ids
  property_count: 0
  slug: unified-to-property-crmcompany-deal-ids
- name: property_CrmCompany_domains
  property_count: 0
  slug: unified-to-property-crmcompany-domains
- name: property_CrmCompany_emails
  property_count: 0
  slug: unified-to-property-crmcompany-emails
- name: property_CrmCompany_link_urls
  property_count: 0
  slug: unified-to-property-crmcompany-link-urls
- name: property_CrmCompany_metadata
  property_count: 0
  slug: unified-to-property-crmcompany-metadata
- name: property_CrmCompany_tags
  property_count: 0
  slug: unified-to-property-crmcompany-tags
- name: property_CrmCompany_telephones
  property_count: 0
  slug: unified-to-property-crmcompany-telephones
- name: property_CrmCompany_websites
  property_count: 0
  slug: unified-to-property-crmcompany-websites
- name: property_CrmContact_address
  property_count: 8
  slug: unified-to-property-crmcontact-address
- name: property_CrmContact_company_ids
  property_count: 0
  slug: unified-to-property-crmcontact-company-ids
- name: property_CrmContact_deal_ids
  property_count: 0
  slug: unified-to-property-crmcontact-deal-ids
- name: property_CrmContact_emails
  property_count: 0
  slug: unified-to-property-crmcontact-emails
- name: property_CrmContact_link_urls
  property_count: 0
  slug: unified-to-property-crmcontact-link-urls
- name: property_CrmContact_metadata
  property_count: 0
  slug: unified-to-property-crmcontact-metadata
- name: property_CrmContact_telephones
  property_count: 0
  slug: unified-to-property-crmcontact-telephones
- name: property_CrmDeal_company_ids
  property_count: 0
  slug: unified-to-property-crmdeal-company-ids
- name: property_CrmDeal_contact_ids
  property_count: 0
  slug: unified-to-property-crmdeal-contact-ids
- name: property_CrmDeal_metadata
  property_count: 0
  slug: unified-to-property-crmdeal-metadata
- name: property_CrmDeal_pipelines
  property_count: 0
  slug: unified-to-property-crmdeal-pipelines
- name: property_CrmDeal_stages
  property_count: 0
  slug: unified-to-property-crmdeal-stages
- name: property_CrmDeal_tags
  property_count: 0
  slug: unified-to-property-crmdeal-tags
- name: property_CrmEvent_call
  property_count: 3
  slug: unified-to-property-crmevent-call
- name: property_CrmEvent_company_ids
  property_count: 0
  slug: unified-to-property-crmevent-company-ids
- name: property_CrmEvent_contact_ids
  property_count: 0
  slug: unified-to-property-crmevent-contact-ids
- name: property_CrmEvent_deal_ids
  property_count: 0
  slug: unified-to-property-crmevent-deal-ids
- name: property_CrmEvent_email_attachment_file_ids
  property_count: 0
  slug: unified-to-property-crmevent-email-attachment-file-ids
- name: property_CrmEvent_email_cc
  property_count: 0
  slug: unified-to-property-crmevent-email-cc
- name: property_CrmEvent_email
  property_count: 6
  slug: unified-to-property-crmevent-email
- name: property_CrmEvent_email_to
  property_count: 0
  slug: unified-to-property-crmevent-email-to
- name: property_CrmEvent_form_fields
  property_count: 0
  slug: unified-to-property-crmevent-form-fields
- name: property_CrmEvent_form
  property_count: 4
  slug: unified-to-property-crmevent-form
- name: property_CrmEvent_lead_ids
  property_count: 0
  slug: unified-to-property-crmevent-lead-ids
- name: property_CrmEvent_marketing_email_attachment_file_ids
  property_count: 0
  slug: unified-to-property-crmevent-marketing-email-attachment-file-ids
- name: property_CrmEvent_marketing_email_cc
  property_count: 0
  slug: unified-to-property-crmevent-marketing-email-cc
- name: property_CrmEvent_marketing_email
  property_count: 7
  slug: unified-to-property-crmevent-marketing-email
- name: property_CrmEvent_marketing_email_to
  property_count: 0
  slug: unified-to-property-crmevent-marketing-email-to
- name: property_CrmEvent_meeting
  property_count: 4
  slug: unified-to-property-crmevent-meeting
- name: property_CrmEvent_note
  property_count: 2
  slug: unified-to-property-crmevent-note
- name: property_CrmEvent_page_view
  property_count: 3
  slug: unified-to-property-crmevent-page-view
- name: property_CrmEvent_task
  property_count: 5
  slug: unified-to-property-crmevent-task
- name: property_CrmEventFormField_options
  property_count: 0
  slug: unified-to-property-crmeventformfield-options
- name: property_CrmLead_address
  property_count: 8
  slug: unified-to-property-crmlead-address
- name: property_CrmLead_emails
  property_count: 0
  slug: unified-to-property-crmlead-emails
- name: property_CrmLead_link_urls
  property_count: 0
  slug: unified-to-property-crmlead-link-urls
- name: property_CrmLead_metadata
  property_count: 0
  slug: unified-to-property-crmlead-metadata
- name: property_CrmLead_telephones
  property_count: 0
  slug: unified-to-property-crmlead-telephones
- name: property_CrmPipeline_stages
  property_count: 0
  slug: unified-to-property-crmpipeline-stages
- name: property_EnrichCompany_address
  property_count: 8
  slug: unified-to-property-enrichcompany-address
- name: property_EnrichCompany_telephones
  property_count: 0
  slug: unified-to-property-enrichcompany-telephones
- name: property_EnrichPerson_address
  property_count: 8
  slug: unified-to-property-enrichperson-address
- name: property_EnrichPerson_emails
  property_count: 0
  slug: unified-to-property-enrichperson-emails
- name: property_EnrichPerson_telephones
  property_count: 0
  slug: unified-to-property-enrichperson-telephones
- name: property_EnrichPerson_work_histories
  property_count: 0
  slug: unified-to-property-enrichperson-work-histories
- name: property_FormAnswer_file_ids
  property_count: 0
  slug: unified-to-property-formanswer-file-ids
- name: property_FormField_choices
  property_count: 0
  slug: unified-to-property-formfield-choices
- name: property_FormsForm_fields
  property_count: 0
  slug: unified-to-property-formsform-fields
- name: property_FormsSubmission_answers
  property_count: 0
  slug: unified-to-property-formssubmission-answers
- name: property_GenaiEmbedding_content
  property_count: 0
  slug: unified-to-property-genaiembedding-content
- name: property_GenaiPrompt_mcp_deferred_tools
  property_count: 0
  slug: unified-to-property-genaiprompt-mcp-deferred-tools
- name: property_GenaiPrompt_messages
  property_count: 0
  slug: unified-to-property-genaiprompt-messages
- name: property_GenaiPrompt_responses
  property_count: 0
  slug: unified-to-property-genaiprompt-responses
- name: property_HrisCompany_address
  property_count: 8
  slug: unified-to-property-hriscompany-address
- name: property_HrisDevice_admin_user_ids
  property_count: 0
  slug: unified-to-property-hrisdevice-admin-user-ids
- name: property_HrisDevice_user_ids
  property_count: 0
  slug: unified-to-property-hrisdevice-user-ids
- name: property_HrisEmployee_address
  property_count: 8
  slug: unified-to-property-hrisemployee-address
- name: property_HrisEmployee_compensation
  property_count: 0
  slug: unified-to-property-hrisemployee-compensation
- name: property_HrisEmployee_emails
  property_count: 0
  slug: unified-to-property-hrisemployee-emails
- name: property_HrisEmployee_employee_roles
  property_count: 0
  slug: unified-to-property-hrisemployee-employee-roles
- name: property_HrisEmployee_groups
  property_count: 0
  slug: unified-to-property-hrisemployee-groups
- name: property_HrisEmployee_locations
  property_count: 0
  slug: unified-to-property-hrisemployee-locations
- name: property_HrisEmployee_metadata
  property_count: 0
  slug: unified-to-property-hrisemployee-metadata
- name: property_HrisEmployee_relationships
  property_count: 0
  slug: unified-to-property-hrisemployee-relationships
- name: property_HrisEmployee_telephones
  property_count: 0
  slug: unified-to-property-hrisemployee-telephones
- name: property_HrisEmployeerelationship_address
  property_count: 8
  slug: unified-to-property-hrisemployeerelationship-address
- name: property_HrisEmployeerelationship_emails
  property_count: 0
  slug: unified-to-property-hrisemployeerelationship-emails
- name: property_HrisEmployeerelationship_telephones
  property_count: 0
  slug: unified-to-property-hrisemployeerelationship-telephones
- name: property_HrisGroup_manager_ids
  property_count: 0
  slug: unified-to-property-hrisgroup-manager-ids
- name: property_HrisGroup_user_ids
  property_count: 0
  slug: unified-to-property-hrisgroup-user-ids
- name: property_HrisLocation_address
  property_count: 8
  slug: unified-to-property-hrislocation-address
- name: property_HrisLocation_telephones
  property_count: 0
  slug: unified-to-property-hrislocation-telephones
- name: property_HrisPayslip_deduction
  property_count: 15
  slug: unified-to-property-hrispayslip-deduction
- name: property_HrisPayslip_details
  property_count: 0
  slug: unified-to-property-hrispayslip-details
- name: property_HrisTimeshift_compensation
  property_count: 0
  slug: unified-to-property-hristimeshift-compensation
- name: property_Integration_categories
  property_count: 0
  slug: unified-to-property-integration-categories
- name: property_Integration_support
  property_count: 0
  slug: unified-to-property-integration-support
- name: property_Integration_token_instructions
  property_count: 0
  slug: unified-to-property-integration-token-instructions
- name: property_Integration_token_names
  property_count: 0
  slug: unified-to-property-integration-token-names
- name: property_IntegrationSupport_inbound_fields
  property_count: 0
  slug: unified-to-property-integrationsupport-inbound-fields
- name: property_IntegrationSupport_methods
  property_count: 0
  slug: unified-to-property-integrationsupport-methods
- name: property_IntegrationSupport_outbound_fields
  property_count: 0
  slug: unified-to-property-integrationsupport-outbound-fields
- name: property_IntegrationSupport_raw_objects
  property_count: 0
  slug: unified-to-property-integrationsupport-raw-objects
- name: property_IntegrationSupport_slow_fields
  property_count: 0
  slug: unified-to-property-integrationsupport-slow-fields
- name: property_IntegrationSupport_webhook_events_created
  property_count: 0
  slug: unified-to-property-integrationsupport-webhook-events-created
- name: property_IntegrationSupport_webhook_events_deleted
  property_count: 0
  slug: unified-to-property-integrationsupport-webhook-events-deleted
- name: property_IntegrationSupport_webhook_events
  property_count: 3
  slug: unified-to-property-integrationsupport-webhook-events
- name: property_IntegrationSupport_webhook_events_updated
  property_count: 0
  slug: unified-to-property-integrationsupport-webhook-events-updated
- name: property_Issue_type
  property_count: 0
  slug: unified-to-property-issue-type
- name: property_KmsPage_metadata
  property_count: 0
  slug: unified-to-property-kmspage-metadata
- name: PropertyLease
  property_count: 21
  slug: unified-to-property-lease
- name: PropertyListing
  property_count: 36
  slug: unified-to-property-listing
- name: property_LmsClass_instructor_ids
  property_count: 0
  slug: unified-to-property-lmsclass-instructor-ids
- name: property_LmsClass_languages
  property_count: 0
  slug: unified-to-property-lmsclass-languages
- name: property_LmsClass_media
  property_count: 0
  slug: unified-to-property-lmsclass-media
- name: property_LmsClass_student_ids
  property_count: 0
  slug: unified-to-property-lmsclass-student-ids
- name: property_LmsCollection_media
  property_count: 0
  slug: unified-to-property-lmscollection-media
- name: property_LmsContent_categories
  property_count: 0
  slug: unified-to-property-lmscontent-categories
- name: property_LmsContent_collection_ids
  property_count: 0
  slug: unified-to-property-lmscontent-collection-ids
- name: property_LmsContent_course_ids
  property_count: 0
  slug: unified-to-property-lmscontent-course-ids
- name: property_LmsContent_instructor_ids
  property_count: 0
  slug: unified-to-property-lmscontent-instructor-ids
- name: property_LmsContent_languages
  property_count: 0
  slug: unified-to-property-lmscontent-languages
- name: property_LmsContent_localizations
  property_count: 0
  slug: unified-to-property-lmscontent-localizations
- name: property_LmsContent_media
  property_count: 0
  slug: unified-to-property-lmscontent-media
- name: property_LmsContent_skills
  property_count: 0
  slug: unified-to-property-lmscontent-skills
- name: property_LmsCourse_categories
  property_count: 0
  slug: unified-to-property-lmscourse-categories
- name: property_LmsCourse_content_ids
  property_count: 0
  slug: unified-to-property-lmscourse-content-ids
- name: property_LmsCourse_instructor_ids
  property_count: 0
  slug: unified-to-property-lmscourse-instructor-ids
- name: property_LmsCourse_instructors
  property_count: 0
  slug: unified-to-property-lmscourse-instructors
- name: property_LmsCourse_languages
  property_count: 0
  slug: unified-to-property-lmscourse-languages
- name: property_LmsCourse_media
  property_count: 0
  slug: unified-to-property-lmscourse-media
- name: property_LmsCourse_skills
  property_count: 0
  slug: unified-to-property-lmscourse-skills
- name: property_LmsCourse_student_ids
  property_count: 0
  slug: unified-to-property-lmscourse-student-ids
- name: property_LmsCourse_students
  property_count: 0
  slug: unified-to-property-lmscourse-students
- name: property_LmsInstructor_emails
  property_count: 0
  slug: unified-to-property-lmsinstructor-emails
- name: property_LmsInstructor_telephones
  property_count: 0
  slug: unified-to-property-lmsinstructor-telephones
- name: property_LmsMedia_languages
  property_count: 0
  slug: unified-to-property-lmsmedia-languages
- name: property_LmsStudent_address
  property_count: 8
  slug: unified-to-property-lmsstudent-address
- name: property_LmsStudent_emails
  property_count: 0
  slug: unified-to-property-lmsstudent-emails
- name: property_LmsStudent_telephones
  property_count: 0
  slug: unified-to-property-lmsstudent-telephones
- name: property_MarketingCampaign_list_ids
  property_count: 0
  slug: unified-to-property-marketingcampaign-list-ids
- name: property_MarketingList_address
  property_count: 8
  slug: unified-to-property-marketinglist-address
- name: property_MarketingMember_emails
  property_count: 0
  slug: unified-to-property-marketingmember-emails
- name: property_MarketingMember_list_ids
  property_count: 0
  slug: unified-to-property-marketingmember-list-ids
- name: property_MarketingMember_tags
  property_count: 0
  slug: unified-to-property-marketingmember-tags
- name: property_MarketingReport_links
  property_count: 0
  slug: unified-to-property-marketingreport-links
- name: property_MessagingChannel_members
  property_count: 0
  slug: unified-to-property-messagingchannel-members
- name: property_MessagingEvent_button
  property_count: 3
  slug: unified-to-property-messagingevent-button
- name: property_MessagingEvent_channel_members
  property_count: 0
  slug: unified-to-property-messagingevent-channel-members
- name: property_MessagingEvent_channel
  property_count: 12
  slug: unified-to-property-messagingevent-channel
- name: property_MessagingEvent_message_attachments
  property_count: 0
  slug: unified-to-property-messagingevent-message-attachments
- name: property_MessagingEvent_message_author_member
  property_count: 4
  slug: unified-to-property-messagingevent-message-author-member
- name: property_MessagingEvent_message_buttons
  property_count: 0
  slug: unified-to-property-messagingevent-message-buttons
- name: property_MessagingEvent_message_channel_ids
  property_count: 0
  slug: unified-to-property-messagingevent-message-channel-ids
- name: property_MessagingEvent_message_channels
  property_count: 0
  slug: unified-to-property-messagingevent-message-channels
- name: property_MessagingEvent_message_destination_members
  property_count: 0
  slug: unified-to-property-messagingevent-message-destination-members
- name: property_MessagingEvent_message_hidden_members
  property_count: 0
  slug: unified-to-property-messagingevent-message-hidden-members
- name: property_MessagingEvent_message_mentioned_members
  property_count: 0
  slug: unified-to-property-messagingevent-message-mentioned-members
- name: property_MessagingEvent_message_reactions
  property_count: 0
  slug: unified-to-property-messagingevent-message-reactions
- name: property_MessagingEvent_message
  property_count: 25
  slug: unified-to-property-messagingevent-message
- name: property_MessagingEvent_user
  property_count: 2
  slug: unified-to-property-messagingevent-user
- name: property_MessagingMessage_attachments
  property_count: 0
  slug: unified-to-property-messagingmessage-attachments
- name: property_MessagingMessage_author_member
  property_count: 4
  slug: unified-to-property-messagingmessage-author-member
- name: property_MessagingMessage_buttons
  property_count: 0
  slug: unified-to-property-messagingmessage-buttons
- name: property_MessagingMessage_channel_ids
  property_count: 0
  slug: unified-to-property-messagingmessage-channel-ids
- name: property_MessagingMessage_channels
  property_count: 0
  slug: unified-to-property-messagingmessage-channels
- name: property_MessagingMessage_destination_members
  property_count: 0
  slug: unified-to-property-messagingmessage-destination-members
- name: property_MessagingMessage_hidden_members
  property_count: 0
  slug: unified-to-property-messagingmessage-hidden-members
- name: property_MessagingMessage_mentioned_members
  property_count: 0
  slug: unified-to-property-messagingmessage-mentioned-members
- name: property_MessagingMessage_reactions
  property_count: 0
  slug: unified-to-property-messagingmessage-reactions
- name: property_MessagingReaction_member
  property_count: 4
  slug: unified-to-property-messagingreaction-member
- name: property_MetadataMetadata_objects
  property_count: 0
  slug: unified-to-property-metadatametadata-objects
- name: property_MetadataMetadata_options
  property_count: 0
  slug: unified-to-property-metadatametadata-options
- name: property_PaymentLink_lineitems
  property_count: 0
  slug: unified-to-property-paymentlink-lineitems
- name: property_PaymentSubscription_lineitems
  property_count: 0
  slug: unified-to-property-paymentsubscription-lineitems
- name: PropertyProspect
  property_count: 21
  slug: unified-to-property-prospect
- name: property_RepoOrganization_user_ids
  property_count: 0
  slug: unified-to-property-repoorganization-user-ids
- name: property_RepoPullrequest_commit_ids
  property_count: 0
  slug: unified-to-property-repopullrequest-commit-ids
- name: property_RepoPullrequest_labels
  property_count: 0
  slug: unified-to-property-repopullrequest-labels
- name: property_RepoPullrequest_user_ids
  property_count: 0
  slug: unified-to-property-repopullrequest-user-ids
- name: PropertyReservation
  property_count: 33
  slug: unified-to-property-reservation
- name: PropertyResident
  property_count: 21
  slug: unified-to-property-resident
- name: property_ScimGroup_members
  property_count: 0
  slug: unified-to-property-scimgroup-members
- name: property_ScimGroup_meta
  property_count: 5
  slug: unified-to-property-scimgroup-meta
- name: property_ScimGroup_schemas
  property_count: 0
  slug: unified-to-property-scimgroup-schemas
- name: property_ScimUser_addresses
  property_count: 0
  slug: unified-to-property-scimuser-addresses
- name: property_ScimUser_emails
  property_count: 0
  slug: unified-to-property-scimuser-emails
- name: property_ScimUser_entitlements
  property_count: 0
  slug: unified-to-property-scimuser-entitlements
- name: property_ScimUser_groups
  property_count: 0
  slug: unified-to-property-scimuser-groups
- name: property_ScimUser_ims
  property_count: 0
  slug: unified-to-property-scimuser-ims
- name: property_ScimUser_meta
  property_count: 5
  slug: unified-to-property-scimuser-meta
- name: property_ScimUser_name
  property_count: 6
  slug: unified-to-property-scimuser-name
- name: property_ScimUser_phoneNumbers
  property_count: 0
  slug: unified-to-property-scimuser-phonenumbers
- name: property_ScimUser_photos
  property_count: 0
  slug: unified-to-property-scimuser-photos
- name: property_ScimUser_roles
  property_count: 0
  slug: unified-to-property-scimuser-roles
- name: property_ScimUser_schemas
  property_count: 0
  slug: unified-to-property-scimuser-schemas
- name: property_ScimUser_urn_ietf_params_scim_schemas_extension_enterprise_2_0_User
  property_count: 14
  slug: unified-to-property-scimuser-urn-ietf-params-scim-schemas-extension-ent
- name: property_ScimUser_urn_ietf_params_scim_schemas_extension_lattice_attributes_1_0_User
  property_count: 10
  slug: unified-to-property-scimuser-urn-ietf-params-scim-schemas-extension-lat
- name: property_ScimUser_urn_ietf_params_scim_schemas_extension_peakon_2_0_User
  property_count: 4
  slug: unified-to-property-scimuser-urn-ietf-params-scim-schemas-extension-pea
- name: property_ScimUser_x509Certificates
  property_count: 0
  slug: unified-to-property-scimuser-x509certificates
- name: property_ShippingRate_from_address
  property_count: 15
  slug: unified-to-property-shippingrate-from-address
- name: property_ShippingRate_packages
  property_count: 0
  slug: unified-to-property-shippingrate-packages
- name: property_ShippingRate_rates
  property_count: 0
  slug: unified-to-property-shippingrate-rates
- name: property_ShippingRate_to_address
  property_count: 15
  slug: unified-to-property-shippingrate-to-address
- name: property_ShippingRateRate_surcharges
  property_count: 0
  slug: unified-to-property-shippingraterate-surcharges
- name: property_ShippingShipment_customs_items
  property_count: 0
  slug: unified-to-property-shippingshipment-customs-items
- name: property_ShippingShipment_customs_restrictions
  property_count: 0
  slug: unified-to-property-shippingshipment-customs-restrictions
- name: property_ShippingShipment_customs
  property_count: 13
  slug: unified-to-property-shippingshipment-customs
- name: property_ShippingShipment_from_address
  property_count: 15
  slug: unified-to-property-shippingshipment-from-address
- name: property_ShippingShipment_insurance
  property_count: 8
  slug: unified-to-property-shippingshipment-insurance
- name: property_ShippingShipment_packages
  property_count: 0
  slug: unified-to-property-shippingshipment-packages
- name: property_ShippingShipment_return_address
  property_count: 15
  slug: unified-to-property-shippingshipment-return-address
- name: property_ShippingShipment_special_instructions
  property_count: 0
  slug: unified-to-property-shippingshipment-special-instructions
- name: property_ShippingShipment_to_address
  property_count: 15
  slug: unified-to-property-shippingshipment-to-address
- name: property_ShippingTracking_events
  property_count: 0
  slug: unified-to-property-shippingtracking-events
- name: property_ShippingTrackingEvent_location_address
  property_count: 15
  slug: unified-to-property-shippingtrackingevent-location-address
- name: property_StorageFile_permissions
  property_count: 0
  slug: unified-to-property-storagefile-permissions
- name: property_StorageFile_references
  property_count: 0
  slug: unified-to-property-storagefile-references
- name: property_StoragePermission_roles
  property_count: 0
  slug: unified-to-property-storagepermission-roles
- name: property_TaskChange_items
  property_count: 0
  slug: unified-to-property-taskchange-items
- name: property_TaskProject_group_ids
  property_count: 0
  slug: unified-to-property-taskproject-group-ids
- name: property_TaskProject_metadata
  property_count: 0
  slug: unified-to-property-taskproject-metadata
- name: property_TaskProject_user_ids
  property_count: 0
  slug: unified-to-property-taskproject-user-ids
- name: property_TaskTask_assigned_user_ids
  property_count: 0
  slug: unified-to-property-tasktask-assigned-user-ids
- name: property_TaskTask_attachment_ids
  property_count: 0
  slug: unified-to-property-tasktask-attachment-ids
- name: property_TaskTask_follower_user_ids
  property_count: 0
  slug: unified-to-property-tasktask-follower-user-ids
- name: property_TaskTask_group_ids
  property_count: 0
  slug: unified-to-property-tasktask-group-ids
- name: property_TaskTask_metadata
  property_count: 0
  slug: unified-to-property-tasktask-metadata
- name: property_TaskTask_tags
  property_count: 0
  slug: unified-to-property-tasktask-tags
- name: property_TicketingCustomer_emails
  property_count: 0
  slug: unified-to-property-ticketingcustomer-emails
- name: property_TicketingCustomer_tags
  property_count: 0
  slug: unified-to-property-ticketingcustomer-tags
- name: property_TicketingCustomer_telephones
  property_count: 0
  slug: unified-to-property-ticketingcustomer-telephones
- name: property_TicketingTicket_tags
  property_count: 0
  slug: unified-to-property-ticketingticket-tags
- name: property_UcCall_contacts
  property_count: 0
  slug: unified-to-property-uccall-contacts
- name: property_UcCall_telephone
  property_count: 2
  slug: unified-to-property-uccall-telephone
- name: property_UcContact_emails
  property_count: 0
  slug: unified-to-property-uccontact-emails
- name: property_UcContact_telephones
  property_count: 0
  slug: unified-to-property-uccontact-telephones
- name: property_UcRecording_media
  property_count: 0
  slug: unified-to-property-ucrecording-media
- name: property_UcRecordingMedia_transcripts
  property_count: 0
  slug: unified-to-property-ucrecordingmedia-transcripts
- name: property_VerificationPackage_aliases
  property_count: 0
  slug: unified-to-property-verificationpackage-aliases
- name: property_VerificationPackage_average_processing_times
  property_count: 0
  slug: unified-to-property-verificationpackage-average-processing-times
- name: property_VerificationPackage_parameters
  property_count: 0
  slug: unified-to-property-verificationpackage-parameters
- name: property_VerificationPackage_tags
  property_count: 0
  slug: unified-to-property-verificationpackage-tags
- name: property_VerificationPackage_valid_regions
  property_count: 0
  slug: unified-to-property-verificationpackage-valid-regions
- name: property_VerificationParameter_file_types
  property_count: 0
  slug: unified-to-property-verificationparameter-file-types
- name: property_VerificationParameter_options
  property_count: 0
  slug: unified-to-property-verificationparameter-options
- name: property_VerificationParameter_valid_regions
  property_count: 0
  slug: unified-to-property-verificationparameter-valid-regions
- name: property_VerificationParameterInput_inputs
  property_count: 0
  slug: unified-to-property-verificationparameterinput-inputs
- name: property_VerificationRequest_parameters
  property_count: 0
  slug: unified-to-property-verificationrequest-parameters
- name: property_VerificationRequest_profile_addresses
  property_count: 0
  slug: unified-to-property-verificationrequest-profile-addresses
- name: property_VerificationRequest_profile_emails
  property_count: 0
  slug: unified-to-property-verificationrequest-profile-emails
- name: property_VerificationRequest_profile_telephones
  property_count: 0
  slug: unified-to-property-verificationrequest-profile-telephones
- name: property_VerificationRequest_response_details
  property_count: 0
  slug: unified-to-property-verificationrequest-response-details
- name: property_VerificationRequest_response_download_urls
  property_count: 0
  slug: unified-to-property-verificationrequest-response-download-urls
- name: property_VerificationTime_valid_regions
  property_count: 0
  slug: unified-to-property-verificationtime-valid-regions
- name: property_Webhook_filters
  property_count: 0
  slug: unified-to-property-webhook-filters
- name: property_Webhook_runs
  property_count: 0
  slug: unified-to-property-webhook-runs
- name: PropertyWorkorder
  property_count: 21
  slug: unified-to-property-workorder
- name: QmsAction
  property_count: 23
  slug: unified-to-qms-action
- name: QmsActions
  property_count: 0
  slug: unified-to-qms-actions
- name: QmsAudit
  property_count: 23
  slug: unified-to-qms-audit
- name: QmsInspection
  property_count: 28
  slug: unified-to-qms-inspection
- name: QmsInspections
  property_count: 0
  slug: unified-to-qms-inspections
- name: QmsIssue
  property_count: 27
  slug: unified-to-qms-issue
- name: RegionTarget
  property_count: 2
  slug: unified-to-regiontarget
- name: RepoBranch
  property_count: 6
  slug: unified-to-repobranch
- name: RepoBranches
  property_count: 0
  slug: unified-to-repobranches
- name: RepoCommit
  property_count: 8
  slug: unified-to-repocommit
- name: RepoCommits
  property_count: 0
  slug: unified-to-repocommits
- name: RepoOrganization
  property_count: 9
  slug: unified-to-repoorganization
- name: RepoOrganizations
  property_count: 0
  slug: unified-to-repoorganizations
- name: RepoPullrequest
  property_count: 10
  slug: unified-to-repopullrequest
- name: RepoPullrequests
  property_count: 0
  slug: unified-to-repopullrequests
- name: RepoRepositories
  property_count: 0
  slug: unified-to-reporepositories
- name: RepoRepository
  property_count: 10
  slug: unified-to-reporepository
- name: Result
  property_count: 0
  slug: unified-to-result
- name: ScimAddress
  property_count: 7
  slug: unified-to-scimaddress
- name: ScimEmail
  property_count: 4
  slug: unified-to-scimemail
- name: ScimEntitlement
  property_count: 4
  slug: unified-to-scimentitlement
- name: ScimGroup
  property_count: 7
  slug: unified-to-scimgroup
- name: ScimGroupMember
  property_count: 5
  slug: unified-to-scimgroupmember
- name: ScimGroups
  property_count: 0
  slug: unified-to-scimgroups
- name: ScimIms
  property_count: 4
  slug: unified-to-scimims
- name: ScimManager
  property_count: 5
  slug: unified-to-scimmanager
- name: ScimPhoneNumber
  property_count: 4
  slug: unified-to-scimphonenumber
- name: ScimPhoto
  property_count: 4
  slug: unified-to-scimphoto
- name: ScimRole
  property_count: 4
  slug: unified-to-scimrole
- name: ScimUser
  property_count: 28
  slug: unified-to-scimuser
- name: ScimUserGroups
  property_count: 4
  slug: unified-to-scimusergroups
- name: ScimUsers
  property_count: 0
  slug: unified-to-scimusers
- name: ShippingCarrier
  property_count: 9
  slug: unified-to-shippingcarrier
- name: ShippingCarriers
  property_count: 0
  slug: unified-to-shippingcarriers
- name: ShippingCustomsItem
  property_count: 9
  slug: unified-to-shippingcustomsitem
- name: ShippingLabel
  property_count: 14
  slug: unified-to-shippinglabel
- name: ShippingLabels
  property_count: 0
  slug: unified-to-shippinglabels
- name: ShippingPackage
  property_count: 11
  slug: unified-to-shippingpackage
- name: ShippingRate
  property_count: 10
  slug: unified-to-shippingrate
- name: ShippingRateRate
  property_count: 20
  slug: unified-to-shippingraterate
- name: ShippingRateSurcharge
  property_count: 4
  slug: unified-to-shippingratesurcharge
- name: ShippingShipment
  property_count: 36
  slug: unified-to-shippingshipment
- name: ShippingShipments
  property_count: 0
  slug: unified-to-shippingshipments
- name: ShippingTracking
  property_count: 14
  slug: unified-to-shippingtracking
- name: ShippingTrackingEvent
  property_count: 10
  slug: unified-to-shippingtrackingevent
- name: SigningDocument
  property_count: 13
  slug: unified-to-signingdocument
- name: SigningDocuments
  property_count: 0
  slug: unified-to-signingdocuments
- name: SigningSignatories
  property_count: 0
  slug: unified-to-signingsignatories
- name: SigningSignatory
  property_count: 12
  slug: unified-to-signingsignatory
- name: SigningTemplate
  property_count: 8
  slug: unified-to-signingtemplate
- name: SigningTemplates
  property_count: 0
  slug: unified-to-signingtemplates
- name: SocialComment
  property_count: 16
  slug: unified-to-social-comment
- name: SocialComments
  property_count: 0
  slug: unified-to-social-comments
- name: SocialInsight
  property_count: 10
  slug: unified-to-social-insight
- name: SocialPost
  property_count: 23
  slug: unified-to-social-post
- name: SocialProfile
  property_count: 20
  slug: unified-to-social-profile
- name: SocialReview
  property_count: 14
  slug: unified-to-social-review
- name: StorageFile
  property_count: 18
  slug: unified-to-storage-file
- name: StorageFile
  property_count: 18
  slug: unified-to-storagefile
- name: StorageFiles
  property_count: 0
  slug: unified-to-storagefiles
- name: StoragePermission
  property_count: 5
  slug: unified-to-storagepermission
- name: StorageReference
  property_count: 3
  slug: unified-to-storagereference
- name: TaskProject
  property_count: 12
  slug: unified-to-task-project
- name: TaskTask
  property_count: 21
  slug: unified-to-task-task
- name: TaskChange
  property_count: 7
  slug: unified-to-taskchange
- name: TaskChangeItem
  property_count: 3
  slug: unified-to-taskchangeitem
- name: TaskChanges
  property_count: 0
  slug: unified-to-taskchanges
- name: TaskComment
  property_count: 8
  slug: unified-to-taskcomment
- name: TaskComments
  property_count: 0
  slug: unified-to-taskcomments
- name: TaskMetadata
  property_count: 8
  slug: unified-to-taskmetadata
- name: TaskProject
  property_count: 12
  slug: unified-to-taskproject
- name: TaskProjects
  property_count: 0
  slug: unified-to-taskprojects
- name: TaskTask
  property_count: 21
  slug: unified-to-tasktask
- name: TaskTasks
  property_count: 0
  slug: unified-to-tasktasks
- name: TicketingCustomer
  property_count: 8
  slug: unified-to-ticketing-customer
- name: TicketingTicket
  property_count: 17
  slug: unified-to-ticketing-ticket
- name: TicketingCategories
  property_count: 0
  slug: unified-to-ticketingcategories
- name: TicketingCategory
  property_count: 8
  slug: unified-to-ticketingcategory
- name: TicketingCustomer
  property_count: 8
  slug: unified-to-ticketingcustomer
- name: TicketingCustomers
  property_count: 0
  slug: unified-to-ticketingcustomers
- name: TicketingEmail
  property_count: 2
  slug: unified-to-ticketingemail
- name: TicketingNote
  property_count: 8
  slug: unified-to-ticketingnote
- name: TicketingNotes
  property_count: 0
  slug: unified-to-ticketingnotes
- name: TicketingTelephone
  property_count: 2
  slug: unified-to-ticketingtelephone
- name: TicketingTicket
  property_count: 17
  slug: unified-to-ticketingticket
- name: TicketingTickets
  property_count: 0
  slug: unified-to-ticketingtickets
- name: UcCall
  property_count: 14
  slug: unified-to-uccall
- name: UcCalls
  property_count: 0
  slug: unified-to-uccalls
- name: UcComment
  property_count: 7
  slug: unified-to-uccomment
- name: UcComments
  property_count: 0
  slug: unified-to-uccomments
- name: UcContact
  property_count: 11
  slug: unified-to-uccontact
- name: UcContacts
  property_count: 0
  slug: unified-to-uccontacts
- name: UcEmail
  property_count: 2
  slug: unified-to-ucemail
- name: UcRecording
  property_count: 17
  slug: unified-to-ucrecording
- name: UcRecordingMedia
  property_count: 6
  slug: unified-to-ucrecordingmedia
- name: UcRecordings
  property_count: 0
  slug: unified-to-ucrecordings
- name: UcRecordingTranscript
  property_count: 5
  slug: unified-to-ucrecordingtranscript
- name: UcTelephone
  property_count: 2
  slug: unified-to-uctelephone
- name: VerificationAddress
  property_count: 8
  slug: unified-to-verificationaddress
- name: VerificationPackage
  property_count: 19
  slug: unified-to-verificationpackage
- name: VerificationPackages
  property_count: 0
  slug: unified-to-verificationpackages
- name: VerificationParameter
  property_count: 8
  slug: unified-to-verificationparameter
- name: VerificationParameterInput
  property_count: 3
  slug: unified-to-verificationparameterinput
- name: VerificationRequest
  property_count: 25
  slug: unified-to-verificationrequest
- name: VerificationRequests
  property_count: 0
  slug: unified-to-verificationrequests
- name: VerificationResponseDetail
  property_count: 6
  slug: unified-to-verificationresponsedetail
- name: VerificationTime
  property_count: 2
  slug: unified-to-verificationtime
- name: Webhook
  property_count: 24
  slug: unified-to-webhook
- name: Webhooks
  property_count: 0
  slug: unified-to-webhooks
json_structures:
- name: Unified.to Accounting Invoice Structure
  property_count: 0
  slug: unified-to-accounting-invoice-structure
- name: Unified.to Ats Candidate Structure
  property_count: 0
  slug: unified-to-ats-candidate-structure
- name: Unified.to Calendar Event Structure
  property_count: 0
  slug: unified-to-calendar-event-structure
- name: Unified.to Commerce Item Structure
  property_count: 0
  slug: unified-to-commerce-item-structure
- name: Unified.to Crm Contact Structure
  property_count: 0
  slug: unified-to-crm-contact-structure
- name: Unified.to Crm Deal Structure
  property_count: 0
  slug: unified-to-crm-deal-structure
- name: Unified.to Hris Employee Structure
  property_count: 0
  slug: unified-to-hris-employee-structure
- name: Unified.to Messaging Message Structure
  property_count: 0
  slug: unified-to-messaging-message-structure
- name: Unified.to Payment Payment Structure
  property_count: 0
  slug: unified-to-payment-payment-structure
- name: Unified.to Structure
  property_count: 0
  slug: unified-to-structure
- name: Unified.to Task Task Structure
  property_count: 0
  slug: unified-to-task-task-structure
- name: Unified.to Ticketing Ticket Structure
  property_count: 0
  slug: unified-to-ticketing-ticket-structure
jsonld:
- class_count: 0
  name: Unified To Context
  property_count: 25
  slug: unified-to-context
layout: provider
mcp_servers:
- description: ''
  name: Unified.to MCP Server
  slug: unified-to-mcp-server
modified: '2026-05-19'
name: Unified.to
nav: Providers
network: true
overview: 'Unified.to publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Accounting API, Ads API, Assessment API, and 44 more. Tagged areas include Integration, Unified API, CRM, Human Resources, and Messaging.


  The Unified.to catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Unified.to''s developer surface includes changelog, sandbox, authentication, engineering blog, pricing, documentation, getting-started guide, and 78 more developer resources.'
plans:
- name: Unified.to Plans Pricing
  plan_count: 4
  slug: unified-to-plans-pricing
- name: Unified.to Price Estimates
  plan_count: 0
  slug: unified-to-price-estimates
random_paper: 12
rate_limits:
- limit_count: 3
  name: Unified.to Rate Limits
  slug: unified-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unified.to — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: unified-to-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Unified.to API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 12
  slug: unified-to-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Unified.to API Rules
  rule_count: 39
  severity_counts:
    error: 13
    hint: 0
    info: 7
    warn: 19
  slug: unified-to-spectral-rules
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.69
      facet: regulatory
      mean: 18.8
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.27
  coverage:
    artifact_dirs: 50
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 75.5
    developer_ergonomics: 78.5
    discoverability: 69.6
    operational_transparency: 64.3
  previous_composite: 75.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unified-to/unified-to-2026-06-20T200106.png
security:
- kind: authentication
  name: Unified.to Authentication
  slug: unified-to-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unified.to Domain Security
  slug: unified-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unified.to Vulnerability Disclosure
  slug: unified-to-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Unified.to Trust Center
  slug: unified-to-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: unified-to-create-and-retrieve-commerce-item
  slug: unified-to-create-and-retrieve-commerce-item
  url: https://artifacts.apis.io/unified-to/skills/unified-to-create-and-retrieve-commerce-item.md
- name: unified-to-create-and-retrieve-payment
  slug: unified-to-create-and-retrieve-payment
  url: https://artifacts.apis.io/unified-to/skills/unified-to-create-and-retrieve-payment.md
- name: unified-to-create-connection
  slug: unified-to-create-connection
  url: https://artifacts.apis.io/unified-to/skills/unified-to-create-connection.md
- name: unified-to-create-crm-contact
  slug: unified-to-create-crm-contact
  url: https://artifacts.apis.io/unified-to/skills/unified-to-create-crm-contact.md
slug: unified-to
tags:
- Integration
- Unified API
- CRM
- Human Resources
- Messaging
- Calendar
- Accounting
- B2B SaaS
use_cases:
- description: Sync contacts, companies, and deals across 47 CRM platforms with a single API integration.
  name: CRM Integration
- description: Read and write employee, payroll, and organizational data across 223 HRIS and directory integrations.
  name: HR System Integration
- description: Automate ATS workflows — publish jobs, track applications, and schedule interviews across 73 ATS platforms.
  name: Recruiting Automation
- description: Create invoices, sync transactions, and manage chart of accounts across 41 accounting platforms.
  name: Accounting Automation
- description: Provide AI agents with access to customer CRM, HR, accounting, and support data via the MCP server.
  name: AI Agent Integration
website: https://unified.to/
---
