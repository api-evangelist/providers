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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 0
  name: Syniverse Agentic Access
  operation_count: 187
  slug: syniverse-agentic-access
  summary_line: 187 operations · 117 acting
api_count: 11
apis:
- description: 'The webhook and event layer of the Syniverse Developer Community. The Event Subscription Service (ESS) API manages topics, topic-subscriptions, delivery-configurations, event-types, event-deliveries, '
  name: Syniverse Event Subscription Service API (Event Manager)
  slug: syniverse-event-subscription-service-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: The 10DLC ATT API from Syniverse — 1 operation(s) for 10dlc att.
  name: Syniverse 10DLC ATT API
  phrasing_intents:
  - id: getApplicationAddress_3
    intent: Get an ATT 10DLC application address
    question: What are the details of an ATT 10DLC application address?
  phrasing_ops: 1
  slug: syniverse-10dlc-att-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: The 10DLC LongCodes API from Syniverse — 1 operation(s) for 10dlc longcodes.
  name: Syniverse 10DLC LongCodes API
  phrasing_intents:
  - id: getApplicationAddress
    intent: Get the address for a long code in a campaign
    question: What address details are stored for a long code in a 10DLC campaign?
  - id: create10DLCNumberV2
    intent: Add a long code to a 10DLC campaign
    question: How do I add a long code to a 10DLC campaign?
  - id: delete10DLCNumberV2
    intent: Remove a long code from a 10DLC campaign
    question: How do I remove a long code from a 10DLC campaign?
  phrasing_ops: 3
  slug: syniverse-10dlc-longcodes-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: The 10DLC Number Pools API from Syniverse — 2 operation(s) for 10dlc number pools.
  name: Syniverse 10DLC Number Pools API
  phrasing_intents:
  - id: campaignWithNumberPoolAssociationV2
    intent: Associate a number pool with a 10DLC campaign
    question: How do I assign a number pool to a 10DLC campaign?
  - id: campaignWithNumberPoolRemovalV2
    intent: Remove a number pool from a 10DLC campaign
    question: How do I unlink a number pool from a 10DLC campaign?
  phrasing_ops: 2
  slug: syniverse-10dlc-number-pools-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: Initial 10DLC Number to Campaign Association Management
  name: Syniverse 10DLC v1 API
  phrasing_intents:
  - id: create10DLCNumberUsingPOST
    intent: Add a 10DLC number to a campaign
    question: How do I add a 10DLC number to a campaign?
  - id: delete10DLCNumberUsingDELETE
    intent: Remove a 10DLC number from a campaign
    question: How do I take a 10DLC number out of a campaign?
  phrasing_ops: 2
  slug: syniverse-10dlc-v1-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: Enhanced 10DLC Number Pool to Campaign Association Management
  name: Syniverse 10DLC v1 Number Pools API
  phrasing_intents:
  - id: campaignWithNumberPoolAssociationUsingPOST
    intent: Associate a number pool with a campaign
    question: How do I add a pool of 10DLC numbers to a campaign?
  - id: campaignWithNumberPoolRemovalUsingDELETE
    intent: Remove a number pool from a campaign
    question: How do I take a pool of 10DLC numbers out of a campaign?
  phrasing_ops: 2
  slug: syniverse-10dlc-v1-number-pools-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Access Token API from Syniverse — 2 operation(s) for access token.
  name: Syniverse Access Token API
  phrasing_intents:
  - id: getAccessTokens
    intent: List access tokens
    question: Which access tokens have been issued to an application?
  - id: postAccessTokens
    intent: Create an access token for a resource
    question: How do I issue a short-lived token for a contact or attachment?
  - id: get'accessTokens{AccessTokenID}'
    intent: Get an access token
    question: What is the expiry time of a specific access token?
  - id: delete'accessTokens{AccessTokenID}'
    intent: Revoke an access token
    question: How do I revoke an access token that leaked?
  phrasing_ops: 4
  slug: syniverse-access-token-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Application API from Syniverse — 2 operation(s) for application.
  name: Syniverse Application API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications are registered in SCG?
  - id: postApplications
    intent: Create an application
    question: How do I register a new application with SCG?
  - id: get'applications{ApplicationID}'
    intent: Get an application
    question: What auth settings does a specific application have?
  - id: delete'applications{ApplicationID}'
    intent: Delete an application
    question: How do I remove an application I no longer use?
  phrasing_ops: 4
  slug: syniverse-application-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Application Instance API from Syniverse — 2 operation(s) for application instance.
  name: Syniverse Application Instance API
  phrasing_intents:
  - id: getAssistantCommunicationApplicationsInstances
    intent: List communication application instances
    question: Which communication application instances are configured on my assistant?
  - id: postAssistantCommunicationApplicationsInstances
    intent: Create a communication application instance
    question: How do I create a new communication application instance for a script?
  - id: get'assistantCommunicationApplicationsInstances{ApplicationInstanceID}'
    intent: Get a communication application instance
    question: What script and state does a specific communication application instance use?
  - id: put'assistantCommunicationApplicationsInstances{ApplicationInstanceID}'
    intent: Update an application instance
    question: Can I edit the settings of a communication app instance?
  - id: delete'assistantCommunicationApplicationsInstances{ApplicationInstanceID}'
    intent: Delete a communication application instance
    question: How do I remove a communication application instance?
  phrasing_ops: 5
  slug: syniverse-application-instance-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Application Instance Session API from Syniverse — 2 operation(s) for application instance session.
  name: Syniverse Application Instance Session API
  phrasing_intents:
  - id: getAssistantCommunicationApplicationsInstancesByApplicationInstanceIDSessions
    intent: List sessions of a communication app instance
    question: What sessions are open on a communication app instance?
  - id: postAssistantCommunicationApplicationsInstancesByApplicationInstanceIDSessions
    intent: Start a session on a communication app instance
    question: How do I start a new session on a communication app instance?
  - id: get'assistantCommunicationApplicationsInstancesByApplicationInstanceIDSessions{ApplicationInstanceSessionID}'
    intent: Get one session of a communication app instance
    question: What state is a specific session on a communication app instance in?
  - id: put'assistantCommunicationApplicationsInstancesByApplicationInstanceIDSessions{ApplicationInstanceSessionID}'
    intent: Update a communication-app session
    question: Can I change settings on a session of an assistant communications app instance?
  - id: delete'assistantCommunicationApplicationsInstancesByApplicationInstanceIDSessions{ApplicationInstanceSessionID}'
    intent: Delete a communication app instance session
    question: How do I end a session on a communication app instance?
  phrasing_ops: 5
  slug: syniverse-application-instance-session-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Application Processor Results API from Syniverse — 1 operation(s) for application processor results.
  name: Syniverse Application Processor Results API
  phrasing_intents:
  - id: postAssistantCommunicationApplicationsInstancesByApplicationInstanceIDSessionsByApplicationInstanceSessionIDProcessorResults
    intent: Send a processor result back to an assistant session
    question: How does an assistant session send back a prompt and next step after processing?
  phrasing_ops: 1
  slug: syniverse-application-processor-results-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Application Script API from Syniverse — 2 operation(s) for application script.
  name: Syniverse Application Script API
  phrasing_intents:
  - id: getAssistantCommunicationApplicationsApplicationsScripts
    intent: List application scripts
    question: Which application scripts are available in my assistant?
  - id: postAssistantCommunicationApplicationsApplicationsScripts
    intent: Create an application script
    question: How do I upload a new application script to my assistant?
  - id: get'assistantCommunicationApplicationsApplicationsScripts{ApplicationScriptID}'
    intent: Get an application script
    question: What does a specific application script contain?
  - id: put'assistantCommunicationApplicationsApplicationsScripts{ApplicationScriptID}'
    intent: Update an application script
    question: Can I change the description of an existing application script?
  - id: delete'assistantCommunicationApplicationsApplicationsScripts{ApplicationScriptID}'
    intent: Delete an application script
    question: How do I remove an application script I no longer use?
  phrasing_ops: 5
  slug: syniverse-application-script-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: The ATT DCA Campaigns API from Syniverse — 1 operation(s) for att dca campaigns.
  name: Syniverse ATT DCA Campaigns API
  phrasing_intents:
  - id: getCampaign_1
    intent: Get an ATT 10DLC campaign
    question: What are the details of an ATT 10DLC campaign?
  phrasing_ops: 1
  slug: syniverse-att-dca-campaigns-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Attachment API from Syniverse — 4 operation(s) for attachment.
  name: Syniverse Attachment API
  phrasing_intents:
  - id: getMessagingAttachments
    intent: List message attachments
    question: Which attachments have been uploaded for my messages?
  - id: postMessagingAttachments
    intent: Create a message attachment
    question: How do I attach a file to a message?
  - id: get'messagingAttachments{AttachmentID}'
    intent: Get a message attachment
    question: What is the current version of an attachment?
  - id: post'messagingAttachments{AttachmentID}'
    intent: Update a message attachment
    question: How do I rename an existing attachment?
  - id: delete'messagingAttachments{AttachmentID}'
    intent: Delete a message attachment
    question: How do I remove an attachment from a message?
  - id: post'messagingAttachmentsByAttachmentIDAccessTokens'
    intent: Create an access token for an attachment
    question: How do I share an attachment with a link?
  - id: get'messagingAttachmentsByAttachmentIDContent'
    intent: Download an attachment's content
    question: How do I download the file data of an attachment?
  - id: post'messagingAttachmentsByAttachmentIDContent'
    intent: Upload data to an attachment
    question: How do I upload the file data to an attachment?
  phrasing_ops: 8
  slug: syniverse-attachment-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Auto Alias History API from Syniverse — 2 operation(s) for auto alias history.
  name: Syniverse Auto Alias History API
  phrasing_intents:
  - id: getAssistantAutoAliasHistory
    intent: List auto alias history entries
    question: Which auto alias history entries are available?
  - id: get'assistantAutoAliasHistory{AutoAliasHistoryID}'
    intent: Get an auto alias history entry
    question: What does one auto alias history entry contain?
  - id: delete'assistantAutoAliasHistory{AutoAliasHistoryID}'
    intent: Delete an auto alias history entry
    question: Can I delete an auto alias history entry?
  phrasing_ops: 3
  slug: syniverse-auto-alias-history-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Auto Alias Message Request API from Syniverse — 1 operation(s) for auto alias message request.
  name: Syniverse Auto Alias Message Request API
  phrasing_intents:
  - id: postAssistantAutoAliasMessageRequests
    intent: Send a message to an alias
    question: How do I send an SMS to a mobile alias instead of a phone number?
  phrasing_ops: 1
  slug: syniverse-auto-alias-message-request-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Bridge API from Syniverse — 3 operation(s) for bridge.
  name: Syniverse Bridge API
  phrasing_intents:
  - id: getCallingBridges
    intent: List calling bridges
    question: Which calling bridges are currently active?
  - id: postCallingBridges
    intent: Create a calling bridge
    question: How do I create a bridge to connect several calls?
  - id: get'callingBridges{BridgeID}'
    intent: Get a calling bridge
    question: What is the current state of a specific calling bridge?
  - id: post'callingBridges{BridgeID}'
    intent: Update a calling bridge
    question: How do I add more calls to an existing bridge?
  - id: delete'callingBridges{BridgeID}'
    intent: Delete a calling bridge
    question: How do I delete a calling bridge?
  - id: get'callingBridgesByBridgeIDCalls'
    intent: List calls on a bridge
    question: Which calls are connected to a particular bridge?
  phrasing_ops: 6
  slug: syniverse-bridge-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Call API from Syniverse — 5 operation(s) for call.
  name: Syniverse Call API
  phrasing_intents:
  - id: getCallingCalls
    intent: List calls
    question: Which calls have been made through the calling gateway?
  - id: postCallingCalls
    intent: Make a call
    question: How do I dial a number through the calling gateway?
  - id: get'callingCalls{CallID}'
    intent: Get a call
    question: What is the current state of a specific call?
  - id: post'callingCalls{CallID}'
    intent: Update a call's state
    question: How do I mark an existing call as completed?
  - id: delete'callingCalls{CallID}'
    intent: Delete a call
    question: How do I remove a call record?
  - id: post'callingCallsByCallIdPlayDtmf'
    intent: Play DTMF tones on a call
    question: How do I send DTMF tones to a call?
  - id: post'callingCallsByCallIdPlayTts'
    intent: Play text to speech on a call
    question: How do I speak text into an active call?
  - id: post'callingCallsByCallIdPlayAudio'
    intent: Play an audio file on a call
    question: How do I play a recorded audio file into a call?
  phrasing_ops: 8
  slug: syniverse-call-api
