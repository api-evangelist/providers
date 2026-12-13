---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 181
  human_in_the_loop: 14
  name: Microsoft Azure Communication Services Agentic Access
  operation_count: 279
  slug: microsoft-azure-communication-services-agentic-access
  summary_line: 279 operations · 181 acting · 14 human-in-the-loop
api_count: 22
apis:
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: 'Identity API: create communication identities and issue or revoke access tokens. 9 operations, data-plane version 2026-09-23, served from the customer''s Communication Services resource endpoint.'
  name: Azure Communication Services Identity API
  phrasing_intents:
  - id: IdentityOperations_Create
    intent: Create a communication identity with a token
    question: Can I create a communication service identity that gets an access token?
  - id: IdentityOperations_Delete
    intent: Delete a Communication Services identity
    question: How do I permanently delete a user identity and revoke all its tokens?
  - id: IdentityOperations_IssueAccessToken
    intent: Issue a new access token for an identity
    question: How do I issue a fresh access token for an existing identity?
  - id: IdentityOperations_RevokeAccessTokens
    intent: Revoke all tokens for an identity
    question: How do I revoke every access token issued to an identity?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-identity-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: 'Advanced Messages API: send WhatsApp notification messages, list templates and download media. 3 operations, data-plane version 2024-08-30, served from the customer''s Communication Services resource e'
  name: Azure Communication Services Advanced Messaging API
  phrasing_intents:
  - id: ChatThread_SendChatMessage
    intent: Send a message to a chat thread
    question: How do I send a message to a chat thread?
  - id: ChatThread_ListChatMessages
    intent: List messages in a chat thread
    question: What messages have been sent in a chat thread?
  - id: ChatThread_GetChatMessage
    intent: Get a chat message
    question: How do I read one message from a chat thread?
  - id: ChatThread_UpdateChatMessage
    intent: Edit a chat message
    question: How do I edit a message I already sent in a chat thread?
  - id: ChatThread_DeleteChatMessage
    intent: Delete a chat message
    question: How do I delete a message from a chat thread?
  phrasing_ops: 5
  slug: microsoft-azure-communication-services-messages-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: 'Rooms API: create and manage rooms and their participants for scheduled interactions. 7 operations, data-plane version 2025-03-13, served from the customer''s Communication Services resource endpoint.'
  name: Azure Communication Services Rooms API
  phrasing_intents:
  - id: Rooms_Create
    intent: Create a room
    question: How do I create a room for a meeting?
  - id: Rooms_List
    intent: List all rooms
    question: Which rooms have I created in Communication Services?
  - id: Rooms_Get
    intent: Get a room
    question: What are the details of one room?
  - id: Rooms_Update
    intent: Update a room
    question: Can I change a room's start or end time?
  - id: Rooms_Delete
    intent: Delete a room
    question: How do I delete a room?
  phrasing_ops: 5
  slug: microsoft-azure-communication-services-rooms-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: 'SMS API: send SMS messages and manage opt-outs. 5 operations, data-plane version 2026-01-23, served from the customer''s Communication Services resource endpoint.'
  name: Azure Communication Services SMS API
  phrasing_intents:
  - id: Sms_Send
    intent: Send an SMS message
    question: How do I send a text message from my Communication Services number?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-sms-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Browse for available countries, cities and area codes API from Microsoft Azure Communication Services — 4 operation(s) for browse for available countries, cities and area codes.
  name: Microsoft Azure Communication Services Browse for available countries, cities and area codes API
  phrasing_intents:
  - id: PhoneNumbers_ListAreaCodes
    intent: List area codes with available numbers
    question: Which area codes in the US have toll-free numbers available?
  - id: PhoneNumbers_ListAvailableCountries
    intent: List countries that support phone numbers
    question: Which countries can I buy phone numbers in?
  - id: PhoneNumbers_ListAvailableLocalities
    intent: List cities with available phone numbers
    question: Which cities in Canada have local phone numbers available?
  - id: PhoneNumbers_ListOfferings
    intent: List phone number offerings and rates
    question: What are the rates for toll-free numbers in the US?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-browse-for-available-countries-cities-and-area-codes-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Browse, reserve and purchase available phone numbers API from Microsoft Azure Communication Services — 4 operation(s) for browse, reserve and purchase available phone numbers.
  name: Microsoft Azure Communication Services Browse, reserve and purchase available phone numbers API
  phrasing_intents:
  - id: PhoneNumbers_BrowseAvailableNumbers
    intent: Browse available phone numbers to buy
    question: Which phone numbers are available to buy in a country?
  - id: PhoneNumbers_ListReservations
    intent: List phone number reservations
    question: Which phone number reservations do I have?
  - id: PhoneNumbers_CreateOrUpdateReservation
    intent: Add or remove numbers from a reservation
    question: Can I add a new number to an existing reservation?
  - id: PhoneNumbers_GetReservation
    intent: Get a phone number reservation
    question: What numbers are in a particular reservation?
  - id: PhoneNumbers_DeleteReservation
    intent: Delete a phone number reservation
    question: How do I release the numbers in a reservation?
  - id: PhoneNumbers_PurchaseReservation
    intent: Purchase the numbers in a reservation
    question: How do I buy the numbers in a reservation?
  phrasing_ops: 6
  slug: microsoft-azure-communication-services-browse-reserve-and-purchase-available-phone-numbers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CommunicationServices API from Microsoft Azure Communication Services — 7 operation(s) for communicationservices.
  name: Microsoft Azure Communication Services Communication Services API
  phrasing_intents:
  - id: CommunicationServices_CheckNameAvailability
    intent: Check if a Communication Services name is available
    question: Is a Communication Services resource name already taken?
  - id: CommunicationServices_ListBySubscription
    intent: List Communication Services resources in a subscription
    question: Which Communication Services resources exist in my subscription?
  - id: CommunicationServices_ListByResourceGroup
    intent: List Communication Services resources in a resource group
    question: What Communication Services resources live in one resource group?
  - id: CommunicationServices_Get
    intent: Get a Communication Services resource
    question: What are the properties of my Communication Services resource?
  - id: CommunicationServices_CreateOrUpdate
    intent: Create or replace a Communication Services resource
    question: How do I create a Communication Services resource?
  - id: CommunicationServices_Update
    intent: Update a Communication Services resource
    question: Can I change the tags or identity of an existing Communication Services resource?
  - id: CommunicationServices_Delete
    intent: Delete a Communication Services resource
    question: How do I delete a Communication Services resource?
  - id: CommunicationServices_LinkNotificationHub
    intent: Link a Notification Hub to a Communication Services resource
    question: How do I connect an Azure Notification Hub to my Communication Services resource?
  phrasing_ops: 10
  slug: microsoft-azure-communication-services-communicationservices-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The DeliveryReports API from Microsoft Azure Communication Services — 1 operation(s) for deliveryreports.
  name: Microsoft Azure Communication Services Delivery Reports API
  phrasing_intents:
  - id: DeliveryReports_Get
    intent: Get the delivery report for an SMS
    question: Did my text message get delivered to the recipient?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-deliveryreports-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Domains API from Microsoft Azure Communication Services — 4 operation(s) for domains.
  name: Microsoft Azure Communication Services Domains API
  phrasing_intents:
  - id: Domains_ListByEmailServiceResource
    intent: List verified domains on an email service
    question: Which verified domains are attached to my Communication Services email service?
  - id: Domains_Get
    intent: Get a verified domain
    question: What are the details of one verified domain on my email service?
  - id: Domains_CreateOrUpdate
    intent: Add or replace a verified domain
    question: How do I add a new verified domain to my email service?
  - id: Domains_Update
    intent: Update an existing verified domain
    question: Can I change the properties of a verified domain I already added?
  - id: Domains_Delete
    intent: Delete a verified domain
    question: How do I remove a verified domain from my email service?
  - id: Domains_CancelVerification
    intent: Cancel a domain verification
    question: How do I give up on verifying a domain's DNS record?
  - id: Domains_InitiateVerification
    intent: Start verifying a domain's DNS record
    question: How do I get Communication Services to verify my domain's DNS record?
  phrasing_ops: 7
  slug: microsoft-azure-communication-services-domains-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The EmailGetSendResult API from Microsoft Azure Communication Services — 1 operation(s) for emailgetsendresult.
  name: Microsoft Azure Communication Services Email Get Send Result API
  phrasing_intents:
  - id: Email_GetSendResult
    intent: Check the status of an email send
    question: Has the email I sent finished being delivered?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-emailgetsendresult-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The EmailSend API from Microsoft Azure Communication Services — 1 operation(s) for emailsend.
  name: Microsoft Azure Communication Services Email Send API
  phrasing_intents:
  - id: Email_Send
    intent: Send an email to recipients
    question: How do I send an email to a list of recipients through Communication Services?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-emailsend-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EmailServices API from Microsoft Azure Communication Services — 4 operation(s) for emailservices.
  name: Microsoft Azure Communication Services Email Services API
  phrasing_intents:
  - id: EmailServices_ListBySubscription
    intent: List email services in a subscription
    question: Which email services are provisioned across my subscription?
  - id: EmailServices_ListVerifiedExchangeOnlineDomains
    intent: List verified Exchange Online domains
    question: Which of my domains are fully verified in Exchange Online?
  - id: EmailServices_ListByResourceGroup
    intent: List email services in a resource group
    question: What email services live in one resource group?
  - id: EmailServices_Get
    intent: Get an email service
    question: What are the properties of a specific email service?
  - id: EmailServices_CreateOrUpdate
    intent: Create or update an email service
    question: How do I create an email service for sending mail?
  - id: EmailServices_Update
    intent: Update an email service's tags
    question: Can I change the tags on an existing email service?
  - id: EmailServices_Delete
    intent: Delete an email service
    question: How do I delete an email service I no longer use?
  phrasing_ops: 7
  slug: microsoft-azure-communication-services-emailservices-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Find and purchase available phone numbers API from Microsoft Azure Communication Services — 3 operation(s) for find and purchase available phone numbers.
  name: Microsoft Azure Communication Services Find and purchase available phone numbers API
  phrasing_intents:
  - id: PhoneNumbers_SearchAvailablePhoneNumbers
    intent: Search available phone numbers to buy
    question: Which phone numbers are available to buy in the US?
  - id: PhoneNumbers_GetSearchResult
    intent: Get a phone number search result
    question: What numbers did my phone number search return?
  - id: PhoneNumbers_PurchasePhoneNumbers
    intent: Purchase phone numbers
    question: How do I buy the phone numbers from a search?
  phrasing_ops: 3
  slug: microsoft-azure-communication-services-find-and-purchase-available-phone-numbers-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Long running operations API from Microsoft Azure Communication Services — 1 operation(s) for long running operations.
  name: Microsoft Azure Communication Services Long running operations API
  phrasing_intents:
  - id: PhoneNumbers_GetOperation
    intent: Check a phone number operation
    question: Has my phone number purchase operation finished?
  - id: PhoneNumbers_CancelOperation
    intent: Cancel a phone number operation
    question: Can I cancel a phone number purchase operation that is still running?
  phrasing_ops: 2
  slug: microsoft-azure-communication-services-long-running-operations-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Manage purchased phone numbers API from Microsoft Azure Communication Services — 3 operation(s) for manage purchased phone numbers.
  name: Microsoft Azure Communication Services Manage purchased phone numbers API
  phrasing_intents:
  - id: PhoneNumbers_UpdateCapabilities
    intent: Update a phone number's calling and SMS capabilities
    question: How do I turn off SMS on a purchased phone number?
  - id: PhoneNumbers_GetByNumber
    intent: Get a purchased phone number's details
    question: What capabilities does a specific purchased phone number have?
  - id: PhoneNumbers_ReleasePhoneNumber
    intent: Release a purchased phone number
    question: How do I give back a phone number I no longer need?
  - id: PhoneNumbers_ListPhoneNumbers
    intent: List all purchased phone numbers
    question: Which phone numbers have I purchased?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-manage-purchased-phone-numbers-api
