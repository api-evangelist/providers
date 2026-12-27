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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 256
  human_in_the_loop: 13
  name: Sinch Agentic Access
  operation_count: 473
  slug: sinch-agentic-access
  summary_line: 473 operations · 256 acting · 13 human-in-the-loop
api_count: 25
apis:
- baseURL: https://{region}.conversation.api.sinch.com
  baseurl_source: declared
  description: 'One API for messaging across SMS, RCS, WhatsApp, Viber, Messenger, Instagram, Telegram and other channels: send and receive messages, manage apps, contacts and conversations. The recommended starting '
  name: Sinch Conversation API
  phrasing_intents:
  - id: Messages_SendMessage
    intent: Send a message to a contact
    question: How do I send a text to a WhatsApp number through Conversation API?
  - id: Messages_UpdateMessageMetadata
    intent: Update a message's metadata
    question: How do I attach metadata to a message after it's sent?
  - id: Messages_GetMessage
    intent: Get a sent or received message
    question: What did a specific message in my project say?
  - id: Messages_DeleteMessage
    intent: Delete a message from storage
    question: Can I remove a message from Conversation API storage?
  - id: Messages_ListMessages
    intent: List messages in a project
    question: Which messages have been sent or received in my project?
  - id: Messages_ListMessagesByChannelIdentity
    intent: Get the last message to a channel identity
    question: What was the most recent message sent to a WhatsApp number?
  - id: App_ListApps
    intent: List Conversation API apps in a project
    question: Which Conversation API apps exist in my project?
  - id: App_CreateApp
    intent: Create a Conversation API app
    question: How do I create a new app to send messages on WhatsApp?
  phrasing_ops: 42
  slug: sinch-conversation-api
- baseURL: https://{region}.conversationbatch.api.sinch.com
  baseurl_source: declared
  description: Send Conversation API messages and run contact and consent operations in bulk.
  name: Sinch Conversation Batch API
  phrasing_intents:
  - id: Batch_SendBatch
    intent: Send a batch of messages to many recipients
    question: How do I send the same message to a large list of recipients in one request?
  - id: Batch_CancelBatch
    intent: Cancel scheduled messages
    question: Can I cancel a message batch I scheduled for later?
  - id: Batch_GetBatchStatusesByMetadata
    intent: Get the status of message batches by metadata
    question: How do I check the status of several message batches that share a metadata key?
  - id: Batch_GetBatchStatus
    intent: Get the status of one message batch
    question: Has a specific message batch been sent yet?
  - id: Batch_CreateContacts
    intent: Create a batch of contacts
    question: How do I add a large number of contacts to Conversation API at once?
  - id: Batch_DeleteContacts
    intent: Delete a batch of contacts
    question: How do I remove a large number of contacts from Conversation API in one request?
  - id: Batch_InsertConsents
    intent: Insert consent records for many identifications
    question: How do I store consent records for many phone numbers in one request?
  phrasing_ops: 7
  slug: sinch-conversation-batch-api
- baseURL: https://{region}.template.api.sinch.com
  baseurl_source: declared
  description: Create and manage omnichannel message templates for the Conversation API.
  name: Sinch Template Management API v2
  phrasing_intents:
  - id: Templates_v2_ListTemplates
    intent: List message templates in a project
    question: Which message templates are available in my Conversation API project?
  - id: Templates_v2_CreateTemplate
    intent: Create a message template
    question: How do I create a new template for a Conversation API project?
  - id: Templates_v2_ListTranslations
    intent: List translations of a template
    question: What language translations exist for one of my templates?
  - id: Templates_v2_UpdateTemplate
    intent: Update a message template
    question: How do I change the text of an existing template?
  - id: Templates_v2_GetTemplate
    intent: Get a message template
    question: What does a particular template contain, including its translations?
  - id: Templates_v2_DeleteTemplate
    intent: Delete a message template
    question: How do I delete a template I no longer use?
  phrasing_ops: 6
  slug: sinch-template-management-api
- baseURL: https://{region}.sms.api.sinch.com
  baseurl_source: declared
  description: 'The standalone SMS API: batches, delivery reports, inbounds and groups. End of sale for new integrations; new integrations should use the Conversation API, which supports SMS alongside other channels.'
  name: Sinch SMS API (end of sale)
  phrasing_intents:
  - id: RetrieveGroup
    intent: Get a group by ID
    question: How do I look up a group's members by its ID?
  - id: ReplaceGroup
    intent: Replace a group's members and settings
    question: How do I overwrite a group's members and auto-update setting?
  - id: UpdateGroup
    intent: Add, remove or rename a group
    question: How do I add a phone number to an existing group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group I no longer need?
  - id: GetBatchMessage
    intent: Get a batch message
    question: How do I look up a batch message by its ID?
  - id: ReplaceBatch
    intent: Replace a batch's parameters
    question: How do I overwrite all parameters of a batch?
  - id: UpdateBatchMessage
    intent: Update a batch's parameters
    question: How do I change the sender or text of a batch?
  - id: CancelBatchMessage
    intent: Cancel a batch message
    question: How do I cancel a batch that's still being delivered?
  phrasing_ops: 20
  slug: sinch-sms-api
- baseURL: https://api.ci.mblox.com/ep/v2
  baseurl_source: declared
  description: Send MMS messages.
  name: Sinch MMS API
  phrasing_intents:
  - id: MMS
    intent: Send an MMS message
    question: How do I send an MMS picture message to a phone number?
  phrasing_ops: 1
  slug: sinch-mms-api
- baseURL: https://voice.api.sinch.com
  baseurl_source: declared
  description: Place and control voice calls, conferences and call batches (version 2).
  name: Sinch Voice API v2
  phrasing_intents:
  - id: listCalls
    intent: List voice calls made with the project
    question: Which calls did my project make last month?
  - id: createCall
    intent: Make an outbound voice call
    question: How do I dial a single person with Sinch Voice?
  - id: getCallById
    intent: Get a voice call by ID
    question: What happened during a specific call?
  - id: patchCallById
    intent: Control an ongoing call by ID
    question: How do I play a message on a call that's already connected?
  - id: patchCallBySessionAndName
    intent: Control a call by session and call name
    question: How do I interact with a call by its name inside a session?
  - id: getSessionById
    intent: Get a call session's details
    question: What calls are in a particular session?
  - id: createBatch
    intent: Queue a batch of outbound calls
    question: How do I dial many people in one batch?
  - id: stopBatchProcessing
    intent: Stop a batch of calls from starting
    question: How do I stop a batch of calls before any are dialed?
  phrasing_ops: 17
  slug: sinch-voice-v2-api
- baseURL: https://calling.api.sinch.com
  baseurl_source: declared
  description: Place and control voice calls and conferences, and manage callbacks (version 1).
  name: Sinch Voice API v1
  phrasing_intents:
  - id: Callouts
    intent: Place an outbound call to a phone number
    question: How do I place an outbound call from my server?
  - id: Calling_UpdateCall
    intent: Manage an ongoing call
    question: Can I play a sound on a connected call?
  - id: Calling_GetCallResult
    intent: Get a call's status
    question: Has a call I made completed?
  - id: Calling_ManageCallWithCallLeg
    intent: Play or say on one leg of a call
    question: Can I play a file on just one side of a call?
  - id: Calling_GetConferenceInfo
    intent: Get conference details
    question: What participants are in a conference?
  - id: Calling_KickConferenceAll
    intent: Remove everyone from a conference
    question: How do I end a conference by kicking all participants?
  - id: Calling_ManageConferenceParticipant
    intent: Mute, hold or play music to a conference participant
    question: Can I mute a participant in a conference?
  - id: Calling_KickConferenceParticipant
    intent: Remove one participant from a conference
    question: Can I drop a single caller from a conference?
  phrasing_ops: 14
  slug: sinch-voice-api