- baseURL: https://api.syniverse.com
  baseurl_source: contract
  description: The Campaigns API from Syniverse — 4 operation(s) for campaigns.
  name: Syniverse Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List 10DLC campaigns
    question: Which 10DLC campaigns have I created?
  - id: getCampaign
    intent: Get a 10DLC campaign
    question: What are the details of one 10DLC campaign?
  - id: suspendCampaign
    intent: Suspend a deployed 10DLC campaign
    question: How do I pause a 10DLC campaign that is already deployed?
  - id: resumeCampaign
    intent: Resume a suspended 10DLC campaign
    question: Can I restart a 10DLC campaign I suspended earlier?
  phrasing_ops: 4
  slug: syniverse-campaigns-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Channel API from Syniverse — 4 operation(s) for channel.
  name: Syniverse Channel API
  phrasing_intents:
  - id: getMessagingChannels
    intent: List private messaging channels
    question: Which private channels have I set up for messaging?
  - id: postMessagingChannels
    intent: Create a private messaging channel
    question: How do I create a new private channel for messaging?
  - id: get'messagingChannels{ChannelID}'
    intent: Get a private channel
    question: What are the details of one private channel?
  - id: post'messagingChannels{ChannelID}'
    intent: Update a private channel
    question: Can I change a private channel's name or priority?
  - id: put'messagingChannels{ChannelID}'
    intent: Replace a private channel
    question: How do I overwrite a private channel's details?
  - id: delete'messagingChannels{ChannelID}'
    intent: Delete a private channel
    question: How do I delete a private channel I no longer use?
  - id: get'messagingChannelsByChannelIDSenderIds'
    intent: List sender IDs on a channel
    question: Which sender IDs are attached to a private channel?
  - id: post'messagingChannelsByChannelIDSenderIds'
    intent: Add sender IDs to a channel
    question: How do I add sender IDs to a private channel?
  phrasing_ops: 9
  slug: syniverse-channel-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Conference API from Syniverse — 4 operation(s) for conference.
  name: Syniverse Conference API
  phrasing_intents:
  - id: getCallingConferences
    intent: List calling conferences
    question: Which of my calling conferences are still active?
  - id: postCallingConferences
    intent: Create a calling conference
    question: How do I start a new conference from a calling number?
  - id: get'callingConferences{ConferenceID}'
    intent: Get a calling conference
    question: What state is a specific conference in?
  - id: post'callingConferences{ConferenceID}'
    intent: Update a calling conference's state
    question: How do I mark a conference as completed?
  - id: delete'callingConferences{ConferenceID}'
    intent: Delete a calling conference
    question: How do I end a conference and remove it?
  - id: post'callingConferencesByConferenceIDPlayTts'
    intent: Play text to speech in a conference
    question: Can I have a conference speak a message aloud?
  - id: post'callingConferencesByConferenceIDPlayAudio'
    intent: Play an audio file in a conference
    question: How do I play a prerecorded audio file to everyone in a conference?
  phrasing_ops: 7
  slug: syniverse-conference-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The ConferenceMember API from Syniverse — 2 operation(s) for conferencemember.
  name: Syniverse Conference Member API
  phrasing_intents:
  - id: getCallingConferencesByConferenceIDMembers
    intent: List members of a conference
    question: Who is currently in a conference?
  - id: postCallingConferencesByConferenceIDMembers
    intent: Add a member to a conference
    question: How do I add a participant to a conference?
  - id: get'callingConferencesByConferenceIDMembers{MemberID}'
    intent: Get one conference member
    question: What state is a specific conference member in?
  - id: post'callingConferencesByConferenceIDMembers{MemberID}'
    intent: Mute or hold a conference member
    question: How do I mute a participant during a conference?
  - id: delete'callingConferencesByConferenceIDMembers{MemberID}'
    intent: Remove a conference member
    question: How do I remove a participant from a conference?
  phrasing_ops: 5
  slug: syniverse-conferencemember-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Connector API from Syniverse — 2 operation(s) for connector.
  name: Syniverse Connector API
  phrasing_intents:
  - id: getConnectConnectors
    intent: List Connectors
    question: Which Connectors are configured for my bot?
  - id: postConnectConnectors
    intent: Create a Connector
    question: How do I register a new bot connector with SCG?
  - id: get'connectConnectors{ConnectorID}'
    intent: Get a Connector
    question: What credentials are stored on a particular Connector?
  - id: post'connectConnectors{ConnectorID}'
    intent: Update a Connector
    question: How do I change the sender ID on an existing Connector?
  - id: delete'connectConnectors{ConnectorID}'
    intent: Delete a Connector
    question: How do I remove a Connector I no longer use?
  phrasing_ops: 5
  slug: syniverse-connector-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact Address History API from Syniverse — 1 operation(s) for contact address history.
  name: Syniverse Contact Address History API
  phrasing_intents:
  - id: getConsentContactAddressHistory
    intent: List contact consent address history
    question: What consent status history exists for a phone number?
  phrasing_ops: 1
  slug: syniverse-contact-address-history-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact Address Status API from Syniverse — 2 operation(s) for contact address status.
  name: Syniverse Contact Address Status API
  phrasing_intents:
  - id: getConsentContactAddressStatuses
    intent: List contact address consent statuses
    question: What consent status does a phone number have with a sender?
  - id: postConsentContactAddressStatuses
    intent: Create a contact address status
    question: How do I record that an address is preferred for a contact?
  - id: get'consentContactAddressStatuses{AddressStatusID}'
    intent: Get a contact address status
    question: What consent status is recorded for a contact address status ID?
  - id: post'consentContactAddressStatuses{AddressStatusID}'
    intent: Update a contact address status
    question: How do I change the consent status of an existing contact address status?
  - id: delete'consentContactAddressStatuses{AddressStatusID}'
    intent: Delete a contact address status
    question: Can I delete a contact address status?
  phrasing_ops: 5
  slug: syniverse-contact-address-status-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact Address Status Optout API from Syniverse — 1 operation(s) for contact address status optout.
  name: Syniverse Contact Address Status Optout API
  phrasing_intents:
  - id: postConsentContactAddressStatusesOptout
    intent: Opt out addresses from contact
    question: How do I stop a customer's addresses from being contacted?
  phrasing_ops: 1
  slug: syniverse-contact-address-status-optout-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact API from Syniverse — 4 operation(s) for contact.
  name: Syniverse Contact API
  phrasing_intents:
  - id: getContacts
    intent: List contacts matching filters
    question: How do I find a customer by phone number or email?
  - id: postContacts
    intent: Create a contact
    question: How do I add a new customer to the contact database?
  - id: get'contacts{ContactID}'
    intent: Get a contact
    question: Who is a given contact and what demographic data do we have on them?
  - id: post'contacts{ContactID}'
    intent: Update a contact's details
    question: Can I change just a contact's phone number or email without resending everything?
  - id: put'contacts{ContactID}'
    intent: Replace a contact record
    question: How do I overwrite a contact record with a fresh version from my CRM?
  - id: delete'contacts{ContactID}'
    intent: Delete a contact
    question: How do I permanently remove a contact from the system?
  - id: post'contactsByContactIDAccessTokens'
    intent: Create an access token for a contact
    question: How do I generate a temporary token to let someone view a contact?
  - id: get'contactsByContactIDAccessTokens{ContactAccessTokenId}'
    intent: Get a contact access token
    question: How do I check when a contact access token expires?
  phrasing_ops: 9
  slug: syniverse-contact-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact Application Token API from Syniverse — 2 operation(s) for contact application token.
  name: Syniverse Contact Application Token API
  phrasing_intents:
  - id: getContactsByContactIDApplicationTokens
    intent: List a contact's application tokens
    question: Which application tokens are registered for a contact?
  - id: postContactsByContactIDApplicationTokens
    intent: Create an application token for a contact
    question: How do I register a new application token for a contact?
  - id: get'contactsByContactIDApplicationTokens{ContactApplicationTokenId}'
    intent: Get a contact application token
    question: What sender address and delivery provider does a contact application token have?
  - id: post'contactsByContactIDApplicationTokens{ContactApplicationTokenId}'
    intent: Update a contact application token
    question: Can I rotate a contact's application token?
  - id: delete'contactsByContactIDApplicationTokens{ContactApplicationTokenId}'
    intent: Delete a contact application token
    question: How do I revoke a contact's application token?
  phrasing_ops: 5
  slug: syniverse-contact-application-token-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Contact Group API from Syniverse — 4 operation(s) for contact group.
  name: Syniverse Contact Group API
  phrasing_intents:
  - id: getContactGroups
    intent: List contact groups
    question: How do I list all my contact groups?
  - id: postContactGroups
    intent: Create a contact group
    question: How do I create a new contact group?
  - id: get'contactGroups{GroupID}'
    intent: Get a contact group
    question: What are the details of one contact group?
  - id: post'contactGroups{GroupID}'
    intent: Update a contact group
    question: How do I change an existing contact group?
  - id: put'contactGroups{GroupID}'
    intent: Replace a contact group
    question: How do I overwrite a contact group's definition?
  - id: delete'contactGroups{GroupID}'
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: get'contactGroupsByGroupIDContacts'
    intent: List contacts in a contact group
    question: Which contacts belong to a given contact group?
  - id: post'contactGroupsByGroupIDContacts'
    intent: Add contacts to a static contact group
    question: How do I add contacts to a static contact group?
  phrasing_ops: 9
  slug: syniverse-contact-group-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Detect API from Syniverse — 1 operation(s) for detect.
  name: Syniverse Detect API
  phrasing_intents:
  - id: postV1SimCheck
    intent: Check if a user's SIM changed
    question: Has the user's SIM card changed recently?
  phrasing_ops: 1
  slug: syniverse-detect-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Digits Collector API from Syniverse — 2 operation(s) for digits collector.
  name: Syniverse Digits Collector API
  phrasing_intents:
  - id: getCallingCallsByCallIDDigitsCollector
    intent: List digit collectors on a call
    question: Which digits collectors are attached to a call?
  - id: postCallingCallsByCallIDDigitsCollector
    intent: Collect digits from a call
    question: How do I collect digits from a caller on a call?
  - id: get'callingCallsByCallIDDigitsCollector{CollectorID}'
    intent: Get a digit collector
    question: What are the settings of one digit collector?
  - id: delete'callingCallsByCallIDDigitsCollector{CollectorID}'
    intent: Delete a digit collector
    question: How do I stop digit collection on a call by removing its collector?
  phrasing_ops: 4
  slug: syniverse-digits-collector-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Fast Access API from Syniverse — 2 operation(s) for fast access.
  name: Syniverse Fast Access API
  phrasing_intents:
  - id: getContactsFastAccess
    intent: List Fast Access rules for contacts
    question: Which Fast Access rules map contact attributes to fast_access fields?
  - id: postContactsFastAccess
    intent: Create a Fast Access rule for contacts
    question: How do I map a contact field to a fast_access attribute?
  - id: get'contactsFastAccess{RuleID}'
    intent: Get one Fast Access rule
    question: What does a specific Fast Access rule contain?
  - id: post'contactsFastAccess{RuleID}'
    intent: Update a Fast Access rule
    question: Can I change the JSON Path derivation of an existing Fast Access rule?
  - id: delete'contactsFastAccess{RuleID}'
    intent: Delete a Fast Access rule
    question: How do I remove a contact Fast Access rule?
  phrasing_ops: 5
  slug: syniverse-fast-access-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Keywords API from Syniverse — 2 operation(s) for keywords.
  name: Syniverse Keywords API
  phrasing_intents:
  - id: getMessagingKeywords
    intent: List message keywords
    question: Which keywords are set up for keyword-triggered replies?
  - id: postMessagingKeywords
    intent: Create a message keyword
    question: How do I set up a keyword that replies automatically when a customer texts it?
  - id: get'messagingKeywords{KeywordID}'
    intent: Get a message keyword
    question: What actions and sender ID does a specific keyword have?
  - id: post'messagingKeywords{KeywordID}'
    intent: Update a message keyword
    question: Can I change just the reply template of an existing keyword?
  - id: put'messagingKeywords{KeywordID}'
    intent: Replace a message keyword
    question: How do I overwrite a keyword's value and actions in one full replacement?
  - id: delete'messagingKeywords{KeywordID}'
    intent: Delete a message keyword
    question: How do I remove a keyword I no longer want?
  phrasing_ops: 6
  slug: syniverse-keywords-api