- baseURL: https://contoso.communication.azure.com
  baseurl_source: declared
  description: The MidConnections API from Microsoft Azure Communication Services — 23 operation(s) for midconnections.
  name: Microsoft Azure Communication Services Mid Connections API
  phrasing_intents:
  - id: CallConnection_GetCall
    intent: Get an ongoing call's details
    question: What are the current details of an ongoing call?
  - id: CallConnection_HangupCall
    intent: Hang up the call automation service from a call
    question: How do I make the call automation service leave an ongoing call without terminating it?
  - id: CallConnection_TerminateCall
    intent: Terminate a call
    question: How do I end a call completely using its call connection ID?
  - id: CallConnection_TransferToParticipant
    intent: Transfer a call to a participant
    question: How do I transfer an ongoing call to a specific participant?
  - id: CallMedia_Play
    intent: Play audio to participants in a call
    question: How do I play a recorded message to everyone on a call?
  - id: CallMedia_StartTranscription
    intent: Start transcription in a call
    question: How do I start live transcription for an ongoing call?
  - id: CallMedia_StopTranscription
    intent: Stop transcription in a call
    question: How do I stop transcription on an ongoing call?
  - id: CallMedia_UpdateTranscription
    intent: Change a call's transcription language
    question: How do I change the transcription language of a call that is already transcribing?
  phrasing_ops: 24
  slug: microsoft-azure-communication-services-midconnections-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Notifications API from Microsoft Azure Communication Services — 1 operation(s) for notifications.
  name: Microsoft Azure Communication Services Notifications API
  phrasing_intents:
  - id: NotificationMessagesOperations_Send
    intent: Send a business-to-user notification
    question: How do I send a notification message from my business to a user?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-notifications-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Obtain operator information for requested numbers API from Microsoft Azure Communication Services — 1 operation(s) for obtain operator information for requested numbers.
  name: Microsoft Azure Communication Services Obtain operator information for requested numbers API
  phrasing_intents:
  - id: PhoneNumbers_OperatorInformationSearch
    intent: Look up operator information for phone numbers
    question: Which mobile operator owns a given phone number?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-obtain-operator-information-for-requested-numbers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Microsoft Azure Communication Services — 1 operation(s) for operations.
  name: Microsoft Azure Communication Services Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Communication Services provider operations
    question: Which REST operations does the Communication Services resource provider support?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-operations-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The OptOutsAdd API from Microsoft Azure Communication Services — 1 operation(s) for optoutsadd.
  name: Microsoft Azure Communication Services Opt Outs Add API
  phrasing_intents:
  - id: OptOuts_Add
    intent: Add phone numbers to the SMS opt-out list
    question: How do I stop SMS messages going to certain phone numbers?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-optoutsadd-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The OptOutsCheck API from Microsoft Azure Communication Services — 1 operation(s) for optoutscheck.
  name: Microsoft Azure Communication Services Opt Outs Check API
  phrasing_intents:
  - id: OptOuts_Check
    intent: Check whether a number has opted out of SMS
    question: Has a recipient opted out of receiving SMS from my sender number?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-optoutscheck-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The OptOutsRemove API from Microsoft Azure Communication Services — 1 operation(s) for optoutsremove.
  name: Microsoft Azure Communication Services Opt Outs Remove API
  phrasing_intents:
  - id: OptOuts_Remove
    intent: Remove phone numbers from the opt-outs list
    question: How do I stop blocking SMS opt-outs for certain numbers?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-optoutsremove-api