- baseURL: https://verification.api.sinch.com
  baseurl_source: declared
  description: Verify phone numbers by SMS, flash call, phone call or data verification.
  name: Sinch Verification API
  phrasing_intents:
  - id: StartVerification
    intent: Start a phone number verification
    question: How do I start a phone number verification from my backend?
  - id: ReportVerificationByIdentity
    intent: Report a verification code by phone number
    question: How do I send the SMS code a user received back to Sinch?
  - id: ReportVerificationById
    intent: Report a verification code by ID
    question: Can I submit the code a user typed in to confirm a verification?
  - id: VerificationStatusById
    intent: Get a verification result by ID
    question: Did a verification with a given ID succeed?
  - id: VerificationStatusByIdentity
    intent: Get a verification result by phone number and method
    question: Has the verification for this phone number using a specific method already finished?
  - id: VerificationStatusByReference
    intent: Get a verification result by reference
    question: Can I look up a verification result using a custom reference?
  phrasing_ops: 6
  slug: sinch-verification-api
- baseURL: https://numbers.api.sinch.com
  baseurl_source: declared
  description: Search for, rent, configure and release phone numbers.
  name: Sinch Numbers API
  phrasing_intents:
  - id: NumberService_RentNumber
    intent: Rent a specific number (deprecated)
    question: How do I rent a specific US local number with the deprecated rent endpoint?
  - id: NumberService_RentAnyNumber
    intent: Rent the first available US local number matching criteria
    question: Can I rent whichever US local number comes first without reviewing it, using the deprecated rent-any endpoint?
  - id: NumberService_ListActiveNumbers
    intent: List a project's active numbers
    question: Which phone numbers are active in my project?
  - id: NumberService_UpdateActiveNumber
    intent: Update an active number
    question: Can I rename an active number?
  - id: NumberService_GetActiveNumber
    intent: Retrieve an active number
    question: What are the details of one active number in my project?
  - id: NumberService_ReleaseNumber
    intent: Release an active number
    question: How do I cancel my subscription to a phone number?
  - id: NumberService_ListAvailableNumbers
    intent: Search available numbers
    question: Which phone numbers are available for me to activate?
  - id: NumberService_GetAvailableNumber
    intent: Check a specific number is available
    question: Is a particular phone number available for me to buy?
  phrasing_ops: 22
  slug: sinch-numbers-api
- baseURL: https://porting.api.sinch.com
  baseurl_source: declared
  description: Port phone numbers in to Sinch and track porting orders.
  name: Sinch Porting API
  phrasing_intents:
  - id: createConfiguration
    intent: Create the porting project configuration
    question: How do I set up the default contact and webhook URL for a new porting project?
  - id: getConfiguration
    intent: Get the porting project configuration
    question: What contact and webhook URL are set for my porting project?
  - id: updateConfiguration
    intent: Update the porting project configuration
    question: How do I change the contact and webhook URL on my porting project?
  - id: checkPortingAvailability
    intent: Check if phone numbers can be ported
    question: Can I check whether a number is portable before ordering it ported?
  - id: orderPortIn
    intent: Order a port-in of phone numbers
    question: How do I port numbers from another carrier into Sinch?
  - id: getPortInOrders
    intent: List port-in orders
    question: Which port-in orders have I placed?
  - id: getPortInAvailableActivation
    intent: List activation groups on a port-in order
    question: Which phone number groups on my port-in order are ready to activate?
  - id: activatePortIn
    intent: Activate a port-in order's numbers
    question: How do I activate the numbers on a port-in order that is ready?
  phrasing_ops: 14
  slug: sinch-porting-api
- baseURL: https://imported.numbers.api.sinch.com
  baseurl_source: declared
  description: Import numbers hosted elsewhere and manage hosting orders.
  name: Sinch Imported Numbers and Hosting Orders API
  phrasing_intents:
  - id: ImportNumberService_ListImportedNumbers
    intent: List numbers imported into a project
    question: Which numbers have I already imported into a project?
  - id: ImportNumberService_ImportNumber
    intent: Import a number into a project
    question: How do I import my own number into a project without porting it?
  - id: ImportNumberService_GetImportedNumber
    intent: Get an imported number
    question: What is the status of a number I imported?
  - id: ImportNumberService_DeleteImportedNumber
    intent: Delete an imported number
    question: How do I remove a number I imported from a project?
  - id: ImportNumberService_UpdateImportedNumber
    intent: Update an imported number
    question: Can I rename an imported number?
  - id: HostingOrderService_ListHostingOrders
    intent: List hosting orders
    question: What hosting orders exist for a project?
  - id: HostingOrderService_GetHostingOrder
    intent: Get a hosting order
    question: What is the status of a hosting order?
  - id: GetHostingOrderReport
    intent: Get a hosting order report
    question: Where can I see the report for a hosting order?
  phrasing_ops: 23
  slug: sinch-imported-numbers-hosting-api
- baseURL: https://lookup.api.sinch.com
  baseurl_source: declared
  description: Look up carrier, line type and porting information for a phone number (version 2).
  name: Sinch Number Lookup API v2
  phrasing_intents:
  - id: NumberLookupV2_Lookup
    intent: Look up a phone number
    question: How do I check a phone number's line type before sending a message?
  phrasing_ops: 1
  slug: sinch-number-lookup-v2-api
- baseURL: https://number-lookup.api.sinch.com
  baseurl_source: declared
  description: Look up information about a phone number (version 1).
  name: Sinch Number Lookup API v1
  phrasing_intents:
  - id: NumberLookup_Lookup
    intent: Look up a phone number
    question: What line type and carrier is a phone number?
  phrasing_ops: 1
  slug: sinch-number-lookup-api
- baseURL: https://us10dlc.numbers.api.sinch.com
  baseurl_source: declared
  description: Register US 10DLC brands and campaigns.
  name: Sinch 10DLC Registration API
  phrasing_intents:
  - id: CampaignRegistrationExternalService_CreateTcrCampaign
    intent: Register a 10DLC campaign with The Campaign Registry
    question: How do I submit a new 10DLC campaign to The Campaign Registry for review?
  - id: CampaignRegistrationExternalService_UploadCampaignFile
    intent: Upload supporting documents for a 10DLC campaign
    question: How do I upload the supporting documents for a 10DLC campaign I already submitted?
  - id: CampaignRegistrationExternalService_GetCampaign
    intent: Get a 10DLC campaign's details
    question: What is the status of a 10DLC campaign I submitted?
  - id: CampaignRegistrationExternalService_GetCampaignByTcrCampaignId
    intent: Get a 10DLC campaign by its TCR ID
    question: Can I look up a 10DLC campaign using its TCR campaign ID?
  - id: CampaignRegistrationExternalService_QualifyBrandByUseCase
    intent: Check how a 10DLC campaign will be treated
    question: Will my 10DLC campaign be supported by all carriers before I submit it?
  - id: CampaignRegistrationExternalService_DeleteCampaign
    intent: Deactivate a 10DLC campaign
    question: How do I deactivate a 10DLC campaign I no longer need?
  - id: CampaignRegistrationService_ListCampaignRegistrationRequest
    intent: List 10DLC campaigns in a project
    question: Which 10DLC campaigns have I submitted in this project?
  - id: CampaignRegistrationService_GetCampaignRegistrationFeedback
    intent: Get feedback on a rejected 10DLC campaign
    question: Why was my 10DLC campaign rejected?
  phrasing_ops: 22
  slug: sinch-10dlc-registration-api