- baseURL: https://api.syniverse.com/numberidentity/v3
  baseurl_source: contract
  description: The Lookup API from Syniverse — 1 operation(s) for lookup.
  name: Syniverse Lookup API
  phrasing_intents:
  - id: POST_lookup
    intent: Look up a phone number's details
    question: Is a phone number valid and what type is it?
  phrasing_ops: 1
  slug: syniverse-lookup-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Match API from Syniverse — 1 operation(s) for match.
  name: Syniverse Match API
  phrasing_intents:
  - id: postV2Match
    intent: Verify a user's identity against carrier records
    question: How do I check whether a customer's phone number and name match what the carrier has on file?
  phrasing_ops: 1
  slug: syniverse-match-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Message API from Syniverse — 3 operation(s) for message.
  name: Syniverse Message API
  phrasing_intents:
  - id: getMessagingMessages
    intent: List sent and received messages
    question: How do I see all the text messages I've sent or received through SCG?
  - id: postMessagingMessages
    intent: Send a text message
    question: How do I send a text message to a customer?
  - id: get'messagingMessages{MessageID}'
    intent: Get a sent message
    question: What does a specific message I sent contain?
  - id: delete'messagingMessages{MessageID}'
    intent: Delete a sent message
    question: How do I delete a message I sent?
  - id: get'messagingMessagesByMessageIDAttachments'
    intent: List attachments on a message
    question: What files are attached to a message?
  phrasing_ops: 5
  slug: syniverse-message-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Message Request API from Syniverse — 3 operation(s) for message request.
  name: Syniverse Message Request API
  phrasing_intents:
  - id: getMessagingMessageRequests
    intent: List message requests
    question: Which text messages have I sent through SCG?
  - id: postMessagingMessageRequests
    intent: Send a text message
    question: How do I send a text message to a customer?
  - id: get'messagingMessageRequests{MessageRequestID}'
    intent: Get a message request
    question: What is the status of one specific message request?
  - id: delete'messagingMessageRequests{MessageRequestID}'
    intent: Delete a message request
    question: How do I cancel a message request I sent by mistake?
  - id: get'messagingMessageRequestsByMessageRequestIDMessages'
    intent: List messages in a message request
    question: What happened to each message in a message request?
  phrasing_ops: 5
  slug: syniverse-message-request-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Message Template API from Syniverse — 2 operation(s) for message template.
  name: Syniverse Message Template API
  phrasing_intents:
  - id: getMessagingMessageTemplates
    intent: List message templates
    question: What message templates are available for validating SMS content?
  - id: postMessagingMessageTemplates
    intent: Create a message template
    question: How do I create a reusable template for sending SMS messages?
  - id: get'messagingMessageTemplates{TemplateID}'
    intent: Get a message template
    question: What pattern and name does a specific message template have?
  - id: post'messagingMessageTemplates{TemplateID}'
    intent: Update a message template
    question: Can I change just the pattern of an existing template?
  - id: put'messagingMessageTemplates{TemplateID}'
    intent: Replace a message template
    question: How do I overwrite a template's pattern and name in one call?
  - id: delete'messagingMessageTemplates{TemplateID}'
    intent: Delete a message template
    question: How do I delete a message template I no longer use?
  phrasing_ops: 6
  slug: syniverse-message-template-api