- baseURL: https://contoso.communication.azure.com
  baseurl_source: declared
  description: The PreConnections API from Microsoft Azure Communication Services — 5 operation(s) for preconnections.
  name: Microsoft Azure Communication Services Pre Connections API
  phrasing_intents:
  - id: CreateCall
    intent: Place an outbound call
    question: How do I dial out to a phone number from my app?
  - id: AnswerCall
    intent: Answer an incoming call
    question: How do I answer an incoming call from Event Grid?
  - id: RedirectCall
    intent: Redirect an incoming call
    question: How do I forward an incoming call to another number?
  - id: RejectCall
    intent: Reject an incoming call
    question: How do I hang up on an incoming call?
  - id: Connect
    intent: Connect to a call locator
    question: How do I join a call using a call locator?
  phrasing_ops: 5
  slug: microsoft-azure-communication-services-preconnections-api
- baseURL: https://contoso.communication.azure.com
  baseurl_source: declared
  description: The Recording API from Microsoft Azure Communication Services — 4 operation(s) for recording.
  name: Microsoft Azure Communication Services Recording API
  phrasing_intents:
  - id: CallRecording_StartRecording
    intent: Start recording a call
    question: How do I start recording a call from a call automation bot?
  - id: CallRecording_GetRecordingProperties
    intent: Get a call recording's properties
    question: What format and channel type was a call recording saved in?
  - id: CallRecording_StopRecording
    intent: Stop recording a call
    question: How do I stop recording a call that's already in progress?
  - id: CallRecording_PauseRecording
    intent: Pause a call recording
    question: Can I pause an ongoing call recording without stopping it?
  - id: CallRecording_ResumeRecording
    intent: Resume a call recording
    question: How do I resume a paused call recording?
  phrasing_ops: 5
  slug: microsoft-azure-communication-services-recording-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Routing API from Microsoft Azure Communication Services — 21 operation(s) for routing.
  name: Microsoft Azure Communication Services Routing API
  phrasing_intents:
  - id: JobRouterAdministrationOperations_ListClassificationPolicies
    intent: List classification policies
    question: Which classification policies are defined for routing jobs?
  - id: JobRouterAdministrationOperations_GetClassificationPolicy
    intent: Get a classification policy
    question: What does a specific classification policy contain?
  - id: JobRouterAdministrationOperations_UpsertClassificationPolicy
    intent: Create or update a classification policy
    question: How do I create a classification policy that routes jobs to a fallback queue?
  - id: JobRouterAdministrationOperations_DeleteClassificationPolicy
    intent: Delete a classification policy
    question: Can I delete a classification policy?
  - id: JobRouterAdministrationOperations_ListDistributionPolicies
    intent: List distribution policies
    question: Which distribution policies exist for routing offers?
  - id: JobRouterAdministrationOperations_GetDistributionPolicy
    intent: Get a distribution policy
    question: What mode and offer expiry does a distribution policy use?
  - id: JobRouterAdministrationOperations_UpsertDistributionPolicy
    intent: Create or update a distribution policy
    question: How do I set how long offers from a distribution policy stay open?
  - id: JobRouterAdministrationOperations_DeleteDistributionPolicy
    intent: Delete a distribution policy
    question: Can I delete a distribution policy?
  phrasing_ops: 33
  slug: microsoft-azure-communication-services-routing-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SenderUsernames API from Microsoft Azure Communication Services — 2 operation(s) for senderusernames.
  name: Microsoft Azure Communication Services Sender Usernames API
  phrasing_intents:
  - id: SenderUsernames_ListByDomains
    intent: List sender usernames for an email domain
    question: Which sender usernames are allowed on my email domain?
  - id: SenderUsernames_Get
    intent: Get a sender username on an email domain
    question: Is a particular sender username already set up on my domain?
  - id: SenderUsernames_CreateOrUpdate
    intent: Add or update a sender username on a domain
    question: How do I add a new sender username to my email domain?
  - id: SenderUsernames_Delete
    intent: Delete a sender username from a domain
    question: Can I remove a sender username from my email domain?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-senderusernames-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SmtpUsernames API from Microsoft Azure Communication Services — 2 operation(s) for smtpusernames.
  name: Microsoft Azure Communication Services Smtp Usernames API
  phrasing_intents:
  - id: SmtpUsernames_List
    intent: List SMTP usernames on a Communication Services resource
    question: Which SMTP usernames are configured on my Communication Services resource?
  - id: SmtpUsernames_Get
    intent: Get an SMTP username on a Communication Services resource
    question: What are the details of one SMTP username on my Communication Services resource?
  - id: SmtpUsernames_CreateOrUpdate
    intent: Create or update an SMTP username
    question: How do I add a custom sender username for Email Service SMTP?
  - id: SmtpUsernames_Delete
    intent: Delete an SMTP username
    question: Can I remove a sender username I no longer need for Email Service?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-smtpusernames-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Stream API from Microsoft Azure Communication Services — 1 operation(s) for stream.
  name: Microsoft Azure Communication Services Stream API
  phrasing_intents:
  - id: StreamOperations_GetMedia
    intent: Download the media payload of a message stream
    question: How do I download the media from a user-to-business message stream?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-stream-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The SuppressionLists API from Microsoft Azure Communication Services — 4 operation(s) for suppressionlists.
  name: Microsoft Azure Communication Services Suppression Lists API
  phrasing_intents:
  - id: SuppressionLists_ListByDomain
    intent: List suppression lists on a domain
    question: Which suppression lists exist for a domain in my email service?
  - id: SuppressionLists_Get
    intent: Get a suppression list
    question: What properties does a specific suppression list have?
  - id: SuppressionLists_CreateOrUpdate
    intent: Create or update a suppression list
    question: How do I create a new suppression list for a domain?
  - id: SuppressionLists_Delete
    intent: Delete a suppression list
    question: Can I delete a suppression list from a domain?
  - id: SuppressionListAddresses_List
    intent: List addresses in a suppression list
    question: Which email addresses are on a suppression list?
  - id: SuppressionListAddresses_Get
    intent: Get one blocked address from an email suppression list
    question: How do I check whether a specific email address is on a suppression list for my domain?
  - id: SuppressionListAddresses_CreateOrUpdate
    intent: Add or update an address in a suppression list
    question: How do I add an email address to a suppression list?
  - id: SuppressionListAddresses_Delete
    intent: Remove an address from a suppression list
    question: Can I take one email address off a suppression list?
  phrasing_ops: 8
  slug: microsoft-azure-communication-services-suppressionlists-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The TeamsExtension API from Microsoft Azure Communication Services — 2 operation(s) for teamsextension.
  name: Microsoft Azure Communication Services Teams Extension API
  phrasing_intents:
  - id: TeamsExtensionOperations_ExchangeToken
    intent: Exchange a Teams Phone token for an ACS user token
    question: How do I turn a Teams Phone access token into an ACS user access token?
  - id: TeamsExtensionOperations_GetAssignment
    intent: Look up a Teams Phone access assignment
    question: Which Teams Phone access assignment is held by a given object id?
  - id: TeamsExtensionOperations_UpsertAssignment
    intent: Create or replace a Teams Phone access assignment
    question: How do I assign Teams Phone access to a user or group?
  - id: TeamsExtensionOperations_DeleteAssignment
    intent: Remove a Teams Phone access assignment
    question: How do I revoke Teams Phone access from a user or group?
  phrasing_ops: 4
  slug: microsoft-azure-communication-services-teamsextension-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The TeamsUser API from Microsoft Azure Communication Services — 1 operation(s) for teamsuser.
  name: Microsoft Azure Communication Services Teams User API
  phrasing_intents:
  - id: TeamsUserOperations_ExchangeTeamsUserAccessToken
    intent: Exchange a Teams user token for a Communication token
    question: Can I convert an Entra ID access token for a Teams user into a Communication Identity access token?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-teamsuser-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Template API from Microsoft Azure Communication Services — 1 operation(s) for template.
  name: Microsoft Azure Communication Services Template API
  phrasing_intents:
  - id: TemplateOperations_ListTemplates
    intent: List message templates for a channel
    question: What message templates are available on a Communication Services messaging channel?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-template-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Threads API from Microsoft Azure Communication Services — 3 operation(s) for threads.
  name: Microsoft Azure Communication Services Threads API
  phrasing_intents:
  - id: ChatThread_ListChatReadReceipts
    intent: List read receipts for a chat thread
    question: Who has read which messages in a chat thread?
  - id: ChatThread_SendChatReadReceipt
    intent: Mark a chat message as read
    question: How do I send a read receipt for a message in a chat thread?
  - id: Chat_CreateChatThread
    intent: Create a chat thread
    question: How do I start a new chat thread with a topic?
  - id: Chat_ListChatThreads
    intent: List a user's chat threads
    question: Which chat threads does a user belong to?
  - id: ChatThread_UpdateChatThreadProperties
    intent: Update a chat thread's properties
    question: Can I change the topic or metadata of an existing chat thread?
  - id: ChatThread_GetChatThreadProperties
    intent: Get a chat thread's properties
    question: What topic and metadata does a chat thread have?
  - id: Chat_DeleteChatThread
    intent: Delete a chat thread
    question: How do I delete a chat thread?
  phrasing_ops: 7
  slug: microsoft-azure-communication-services-threads-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The TypingNotifications API from Microsoft Azure Communication Services — 1 operation(s) for typingnotifications.
  name: Microsoft Azure Communication Services Typing Notifications API
  phrasing_intents:
  - id: ChatThread_SendTypingNotification
    intent: Send a typing notification to a chat thread
    question: How do I show a user is typing in a chat thread?
  phrasing_ops: 1
  slug: microsoft-azure-communication-services-typingnotifications-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Participants API from Microsoft Azure Communication Services — 4 operation(s) for participants.
  name: Microsoft Azure Communication Services Participants API
  phrasing_intents:
  - id: ChatThread_ListChatParticipants
    intent: List the participants of a chat thread
    question: Who is in a particular chat thread?
  - id: ChatThread_RemoveChatParticipant
    intent: Remove a participant from a chat thread
    question: How do I take someone out of a chat thread?
  - id: ChatThread_AddChatParticipants
    intent: Add participants to a chat thread
    question: How do I add several people to a chat thread at once?
  - id: Participants_List
    intent: List participants in a chat room
    question: Who is in a Communication Services chat room?
  - id: Participants_Update
    intent: Update participants in a room
    question: How do I update the participants in a room?
  phrasing_ops: 5
  slug: microsoft-azure-communication-services-participants-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The SIP Configuration API from Microsoft Azure Communication Services — 1 operation(s) for sip configuration.
  name: Microsoft Azure Communication Services SIP Configuration API
  phrasing_intents:
  - id: SipRouting_Get
    intent: Get the SIP routing configuration
    question: What SIP trunks and routes are configured for my resource?
  - id: SipRouting_Update
    intent: Update the SIP routing configuration
    question: How do I change which SIP trunks my calls route through?
  phrasing_ops: 2
  slug: microsoft-azure-communication-services-sip-configuration-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Callautomation API from Microsoft Azure Communication Services, for azure communication services callautomation.
  name: Microsoft Azure Communication Services Azure Communication Services Callautomation API
  slug: microsoft-azure-communication-services-callautomation-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Chat API from Microsoft Azure Communication Services, for azure communication services chat.
  name: Microsoft Azure Communication Services Azure Communication Services Chat API
  slug: microsoft-azure-communication-services-chat-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Email API from Microsoft Azure Communication Services, for azure communication services email.
  name: Microsoft Azure Communication Services Azure Communication Services Email API
  slug: microsoft-azure-communication-services-email-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Jobrouter API from Microsoft Azure Communication Services, for azure communication services jobrouter.
  name: Microsoft Azure Communication Services Azure Communication Services Jobrouter API
  slug: microsoft-azure-communication-services-jobrouter-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Phonenumbers API from Microsoft Azure Communication Services, for azure communication services phonenumbers.
  name: Microsoft Azure Communication Services Azure Communication Services Phonenumbers API
  slug: microsoft-azure-communication-services-phonenumbers-api