- baseURL: https://senderid.registrations.api.sinch.com
  baseurl_source: declared
  description: Register sender IDs by market, with policies, attachments and callbacks.
  name: Sinch Sender ID Registrations API
  phrasing_intents:
  - id: getCallbackConfiguration
    intent: Get a project's callback configuration
    question: What webhook URL and HMAC secret are set for my project's callback?
  - id: updateCallbackConfiguration
    intent: Update a project's callback configuration
    question: How do I change the webhook URL notified about registration status updates for my project?
  - id: listAvailableMarkets
    intent: List markets available for sender ID registration
    question: Which countries currently allow alphanumeric sender ID registration?
  - id: listMarketVersions
    intent: List market versions and policies in a project
    question: What sender ID policies are active in a given market for my project?
  - id: GetPolicy
    intent: Get a sender ID policy
    question: What fields and attachments does a sender ID policy require?
  - id: downloadTemplate
    intent: Download a sender ID policy template
    question: Where do I get the template to fill in for a sender ID policy?
  - id: listRegistrations
    intent: List sender ID registrations
    question: Which sender ID registrations are still in progress?
  - id: createRegistration
    intent: Register sender IDs for a project
    question: How do I submit a sender ID registration for a project?
  phrasing_ops: 13
  slug: sinch-sender-id-registrations-api
- baseURL: https://brand.registrations.api.sinch.com
  baseurl_source: declared
  description: Register and manage brands for messaging compliance.
  name: Sinch Brands API
  phrasing_intents:
  - id: getCallbackConfiguration
    intent: Get a project's callback configuration
    question: What HMAC secret is set on my project's callback configuration?
  - id: updateCallbackConfiguration
    intent: Update a project's callback configuration
    question: How do I rotate the HMAC secret on a project's callback?
  - id: createBrand
    intent: Create a draft brand
    question: How do I start a new brand without submitting it yet?
  - id: listBrands
    intent: List brands in a project
    question: Which brand identities are set up in my Sinch project?
  - id: getBrand
    intent: Get a brand's details
    question: What status is a particular brand in?
  - id: deleteBrand
    intent: Delete a brand
    question: How do I remove a brand I no longer need?
  - id: updateBrand
    intent: Update a brand
    question: Can I change a brand's name or callback URL?
  - id: submitBrand
    intent: Submit a brand for review
    question: How do I send a brand to review?
  phrasing_ops: 10
  slug: sinch-brands-api
- baseURL: https://compliance.api.sinch.com
  baseurl_source: declared
  description: Manage brand records in the Sinch Compliance Center.
  name: Sinch Compliance API - Brands
  phrasing_intents:
  - id: createBrand
    intent: Create a new US brand
    question: How do I create a new brand for 10DLC or RCS verification?
  - id: listBrands
    intent: List US brands in a project
    question: Which US brands exist in my project?
  - id: importBrand
    intent: Import an existing US brand
    question: Can I import a brand already registered with another reseller?
  - id: getBrand
    intent: Get a US brand
    question: What details are stored for a particular brand?
  - id: deleteBrand
    intent: Delete a US brand
    question: How do I delete a brand I no longer need?
  - id: patchBrand
    intent: Update a US brand
    question: Can I change the legal name or website on an existing brand?
  - id: uploadBrandAttachment
    intent: Upload an attachment to a brand
    question: How do I attach supporting documents to a brand?
  - id: downloadBrandAttachment
    intent: Download a brand attachment
    question: Can I download a file attached to a brand?
  phrasing_ops: 21
  slug: sinch-compliance-brands-api
- baseURL: https://usshortcode.registrations.api.sinch.com
  baseurl_source: declared
  description: Register and manage US short code campaigns.
  name: Sinch US ShortCode Campaigns API
  phrasing_intents:
  - id: createCampaign
    intent: Create a US short code campaign draft
    question: How do I draft a new US short code campaign without submitting it?
  - id: listCampaigns
    intent: List US short code campaigns
    question: Which US short code campaigns have I created?
  - id: createAndSubmitCampaign
    intent: Create and submit a US short code campaign
    question: Can I create a US short code campaign and submit it for review in one step?
  - id: updateCampaign
    intent: Update a US short code campaign
    question: How do I edit a US short code campaign draft?
  - id: getCampaign
    intent: Get a US short code campaign
    question: What are the details of a US short code campaign?
  - id: submitCampaign
    intent: Submit a US short code campaign for review
    question: How do I submit a US short code campaign for carrier review?
  - id: cancelCampaign
    intent: Cancel a US short code campaign
    question: Can I cancel a US short code campaign before it is submitted?
  - id: addCampaignNote
    intent: Add a note to a US short code campaign
    question: How do I leave a note on a US short code campaign for my team?
  phrasing_ops: 16
  slug: sinch-us-shortcode-campaigns-api
- baseURL: https://elastic-trunking.api.sinch.com
  baseurl_source: declared
  description: Create and manage elastic SIP trunks, SIP endpoints, access control lists and phone numbers.
  name: Sinch Elastic SIP Trunk API
  phrasing_intents:
  - id: findCalls
    intent: Find SIP trunk calls
    question: How do I list outbound calls from a SIP trunk?
  - id: exportCallRecords
    intent: Export SIP call records as CSV
    question: How do I export SIP call records as CSV for billing?
  - id: getPcap
    intent: Download a PCAP of a SIP trunk call
    question: Can I download a packet capture of a call on my SIP trunk?
  - id: getBlockingRules
    intent: List call blocking rules in a project
    question: Which call blocking rules are set up in my project?
  - id: createBlockingRule
    intent: Block calls from certain countries or prefixes
    question: Can I block all inbound calls from a country?
  - id: updateBlockingRuleById
    intent: Update a call blocking rule
    question: Can I change the country or prefix a blocking rule matches?
  - id: deleteBlockingRuleById
    intent: Delete a call blocking rule
    question: Can I remove a call blocking rule?
  - id: getSipEndpoint
    intent: List SIP endpoints on a trunk
    question: Which SIP endpoints are provisioned on a trunk?
  phrasing_ops: 46
  slug: sinch-elastic-sip-trunking-api
- baseURL: https://fax.api.sinch.com
  baseurl_source: declared
  description: Send and receive faxes, and manage fax services and email-to-fax.
  name: Sinch Fax API
  phrasing_intents:
  - id: sendFax
    intent: Send a fax
    question: How do I send a fax from my Sinch number?
  - id: getFaxes
    intent: List faxes sent or received
    question: Which faxes have I sent or received in a project?
  - id: getFaxInfoPerId
    intent: Get a fax's status and details
    question: Has my fax gone through, and what's its status?
  - id: getFaxFilebyId
    intent: Download a fax's content
    question: Can I download the pages of a fax I sent or received?
  - id: deleteFaxContentById
    intent: Delete a fax's stored content
    question: Can I remove the stored pages of a fax?
  - id: getFaxFileByIdDeprecated
    intent: Download a fax's content
    question: How do I download a fax's scanned pages as a PDF?
  - id: createService
    intent: Create a fax service
    question: How do I create a service to set default fax settings?
  - id: listServices
    intent: List fax services in a project
    question: What fax services exist in my project?
  phrasing_ops: 31
  slug: sinch-fax-api