- baseURL: https://api.mt1.messaging-trust.syniverse.com/api
  baseurl_source: contract
  description: The MMS Resolver API API from Syniverse — 1 operation(s) for mms resolver api.
  name: Syniverse MMS Resolver API
  phrasing_intents:
  - id: postV1MmsResolve
    intent: Resolve an MMS message to a disposition
    question: How do I get an MMS message resolved to a disposition?
  phrasing_ops: 1
  slug: syniverse-mms-resolver-api-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Regenerate access token API from Syniverse — 1 operation(s) for regenerate access token.
  name: Syniverse Regenerate access token API
  phrasing_intents:
  - id: getSaopRestDataV1ApptokenRefresh
    intent: Regenerate an SDC application access token
    question: How do I rotate an SDC application's access token before it expires?
  phrasing_ops: 1
  slug: syniverse-regenerate-access-token-api
- baseURL: https://api.mt1.messaging-trust.syniverse.com/api/v1
  baseurl_source: contract
  description: The reports API from Syniverse — 1 operation(s) for reports.
  name: Syniverse Reports API
  phrasing_intents:
  - id: postSpamReport
    intent: Submit spam reports
    question: How do I report spam messages to Syniverse?
  phrasing_ops: 1
  slug: syniverse-reports-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Scheduled Message API from Syniverse — 1 operation(s) for scheduled message.
  name: Syniverse Scheduled Message API
  phrasing_intents:
  - id: delete'messagingMessagesScheduled{MessageScheduledID}'
    intent: Cancel a scheduled message
    question: Can I cancel a message that's scheduled to go out later?
  phrasing_ops: 1
  slug: syniverse-scheduled-message-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Scheduled Message Request API from Syniverse — 1 operation(s) for scheduled message request.
  name: Syniverse Scheduled Message Request API
  phrasing_intents:
  - id: delete'messagingMessageRequestsScheduled{MessageRequestScheduledID}'
    intent: Cancel a scheduled message request
    question: Can I cancel a scheduled message request before it goes out?
  phrasing_ops: 1
  slug: syniverse-scheduled-message-request-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Sender ID API from Syniverse — 4 operation(s) for sender id.
  name: Syniverse Sender ID API
  phrasing_intents:
  - id: getMessagingSenderIds
    intent: List sender addresses
    question: Which sender addresses are available for my application?
  - id: postMessagingSenderIds
    intent: Create an A2P sender ID
    question: How do I create a sender ID for a short code or alphanumeric sender?
  - id: deleteMessagingSenderIds
    intent: Delete sender addresses
    question: How do I delete sender addresses that are no longer used?
  - id: post'messagingSenderIdsPurchase'
    intent: Purchase a preprovisioned sender ID
    question: How do I buy a preprovisioned sender ID?
  - id: get'messagingSenderIds{SenderID}'
    intent: Get a sender address
    question: What is the status of a specific sender ID?
  - id: post'messagingSenderIds{SenderID}'
    intent: Update a sender address
    question: How do I change the message templates on an existing sender ID?
  - id: delete'messagingSenderIds{SenderID}'
    intent: Delete a sender address
    question: How do I delete one sender ID?
  - id: getMessagingSenderIdsList
    intent: Find sender addresses by name
    question: Which sender addresses match a name?
  phrasing_ops: 8
  slug: syniverse-sender-id-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The Sender Import Job API from Syniverse — 2 operation(s) for sender import job.
  name: Syniverse Sender Import Job API
  phrasing_intents:
  - id: getSenderIdsImport
    intent: List sender ID import jobs
    question: Which sender ID import jobs have been run?
  - id: postSenderIdsImport
    intent: Import sender IDs from a CSV
    question: How do I bulk import sender IDs for text messaging?
  - id: get'senderIdsImport{importID}'
    intent: Check a sender ID import job
    question: Has my sender ID import job finished?
  - id: post'senderIdsImport{importID}'
    intent: Approve or reject a sender import
    question: How do I approve a sender ID import job?
  - id: delete'senderIdsImport{importID}'
    intent: Delete a sender import job
    question: Can I delete a sender ID import job?
  phrasing_ops: 5
  slug: syniverse-sender-import-job-api