- baseURL: https://{resource}.communication.azure.com/
  baseurl_source: declared
  description: The Azure Communication Services Siprouting API from Microsoft Azure Communication Services, for azure communication services siprouting.
  name: Microsoft Azure Communication Services Azure Communication Services Siprouting API
  slug: microsoft-azure-communication-services-siprouting-api
artifact_total: 144
asyncapis:
- description: ''
  name: Microsoft Azure Communication Services Webhooks
  slug: microsoft-azure-communication-services-webhooks
collections:
- collection_type: open
  name: Azure Communication Services REST Email API
  slug: open-microsoft-azure-communication-services-email-api
- collection_type: open
  name: Azure Communication Services REST Email Identity API
  slug: open-microsoft-azure-communication-services-identity-api
- collection_type: open
  name: Azure Communication Services REST Email SMS API
  slug: open-microsoft-azure-communication-services-sms-api
- collection_type: open
  name: Azure Communication Services REST API
  slug: open-microsoft-azure-communication-services
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-communication-services/capabilities/microsoft-azure-communication-services-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-communication-services-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/rules/microsoft-azure-communication-services-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-communication-services-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/json-ld/microsoft-azure-communication-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-communication-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/vocabulary/microsoft-azure-communication-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-communication-services-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-communication-services/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/asyncapi/microsoft-azure-communication-services-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/microsoft-azure-communication-services-webhooks.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/data-model/microsoft-azure-communication-services-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-communication-services-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/components/microsoft-azure-communication-services-components.yml
  title: ''
  type: Components
  url: components/microsoft-azure-communication-services-components.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-communication-services/cli/microsoft-azure-communication-services-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-communication-services-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-communication-services/changelog/microsoft-azure-communication-services-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-communication-services-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/conventions/microsoft-azure-communication-services-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-communication-services-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/conventions/microsoft-azure-communication-services-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-communication-services-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/lifecycle/microsoft-azure-communication-services-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-communication-services-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/errors/microsoft-azure-communication-services-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-communication-services-error-codes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/errors/microsoft-azure-communication-services-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-communication-services-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-communication-services/conformance/microsoft-azure-communication-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-communication-services-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-communication-services/llms/microsoft-azure-communication-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-communication-services-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-communication-services/mcp/microsoft-azure-communication-services-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-communication-services-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-communication-services/mcp/microsoft-azure-communication-services-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-communication-services-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/well-known/microsoft-azure-communication-services-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-communication-services-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-communication-services/well-known/microsoft-azure-communication-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-communication-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-communication-services/hosts/microsoft-azure-communication-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-communication-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-communication-services/vendors/microsoft-azure-communication-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-communication-services-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-communication-services/packages/microsoft-azure-communication-services-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-communication-services-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-communication-services/packages/microsoft-azure-communication-services-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-communication-services-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/scopes/microsoft-azure-communication-services-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-communication-services-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/communication-services
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/security/microsoft-azure-communication-services-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-communication-services-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/security/microsoft-azure-communication-services-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-communication-services-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-communication-services/plans/microsoft-azure-communication-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-communication-services-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-communication-services/rate-limits/microsoft-azure-communication-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-communication-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-communication-services/finops/microsoft-azure-communication-services-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-communication-services-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-communication-services/agentic-access/microsoft-azure-communication-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-communication-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/security/microsoft-azure-communication-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-communication-services-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-communication-services/authentication/microsoft-azure-communication-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-communication-services-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/communication-services/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/communication-services/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/communication/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/communication-services/quickstarts/create-communication-resource
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/communication-services/whats-new
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Azure/azure-rest-api-specs/tree/main/specification/communication/data-plane
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-communication-services/terms/microsoft-azure-communication-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-communication-services-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-communication-services/deprecation/microsoft-azure-communication-services-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-communication-services-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-communication-services/eligibility/microsoft-azure-communication-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-communication-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-communication-services/ai-preferences/microsoft-azure-communication-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-communication-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-communication-services/data-license/microsoft-azure-communication-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-communication-services-data-license.yml
created: '2026-03-13'
description: Azure Communication Services is Microsoft Azure's cloud communications platform-as-a-service, exposing data-plane REST APIs for SMS, email, chat, voice and video calling (Call Automation), Rooms, Job Router, phone number management, SIP direct routing, WhatsApp Advanced Messaging and identity/token issuance, authenticated by HMAC-SHA256 access keys or Microsoft Entra ID, with SDKs for .NET, Java, JavaScript, Python, iOS and Android.
finops:
- has_sources: true
  method: derived
  name: Microsoft Azure Communication Services Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-communication-services-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-communication-services.png