- baseURL: https://provisioning.api.sinch.com
  baseurl_source: declared
  description: Provision messaging channels such as WhatsApp, RCS, KakaoTalk and Conversation API apps, including senders, templates and webhooks.
  name: Sinch Provisioning API
  phrasing_intents:
  - id: WebhookWebhookController_listWebhooks_v1
    intent: List a project's webhooks
    question: Which webhooks are registered for my project?
  - id: WebhookWebhookController_createWebhook_v1
    intent: Register a webhook for a project
    question: How do I get webhook notifications when resources change?
  - id: WebhookWebhookController_getWebhook_v1
    intent: Get a webhook
    question: What URL and triggers does a specific webhook use?
  - id: WebhookWebhookController_deleteWebhook_v1
    intent: Delete a webhook
    question: How do I stop webhook notifications for a webhook?
  - id: WebhookWebhookController_replaceWebhook_v1
    intent: Replace a webhook
    question: How do I overwrite a webhook's URL and triggers in one call?
  - id: WebhookWebhookController_updateWebhook_v1
    intent: Update a webhook
    question: Can I change just the URL of an existing webhook?
  - id: WhatsappAccountsController_getAccount_v1
    intent: Get a WhatsApp account for a project
    question: What WhatsApp account is my project connected to?
  - id: WhatsappAccountsController_createAccount_v1
    intent: Create a WhatsApp account for a project
    question: How do I create a WhatsApp account for a project?
  phrasing_ops: 94
  slug: sinch-provisioning-api
- baseURL: https://accesskey.api.sinch.com
  baseurl_source: declared
  description: Create and manage project access keys.
  name: Sinch Access Keys Management API
  phrasing_intents:
  - id: AccessKeyService_ListAccessKeys
    intent: List access keys for a project
    question: Which access keys exist for my project?
  - id: AccessKeyService_CreateAccessKey
    intent: Create an access key
    question: How do I generate a new access key for a project?
  - id: AccessKeyService_GetAccessKey
    intent: Get an access key
    question: What are the details of one access key?
  - id: AccessKeyService_DeleteAccessKey
    intent: Delete an access key
    question: Can I delete an access key from a project?
  - id: AccessKeyService_UpdateAccessKey
    intent: Rename an access key
    question: Can I change the display name of an access key?
  phrasing_ops: 5
  slug: sinch-access-keys-api
- baseURL: https://account.api.sinch.com
  baseurl_source: declared
  description: The earlier version of the Access Keys Management API, served from account.api.sinch.com.
  name: Sinch Access Keys Management API (legacy)
  phrasing_intents:
  - id: AccessKeyService_ListAccessKeys
    intent: List access keys for a project
    question: Which access keys exist for my project?
  - id: AccessKeyService_CreateAccessKey
    intent: Create an access key for a project
    question: How do I generate a new access key for my project?
  - id: AccessKeyService_GetAccessKey
    intent: Get one access key
    question: What are the details of a specific access key?
  - id: AccessKeyService_DeleteAccessKey
    intent: Delete an access key
    question: Can I delete an access key from my project?
  - id: AccessKeyService_UpdateAccessKey
    intent: Rename an access key
    question: Can I rename an existing access key?
  phrasing_ops: 5
  slug: sinch-access-keys-legacy-api
- baseURL: https://subproject.api.sinch.com
  baseurl_source: declared
  description: Create and manage subprojects under a Sinch project.
  name: Sinch Subprojects API
  phrasing_intents:
  - id: SubprojectService_CreateSubproject
    intent: Create a subproject under a project
    question: How do I create a subproject to group resources under a parent project?
  - id: SubprojectService_ListSubprojects
    intent: List subprojects under a project
    question: Which subprojects belong to a parent project?
  - id: SubprojectService_GetSubproject
    intent: Get a subproject by ID
    question: What are the details of one subproject?
  - id: SubprojectService_UpdateSubproject
    intent: Update a subproject's name or labels
    question: Can I rename a subproject or change its labels?
  - id: SubprojectService_DeleteSubproject
    intent: Delete a subproject
    question: How do I delete a subproject I no longer need?
  phrasing_ops: 5
  slug: sinch-subprojects-api
- baseURL: https://analytics.api.chatlayer.ai
  baseurl_source: declared
  description: Retrieve analytics for Chatlayer conversational AI bots, including sessions, messages and voice minutes.
  name: Sinch Chatlayer Analytics API
  phrasing_intents:
  - id: Analytics_ListAppIntegrationsLogs
    intent: Stream app integration logs
    question: How do I stream the integration logs for an app over a time range?
  - id: Analytics_GetConversations
    intent: Get conversation counts per channel and language
    question: How many conversations did my bot have in each channel and language?
  - id: Analytics_GetConversationsInsights
    intent: Get conversation statistics
    question: What is the average duration of conversations for my bot?
  - id: Analytics_GetConversationFlow
    intent: Get a conversation's flow
    question: How did a specific conversation flow through the bot?
  - id: Analytics_GetEventAttributeValues
    intent: List values for an event attribute
    question: What values have been recorded for a custom event attribute?
  - id: Analytics_ListEventDefinitions
    intent: List custom event definitions
    question: What custom events have I defined for my bot?
  - id: Analytics_CreateEventDefinition
    intent: Create a custom event definition
    question: How do I define a new custom event for my bot?
  - id: Analytics_ComputeEventsFunnel
    intent: Compute a funnel of custom events
    question: How many users drop off between each step of a custom event funnel?
  phrasing_ops: 31
  slug: sinch-chatlayer-analytics-api
artifact_total: 335
asyncapis:
- description: 'Event-driven webhooks for the Sinch Conversation API. The Conversation API delivers contact messages, delivery receipts, and various notifications through HTTP POST callbacks. Up to 5 webhooks can be '
  name: Sinch Conversation API Webhooks
  slug: sinch-conversation-webhooks-asyncapi
- description: Event-driven webhooks for the Sinch SMS API. The SMS API delivers delivery reports and inbound messages via HTTP POST callbacks to your configured webhook URL. Delivery reports notify you of the deliv
  name: Sinch SMS Webhooks
  slug: sinch-sms-webhooks-asyncapi
- description: Event-driven callbacks for the Sinch Verification API. The Verification API sends HTTP POST callbacks to your application during the verification lifecycle. These include verification request events w
  name: Sinch Verification Callbacks
  slug: sinch-verification-callbacks-asyncapi