- baseURL: https://api.mt1.messaging-trust.syniverse.com/api
  baseurl_source: contract
  description: The Text Resolver API API from Syniverse — 1 operation(s) for text resolver api.
  name: Syniverse Text Resolver API
  phrasing_intents:
  - id: postV1TxtResolve
    intent: Resolve a text message to a disposition
    question: How do I find out whether a text message is spam or not?
  phrasing_ops: 1
  slug: syniverse-text-resolver-api-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The User API from Syniverse — 5 operation(s) for user.
  name: Syniverse User API
  phrasing_intents:
  - id: getApplicationsByApplicationIDUsers
    intent: List users of an application
    question: Which users are registered under my application?
  - id: get'applicationsByApplicationIDUsers{UserID}'
    intent: Get a user of an application
    question: What is the status of a user in my application?
  - id: delete'applicationsByApplicationIDUsers{UserID}'
    intent: Delete a user from an application
    question: How do I remove a user from my application?
  - id: post'applicationsByApplicationIDUsersByUserIDAssociate'
    intent: Associate a phone number with a user
    question: How do I link a phone number to a user?
  - id: delete'applicationsByApplicationIDUsersByUserIDAssociate'
    intent: Remove a user's phone number association
    question: How do I unlink a phone number from a user?
  - id: post'applicationsByApplicationIDUsersByUserIDValidate'
    intent: Validate a user's phone number association
    question: How do I confirm a user's phone number?
  - id: post'applicationsByApplicationIDUsersByUserIDLoginStart'
    intent: Send an MFA code to a user
    question: How do I start a user's login with a verification code?
  phrasing_ops: 7
  slug: syniverse-user-api