json_schemas:
- name: AddChatParticipantsRequest
  property_count: 1
  slug: microsoft-azure-communication-services-add-chat-participants-request
- name: AddChatParticipantsResult
  property_count: 1
  slug: microsoft-azure-communication-services-add-chat-participants-result
- name: AddParticipantRequest
  property_count: 7
  slug: microsoft-azure-communication-services-add-participant-request
- name: CallConnectionProperties
  property_count: 13
  slug: microsoft-azure-communication-services-call-connection-properties
- name: ChatMessageReadReceiptsCollection
  property_count: 2
  slug: microsoft-azure-communication-services-chat-message-read-receipts-collection
- name: ChatMessage
  property_count: 11
  slug: microsoft-azure-communication-services-chat-message
- name: ChatParticipantsCollection
  property_count: 2
  slug: microsoft-azure-communication-services-chat-participants-collection
- name: ChatThreadProperties
  property_count: 7
  slug: microsoft-azure-communication-services-chat-thread-properties
- name: CheckNameAvailabilityResponse
  property_count: 3
  slug: microsoft-azure-communication-services-check-name-availability-response
- name: ClassificationPolicy
  property_count: 7
  slug: microsoft-azure-communication-services-classification-policy
- name: CommunicationIdentityAccessTokenRequest
  property_count: 2
  slug: microsoft-azure-communication-services-communication-identity-access-token-request