- description: Event-driven callbacks for the Sinch Voice API. The Voice API sends HTTP POST callbacks to your application during the lifecycle of a voice call. Your application responds with SVAML (Sinch Voice Appl
  name: Sinch Voice Callbacks
  slug: sinch-voice-callbacks-asyncapi
- description: ''
  name: Sinch Webhooks
  slug: sinch-webhooks
collections:
- collection_type: postman
  name: Sinch Brands Access Control Lists API
  slug: postman-sinch-access-control-lists-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Active Numbers API
  slug: postman-sinch-active-numbers-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Applications API
  slug: postman-sinch-applications-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Apps API
  slug: postman-sinch-apps-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Available Numbers API
  slug: postman-sinch-available-numbers-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Available Regions API
  slug: postman-sinch-available-regions-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Batches API
  slug: postman-sinch-batches-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Brand Metadata API
  slug: postman-sinch-brand-metadata-api
- collection_type: postman
  name: Sinch Access Control Lists Brands API
  slug: postman-sinch-brands-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Callouts API
  slug: postman-sinch-callouts-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Calls API
  slug: postman-sinch-calls-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Capability API
  slug: postman-sinch-capability-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Conferences API
  slug: postman-sinch-conferences-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Contacts API
  slug: postman-sinch-contacts-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Conversations API
  slug: postman-sinch-conversations-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Delivery Reports API
  slug: postman-sinch-delivery-reports-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Events API
  slug: postman-sinch-events-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Fax to Email API
  slug: postman-sinch-fax-to-email-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Faxes API
  slug: postman-sinch-faxes-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Groups API
  slug: postman-sinch-groups-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Inbounds API
  slug: postman-sinch-inbounds-api
- collection_type: postman
  name: Sinch Brands Access Control Lists KakaoTalk Senders API
  slug: postman-sinch-kakaotalk-senders-api
- collection_type: postman
  name: Sinch Brands Access Control Lists LINE Senders API
  slug: postman-sinch-line-senders-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Market Requirements API
  slug: postman-sinch-market-requirements-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Messages API
  slug: postman-sinch-messages-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Phone Numbers API
  slug: postman-sinch-phone-numbers-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Projects API
  slug: postman-sinch-projects-api
- collection_type: postman
  name: Sinch Brands Access Control Lists RCS Senders API
  slug: postman-sinch-rcs-senders-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Registrations API
  slug: postman-sinch-registrations-api
- collection_type: postman
  name: Sinch Brands Access Control Lists SIP Endpoints API
  slug: postman-sinch-sip-endpoints-api
- collection_type: postman
  name: Sinch Brands Access Control Lists SIP Trunks API
  slug: postman-sinch-sip-trunks-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Telegram Senders API
  slug: postman-sinch-telegram-senders-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Transcoding API
  slug: postman-sinch-transcoding-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Verifications API
  slug: postman-sinch-verifications-api
- collection_type: postman
  name: Sinch Brands Access Control Lists Webhooks API
  slug: postman-sinch-webhooks-api
- collection_type: open
  name: Sinch Brands Access Control Lists API
  slug: open-sinch-access-control-lists-api
- collection_type: open
  name: Sinch Brands Access Control Lists Active Numbers API
  slug: open-sinch-active-numbers-api
- collection_type: open
  name: Sinch Brands Access Control Lists Applications API
  slug: open-sinch-applications-api
- collection_type: open
  name: Sinch Brands Access Control Lists Apps API
  slug: open-sinch-apps-api
- collection_type: open
  name: Sinch Brands Access Control Lists Available Numbers API
  slug: open-sinch-available-numbers-api
- collection_type: open
  name: Sinch Brands Access Control Lists Available Regions API
  slug: open-sinch-available-regions-api
- collection_type: open
  name: Sinch Brands Access Control Lists Batches API
  slug: open-sinch-batches-api
- collection_type: open
  name: Sinch Brands Access Control Lists Brand Metadata API
  slug: open-sinch-brand-metadata-api
- collection_type: open
  name: Sinch Access Control Lists Brands API
  slug: open-sinch-brands-api
- collection_type: open
  name: Sinch Brands API
  slug: open-sinch-brands
- collection_type: open
  name: Sinch Brands Access Control Lists Callouts API
  slug: open-sinch-callouts-api
- collection_type: open
  name: Sinch Brands Access Control Lists Calls API
  slug: open-sinch-calls-api
- collection_type: open
  name: Sinch Brands Access Control Lists Capability API
  slug: open-sinch-capability-api
- collection_type: open
  name: Sinch Brands Access Control Lists Conferences API
  slug: open-sinch-conferences-api
- collection_type: open
  name: Sinch Brands Access Control Lists Contacts API
  slug: open-sinch-contacts-api
- collection_type: open
  name: Sinch Conversation API
  slug: open-sinch-conversation
- collection_type: open
  name: Sinch Brands Access Control Lists Conversations API
  slug: open-sinch-conversations-api
- collection_type: open
  name: Sinch Brands Access Control Lists Delivery Reports API
  slug: open-sinch-delivery-reports-api
- collection_type: open
  name: Sinch Elastic SIP Trunking API
  slug: open-sinch-elastic-sip-trunking
- collection_type: open
  name: Sinch Brands Access Control Lists Events API
  slug: open-sinch-events-api
- collection_type: open
  name: Sinch Brands Access Control Lists Fax to Email API
  slug: open-sinch-fax-to-email-api
- collection_type: open
  name: Sinch Fax API
  slug: open-sinch-fax
- collection_type: open
  name: Sinch Brands Access Control Lists Faxes API
  slug: open-sinch-faxes-api
- collection_type: open
  name: Sinch Brands Access Control Lists Groups API
  slug: open-sinch-groups-api
- collection_type: open
  name: Sinch Brands Access Control Lists Inbounds API
  slug: open-sinch-inbounds-api
- collection_type: open
  name: Sinch Brands Access Control Lists KakaoTalk Senders API
  slug: open-sinch-kakaotalk-senders-api
- collection_type: open
  name: Sinch Brands Access Control Lists LINE Senders API
  slug: open-sinch-line-senders-api
- collection_type: open
  name: Sinch Brands Access Control Lists Market Requirements API
  slug: open-sinch-market-requirements-api
- collection_type: open
  name: Sinch Brands Access Control Lists Messages API
  slug: open-sinch-messages-api
- collection_type: open
  name: Sinch Numbers API
  slug: open-sinch-numbers
- collection_type: open
  name: Sinch Brands Access Control Lists Phone Numbers API
  slug: open-sinch-phone-numbers-api
- collection_type: open
  name: Sinch Brands Access Control Lists Projects API
  slug: open-sinch-projects-api
- collection_type: open
  name: Sinch Provisioning API
  slug: open-sinch-provisioning
- collection_type: open
  name: Sinch Brands Access Control Lists RCS Senders API
  slug: open-sinch-rcs-senders-api
- collection_type: open
  name: Sinch Registration API
  slug: open-sinch-registration
- collection_type: open
  name: Sinch Brands Access Control Lists Registrations API
  slug: open-sinch-registrations-api
- collection_type: open
  name: Sinch Brands Access Control Lists SIP Endpoints API
  slug: open-sinch-sip-endpoints-api
- collection_type: open
  name: Sinch Brands Access Control Lists SIP Trunks API
  slug: open-sinch-sip-trunks-api
- collection_type: open
  name: Sinch SMS API
  slug: open-sinch-sms
- collection_type: open
  name: Sinch Brands Access Control Lists Telegram Senders API
  slug: open-sinch-telegram-senders-api
- collection_type: open
  name: Sinch Brands Access Control Lists Transcoding API
  slug: open-sinch-transcoding-api
- collection_type: open
  name: Sinch Verification API
  slug: open-sinch-verification
- collection_type: open
  name: Sinch Brands Access Control Lists Verifications API
  slug: open-sinch-verifications-api
- collection_type: open
  name: Sinch Voice API
  slug: open-sinch-voice
- collection_type: open
  name: Sinch Brands Access Control Lists Webhooks API
  slug: open-sinch-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/sinch/finops/sinch-finops.yml
  title: ''
  type: FinOps
  url: finops/sinch-finops.yml
- group: operate
  href: https://artifacts.apis.io/sinch/rate-limits/sinch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sinch/rules/sinch-rules.yml
  title: ''
  type: Spectral
  url: rules/sinch-rules.yml
- group: design
  href: https://artifacts.apis.io/sinch/rules/sinch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sinch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sinch/rules/sinch-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sinch-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sinch/json-ld/sinch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sinch-context.jsonld
- group: design
  href: https://artifacts.apis.io/sinch/vocabulary/sinch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sinch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sinch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sinch/asyncapi/sinch-sms-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sinch-sms-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sinch/asyncapi/sinch-conversation-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sinch-conversation-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sinch/data-model/sinch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sinch-data-model.yml
- group: build
  href: https://artifacts.apis.io/sinch/cli/sinch-cli.yml
  title: ''
  type: CLI
  url: cli/sinch-cli.yml
- group: operate
  href: https://artifacts.apis.io/sinch/changelog/sinch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sinch-changelog.yml
- group: design
  href: https://artifacts.apis.io/sinch/conventions/sinch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sinch-conventions.yml
- group: design
  href: https://artifacts.apis.io/sinch/conventions/sinch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sinch-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sinch.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.sinch.com/docs/numbers/api-reference/numbers
- group: design
  href: https://artifacts.apis.io/sinch/lifecycle/sinch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sinch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sinch/errors/sinch-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinch-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sinch/errors/sinch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sinch/conformance/sinch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sinch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sinch/llms/sinch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinch-llms.txt
- group: other
  href: https://artifacts.apis.io/sinch/a2a/sinch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sinch-a2a.yml
- group: build
  href: https://artifacts.apis.io/sinch/mcp/sinch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sinch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sinch/mcp/sinch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sinch-mcp.yml
- group: other
  href: https://artifacts.apis.io/sinch/hosts/sinch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sinch-hosts.yml
- group: other
  href: https://artifacts.apis.io/sinch/vendors/sinch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sinch-vendors.yml
- group: build
  href: https://artifacts.apis.io/sinch/packages/sinch-packages.yml
  title: ''
  type: SDKs
  url: packages/sinch-packages.yml
- group: build
  href: https://artifacts.apis.io/sinch/packages/sinch-packages.yml
  title: ''
  type: Packages
  url: packages/sinch-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sinch.com/security/
- group: commercial
  href: https://artifacts.apis.io/sinch/plans/sinch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sinch-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sinch/capabilities/sinch-capability-edges.yml
  title: Sinch Business Capability Map
  type: CapabilityMap
  url: capabilities/sinch-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sinch/overview
- group: agent
  href: https://artifacts.apis.io/sinch/agentic-access/sinch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sinch/security/sinch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sinch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sinch/security/sinch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sinch/authentication/sinch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sinch/scopes/sinch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sinch-scopes.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sinch/skills
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sinch
- group: company
  title: ''
  type: Website
  url: https://www.sinch.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sinch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sinch.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sinch.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.sinch.com/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sinch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sinch.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sinch.com/legal/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.sinch.com/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sinch.com/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.sinch.com/signup
- group: build
  title: ''
  type: Integrations
  url: https://sinch.com/integrations/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.sinch.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://sinch.com/news/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sinch.com/docs/conversation/api-reference/conversation
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sinch.com/docs/conversation/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.sinch.com/docs/conversation/release-notes
- group: other
  title: ''
  type: Subprocessors
  url: https://sinch.com/legal/data-protection-agreement-sub-processors/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sinch/sinch-mcp-server
- group: other
  href: https://artifacts.apis.io/sinch/privacy/sinch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sinch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sinch/compliance/sinch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sinch-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sinch/sinch-plugins
created: '2025-01-01'
description: Sinch is a cloud communications platform. Its Conversation API is the recommended starting point for messaging, covering SMS, RCS, WhatsApp and other channels through one API, alongside APIs for voice, video, fax, verification and number management. The standalone SMS API is end of sale for new integrations.
examples:
- key_count: 4
  name: Sinch Send Conversation Message Example
  slug: sinch-send-conversation-message-example
- key_count: 4
  name: Sinch Send Sms Batch Example
  slug: sinch-send-sms-batch-example
- key_count: 4
  name: Sinch Start Verification Example
  slug: sinch-start-verification-example
finops:
- has_sources: true
  method: derived
  name: Sinch Finops
  primary_unit: ''
  service_category: ''
  slug: sinch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sinch.png
json_schemas:
- name: AccessControlList
  property_count: 8
  slug: sinch-access-control-list
- name: AccessKey
  property_count: 5
  slug: sinch-access-key
- name: AclList
  property_count: 1
  slug: sinch-acl-list
- name: Acl
  property_count: 6
  slug: sinch-acl
- name: ActiveNumberList
  property_count: 3
  slug: sinch-active-number-list
- name: Active Number Response
  property_count: 13
  slug: sinch-active-number-response
- name: ActiveNumber
  property_count: 13
  slug: sinch-active-number
- name: AddPhoneNumberRequest
  property_count: 1
  slug: sinch-add-phone-number-request
- name: AppList
  property_count: 1
  slug: sinch-app-list
- name: App
  property_count: 4
  slug: sinch-app
- name: ApplicationCallbacks
  property_count: 1
  slug: sinch-application-callbacks
- name: Attachment
  property_count: 7
  slug: sinch-attachment
- name: AvailableNumberList
  property_count: 1
  slug: sinch-available-number-list
- name: AvailableNumber
  property_count: 7
  slug: sinch-available-number
- name: AvailableRegionList
  property_count: 1
  slug: sinch-available-region-list
- name: BatchList
  property_count: 4
  slug: sinch-batch-list
- name: Batch
  property_count: 11
  slug: sinch-batch
- name: Batch Summary
  property_count: 9
  slug: sinch-batch-summary
- name: BrandList
  property_count: 3
  slug: sinch-brand-list
- name: BrandMetadata
  property_count: 7
  slug: sinch-brand-metadata
- name: BrandOrder
  property_count: 11
  slug: sinch-brand-order
- name: Brand
  property_count: 9
  slug: sinch-brand
- name: BrandUpdateRequest
  property_count: 3
  slug: sinch-brand-update-request
- name: CallInformation
  property_count: 11
  slug: sinch-call-information
- name: Callout requests
  property_count: 3
  slug: sinch-call-request
- name: Call
  property_count: 15
  slug: sinch-call
- name: CallbackConfigResponse
  property_count: 2
  slug: sinch-callback-config-response
- name: CallbackConfigurationResponse
  property_count: 2
  slug: sinch-callback-configuration-response
- name: CallbackConfigurationUpdateBody
  property_count: 1
  slug: sinch-callback-configuration-update-body
- name: CalloutRequest
  property_count: 4
  slug: sinch-callout-request
- name: CalloutResponse
  property_count: 1
  slug: sinch-callout-response
- name: CampaignAttachment
  property_count: 3
  slug: sinch-campaign-attachment
- name: Campaign
  property_count: 26
  slug: sinch-campaign
- name: CapabilityQueryRequest
  property_count: 2
  slug: sinch-capability-query-request
- name: CapabilityQueryResponse
  property_count: 3
  slug: sinch-capability-query-response
- name: CarrierOrder
  property_count: 8
  slug: sinch-carrier-order
- name: ConferenceInfo
  property_count: 2
  slug: sinch-conference-info
- name: ContactList
  property_count: 2
  slug: sinch-contact-list
- name: Sinch Contact
  property_count: 8
  slug: sinch-contact
- name: ConversationList
  property_count: 2
  slug: sinch-conversation-list
- name: ConversationMessage
  property_count: 9
  slug: sinch-conversation-message
- name: Conversation
  property_count: 7
  slug: sinch-conversation
- name: CoverPage
  property_count: 7
  slug: sinch-cover-page
- name: CreateAccessKeyResponse
  property_count: 2
  slug: sinch-create-access-key-response
- name: CreateAccessKey
  property_count: 1
  slug: sinch-create-access-key
- name: CreateAclRequest
  property_count: 3
  slug: sinch-create-acl-request
- name: CreateAppRequest
  property_count: 2
  slug: sinch-create-app-request
- name: CreateBrandRequest
  property_count: 42
  slug: sinch-create-brand-request
- name: CreateCampaignRequest
  property_count: 21
  slug: sinch-create-campaign-request
- name: CreateContactRequest
  property_count: 6
  slug: sinch-create-contact-request
- name: CreateConversationRequest
  property_count: 5
  slug: sinch-create-conversation-request
- name: CreateGroupRequest
  property_count: 3
  slug: sinch-create-group-request
- name: CreateNumberOrderRequest
  property_count: 5
  slug: sinch-create-number-order-request
- name: CreateRcsSenderRequest
  property_count: 9
  slug: sinch-create-rcs-sender-request
- name: CreateRegistrationRequest
  property_count: 5
  slug: sinch-create-registration-request
- name: CreateSenderRequest
  property_count: 2
  slug: sinch-create-sender-request
- name: CreateServiceRequest
  property_count: 6
  slug: sinch-create-service-request
- name: CreateSipEndpointRequest
  property_count: 3
  slug: sinch-create-sip-endpoint-request
- name: Campaign Request
  property_count: 29
  slug: sinch-create-tcr-campaign-request
- name: CreateTrunkRequest
  property_count: 2
  slug: sinch-create-trunk-request
- name: CreateWebhookRequest
  property_count: 5
  slug: sinch-create-webhook-request
- name: DefaultsConfiguration
  property_count: 4
  slug: sinch-defaults-configuration
- name: DeliveryReportList
  property_count: 4
  slug: sinch-delivery-report-list
- name: DeliveryReport
  property_count: 4
  slug: sinch-delivery-report
- name: DryRunResponse
  property_count: 3
  slug: sinch-dry-run-response
- name: FaxList
  property_count: 4
  slug: sinch-fax-list
- name: Fax
  property_count: 34
  slug: sinch-fax
- name: FaxToEmailList
  property_count: 1
  slug: sinch-fax-to-email-list
- name: FaxToEmailRequest
  property_count: 2
  slug: sinch-fax-to-email-request
- name: FaxToEmail
  property_count: 4
  slug: sinch-fax-to-email
- name: FunnelStepFilter
  property_count: 4
  slug: sinch-funnel-step-filter
- name: FunnelStep
  property_count: 3
  slug: sinch-funnel-step
- name: getCallResponseObj
  property_count: 12
  slug: sinch-get-call-response-obj
- name: getConferenceInfoResponse
  property_count: 1
  slug: sinch-get-conference-info-response
- name: GetConversationFlowResponse
  property_count: 4
  slug: sinch-get-conversation-flow-response
- name: GetFlowStepDetailsResponse
  property_count: 3
  slug: sinch-get-flow-step-details-response
- name: GetIntentsResponse
  property_count: 2
  slug: sinch-get-intents-response
- name: getQueryNumber
  property_count: 1
  slug: sinch-get-query-number
- name: GroupList
  property_count: 4
  slug: sinch-group-list
- name: Group
  property_count: 6
  slug: sinch-group
- name: HostingOrderNumber
  property_count: 10
  slug: sinch-hosting-order-number
- name: HostingOrder
  property_count: 14
  slug: sinch-hosting-order
- name: ImportBrandRequest
  property_count: 4
  slug: sinch-import-brand-request
- name: ImportedNumber
  property_count: 6
  slug: sinch-imported-number
- name: InboundMessageList
  property_count: 4
  slug: sinch-inbound-message-list
- name: InboundMessage
  property_count: 8
  slug: sinch-inbound-message
- name: IpRange
  property_count: 8
  slug: sinch-ip-range
- name: ListAccessKeysResponse
  property_count: 2
  slug: sinch-list-access-keys-response
- name: ListBrandResponse
  property_count: 3
  slug: sinch-list-brand-response
- name: ListCampaignResponse
  property_count: 3
  slug: sinch-list-campaign-response
- name: ListEventDefinitionsResponse
  property_count: 2
  slug: sinch-list-event-definitions-response
- name: List Imported Numbers Response
  property_count: 3
  slug: sinch-list-imported-numbers-response
- name: ListMessagesResponse
  property_count: 2
  slug: sinch-list-messages-response
- name: ListSubprojectsResponse
  property_count: 2
  slug: sinch-list-subprojects-response
- name: manageConferenceParticipantRequest
  property_count: 2
  slug: sinch-manage-conference-participant-request
- name: ManageParticipantRequest
  property_count: 1
  slug: sinch-manage-participant-request
- name: MarketList
  property_count: 1
  slug: sinch-market-list
- name: Market
  property_count: 6
  slug: sinch-market
- name: MessageList
  property_count: 2
  slug: sinch-message-list
- name: Sinch Message
  property_count: 20
  slug: sinch-message
- name: Note
  property_count: 3
  slug: sinch-note
- name: NumberConfiguration
  property_count: 3
  slug: sinch-number-configuration
- name: NumberList
  property_count: 1
  slug: sinch-number-list
- name: NumberLookupRequest
  property_count: 3
  slug: sinch-number-lookup-request
- name: NumberLookupResponse
  property_count: 7
  slug: sinch-number-lookup-response
- name: NumberOrder
  property_count: 11
  slug: sinch-number-order
- name: Number
  property_count: 6
  slug: sinch-number
- name: OrderDocumentBase
  property_count: 3
  slug: sinch-order-document-base
- name: OrderListItem
  property_count: 9
  slug: sinch-order-list-item
- name: Pagination
  property_count: 4
  slug: sinch-pagination
- name: PortInOrderGroup
  property_count: 1
  slug: sinch-port-in-order-group
- name: Project Settings
  property_count: 2
  slug: sinch-project-settings
- name: QualifiedNumber
  property_count: 9
  slug: sinch-qualified-number
- name: RcsSenderList
  property_count: 1
  slug: sinch-rcs-sender-list
- name: RcsSender
  property_count: 13
  slug: sinch-rcs-sender
- name: RecipientDeliveryReport
  property_count: 6
  slug: sinch-recipient-delivery-report
- name: RegistrationList
  property_count: 3
  slug: sinch-registration-list
- name: Registration
  property_count: 3
  slug: sinch-registration
- name: RentAnyNumberRequest
  property_count: 7
  slug: sinch-rent-any-number-request
- name: RentNumberRequest
  property_count: 3
  slug: sinch-rent-number-request
- name: ReportVerificationRequest
  property_count: 3
  slug: sinch-report-verification-request
- name: ReportVerificationResponse
  property_count: 4
  slug: sinch-report-verification-response
- name: SendBatchRequest
  property_count: 10
  slug: sinch-send-batch-request
- name: SendEventRequest
  property_count: 7
  slug: sinch-send-event-request
- name: SendEventResponse
  property_count: 2
  slug: sinch-send-event-response
- name: SendFaxMultipartRequest
  property_count: 4
  slug: sinch-send-fax-multipart-request
- name: SendFaxRequest
  property_count: 7
  slug: sinch-send-fax-request
- name: SendMessageRequest
  property_count: 8
  slug: sinch-send-message-request
- name: SendMessageResponse
  property_count: 2
  slug: sinch-send-message-response
- name: SenderList
  property_count: 1
  slug: sinch-sender-list
- name: Sender
  property_count: 5
  slug: sinch-sender
- name: ServiceList
  property_count: 1
  slug: sinch-service-list
- name: ServiceNumberList
  property_count: 1
  slug: sinch-service-number-list
- name: ServicePhoneNumber
  property_count: 7
  slug: sinch-service-phone-number
- name: Service Response
  property_count: 8
  slug: sinch-service-response
- name: Service
  property_count: 18
  slug: sinch-service
- name: Session Resource
  property_count: 8
  slug: sinch-session
- name: SipEndpointList
  property_count: 1
  slug: sinch-sip-endpoint-list
- name: SipEndpoint
  property_count: 8
  slug: sinch-sip-endpoint
- name: SipTrunk
  property_count: 12
  slug: sinch-sip-trunk
- name: StartVerificationRequest
  property_count: 5
  slug: sinch-start-verification-request
- name: StartVerificationResponse
  property_count: 6
  slug: sinch-start-verification-response
- name: Subproject
  property_count: 7
  slug: sinch-subproject
- name: SVAMLControl
  property_count: 2
  slug: sinch-svamlcontrol
- name: TemplateByNameResponse
  property_count: 1
  slug: sinch-template-by-name-response
- name: TextEnableNumbersRequest
  property_count: 13
  slug: sinch-text-enable-numbers-request
- name: TranscodeMessageRequest
  property_count: 5
  slug: sinch-transcode-message-request
- name: TranscodeMessageResponse
  property_count: 1
  slug: sinch-transcode-message-response
- name: TranscodeRequest
  property_count: 3
  slug: sinch-transcode-request
- name: TranscodeResponse
  property_count: 1
  slug: sinch-transcode-response
- name: TrunkList
  property_count: 2
  slug: sinch-trunk-list
- name: TrunkPhoneNumberList
  property_count: 1
  slug: sinch-trunk-phone-number-list
- name: Trunk
  property_count: 9
  slug: sinch-trunk
- name: unassignNumbers
  property_count: 3
  slug: sinch-unassign-numbers
- name: UpdateAccessKey
  property_count: 1
  slug: sinch-update-access-key
- name: UpdateAclRequest
  property_count: 3
  slug: sinch-update-acl-request
- name: UpdateActiveNumberRequest
  property_count: 4
  slug: sinch-update-active-number-request
- name: UpdateAppRequest
  property_count: 2
  slug: sinch-update-app-request
- name: UpdateBatchRequest
  property_count: 5
  slug: sinch-update-batch-request
- name: UpdateBrandRequest
  property_count: 13
  slug: sinch-update-brand-request
- name: UpdateContactRequest
  property_count: 6
  slug: sinch-update-contact-request
- name: UpdateConversationRequest
  property_count: 3
  slug: sinch-update-conversation-request
- name: UpdateGroupRequest
  property_count: 5
  slug: sinch-update-group-request
- name: updateNumbers
  property_count: 3
  slug: sinch-update-numbers
- name: UpdateRcsSenderRequest
  property_count: 4
  slug: sinch-update-rcs-sender-request
- name: UpdateRegistrationRequest
  property_count: 2
  slug: sinch-update-registration-request
- name: UpdateServiceRequest
  property_count: 3
  slug: sinch-update-service-request
- name: UpdateSipEndpointRequest
  property_count: 3
  slug: sinch-update-sip-endpoint-request
- name: UpdateTemplateRequest
  property_count: 1
  slug: sinch-update-template-request
- name: UpdateTrunkRequest
  property_count: 1
  slug: sinch-update-trunk-request
- name: UpdateWebhookRequest
  property_count: 4
  slug: sinch-update-webhook-request
- name: v2ListTemplatesResponse
  property_count: 1
  slug: sinch-v2-list-templates-response
- name: v2ListTranslationsResponse
  property_count: 1
  slug: sinch-v2-list-translations-response
- name: v2Template
  property_count: 7
  slug: sinch-v2-template
- name: Validate Emergency Address Response
  property_count: 7
  slug: sinch-validate-address-response
- name: validateSvamlResponse
  property_count: 2
  slug: sinch-validate-svaml-response
- name: VerificationReportRequest
  property_count: 0
  slug: sinch-verification-report-request
- name: Sinch Verification
  property_count: 12
  slug: sinch-verification
- name: VerificationStatus
  property_count: 7
  slug: sinch-verification-status
- name: VoiceConfiguration
  property_count: 0
  slug: sinch-voice-configuration
- name: WebhookList
  property_count: 1
  slug: sinch-webhook-list
- name: Webhook
  property_count: 7
  slug: sinch-webhook
- name: WebhookUpdateWebhookInputDto
  property_count: 3
  slug: sinch-webhook-update-webhook-input-dto
- name: WebhookWebhookInputDto
  property_count: 3
  slug: sinch-webhook-webhook-input-dto
- name: WhatsappAccountDto
  property_count: 16
  slug: sinch-whatsapp-account-dto
- name: WhatsappPartialTemplateDto
  property_count: 11
  slug: sinch-whatsapp-partial-template-dto
- name: WhatsappSenderDto
  property_count: 23
  slug: sinch-whatsapp-sender-dto
- name: WhatsappTemplateDto
  property_count: 11
  slug: sinch-whatsapp-template-dto
json_structures:
- name: Sinch Contact Structure
  property_count: 0
  slug: sinch-contact-structure
- name: Sinch Message Structure
  property_count: 0
  slug: sinch-message-structure
jsonld:
- class_count: 0
  name: Sinch Context
  property_count: 12
  slug: sinch-context
layout: provider
mcp_servers:
- description: 'Sinch ships two MCP surfaces. (1) A REMOTE documentation server at https://developers.sinch.com/mcp, announced by the developer portal agent card and reachable anonymously: it exposes two meta-tools ('
  name: Sinch MCP servers
  slug: sinch-mcp-servers
modified: '2026-10-08'
name: Sinch
nav: Providers
network: true
overview: 'Sinch publishes 25 API contracts indexed on the [APIs.io](https://apis.io/) network, including Conversation API, Conversation Batch API, Template Management API v2, and 22 more. Tagged areas include Communications, Messaging, SMS, Voice, and Verification.


  The Sinch catalog on APIs.io includes 5 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Sinch''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, support, and 55 more developer resources.'
plans:
- name: Sinch Plans Pricing
  plan_count: 0
  slug: sinch-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Sinch Rate Limits
  slug: sinch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Sinch — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: sinch-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Sinch — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: sinch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Sinch API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: sinch-rules
scopes:
- name: Sinch Scopes
  scope_count: 3
  slug: sinch-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 20.4
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.43
  coverage:
    artifact_dirs: 48
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 80.2
    discoverability: 81.7
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sinch/sinch-2026-06-20T193947.png
security:
- kind: authentication
  name: Sinch Authentication
  slug: sinch-authentication
  summary_line: apiKey/http/oauth2 · 8 schemes
- kind: domain-security
  name: Sinch Domain Security
  slug: sinch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sinch Trust Center
  slug: sinch-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 19
skills:
- name: sinch-10dlc
  slug: sinch-10dlc
- name: sinch-authentication
  slug: sinch-authentication
- name: sinch-conversation-api
  slug: sinch-conversation-api
- name: sinch-elastic-sip-trunking
  slug: sinch-elastic-sip-trunking
- name: sinch-fax-api
  slug: sinch-fax-api
- name: sinch-imported-numbers-hosting-orders
  slug: sinch-imported-numbers-hosting-orders
- name: sinch-in-app-calling
  slug: sinch-in-app-calling
- name: sinch-mailgun-inspect
  slug: sinch-mailgun-inspect
- name: sinch-mailgun-optimize
  slug: sinch-mailgun-optimize
- name: sinch-mailgun-validate
  slug: sinch-mailgun-validate
- name: sinch-mailgun
  slug: sinch-mailgun
- name: sinch-number-lookup-api
  slug: sinch-number-lookup-api
- name: sinch-number-order-api
  slug: sinch-number-order-api
- name: sinch-numbers-api
  slug: sinch-numbers-api
- name: sinch-porting-api
  slug: sinch-porting-api
- name: sinch-provisioning-api
  slug: sinch-provisioning-api
- name: sinch-sdks
  slug: sinch-sdks
- name: sinch-verification-api
  slug: sinch-verification-api
- name: sinch-voice-api
  slug: sinch-voice-api
slug: sinch
tags:
- Communications
- Messaging
- SMS
- Voice
- Verification
- CPaaS
- Telecommunications
- WhatsApp
website: https://www.sinch.com/
---