- baseURL: https://api.syniverse.com/scg-external-api/api/v1
  baseurl_source: declared
  description: The whitelist API from Syniverse — 3 operation(s) for whitelist.
  name: Syniverse Whitelist API
  phrasing_intents:
  - id: post_whitelist/{WHITELIST_ID}
    intent: Update a whitelist
    question: How do I change the settings of an existing whitelist?
  - id: get_whitelist/{WHITELIST_ID}
    intent: Get a whitelist
    question: What is configured on a particular whitelist?
  - id: get_whitelist/{WHITELIST_ID}/{ENTITY_ID}
    intent: Get an entity on a whitelist
    question: Is a particular entity on a given whitelist?
  - id: delete_whitelist/{WHITELIST_ID}/{ENTITY_ID}
    intent: Remove an entity from a whitelist
    question: How do I take an entity off a whitelist?
  - id: post_whitelist/{WHITELIST_ID}/{ENTITY_ID}/{TRANSACTION_ID}
    intent: Record a transaction on a whitelist entity
    question: How do I log a transaction for an entity on a whitelist?
  - id: get_whitelist/{WHITELIST_ID}/{ENTITY_ID}/{TRANSACTION_ID}
    intent: Get a transaction on a whitelist entity
    question: What happened in one transaction on a whitelisted entity?
  phrasing_ops: 6
  slug: syniverse-whitelist-api