- name: CommunicationIdentityAccessTokenResult
  property_count: 2
  slug: microsoft-azure-communication-services-communication-identity-access-token-result
- name: CommunicationIdentityAccessToken
  property_count: 2
  slug: microsoft-azure-communication-services-communication-identity-access-token
- name: CommunicationIdentityCreateRequest
  property_count: 2
  slug: microsoft-azure-communication-services-communication-identity-create-request
- name: CommunicationServiceKeys
  property_count: 4
  slug: microsoft-azure-communication-services-communication-service-keys
- name: CommunicationServiceResourceList
  property_count: 2
  slug: microsoft-azure-communication-services-communication-service-resource-list
- name: CommunicationServiceResource
  property_count: 4
  slug: microsoft-azure-communication-services-communication-service-resource
- name: CommunicationServiceResourceUpdate
  property_count: 3
  slug: microsoft-azure-communication-services-communication-service-resource-update
- name: CreateCallRequest
  property_count: 10
  slug: microsoft-azure-communication-services-create-call-request
- name: CreateChatThreadRequest
  property_count: 4
  slug: microsoft-azure-communication-services-create-chat-thread-request
- name: CreateRoomRequest
  property_count: 4
  slug: microsoft-azure-communication-services-create-room-request
- name: DeliveryReport
  property_count: 9
  slug: microsoft-azure-communication-services-delivery-report