artifact_total: 72
asyncapis:
- description: ''
  name: Syniverse Event Manager Webhooks
  slug: syniverse-event-manager-webhooks
collections:
- collection_type: open
  name: Syniverse 10DLC Provissioning API
  slug: open-syniverse-10dlc-number-pool
- collection_type: open
  name: 10DLC
  slug: open-syniverse-10dlc
- collection_type: open
  name: Syniverse Account Takeover Detection API
  slug: open-syniverse-account-takeover-detection
- collection_type: open
  name: MT Spam Datafeed
  slug: open-syniverse-messaging-trust-datafeed
- collection_type: open
  name: SCG API
  slug: open-syniverse-multi-factor-authentication
- collection_type: open
  name: SCG API
  slug: open-syniverse-omni-channel-messaging
- collection_type: open
  name: PNV
  slug: open-syniverse-phone-number-verification
- collection_type: open
  name: Syniverse Right Party Verification API
  slug: open-syniverse-right-party-verification
- collection_type: open
  name: SDC Application Access Token Management
  slug: open-syniverse-token-management
- collection_type: open
  name: Whitelisting_Service
  slug: open-syniverse-whitelisting-service
common:
- group: other
  href: https://artifacts.apis.io/syniverse/capabilities/syniverse-capability-edges.yml
  title: Syniverse Business Capability Map
  type: CapabilityMap
  url: capabilities/syniverse-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-omni-channel-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-omni-channel-messaging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-multi-factor-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-multi-factor-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-phone-number-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-phone-number-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-right-party-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-right-party-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-account-takeover-detection-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-account-takeover-detection-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-messaging-trust-resolve-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-messaging-trust-resolve-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-messaging-trust-datafeed-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-messaging-trust-datafeed-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-10dlc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-10dlc-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-10dlc-number-pool-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-10dlc-number-pool-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-whitelisting-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-whitelisting-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/syniverse/overlays/syniverse-token-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syniverse-token-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/syniverse/mcp/syniverse-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/syniverse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/syniverse/agentic-access/syniverse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syniverse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/syniverse/security/syniverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syniverse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/syniverse/scopes/syniverse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/syniverse-scopes.yml
- group: auth
  href: https://artifacts.apis.io/syniverse/authentication/syniverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syniverse-authentication.yml
- group: build
  href: https://artifacts.apis.io/syniverse/packages/syniverse-packages.yml
  title: Syniverse client libraries and quickstarts
  type: Packages
  url: packages/syniverse-packages.yml
- group: build
  href: https://artifacts.apis.io/syniverse/packages/syniverse-packages.yml
  title: Syniverse SDKs (Maven Central, npm, GitHub source)
  type: SDKs
  url: packages/syniverse-packages.yml
- group: design
  href: https://artifacts.apis.io/syniverse/conventions/syniverse-conventions.yml
  title: Syniverse API conventions
  type: Conventions
  url: conventions/syniverse-conventions.yml
- group: design
  href: https://artifacts.apis.io/syniverse/errors/syniverse-error-codes.yml
  title: SCG error code registry
  type: ErrorCatalog
  url: errors/syniverse-error-codes.yml
- group: design
  href: https://artifacts.apis.io/syniverse/errors/syniverse-problem-types.yml
  title: Derived error responses from the published definitions
  type: ErrorCatalog
  url: errors/syniverse-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/syniverse/rate-limits/syniverse-rate-limits.yml
  title: Syniverse throughput and throttling
  type: RateLimits
  url: rate-limits/syniverse-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/syniverse/lifecycle/syniverse-lifecycle.yml
  title: Syniverse versioning and deprecation posture
  type: Lifecycle
  url: lifecycle/syniverse-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/syniverse/sandbox/syniverse-sandbox.yml
  title: Trial account, public test channel and sandbox hosts
  type: Sandbox
  url: sandbox/syniverse-sandbox.yml
- group: design
  href: https://artifacts.apis.io/syniverse/asyncapi/syniverse-event-manager-webhooks.yml
  title: Event Manager (Event Subscription Service) event catalog
  type: Webhooks
  url: asyncapi/syniverse-event-manager-webhooks.yml
- group: design
  href: https://artifacts.apis.io/syniverse/conformance/syniverse-conformance.yml
  title: Standards conformance assessment
  type: Conformance
  url: conformance/syniverse-conformance.yml
- group: design
  href: https://artifacts.apis.io/syniverse/data-model/syniverse-data-model.yml
  title: Syniverse Communication Gateway entity model
  type: DataModel
  url: data-model/syniverse-data-model.yml
- group: agent
  href: https://artifacts.apis.io/syniverse/skills/_index.yml
  title: Syniverse agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/syniverse/llms/syniverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syniverse-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://sdcdocumentation.syniverse.com/index.php/omni-channel/getting-started/sms-mms-quickstart
- group: company
  title: ''
  type: Website
  url: https://www.syniverse.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.syniverse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sdcdocumentation.syniverse.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.syniverse.com/home.html#apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Syniverse
- group: operate
  title: ''
  type: Support
  url: https://sdcsupport.syniverse.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.syniverse.com/blog
- group: company
  title: ''
  type: News
  url: https://www.syniverse.com/news-and-events
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/syniverse
- group: operate
  title: ''
  type: Contact
  url: https://www.syniverse.com/contact/general-inquiries
- group: commercial
  title: ''
  type: Legal
  url: https://www.syniverse.com/legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syniverse.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.syniverse.com/privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syniverse.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/syniverse/terms/syniverse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syniverse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syniverse/eligibility/syniverse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syniverse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/syniverse/data-license/syniverse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syniverse-data-license.yml
created: '2026-07-25'
description: 'Syniverse is a United States headquartered wholesale telecommunications company that sits between mobile network operators rather than in front of consumers. Its mobility business runs inter-carrier roaming, IPX network and signaling, 5G SEPP, clearing and settlement, global SIM and satellite roaming for carriers, and none of that carrier-side estate is exposed as a public API. Its messaging business is the opposite: an A2P/CPaaS aggregator selling SMS, MMS, RCS, WhatsApp, push, voice, 10DLC campaign registration, messaging trust/anti-spam and mobile identity services to enterprises, and it is published through a genuine self-serve developer portal, the Syniverse Developer Community (SDC), where anyone can sign up for a free API key, read the docs, and download eleven Redoc-rendered OpenAPI/Swagger definitions. On network APIs Syniverse is a channel, not a source — it joined GSMA Open Gateway in April 2025 as a channel partner and announced an integration with Aduna in June
  2025, but no CAMARA-defined API is documented or callable on its developer portal today.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Syniverse
nav: Providers
network: true
overview: 'Syniverse publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including 10DLC ATT API, 10DLC LongCodes API, 10DLC Number Pools API, and 45 more. Tagged areas include Telecommunications, United States, CPaaS, Messaging, and SMS.


  The Syniverse catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Syniverse''s developer surface includes authentication, sandbox, getting-started guide, documentation, signup flow, support, engineering blog, and 41 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 4
  name: Syniverse Rate Limits
  slug: syniverse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Syniverse API Rules
  rule_count: 62
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 22
  slug: syniverse-rules
scopes:
- name: Syniverse Scopes
  scope_count: 0
  slug: syniverse-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 85.1
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/syniverse/syniverse-2026-08-17T082233.png
security:
- kind: authentication
  name: Syniverse Authentication
  slug: syniverse-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Syniverse Domain Security
  slug: syniverse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: Keep an SDC application access token valid
  slug: syniverse-refresh-sdc-access-token
  url: https://artifacts.apis.io/syniverse/skills/syniverse-refresh-sdc-access-token.md
- name: Provision numbers on a US 10DLC campaign
  slug: syniverse-register-10dlc-campaign-numbers
  url: https://artifacts.apis.io/syniverse/skills/syniverse-register-10dlc-campaign-numbers.md
- name: Screen inbound messaging traffic for spam and abuse
  slug: syniverse-screen-messaging-for-spam
  url: https://artifacts.apis.io/syniverse/skills/syniverse-screen-messaging-for-spam.md
- name: Deliver and validate a one-time passcode
  slug: syniverse-send-otp-and-validate
  url: https://artifacts.apis.io/syniverse/skills/syniverse-send-otp-and-validate.md
- name: Send an SMS or MMS with the Syniverse Communication Gateway
  slug: syniverse-send-sms-message
  url: https://artifacts.apis.io/syniverse/skills/syniverse-send-sms-message.md
- name: Subscribe to Syniverse events instead of polling
  slug: syniverse-subscribe-to-events
  url: https://artifacts.apis.io/syniverse/skills/syniverse-subscribe-to-events.md
- name: Verify a phone number before you message it
  slug: syniverse-verify-phone-number
  url: https://artifacts.apis.io/syniverse/skills/syniverse-verify-phone-number.md
slug: syniverse
tags:
- Telecommunications
- United States
- CPaaS
- Messaging
- SMS
- Roaming
- IPX
- Wholesale
- Identity Verification
- SIM Swap
- 10DLC
- Open Gateway
- Network APIs
- Aggregator
website: https://www.syniverse.com/
---