- name: DomainResourceList
  property_count: 2
  slug: microsoft-azure-communication-services-domain-resource-list
- name: DomainResource
  property_count: 3
  slug: microsoft-azure-communication-services-domain-resource
- name: EmailMessage
  property_count: 7
  slug: microsoft-azure-communication-services-email-message
- name: EmailSendResult
  property_count: 3
  slug: microsoft-azure-communication-services-email-send-result
- name: EmailServiceResourceList
  property_count: 2
  slug: microsoft-azure-communication-services-email-service-resource-list
- name: EmailServiceResource
  property_count: 3
  slug: microsoft-azure-communication-services-email-service-resource
- name: EmailServiceResourceUpdate
  property_count: 1
  slug: microsoft-azure-communication-services-email-service-resource-update
- name: LinkNotificationHubParameters
  property_count: 2
  slug: microsoft-azure-communication-services-link-notification-hub-parameters
- name: OfferingsResponse
  property_count: 2
  slug: microsoft-azure-communication-services-offerings-response
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-communication-services-operation-list-result
- name: OperatorInformationRequest
  property_count: 2
  slug: microsoft-azure-communication-services-operator-information-request
- name: OperatorInformationResult
  property_count: 1
  slug: microsoft-azure-communication-services-operator-information-result
- name: OptOutRequest
  property_count: 2
  slug: microsoft-azure-communication-services-opt-out-request
- name: OptOutResponse
  property_count: 1
  slug: microsoft-azure-communication-services-opt-out-response
- name: PagedMessageTemplateItem
  property_count: 2
  slug: microsoft-azure-communication-services-paged-message-template-item
- name: ParticipantsCollection
  property_count: 2
  slug: microsoft-azure-communication-services-participants-collection
- name: PhoneNumberAreaCodes
  property_count: 2
  slug: microsoft-azure-communication-services-phone-number-area-codes
- name: PhoneNumberCountries
  property_count: 2
  slug: microsoft-azure-communication-services-phone-number-countries
- name: PhoneNumberLocalities
  property_count: 2
  slug: microsoft-azure-communication-services-phone-number-localities
- name: PhoneNumberOperation
  property_count: 7
  slug: microsoft-azure-communication-services-phone-number-operation
- name: PhoneNumberSearchRequest
  property_count: 5
  slug: microsoft-azure-communication-services-phone-number-search-request
- name: PhoneNumberSearchResult
  property_count: 10
  slug: microsoft-azure-communication-services-phone-number-search-result
- name: PhoneNumbersBrowseRequest
  property_count: 4
  slug: microsoft-azure-communication-services-phone-numbers-browse-request
- name: PhoneNumbersReservation
  property_count: 4
  slug: microsoft-azure-communication-services-phone-numbers-reservation
- name: PlayRequest
  property_count: 6
  slug: microsoft-azure-communication-services-play-request
- name: PurchasedPhoneNumber
  property_count: 8
  slug: microsoft-azure-communication-services-purchased-phone-number
- name: RecognizeRequest
  property_count: 7
  slug: microsoft-azure-communication-services-recognize-request
- name: RoomModel
  property_count: 5
  slug: microsoft-azure-communication-services-room-model
- name: RoomsCollection
  property_count: 2
  slug: microsoft-azure-communication-services-rooms-collection
- name: RouterJobCreateOrUpdate
  property_count: 11
  slug: microsoft-azure-communication-services-router-job-create-or-update
- name: RouterJob
  property_count: 18
  slug: microsoft-azure-communication-services-router-job
- name: RouterQueue
  property_count: 6
  slug: microsoft-azure-communication-services-router-queue
- name: RouterWorkerCreateOrUpdate
  property_count: 6
  slug: microsoft-azure-communication-services-router-worker-create-or-update
- name: RouterWorker
  property_count: 12
  slug: microsoft-azure-communication-services-router-worker
- name: SendChatMessageRequest
  property_count: 4
  slug: microsoft-azure-communication-services-send-chat-message-request
- name: SendMessageRequest
  property_count: 4
  slug: microsoft-azure-communication-services-send-message-request
- name: SendMessageResult
  property_count: 1
  slug: microsoft-azure-communication-services-send-message-result
- name: SendTypingNotificationRequest
  property_count: 1
  slug: microsoft-azure-communication-services-send-typing-notification-request
- name: SenderUsernameResourceCollection
  property_count: 2
  slug: microsoft-azure-communication-services-sender-username-resource-collection
- name: SenderUsernameResource
  property_count: 1
  slug: microsoft-azure-communication-services-sender-username-resource
- name: SipConfiguration
  property_count: 2
  slug: microsoft-azure-communication-services-sip-configuration
- name: SipConfigurationUpdate
  property_count: 2
  slug: microsoft-azure-communication-services-sip-configuration-update
- name: SmsSendResponse
  property_count: 1
  slug: microsoft-azure-communication-services-sms-send-response
- name: SmtpUsernameResourceCollection
  property_count: 2
  slug: microsoft-azure-communication-services-smtp-username-resource-collection
- name: SmtpUsernameResource
  property_count: 1
  slug: microsoft-azure-communication-services-smtp-username-resource
- name: StartCallRecordingRequest
  property_count: 10
  slug: microsoft-azure-communication-services-start-call-recording-request
- name: SuppressionListAddressResourceCollection
  property_count: 2
  slug: microsoft-azure-communication-services-suppression-list-address-resource-collection
- name: SuppressionListAddressResource
  property_count: 1
  slug: microsoft-azure-communication-services-suppression-list-address-resource
- name: SuppressionListResourceCollection
  property_count: 2
  slug: microsoft-azure-communication-services-suppression-list-resource-collection
- name: SuppressionListResource
  property_count: 1
  slug: microsoft-azure-communication-services-suppression-list-resource
- name: TeamsExtensionAssignmentCreateOrUpdateRequest
  property_count: 2
  slug: microsoft-azure-communication-services-teams-extension-assignment-create-or-update-request
- name: TeamsExtensionAssignmentResponse
  property_count: 4
  slug: microsoft-azure-communication-services-teams-extension-assignment-response
- name: TeamsExtensionExchangeTokenRequest
  property_count: 0
  slug: microsoft-azure-communication-services-teams-extension-exchange-token-request
- name: TeamsUserExchangeTokenRequest
  property_count: 3
  slug: microsoft-azure-communication-services-teams-user-exchange-token-request
- name: UpdateChatThreadRequest
  property_count: 3
  slug: microsoft-azure-communication-services-update-chat-thread-request
- name: UpdateDomainRequestParameters
  property_count: 2
  slug: microsoft-azure-communication-services-update-domain-request-parameters
- name: UpdateParticipantsRequest
  property_count: 1
  slug: microsoft-azure-communication-services-update-participants-request
- name: UpdateParticipantsResult
  property_count: 0
  slug: microsoft-azure-communication-services-update-participants-result
- name: UpdateRoomRequest
  property_count: 3
  slug: microsoft-azure-communication-services-update-room-request
- name: VerificationParameter
  property_count: 1
  slug: microsoft-azure-communication-services-verification-parameter
- name: VerifiedExchangeOnlineDomainList
  property_count: 0
  slug: microsoft-azure-communication-services-verified-exchange-online-domain-list
jsonld:
- class_count: 120
  name: Microsoft Azure Communication Services Context
  property_count: 147
  slug: microsoft-azure-communication-services-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 2 tools listed.
  name: Azure MCP Server - Azure Communication Services tools
  slug: azure-mcp-server---azure-communication-services-tools
modified: '2026-11-05'
name: Microsoft Azure Communication Services
nav: Providers
network: true
overview: 'Microsoft Azure Communication Services publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Azure Communication Services Identity API, Azure Communication Services Advanced Messaging API, Azure Communication Services Rooms API, and 39 more. Tagged areas include Microsoft Azure, CPaaS, Calling, Chat, and Communications.


  The Microsoft Azure Communication Services catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Microsoft Azure Communication Services'' developer surface includes CLI, changelog, authentication, developer portal, pricing, support, engineering blog, and 50 more developer resources.'
plans:
- name: Microsoft Azure Communication Services Plans Pricing
  plan_count: 3
  slug: microsoft-azure-communication-services-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 24
  name: Microsoft Azure Communication Services Rate Limits
  slug: microsoft-azure-communication-services-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Microsoft Azure Communication Services API Rules
  rule_count: 58
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 14
  slug: microsoft-azure-communication-services-rules
scopes:
- name: Microsoft Azure Communication Services Scopes
  scope_count: 2
  slug: microsoft-azure-communication-services-scopes
  summary_line: 2 scopes · authorizationCode/implicit
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 20.4
      score: 44.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.26
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 73.8
    discoverability: 88.3
    operational_transparency: 90.5
  previous_composite: 74.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 39.5
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 44.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-azure-communication-services/microsoft-azure-communication-services-2026-06-20T185404.png
security:
- kind: authentication
  name: Microsoft Azure Communication Services Authentication
  slug: microsoft-azure-communication-services-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Microsoft Azure Communication Services Domain Security
  slug: microsoft-azure-communication-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Azure Communication Services Vulnerability Disclosure
  slug: microsoft-azure-communication-services-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Azure Communication Services Trust Center
  slug: microsoft-azure-communication-services-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: send-email
  slug: microsoft-azure-communication-services-send-email
- name: send-sms
  slug: microsoft-azure-communication-services-send-sms
slug: microsoft-azure-communication-services
tags:
- Microsoft Azure
- CPaaS
- Calling
- Chat
- Communications
- Contact Center
- Email
- Identity
- Messaging
- Phone Numbers
- Rooms
- Routing
- SIP
- SMS
- Telephony
- Tokens
- Video
- Voice
- WhatsApp
website: https://azure.microsoft.com/en-us/products/communication-services
---
