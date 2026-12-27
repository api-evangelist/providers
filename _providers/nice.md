---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 343
  human_in_the_loop: 10
  name: NiCE Agentic Access
  operation_count: 652
  slug: nice-agentic-access
  summary_line: 652 operations · 343 acting · 10 human-in-the-loop
api_count: 152
apis:
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Access Keys Management'
  name: NiCE Access Keys API
  phrasing_intents:
  - id: CreateAnAccessKeyForAUser
    intent: Create an access key
    question: How do I generate a new API access key for a user?
  - id: UpdatesAnAccessKeyForAUser
    intent: Activate or deactivate an access key
    question: Can I deactivate an access key without deleting it?
  - id: ReturnsAListOfAccessKeys
    intent: List access keys
    question: Which API access keys exist in my tenant?
  - id: ReturnsAnAccessKeyConfig
    intent: Get an access key's configuration
    question: What are the details of a specific access key?
  - id: DeletesAnAccessKey
    intent: Delete an access key
    question: Can I permanently remove an access key?
  phrasing_ops: 5
  slug: nice-accesskeys-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Messages'
  name: NiCE Agent Messaging API
  phrasing_intents:
  - id: get-agent-messages
    intent: List agent messages
    question: How do I see all the messages sent to agents?
  - id: post-agent-messages
    intent: Send an agent message
    question: How do I send a message to agents?
  - id: delete-communications-agent-messages
    intent: Delete agent messages in bulk
    question: How do I delete several agent messages at once?
  - id: get-agent-messages-id
    intent: Get an agent message group
    question: How do I read the messages in one agent message group?
  - id: delete-agent-messages-id
    intent: Delete an agent message group
    question: How do I delete one agent message group?
  phrasing_ops: 5
  slug: nice-agentmessaging-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Phone Management'
  name: NiCE Agent Phone API
  phrasing_intents:
  - id: dialAgentPhone
    intent: Dial the agent's phone
    question: How do I connect an agent's phone manually?
  - id: muteAgentPhone
    intent: Mute the agent's phone
    question: Can I mute the agent's phone so callers can't hear them?
  - id: unmuteAgentLeg
    intent: Unmute the agent's phone
    question: How do I unmute an agent's phone after it was muted?
  - id: disconnectAgentPhone
    intent: End the agent's phone call
    question: How do I end an agent's phone call manually?
  phrasing_ops: 4
  slug: nice-agentphone-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Updated in v34.0 Agent Management
  name: NiCE Agents API
  phrasing_intents:
  - id: get-agents
    intent: List agents in the business unit
    question: Which agents are configured in my business unit?
  - id: operations-Agents-post-agents
    intent: Create an agent
    question: How do I add a new agent to the business unit?
  - id: operations-Agents-put-agents
    intent: Update many agents at once
    question: How do I bulk update several agents in one request?
  - id: operations-Agents-get-agents-id
    intent: Get an agent's details
    question: What are the details of a specific agent?
  - id: operations-Agents-put-agents-id
    intent: Update one agent
    question: How do I change a single agent's settings?
  - id: SetAgentState
    intent: Set an agent's state
    question: How do I make an agent available or unavailable?
  - id: get-agents-skills
    intent: List skills assigned to all agents
    question: Which skills are assigned to every agent in the business unit?
  - id: post-agents-skills
    intent: Assign skills to several agents
    question: How do I assign multiple skills to a batch of agents?
  phrasing_ops: 53
  slug: nice-agents-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Interaction Analytics Reporting APIs'
  name: NiCE Analyzed Interaction Segments API
  phrasing_intents:
  - id: get-segments-analyzed
    intent: List analyzed interaction segments
    question: Which analyzed interaction segments exist for my tenant?
  - id: get-segments-segmentId-analyzed-transcript
    intent: Get the transcript of an analyzed segment
    question: What did the agent and customer say in an analyzed interaction segment?
  phrasing_ops: 2
  slug: nice-analyzed-interaction-segments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Applications API from NiCE — 4 operation(s) for applications.
  name: NiCE Applications API
  phrasing_intents:
  - id: createApplication
    intent: Create a new application
    question: How do I register a new application?
  - id: listApplication
    intent: List registered applications
    question: Which applications are registered in my account?
  - id: viewApplication
    intent: Get one application
    question: What are the details of a specific application?
  - id: patchApplication
    intent: Edit an existing application
    question: Can I rename an existing application?
  - id: deleteApplication
    intent: Schedule an application for deletion
    question: How do I delete an application I no longer use?
  - id: enableApplication
    intent: Re-enable a deleted application
    question: How do I bring back an application I scheduled for deletion?
  - id: disableApplication
    intent: Disable an existing application
    question: How do I temporarily disable an application?
  phrasing_ops: 7
  slug: nice-applications-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Association API from NiCE — 1 operation(s) for association.
  name: NiCE Association API
  phrasing_intents:
  - id: getAccountAccessAssociations
    intent: List users associated with my access token
    question: Which users are associated with the access token I'm using?
  phrasing_ops: 1
  slug: nice-association-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Attachment'
  name: NiCE Attachment API
  phrasing_intents:
  - id: uploadTemporaryFile
    intent: Upload a file to temporary storage
    question: How do I upload a file to temporary storage so I can attach it to a message?
  - id: downloadAttachment
    intent: Download an attachment
    question: How do I download a file attachment by its ID?
  - id: downloadAttachmentsZip
    intent: Download several attachments as a ZIP
    question: How do I download multiple attachments as one ZIP file?
  phrasing_ops: 3
  slug: nice-attachment-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Authentication Management'
  name: NiCE Authenticate API
  phrasing_intents:
  - id: passwordReset
    intent: Reset an agent's password
    question: How do I reset an agent's password through the API?
  - id: PasswordChange
    intent: Change an agent's own password
    question: How does an agent change their own password?
  phrasing_ops: 2
  slug: nice-authenticate-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Authorization Management'
  name: NiCE Authorization Management API
  phrasing_intents:
  - id: searchRole
    intent: Search roles by filter
    question: How do I find roles that match a filter?
  phrasing_ops: 1
  slug: nice-authorizationmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Authorize API from NiCE — 1 operation(s) for authorize.
  name: NiCE Authorize API
  phrasing_intents:
  - id: getAuthAuthorize
    intent: Start user authorization with a GET request
    question: How do I start an OpenID Connect login with a GET request?
  - id: authAuthorize
    intent: Start or continue user authorization with a POST
    question: How do I start a user login with a POST request to authorize?
  phrasing_ops: 2
  slug: nice-authorize-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Billing - ProductUsage API from NiCE — 2 operation(s) for billing - productusage.
  name: NiCE Billing - ProductUsage API
  phrasing_intents:
  - id: submitProductUsages
    intent: Submit product usage data
    question: How do I send product usage data for billing?
  - id: getProductUsageById
    intent: Get product usage for a product type
    question: How do I fetch usage data for a product type?
  phrasing_ops: 2
  slug: nice-billing-productusage-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Business data update on a live call'
  name: NiCE Business Data API
  phrasing_intents:
  - id: postInteractionRecordingManagementServiceV1InteractionsBusinessDataUpdate
    intent: Update business data during a call
    question: Can I enrich a live call's metadata with business data?
  phrasing_ops: 1
  slug: nice-businessdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': The Business Data API lets you access business data microservice APIs.'
  name: NiCE Business Data API
  phrasing_intents:
  - id: updateBusinessDataFieldForClosedInteraction
    intent: Update business data for a closed interaction
    question: How do I update the business data for a closed interaction?
  - id: updateBusinessDataFieldAtSegmentLevelForClosedInteraction
    intent: Update business data for one segment of a closed interaction
    question: Can I update business data for just one segment of a closed interaction?
  phrasing_ops: 2
  slug: nice-businessdataapi-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Callback API'
  name: NiCE Callback API
  phrasing_intents:
  - id: requestACallback
    intent: Queue a callback for an agent
    question: How do I get an agent to call a patron back as soon as one is free?
  - id: scheduleACallback
    intent: Schedule a callback for a future time
    question: Can I schedule a callback for a specific date and time?
  phrasing_ops: 2
  slug: nice-callback-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Point of Contact Management'
  name: NiCE Channel (Point of Contact) API
  phrasing_intents:
  - id: get-external-templates
    intent: List external platform templates for a channel
    question: Which external templates can I attach to a channel?
  - id: createOrUpdateChannel
    intent: Create or update a channel (PUT)
    question: How do I create a new digital channel through the PUT endpoint?
  - id: create-update-Channel
    intent: Create or update a channel (POST)
    question: Can I create a channel with a POST request instead of PUT?
  - id: searchChannels
    intent: List channels
    question: Which digital channels exist in my DFO platform?
  - id: deleteChannel
    intent: Delete a channel
    question: How do I delete a channel from the DFO platform?
  phrasing_ops: 5
  slug: nice-channel-point-of-contact-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Chat Contact Management'
  name: NiCE Chat Requests API
  phrasing_intents:
  - id: addChatContact
    intent: Request an extra chat or SMS for an agent
    question: How do I get another chat routed to an agent who already has one?
  - id: post-agent-sessions-id-interactions-add-text
    intent: Request another chat or SMS for an agent
    question: How do I route another SMS to a chat agent who already has a chat open?
  - id: post-agent-sessions-id-interactions-id-accept
    intent: Accept an incoming chat or SMS contact
    question: How does an agent accept an incoming chat?
  - id: post-agent-sessions-id-interactions-id-reject
    intent: Reject an incoming chat or SMS contact
    question: How does an agent turn down an incoming chat?
  - id: post-agent-sessions-id-interactions-id-end
    intent: End an active chat or SMS contact
    question: How do I end an agent's active chat?
  - id: activateChatContact
    intent: Make a chat the active one for an agent
    question: How do I make a particular chat the active one for an agent?
  - id: post-agent-sessions-id-interactions-id-send-chat-text
    intent: Send text to a patron in a chat
    question: How do I reply to a patron in a chat?
  - id: post-agent-sessions-id-interactions-id-transfer-chat-to-agent
    intent: Transfer a chat to a specific agent
    question: How do I send a chat to a particular agent?
  phrasing_ops: 18
  slug: nice-chatrequests-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 Scheduled Callback Management'
  name: NiCE Commitments API
  phrasing_intents:
  - id: AgentScheduledCallbacks
    intent: List an agent's scheduled callbacks
    question: What callbacks are waiting for an agent to call back?
  - id: CreateScheduledCallback
    intent: Schedule a callback for a skill or agent
    question: How do I schedule a callback for a customer who asked for one?
  - id: UpdateScheduledCallback
    intent: Update a scheduled callback
    question: Can I reschedule an existing callback?
  - id: DeleteScheduledCallback
    intent: Delete a scheduled callback
    question: How do I cancel a callback that was scheduled by mistake?
  - id: SkillScheduledCallbacks
    intent: List a skill's scheduled callbacks
    question: Which callbacks are waiting for a skill to call back?
  phrasing_ops: 5
  slug: nice-commitments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Contact Management'
  name: NiCE Contact API
  phrasing_intents:
  - id: searchContacts
    intent: Search contacts by channel, tag or status
    question: Which contacts are assigned to a particular routing queue?
  - id: getContact
    intent: Get a contact's details
    question: What are the details of a specific contact?
  - id: updateContact
    intent: Update a contact's routing priority or proficiency
    question: Can I change the routing queue priority of a contact?
  - id: create-contacts-contactnumber-abandon
    intent: Mark a contact as abandoned
    question: How do I mark a contact as abandoned?
  - id: getContactDetailPagination
    intent: Get a contact's detail page by number
    question: Can I look up a contact's details when I only have their contact number?
  - id: getContactMessages
    intent: Get a contact's messages
    question: What messages have been exchanged with a contact?
  - id: changeContactInboxAssignee
    intent: Assign a contact to an inbox user
    question: How do I assign a contact to a specific agent?
  - id: unassignContactInboxAssignee
    intent: Unassign a contact from its inbox assignee
    question: How do I remove an agent's assignment from a contact?
  phrasing_ops: 14
  slug: nice-contact-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': General Contact Management'
  name: NiCE Contacts API
  phrasing_intents:
  - id: ChatTranscript
    intent: Get a live chat transcript
    question: How do I read the live chat transcript of a contact?
  - id: get-contacts-id-disposition
    intent: Get a contact's disposition
    question: What disposition was recorded for a digital or ACD contact?
  - id: getHistoricalChatTranscript
    intent: Get a stored chat transcript
    question: How do I retrieve a chat transcript that's no longer active?
  - id: EmailTranscript
    intent: Get an email transcript
    question: How do I read the email transcript of a contact?
  - id: ContactFiles
    intent: List a contact's files
    question: Which files are attached to a contact?
  - id: endAContact
    intent: Force a contact to disconnect
    question: How do I end a stuck phone contact that won't disconnect?
  - id: monitorAContactCall
    intent: Monitor a phone call
    question: How do I listen in on a phone call without joining it?
  - id: recordAContact
    intent: Start recording a phone call
    question: How do I begin recording a live phone call?
  phrasing_ops: 16
  slug: nice-contacts-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.2 Correlation management to ensure consistent entity synchronization'
  name: NiCE Correlation Management API
  phrasing_intents:
  - id: createCorrelation
    intent: Create a primary or secondary tenant correlation
    question: How do I link a primary tenant to a secondary BCP tenant?
  - id: updateCorrelation
    intent: Update a correlation's status or version
    question: Can I change the status of an existing correlation?
  - id: searchCorrelations
    intent: Search tenant correlations
    question: Which correlations exist between a primary and secondary tenant?
  phrasing_ops: 3
  slug: nice-correlationmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Custom Field Definitions Management'
  name: NiCE Custom field definitions API
  phrasing_intents:
  - id: getContactCustomFieldDefinitions
    intent: List custom fields for contacts
    question: What custom fields are defined for contact records?
  - id: getCustomerCustomFieldDefinitions
    intent: List custom fields for customers
    question: What custom fields are defined for customer records?
  - id: createOrUpdateCustomerCustomFieldDefinition
    intent: Create or update a customer custom field
    question: How do I add a custom field to customer records?
  phrasing_ops: 3
  slug: nice-custom-field-definitions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Customer Management'
  name: NiCE Customer API
  phrasing_intents:
  - id: searchCustomers
    intent: Find customers matching a search
    question: How do I find a customer by name or email?
  - id: getCustomer
    intent: Get a customer's details
    question: What are the details of a specific customer?
  - id: getCustomerNotes
    intent: List notes on a customer
    question: What notes have been recorded on a customer?
  - id: createCustomerNote
    intent: Add a note to a customer
    question: How do I add a note to a customer's profile?
  - id: updateCustomerNote
    intent: Edit a customer note
    question: Can I edit an existing note on a customer?
  - id: deleteCustomerNote
    intent: Delete a customer note
    question: How do I remove a note from a customer?
  - id: mergeCustomer
    intent: Merge a customer into another
    question: How do I merge a customer into another customer?
  - id: removeCustomerCustomFieldValue
    intent: Remove a custom field value from a customer
    question: How do I clear a custom field value on a customer?
  phrasing_ops: 9
  slug: nice-customer-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Agent Profiles'
  name: NiCE Desktop Profiles API
  phrasing_intents:
  - id: getAgentProfilesV1Assigned
    intent: Get the agent profile a CMA agent is assigned to
    question: Which agent profile is my CMA agent assigned to?
  - id: AssignableConfigurations
    intent: List settings I can assign to an agent profile
    question: Which agent profile settings can I change in the UI?
  - id: postAgentProfilesV1ProfilesSearch
    intent: Search agent profiles with filters
    question: How do I find agent profiles matching a filter?
  - id: getAgentProfilesV1ProfilesById
    intent: Get one agent profile by ID
    question: What name, description and status does a specific agent profile have?
  - id: putAgentProfilesV1ProfilesById
    intent: Update an agent profile
    question: How do I rename an agent profile or change its settings?
  - id: AgentProfile
    intent: List all agent profiles
    question: What desktop profiles exist in my tenant?
  - id: postAgentProfilesV1Profiles
    intent: Create an agent profile
    question: How do I create a new desktop profile with settings?
  - id: putAgentProfilesV1ProfilesStatus
    intent: Activate or deactivate an agent profile
    question: How do I deactivate a desktop profile?
  phrasing_ops: 12
  slug: nice-desktopprofiles-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Discovery API from NiCE — 2 operation(s) for discovery.
  name: NiCE Discovery API
  phrasing_intents:
  - id: getOIDCConfig
    intent: Get the OpenID Connect configuration document
    question: Where can I find the OpenID Connect configuration document for my tenant?
  - id: getCXoneConfig
    intent: Get the CXone tenant discovery document
    question: Which endpoints does CXone publish for my tenant?
  phrasing_ops: 2
  slug: nice-discovery-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.1 release - Segmentation based on division'
  name: NiCE Division Management API
  phrasing_intents:
  - id: postDivisionManagementV1Division
    intent: Create a division
    question: How do I create a new division for our organization?
  - id: putDivisionManagementV1Division
    intent: Update a division
    question: How do I rename or change the status of an existing division?
  - id: getDivisionManagementV1DivisionByDivisionId
    intent: Get a division
    question: What are the details of a specific division?
  - id: postDivisionManagementV1DivisionSearch
    intent: Search divisions
    question: How do I find divisions matching a filter?
  - id: postDivisionManagementV1DivisionIdentities
    intent: Search division identities
    question: How do I look up division identities by filter?
  - id: getDivisionManagementV1DivisionByDivisionIdGetAllBillingCodes
    intent: Get all parent billing codes for a division
    question: Which parent billing codes belong to a division?
  - id: getDivisionManagementV1DivisionBillingCodeByBillingCodeValidate
    intent: Validate a billing code
    question: Is a billing code unique and within the tenant's limit?
  phrasing_ops: 7
  slug: nice-divisionmanagement-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Knowledge hub Custom connector document ingestion operations'
  name: NiCE Documents API
  phrasing_intents:
  - id: createKnowledgeHubConfiguration
    intent: Ingest documents into Knowledge Hub
    question: How do I push documents into a Knowledge Hub data source?
  - id: getDocumentSnapshot
    intent: List ingested documents in Knowledge Hub
    question: Which documents were successfully ingested into my Knowledge Base?
  phrasing_ops: 2
  slug: nice-documents-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Manage Disaster Recovery configurations for tenants, including secondary tenant mappings and entity sync configurations'
  name: NiCE DR Management API
  phrasing_intents:
  - id: getDrConfigByTenantId
    intent: Get a tenant's DR configuration
    question: What DR configuration is set up for my tenant?
  - id: createDrConfig
    intent: Create a tenant's DR configuration
    question: How do I set up disaster recovery for a tenant that has none?
  - id: updateDrTenantConfig
    intent: Update a tenant's DR configuration
    question: Can I change the DR configuration of an existing tenant?
  phrasing_ops: 3
  slug: nice-dr-management-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve edited summaries for interactions.'
  name: NiCE Edited Summary API
  phrasing_intents:
  - id: storeOrPublishToKafkaEditedSummary
    intent: Save and publish an edited summary
    question: How do I save an agent-edited summary so analytics can use it?
  - id: getEditedSummary
    intent: Get the stored edited summary
    question: What did the agent write in the edited summary for this interaction?
  phrasing_ops: 2
  slug: nice-edited-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Email Contact Management'
  name: NiCE Emails API
  phrasing_intents:
  - id: AddEmail
    intent: Add an email contact to an agent's inbox
    question: How do I add an email contact to an agent's inbox?
  - id: EmailOutbound
    intent: Create an outbound email contact
    question: How do I create a contact for sending an email from an agent session?
  - id: post-agent-sessions-sessionId-interactions-contactId-email-forward
    intent: Forward an email contact
    question: How do I forward an email contact to other agents or external addresses?
  - id: EmailReply
    intent: Reply to an email contact
    question: How do I reply to an email contact an agent is working on?
  - id: EmailSend
    intent: Send an email contact
    question: How do I send an email contact to other agents or external addresses?
  - id: EndContact
    intent: End an email contact
    question: How do I end an email contact so the agent can move on?
  - id: post-agent-sessions-id-interactions-id-transfer-email-to-agent
    intent: Transfer an email to another agent
    question: How do I transfer an email contact to a different agent?
  - id: post-agent-sessions-id-interactions-id-transfer-email-to-skill
    intent: Transfer an email to a skill queue
    question: How do I transfer an email contact to a different skill queue?
  phrasing_ops: 13
  slug: nice-emails-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Export Summary Information'
  name: NiCE Export Summary API
  phrasing_intents:
  - id: get-summary
    intent: Get a time-off summary for an activity code
    question: How many hours did employees take off for a given activity code?
  phrasing_ops: 1
  slug: nice-export-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': The Data Extraction API let you extract data from CXone.'
  name: NiCE Extracting Data API
  phrasing_intents:
  - id: getAllJobs
    intent: List data extraction jobs
    question: Which data extraction jobs have been run for my tenant?
  - id: extractData
    intent: Request data extraction
    question: How do I get customer data extracted into a CSV file?
  - id: getJobStatus
    intent: Check a data extraction job
    question: Has my data extraction job finished?
  phrasing_ops: 3
  slug: nice-extractingdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Search and export survey feedback records.'
  name: NiCE Feedback Export API
  phrasing_intents:
  - id: searchFeedbackExport
    intent: Search survey feedback for export
    question: How do I pull survey feedback records into my data warehouse?
  - id: initiateFeedbackExport
    intent: Export survey feedback older than a month
    question: How do I export survey responses that are more than a month old?
  - id: feedbackExportStatus
    intent: Check a survey feedback export
    question: Has my survey feedback export finished?
  phrasing_ops: 3
  slug: nice-feedback-export-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve final summaries for interactions.'
  name: NiCE Final Summary API
  phrasing_intents:
  - id: retrieveOrGenerateFinalSummary
    intent: Get or generate an interaction's final summary
    question: How do I get the final summary of a completed call or meeting?
  phrasing_ops: 1
  slug: nice-final-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Erasure Request for Contact info Phone and Email'
  name: NiCE Gdpr Manager Request Controller API
  phrasing_intents:
  - id: createGdprErasureRequest
    intent: Erase personal data under GDPR
    question: How do I erase a user's personal data under GDPR?
  phrasing_ops: 1
  slug: nice-gdpr-manager-request-controller-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 General Admin Management'
  name: NiCE General API
  phrasing_intents:
  - id: get-apiversion
    intent: List available API versions
    question: Which versions of the ACD APIs are available in production?
  - id: get-apiversionreleaseinfo
    intent: Get marketing release versions of APIs
    question: What marketing release version is each ACD API on?
  - id: BrandingProfiles
    intent: Get the active branding profile
    question: What branding profile is active for my business unit?
  - id: BusinessUnitInfo
    intent: Get a business unit's configuration
    question: Which features are enabled on my business unit?
  - id: get-business-unit-outbound-routes
    intent: List outbound telecom routes for skills
    question: Which outbound telecom routes can I assign to an outbound dialer skill?
  - id: get-agents-id-agent-settings
    intent: Get an agent's application settings
    question: What settings does MAX use for a specific agent?
  - id: GetCountries
    intent: List countries for agent creation
    question: Which countries can I choose from when creating an agent?
  - id: GetsStatesProvinces
    intent: List states or provinces for a country
    question: What states or provinces are available for a given country?
  phrasing_ops: 75
  slug: nice-general-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Group Management'
  name: NiCE Groups API
  phrasing_intents:
  - id: getgroups
    intent: List agent groups
    question: Which agent groups exist in CXone Central?
  - id: postgroups
    intent: Create an agent group
    question: How do I create a new group of agents?
  - id: getgroupsbygroupid
    intent: Get an agent group's configuration
    question: What is the configuration of a specific group?
  - id: putgroupsbygroupid
    intent: Rename or deactivate a group
    question: How do I rename an existing group?
  - id: GetGroupAgent
    intent: List agents in a group
    question: Which agents are assigned to a group?
  - id: blank
    intent: Assign agents to a group
    question: How do I add agents to a group?
  - id: deleteGroupAgents
    intent: Remove agents from a group
    question: How do I take agents out of a group?
  phrasing_ops: 7
  slug: nice-groups-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Monitor service health'
  name: NiCE Health Check API
  phrasing_intents:
  - id: healthCheck
    intent: Check the health of the voice biometric hub
    question: Is the voice biometric hub up and responding?
  phrasing_ops: 1
  slug: nice-health-check-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Import Allotments Information'
  name: NiCE Import Allotments API
  phrasing_intents:
  - id: put-allotments
    intent: Import agent time-off allotments by activity code
    question: How do I load an agent's time-off allotment into WFM by activity code?
  phrasing_ops: 1
  slug: nice-import-allotments-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Create and retrieve custom informational cards for interactions.
  name: NiCE Insights - Custom Card API
  phrasing_intents:
  - id: createCustomCard
    intent: Add a custom card to an interaction
    question: How do I attach a custom card to an active interaction?
  - id: getCustomCard
    intent: List custom cards on an interaction
    question: What custom cards have been saved for a contact?
  phrasing_ops: 2
  slug: nice-insights-custom-card-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Retrieve context information for interactions.'
  name: NiCE Insights - Interaction Context API
  phrasing_intents:
  - id: createOrUpdateInteractionContext
    intent: Store or merge interaction context data
    question: How do I store key-value data in a contact's interaction context?
  - id: getInteractionContext
    intent: Get all interaction context for a contact
    question: How do I read every key-value pair stored in a contact's interaction context?
  - id: resetInteractionContext
    intent: Clear a contact's interaction context
    question: How do I clear all stored interaction context for a contact?
  - id: getInteractionContextByKey
    intent: Get one interaction context key's value
    question: How do I read a single value from a contact's interaction context?
  phrasing_ops: 4
  slug: nice-insights-interaction-context-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Generate and retrieve self-service summaries for interactions.'
  name: NiCE Insights - Self Service Summary API
  phrasing_intents:
  - id: generateSelfServiceSummary
    intent: Generate a self-service summary
    question: How do I generate a fresh self-service summary for an interaction?
  - id: getCachedSelfServiceSummary
    intent: Get a cached self-service summary
    question: Is there a cached self-service summary for this interaction?
  phrasing_ops: 2
  slug: nice-insights-self-service-summary-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Search and export survey invitation records.'
  name: NiCE Invitation Export API
  phrasing_intents:
  - id: searchInvitationExport
    intent: Search survey invitation records
    question: How do I pull survey invitation records for analytics?
  - id: initiateInvitationExport
    intent: Export survey invitations older than a month
    question: How do I export survey invitations that are older than a month?
  - id: invitationExportStatus
    intent: Check an invitation export job
    question: Has my invitation export finished?
  phrasing_ops: 3
  slug: nice-invitation-export-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The JWKS API from NiCE — 1 operation(s) for jwks.
  name: NiCE JWKS API
  phrasing_intents:
  - id: getAuthJwks
    intent: Get the JWKS for OIDC signing keys
    question: Where are the public keys for verifying ID tokens?
  phrasing_ops: 1
  slug: nice-jwks-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Calling/DNC Group Management'
  name: NiCE List API
  phrasing_intents:
  - id: DncGroupsResultSet
    intent: List Do Not Call groups
    question: What DNC groups exist for blocking phone numbers?
  - id: post-dnc-groups
    intent: Create a Do Not Call group
    question: How do I create a new DNC group to block numbers?
  - id: GetDNCgroupByID
    intent: Get a Do Not Call group
    question: What are the details of one DNC group?
  - id: PutDNCgroupByID
    intent: Update a Do Not Call group
    question: How do I rename an existing DNC group?
  - id: GetDncGroupsContribSkills
    intent: List skills that contribute to a DNC group
    question: Which skills are allowed to add numbers to a DNC group?
  - id: PostDncGroupsContribSkillsById
    intent: Add a skill as a DNC group contributor
    question: How do I let a skill add numbers to a DNC group?
  - id: DeleteDncGroupsContribSkillsById
    intent: Remove a skill as a DNC group contributor
    question: How do I stop a skill from adding numbers to a DNC group?
  - id: DncGroupsRecords
    intent: List records in a DNC group
    question: What phone numbers are in a DNC group?
  phrasing_ops: 25
  slug: nice-list-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Logout API from NiCE — 1 operation(s) for logout.
  name: NiCE Logout API
  phrasing_intents:
  - id: getAuthAuthorizeLogout
    intent: Request a logout from the identity provider
    question: How do I sign a user out of the CXone identity provider?
  - id: postAuthAuthorizeLogout
    intent: Confirm a logout request
    question: How do I confirm a logout request with a yes or no answer?
  phrasing_ops: 2
  slug: nice-logout-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Recording Masking management'
  name: NiCE Masking API
  phrasing_intents:
  - id: post-interaction-mask
    intent: Stop recording a call for privacy
    question: How do I mask a call so sensitive information isn't recorded?
  - id: post-interaction-unmask
    intent: Resume recording a call
    question: How do I unmask a call after an agent finishes collecting sensitive data?
  phrasing_ops: 2
  slug: nice-masking-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Operations for submitting and tracking bulk media download requests'
  name: NiCE Media Download Service API
  phrasing_intents:
  - id: createContactMediaRequest
    intent: Download media for contacts
    question: How do I download voice or screen recordings for several contacts at once?
  - id: createSegmentMediaRequest
    intent: Download media for segments
    question: Can I download media recordings for segments instead of contacts?
  - id: getRequestStatus
    intent: Check a media download request
    question: Has my bulk media download finished yet?
  phrasing_ops: 3
  slug: nice-media-download-service-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Message Management'
  name: NiCE Message API
  phrasing_intents:
  - id: channels-channelId-createmessage
    intent: Send a message to a channel
    question: How do I post a message into a DFO channel?
  - id: updateMessageStatus
    intent: Update a message's seen, delivered or failed status
    question: How do I mark a message as seen or delivered?
  - id: createMessagePreview
    intent: Send a typing or preview event for a thread
    question: How do I show a customer is typing in a thread?
  - id: createMessageEvent
    intent: Record a message event like read or delivered
    question: How do I record that a customer read a message?
  - id: sendOutboundMessage
    intent: Send an outbound message to a channel
    question: How do I send a reply to a customer on a channel?
  - id: sendInboundMessage
    intent: Open an email contact from an external form
    question: How do I open a customer's email contact from a form submission?
  - id: searchMessages
    intent: Search messages across channels
    question: Which messages contain a certain word?
  - id: getMessage
    intent: Get a message's details
    question: What content and attachments does a message have?
  phrasing_ops: 16
  slug: nice-message-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Personal Connection Management'
  name: NiCE Personal Con API
  phrasing_intents:
  - id: dialerLogon
    intent: Log an agent into a dialer campaign
    question: How does an agent join an outbound Personal Connection skill?
  - id: dialerLogout
    intent: Log an agent out of a dialer campaign
    question: How does an agent log out of an outbound Personal Connection skill?
  - id: PersonalConSnoozes
    intent: Snooze a preview contact
    question: How do I snooze a preview personal connection contact?
  phrasing_ops: 3
  slug: nice-personalcon-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Phone Call Management'
  name: NiCE Phone Calls API
  phrasing_intents:
  - id: agentTransfer
    intent: Transfer a call to another agent's queue
    question: How do I transfer a call to another agent's personal queue?
  - id: dialPhone
    intent: Dial an outbound phone number
    question: How do I place an outbound call from an agent session?
  - id: dialSkill
    intent: Dial an outbound skill for an agent session
    question: How do I make an outbound phone call from an agent session into a skill queue?
  - id: SendDtmfTone
    intent: Send DTMF tones to a party on a call
    question: How do I send DTMF tones to an IVR or another party on a call?
  - id: dialAgentConsult
    intent: Call another agent as a consultation
    question: How do I consult another agent during a call?
  - id: transferCall
    intent: Transfer a call to another party
    question: How do I transfer a call to another party?
  - id: conferenceCall
    intent: Conference two calls together
    question: How do I conference two calls together?
  - id: acceptConsultRequest
    intent: Accept a pending agent consultation
    question: How do I accept a consultation request from another agent?
  phrasing_ops: 17
  slug: nice-phonecalls-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Platform Analytics API from NiCE — 1 operation(s) for platform analytics.
  name: NiCE Platform Analytics API
  phrasing_intents:
  - id: get-segments
    intent: List platform analytics segments by date
    question: Which platform analytics segments started within a date range?
  phrasing_ops: 1
  slug: nice-platform-analytics-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Data Policy Instance APIs'
  name: NiCE Policy Instance Services API
  phrasing_intents:
  - id: getPolicyInstance
    intent: Get a policy instance
    question: What are the details of one recurring policy instance?
  - id: generateEvidenceReportUrl
    intent: Get a presigned link to a policy evidence report
    question: How do I download the evidence report for a policy instance?
  - id: getAllPolicyInstances
    intent: List all instances of a policy
    question: Which policy instances exist for a given policy?
  - id: getPolicyInstances
    intent: Search policy instances by status
    question: How do I find all policy instances with a certain status?
  phrasing_ops: 4
  slug: nice-policy-instance-services-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Data Policy APIs'
  name: NiCE Policy Services API
  phrasing_intents:
  - id: createPolicyDefinition
    intent: Create a data retention or deletion policy
    question: How do I create a data retention policy that deletes media after a set number of days?
  - id: getPolicies
    intent: Search data policies
    question: Which data policies has my tenant created?
  - id: getPolicyDefinition
    intent: Get a data policy's definition
    question: What criteria and retention period does a specific data policy use?
  phrasing_ops: 3
  slug: nice-policy-services-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Real Time Reporting'
  name: NiCE Real Time API
  phrasing_intents:
  - id: getAgentStates
    intent: List the state of every agent
    question: What is the current state of every agent in my business unit?
  - id: get-agents-client-data
    intent: Get an agent's client data
    question: Can I read the client data stored for an agent?
  - id: put-agents-client-data
    intent: Update or insert an agent's client data
    question: How do I save custom client data for an agent?
  - id: getAgentStateByid
    intent: Get one agent's current state
    question: What is the current state of a specific agent?
  - id: ActiveContacts
    intent: List active contacts
    question: Which contacts are currently active in my business unit?
  - id: ParkedContactDetails
    intent: List parked email contacts
    question: Which email contacts are parked in my business unit?
  - id: getContactsStates
    intent: List real-time states of active contacts
    question: What is the real-time state of every active contact?
  - id: SkillActivity
    intent: List activity for all skills
    question: How busy are all the skills in my business unit right now?
  phrasing_ops: 12
  slug: nice-realtime-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Return interaction metadata, a link to the media file, or the interaction metadata and transcript for call segments or contacts.'
  name: NiCE Recording Media Playback API
  phrasing_intents:
  - id: getACDContactRecordingData
    intent: Play a contact's full recording
    question: How do I play every segment of a contact's interaction?
  - id: getDataToPlayByContactStatementId
    intent: Play one statement of a contact's recording
    question: How do I play just one statement of a contact's interaction?
  - id: getSegmentRecordingData
    intent: Play a single recording segment
    question: How do I play one segment of a recording by its segment ID?
  phrasing_ops: 3
  slug: nice-recording-media-playback-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Recording control management'
  name: NiCE Recording Control API
  phrasing_intents:
  - id: StopRecord
    intent: Start recording a call on demand
    question: How do I start recording a call in progress for a specific user?
  - id: ReleaseRecording
    intent: Stop recording a call on demand
    question: How do I stop recording a call in progress for a user?
  - id: DoNotRecord
    intent: Block recording of a call
    question: How do I stop recording a call because the customer declined consent?
  phrasing_ops: 3
  slug: nice-recordingcontrol-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Call Recording Status'
  name: NiCE Recording Status API
  phrasing_intents:
  - id: GetRecordingStatus
    intent: Check whether a live call is being recorded
    question: Is the agent's live call currently being recorded?
  phrasing_ops: 1
  slug: nice-recordingstatus-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Historical Reporting (DL)'
  name: NiCE Reporting DL API
  phrasing_intents:
  - id: getActivityAudit
    intent: List activity audit events
    question: Who changed what in my tenant's activity log?
  phrasing_ops: 1
  slug: nice-reporting-dl-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Historical Reporting (DW)'
  name: NiCE Reporting DW API
  phrasing_intents:
  - id: getAgentsInteractionHistory
    intent: Get contact history for all agents
    question: How do I see every contact all agents were involved in?
  - id: getAgentHistoryByid
    intent: Get one agent's contact history
    question: How do I see the contacts an individual agent was involved in?
  - id: RecentContactHistory
    intent: Get recent outbound contacts for an agent
    question: How do I see the outbound phone contacts an agent handled recently?
  - id: AgentLoginHistory
    intent: Get login history for an agent
    question: How do I see when an agent logged in and out?
  - id: getAgentsStateHistory
    intent: Get state time for all agents
    question: How much time did all agents spend in each state?
  - id: getAgentsByAgentIdStateHistory
    intent: Get state time for one agent
    question: How much time did one specific agent spend in each state?
  - id: PerformanceSummary
    intent: Get performance summary for all agents
    question: How do I get a performance summary for every agent in the business unit?
  - id: AgentPerformanceSummary
    intent: Get a single agent's performance for a date range
    question: How did one specific agent perform over a quarter-hour period?
  phrasing_ops: 29
  slug: nice-reporting-dw-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Retrieve voice biometric operation results'
  name: NiCE Results API
  phrasing_intents:
  - id: getVoiceBiometricResultLongPoll
    intent: Wait for a voice biometric result
    question: How do I wait for the result of a voice biometric operation?
  phrasing_ops: 1
  slug: nice-results-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Routing Attributes API Documentation'
  name: NiCE Routing Attributes API
  phrasing_intents:
  - id: getRoutingAttributes
    intent: List routing attributes
    question: Which routing attributes are set up for my business unit?
  - id: getRoutingAttribute
    intent: Get a routing attribute
    question: What are the details of one routing attribute?
  - id: addUpdateRoutingAttribute
    intent: Create or update a routing attribute
    question: How do I create a new routing attribute?
  - id: getRoutingAttributeAgents
    intent: List agents assigned to a routing attribute
    question: Which agents are assigned to a given routing attribute?
  - id: getAgentRoutingAttributes
    intent: List an agent's assigned routing attributes
    question: Which routing attributes is a particular agent assigned to?
  - id: updateAgentRoutingAttributes
    intent: Assign a routing attribute to an agent
    question: How do I assign a routing attribute to an agent?
  - id: removeAgentRoutingAttribute
    intent: Unassign a routing attribute from an agent
    question: How do I stop an agent from using a routing attribute?
  phrasing_ops: 7
  slug: nice-routingattributes-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Routing Queue Management'
  name: NiCE Routing Queue API
  phrasing_intents:
  - id: searchRoutingQueues
    intent: List routing queues
    question: Which routing queues can I assign to?
  phrasing_ops: 1
  slug: nice-routingqueue-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Scheduled Callbacks Management'
  name: NiCE Scheduled Callbacks API
  phrasing_intents:
  - id: DialCallback
    intent: Dial a scheduled callback
    question: How do I call the number a scheduled callback is set up for?
  - id: RescheduleCallback
    intent: Reschedule a scheduled callback
    question: Can I move a scheduled callback to a later date?
  - id: agentinteractionscallbackcancel
    intent: Accept or reject a scheduled callback
    question: How does an agent accept or reject a callback that was presented?
  phrasing_ops: 3
  slug: nice-scheduledcallbacks-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Schedules Information'
  name: NiCE Schedules API
  phrasing_intents:
  - id: exportScheduleAsList
    intent: Get an agent's schedule from WFM
    question: How do I pull an agent's schedule and activity data from Workforce Management?
  phrasing_ops: 1
  slug: nice-schedules-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': System for Cross domain Identity Management'
  name: NiCE SCIM API
  phrasing_intents:
  - id: searchUser
    intent: Find a SCIM user by email
    question: Does a user with a given email already exist in User Hub?
  - id: registerScimUser
    intent: Create a SCIM user
    question: How do I add a new user to User Hub through SCIM?
  - id: getScimUserById
    intent: Get a SCIM user by ID
    question: What are the details of a SCIM user in User Hub?
  - id: updateScimUser
    intent: Replace a SCIM user's details
    question: How do I fully overwrite a SCIM user's profile?
  - id: updateScimUserPatch
    intent: Partially update a SCIM user
    question: Can I change just one field on a SCIM user without resending the rest?
  - id: getSchemas
    intent: Get the SCIM user schema
    question: What attributes does a SCIM user have?
  - id: get-basic-auth-Users
    intent: Find a SCIM user by email with basic auth
    question: Can I find a SCIM user by email using basic authentication?
  - id: post-basic-auth-users
    intent: Create a SCIM user with basic auth
    question: How do I create a SCIM user with basic authentication?
  phrasing_ops: 12
  slug: nice-scim-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Screen interaction recording management'
  name: NiCE Screen Interaction API
  phrasing_intents:
  - id: StartScreenrecord
    intent: Start a screen interaction recording
    question: How do I record a user's screen for a set duration?
  - id: StopScreenRecording
    intent: Stop a screen interaction recording
    question: How do I stop a screen recording early for a user?
  phrasing_ops: 2
  slug: nice-screeninteraction-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Script Schedules'
  name: NiCE Script Schedules API
  phrasing_intents:
  - id: get-script-schedules
    intent: List script schedules
    question: Which script schedules are set up for my script scheduler?
  - id: get-script-schedules-id
    intent: Get a script schedule
    question: What are the details of one script schedule?
  - id: get-script-schedules-id-audit-history
    intent: Get a script schedule's audit history
    question: Who changed a script schedule and when?
  - id: get-script-schedules-scripts
    intent: List scripts available to the scheduler
    question: Which scripts can I assign to the script scheduler?
  - id: get-script-schedules-skills
    intent: List skills available to the scheduler
    question: Which skills can I assign to the script scheduler?
  phrasing_ops: 5
  slug: nice-scriptschedules-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Agent Session Management'
  name: NiCE Sessions API
  phrasing_intents:
  - id: startSession
    intent: Start an agent session
    question: How do I start an agent session for a phone number?
  - id: joinSession
    intent: Join an existing agent session
    question: Can I log in to an agent's session from another device?
  - id: endSession
    intent: End an agent session
    question: How do I end an agent session so they log off?
  - id: getNextEvent
    intent: Get the next agent session event
    question: What event happened on the agent's session next?
  - id: ContinueReskill
    intent: Continue or cancel a reskill call
    question: Can I keep a call going after hours instead of ending it?
  - id: DispositionContact
    intent: Disposition a contact
    question: How do I set the primary and secondary dispositions on a contact?
  - id: setAgentStatus
    intent: Set an agent's status
    question: How do I mark an agent as available or unavailable?
  - id: SendFeedback
    intent: Submit agent feedback
    question: How do I report a voice quality issue from an agent application?
  phrasing_ops: 17
  slug: nice-sessions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Updated in v33.0 Skill/Campaign Management'
  name: NiCE Skills API
  phrasing_intents:
  - id: get-campaigns
    intent: List skill campaigns
    question: Which campaigns are set up for skills?
  - id: post-campaigns
    intent: Create a skill campaign
    question: How do I create a campaign for skills?
  - id: get-campaigns-id
    intent: Get a skill campaign
    question: What are the details of one skill campaign?
  - id: put-campaigns-id
    intent: Update a skill campaign
    question: How do I rename an existing skill campaign?
  - id: get-campaigns-id-skills-unassigned
    intent: List skills not assigned to a campaign
    question: Which skills are not yet assigned to a campaign?
  - id: patch-campaigns-id-status
    intent: Activate or deactivate a skill campaign
    question: How do I activate a skill campaign?
  - id: get-campaigns-id-audit-history
    intent: View a skill campaign's audit history
    question: Who changed a skill campaign and when?
  - id: get-dispositions-skills
    intent: List disposition skill assignments
    question: Which skills are assigned to each disposition in the contact center?
  phrasing_ops: 58
  slug: nice-skills-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Station Profile Management'
  name: NiCE Station Profiles API
  phrasing_intents:
  - id: get-station-profiles
    intent: List station profiles
    question: Which station profiles are configured for my stations?
  - id: post-station-profiles
    intent: Create a station profile
    question: How do I create a new station profile with a timeout?
  - id: get-station-profiles-id
    intent: Get a station profile
    question: What timeout and name does a station profile have?
  - id: put-station-profiles-id
    intent: Update a station profile
    question: How do I change the timeout on an existing station profile?
  - id: delete-station-profiles-id
    intent: Delete a station profile
    question: How do I delete a station profile?
  - id: get-station-profiles-id-audit-history
    intent: List a station profile's audit history
    question: Who changed a station profile and when?
  phrasing_ops: 6
  slug: nice-stationprofiles-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: Station Management
  name: NiCE Stations API
  phrasing_intents:
  - id: get-stations
    intent: List call stations
    question: Which call stations are set up in my account?
  - id: create-station
    intent: Create a call station
    question: How do I add a new call station with a caller ID?
  - id: get-station-by-id
    intent: Get a call station
    question: What are the details of one call station?
  - id: update-station
    intent: Update a call station
    question: How do I change the caller ID of an existing call station?
  - id: get-stations-audit-history
    intent: Get a call station's audit history
    question: Who changed a call station and when?
  - id: get-stations-login-history
    intent: Get a call station's login history
    question: When did a call station last log in?
  - id: update-station-status
    intent: Activate or deactivate a call station
    question: How do I turn a call station on or off?
  phrasing_ops: 7
  slug: nice-stations-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': New in 26.4. Store and Forward generic ingestion operations'
  name: NiCE Store And Forward Generic API
  phrasing_intents:
  - id: createInteractionIngestionJob
    intent: Submit a batch of interactions for ingestion
    question: How do I upload a batch of interactions for processing?
  - id: getInteractionIngestionJob
    intent: Check an ingestion job's status
    question: Has my interaction ingestion job finished?
  - id: listJobInteractions
    intent: List interactions in an ingestion job
    question: Which interactions were processed in a job, and did each succeed?
  phrasing_ops: 3
  slug: nice-storeandforwardgeneric-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Supervisor Management'
  name: NiCE Supervisor API
  phrasing_intents:
  - id: contactMonitor
    intent: Monitor another agent's live call
    question: How do I listen in on an agent's live call without speaking?
  - id: contactCoach
    intent: Coach an agent on a live call
    question: How do I whisper advice to an agent during a live call?
  - id: contactBarge
    intent: Barge into an agent's live call
    question: How do I jump in and speak to both the agent and the patron?
  - id: post-agent-sessions-sessionId-take-over
    intent: Take over an agent's live call
    question: How do I replace an agent on a live call?
  phrasing_ops: 4
  slug: nice-supervisor-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Query survey structural metadata.'
  name: NiCE Survey Metadata API
  phrasing_intents:
  - id: getAllSurveysMetadata
    intent: Get metadata for all surveys
    question: What contact fields, questions and follow-up fields exist across all surveys?
  - id: getSurveyMetadata
    intent: Get metadata for one survey
    question: What questions and follow-up fields does a specific survey have?
  phrasing_ops: 2
  slug: nice-survey-metadata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Export table data for observability dashboard analytics'
  name: NiCE Table Export API
  phrasing_intents:
  - id: exportCopilotKBTable
    intent: Export Copilot knowledge base analytics
    question: How do I export Copilot knowledge base analytics for a date range?
  - id: exportCopilotAQTable
    intent: Export Copilot agent query analytics
    question: How do I export Copilot agent query analytics?
  - id: exportCopilotASTable
    intent: Export Copilot auto summary analytics
    question: How do I export Copilot auto summary analytics?
  - id: exportAutopilotKnowledgeGRTable
    intent: Export Autopilot Knowledge generative response analytics
    question: How do I export Autopilot Knowledge generative response analytics?
  - id: exportAutopilotGRTable
    intent: Export Autopilot generative response analytics
    question: How do I export Autopilot generative response analytics?
  phrasing_ops: 5
  slug: nice-tableexport-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Tag Management'
  name: NiCE Tag API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in my account?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag?
  phrasing_ops: 2
  slug: nice-tag-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Thread Management'
  name: NiCE Thread API
  phrasing_intents:
  - id: searchThreads
    intent: Find threads matching a query
    question: Which conversations match a search query?
  - id: sendSenderAction
    intent: Send a typing indicator to a thread
    question: How do I show a typing indicator in a conversation?
  - id: updateThread
    intent: Lock or unlock a thread for more messages
    question: Can I stop people adding messages to a conversation?
  phrasing_ops: 3
  slug: nice-thread-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The Token API from NiCE — 1 operation(s) for token.
  name: NiCE Token API
  phrasing_intents:
  - id: getToken
    intent: Exchange an authorization code for tokens
    question: How do I get an access token from an authorization code?
  phrasing_ops: 1
  slug: nice-token-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Unavailable Codes Management'
  name: NiCE Unavailable Codes API
  phrasing_intents:
  - id: get-unavailable-codes-id-audit-history
    intent: Search the audit history of an unavailable code
    question: Who changed an unavailable code and when?
  - id: patch-status-by-unavailable-codes-id
    intent: Activate or deactivate an unavailable code
    question: How do I switch an unavailable code on or off?
  - id: get-unavailable-codes-id-teams
    intent: List teams assigned to an unavailable code
    question: Which teams are assigned to a given unavailable code?
  - id: post-unavailable-codes-id-teams
    intent: Assign unassigned teams to an unavailable code
    question: Can I add teams that are not yet assigned to an unavailable code?
  - id: put-unavailable-codes-id-teams
    intent: Replace the teams assigned to an unavailable code
    question: How do I replace all teams assigned to an unavailable code?
  - id: delete-unavailable-codes-id-teams
    intent: Unassign teams from an unavailable code
    question: How do I remove teams from an unavailable code?
  - id: get-unavailable-codes-id-teams-unassigned
    intent: List teams not assigned to an unavailable code
    question: Which teams are still free to assign to an unavailable code?
  - id: get-unavailable-codes-id
    intent: Get an unavailable code's details
    question: What name and settings does an unavailable code have?
  phrasing_ops: 9
  slug: nice-unavailablecodes-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The UniversalApplication API from NiCE — 2 operation(s) for universalapplication.
  name: NiCE Universal Application API
  phrasing_intents:
  - id: redirectToGA
    intent: Open the Universal Application login page
    question: How do I send users to the Universal Application login page?
  - id: getCallback
    intent: Complete the Universal Application login callback
    question: What happens after the user logs in to Universal Application?
  phrasing_ops: 2
  slug: nice-universalapplication-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': One time verification token'
  name: NiCE Verification Token API
  phrasing_intents:
  - id: getOneTimeToken
    intent: Get a one-time authentication token
    question: How do I get a one-time token to authenticate a redirect?
  - id: verifyOneTimeToken
    intent: Verify a one-time token and get a JWT
    question: How do I exchange a one-time token for a CXone JWT?
  phrasing_ops: 2
  slug: nice-verificationtoken-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Perform voice biometric actions (enrollment, authentication, opt-out)'
  name: NiCE Voice Biometric Actions API
  phrasing_intents:
  - id: voiceBiometricAuthAction
    intent: Start a voice biometric action
    question: How do I authenticate a caller with their voiceprint?
  phrasing_ops: 1
  slug: nice-voice-biometric-actions-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Check voice biometric enrollment status'
  name: NiCE Voice Print Status API
  phrasing_intents:
  - id: getVoiceBiometricPrintStatus
    intent: Check a user's voice biometric enrollment status
    question: Is this caller enrolled in voice biometrics?
  phrasing_ops: 1
  slug: nice-voice-print-status-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Voicemail Contact Management'
  name: NiCE Voicemails API
  phrasing_intents:
  - id: PlayVoicemail
    intent: Play a voicemail to an agent
    question: How do I play a voicemail to the agent on the call?
  - id: PauseVoicemail
    intent: Pause a voicemail
    question: Can I pause a voicemail that's playing?
  - id: EndContact
    intent: End a voicemail contact
    question: How do I end a voicemail contact?
  - id: VoicemailTransferAgent
    intent: Transfer a voicemail to another agent
    question: Can I transfer a voicemail to a different agent?
  - id: VoicemailTransferSkill
    intent: Transfer a voicemail to a skill queue
    question: Can I send a voicemail to a skill queue?
  phrasing_ops: 5
  slug: nice-voicemails-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': WFM Management'
  name: NiCE WFM Data API
  phrasing_intents:
  - id: wfmskillscontacts
    intent: Get contact statistics for a media type
    question: How many contacts did each skill handle for a media type in a given time range?
  - id: wfmDataAgent
    intent: Get agent metadata changes
    question: Which agent metadata changed between two dates?
  - id: wfmDailerContactStatistics
    intent: Get dialer contact statistics
    question: How many dialer contacts were generated for a media type?
  - id: wfmAdherenceStatistics
    intent: Get schedule adherence statistics
    question: How well are agents sticking to their schedules?
  - id: wfmAgentScorecard
    intent: Get daily agent scorecard statistics
    question: What scorecard results did agents achieve each day?
  - id: wfmAgentPerformance
    intent: Get daily agent performance
    question: How did each agent perform each day?
  phrasing_ops: 6
  slug: nice-wfmdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Management of Workflow Data Profiles'
  name: NiCE Workflow Data API
  phrasing_intents:
  - id: list-workflow-data
    intent: List workflow data profiles by active flag
    question: Which workflow data profiles are active versus inactive?
  - id: get-workflow-data
    intent: List workflow data profiles
    question: What workflow data profiles exist in my account?
  - id: create-workflow-data
    intent: Create a workflow data profile
    question: How do I add a new workflow data profile?
  - id: update-workflow-data
    intent: Update a workflow data profile
    question: How do I change an existing workflow data profile?
  - id: get-workflow-data-identities
    intent: List workflow data identities
    question: Which workflow data identities are registered?
  - id: get-workflow-data-id
    intent: Get a workflow data profile
    question: What are the details of one workflow data profile?
  - id: deactivate-workflow-data
    intent: Deactivate a workflow data profile
    question: How do I deactivate a workflow data profile?
  - id: activate-workflow-data
    intent: Activate a workflow data profile
    question: How do I reactivate a deactivated workflow data profile?
  phrasing_ops: 8
  slug: nice-workflowdata-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Work Item API'
  name: NiCE Work Item API
  phrasing_intents:
  - id: requestAWorkitem
    intent: Create a work item with a point of contact
    question: How do I create a work item and launch the point of contact script?
  - id: post-interactions-work-items-persistent
    intent: Queue a persistent work item
    question: Can I queue a work item that stays in the queue until processed?
  phrasing_ops: 2
  slug: nice-workitem-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Address Book Management'
  name: NiCE Address Book API
  phrasing_intents:
  - id: getAddressBooks
    intent: List address books
    question: Which address books exist in my contact center?
  - id: CreateAddressBookv4
    intent: Create an address book
    question: How do I create a new address book?
  - id: DeleteAddressbook
    intent: Delete an address book
    question: How do I delete an address book?
  - id: get-address-books-id-agents-assigned
    intent: List agents assigned to an address book
    question: Which agents have been assigned to an address book?
  - id: get-address-books-id-agents-unassigned
    intent: List agents not assigned to an address book
    question: Which agents are still free to be added to an address book?
  - id: AddressBookAssignmentV4
    intent: Assign an address book to agents, teams, skills or campaigns
    question: How do I assign an address book to a team or skill?
  - id: get-address-books-id-dynamic-entries
    intent: List dynamic address book entries
    question: How do I get the federated presence entries in a dynamic address book?
  - id: CreateOrUpdateDynamicAddressbook
    intent: Create or update dynamic address book entries
    question: How do I bulk add or update entries in a dynamic address book?
  phrasing_ops: 17
  slug: nice-address-book-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: The User Info API from NiCE — 1 operation(s) for user info.
  name: NiCE User Info API
  phrasing_intents:
  - id: getAuthUserinfo
    intent: Get the signed-in user's basic info
    question: What basic information is available about the user I'm signed in as?
  - id: postAuthUserinfo
    intent: Get the signed-in user's basic info via POST
    question: Is there a POST form of the user info endpoint?
  phrasing_ops: 2
  slug: nice-user-info-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': User Management'
  name: NiCE User Management API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team for agents?
  - id: updateTeam
    intent: Update a team's details
    question: How do I change the lead agent on a team?
  - id: getTeamById
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: getTeamsByCriteria
    intent: Search teams by filter
    question: How do I find teams by name or division?
  - id: getUserList
    intent: List users in the tenant
    question: Who are all the users in my tenant?
  - id: registerUserV1
    intent: Create a user
    question: How do I add a new agent to the tenant?
  - id: updateUserV1
    intent: Update a user's details
    question: How do I change a user's email or role?
  - id: deactivateUser
    intent: Deactivate users
    question: How do I deactivate several users at once?
  phrasing_ops: 16
  slug: nice-user-management-api
- baseURL: https://api-na1.niceincontact.com
  baseurl_source: declared
  description: ': Work Items Contact Management'
  name: NiCE Work Items API
  phrasing_intents:
  - id: acceptWorkItem
    intent: Accept a work item
    question: How do I accept a work item routed to my agent session?
  - id: rejectWorkItem
    intent: Reject a work item
    question: How do I reject a work item so the agent can move on?
  - id: holdAWorkItem
    intent: Hold a work item
    question: How do I hold a work item so I can make an outbound call?
  - id: resumeAWorkItem
    intent: Resume a work item
    question: How do I resume a work item I held earlier?
  - id: endAWorkItem
    intent: End a work item
    question: How do I end a work item when I'm done with it?
  phrasing_ops: 5
  slug: nice-work-items-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Channels API from NiCE, for channels.
  name: NiCE Channels API
  phrasing_intents:
  - id: post_channels
    intent: Create a digital channel for BYOC
    question: How do I add a new digital channel to my bring-your-own-chat integration?
  phrasing_ops: 1
  slug: nice-channels-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Incontactapi API from NiCE, for incontactapi.
  name: NiCE Incontactapi API
  phrasing_intents:
  - id: get_InContactAPI_services_v24_0_agents_agentid
    intent: Get an agent's profile
    question: What are the details of a specific agent?
  - id: get_InContactAPI_services_v7_0_tags
    intent: List tags
    question: What tags are available for categorizing contacts?
  - id: put_incontactapi_services_v30_0_agents_AGENT_ID_custom_event
    intent: Send a custom event to an agent
    question: How do I send a custom event to a contact center agent?
  phrasing_ops: 3
  slug: nice-incontactapi-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Perform Action API from NiCE, for perform action.
  name: NiCE Perform Action API
  phrasing_intents:
  - id: post_perform_action
    intent: Initiate a voice biometric action
    question: How do I trigger a voice biometric action through the Voice Biometric Hub?
  phrasing_ops: 1
  slug: nice-perform-action-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Result API from NiCE, for result.
  name: NiCE Result API
  phrasing_intents:
  - id: get_result
    intent: Poll for voice biometric results
    question: How do I fetch voice biometric results from the Voice Biometric Hub?
  phrasing_ops: 1
  slug: nice-result-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Segments API from NiCE, for segments.
  name: NiCE Segments API
  phrasing_intents:
  - id: post_segments
    intent: Request a bulk download of segments
    question: How do I request a large export of segments data?
  phrasing_ops: 1
  slug: nice-segments-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The Status API from NiCE, for status.
  name: NiCE Status API
  phrasing_intents:
  - id: get_status_requestid
    intent: Check the status of a transcription request
    question: Has my speech-to-text transcription finished yet?
  phrasing_ops: 1
  slug: nice-status-api
- baseURL: https://api-do72.dev.nice-incontact.com
  baseurl_source: declared
  description: The .well Known API from NiCE, for .well known.
  name: NiCE .well Known API
  phrasing_intents:
  - id: get_well_known_openid_configuration
    intent: Get the OpenID configuration
    question: Where do I find the OpenID configuration for my client?
  phrasing_ops: 1
  slug: nice-well-known-api
artifact_total: 174
asyncapis:
- description: ''
  name: Nice Webhooks
  slug: nice-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nice/agentic-access/nice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nice-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nice/finops/nice-finops.yml
  title: ''
  type: FinOps
  url: finops/nice-finops.yml
- group: operate
  href: https://artifacts.apis.io/nice/rate-limits/nice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nice-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nice/components/nice-components.yml
  title: ''
  type: Components
  url: components/nice-components.yml
- group: operate
  href: https://artifacts.apis.io/nice/changelog/nice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nice-changelog.yml
- group: design
  href: https://artifacts.apis.io/nice/conventions/nice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nice-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nice/lifecycle/nice-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nice/lifecycle/nice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nice/errors/nice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nice-problem-types.yml
- group: other
  href: https://artifacts.apis.io/nice/overlays/nice-admin-addressbook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nice-admin-addressbook-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nice/mcp/nice-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nice-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nice/mcp/nice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nice-mcp.yml
- group: build
  href: https://artifacts.apis.io/nice/integrations/nice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nice-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nice/packages/nice-packages.yml
  title: ''
  type: Packages
  url: packages/nice-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nice/plans/nice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nice/rules/nice-rules.yml
  title: ''
  type: Spectral
  url: rules/nice-rules.yml
- group: design
  href: https://artifacts.apis.io/nice/json-ld/nice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nice-context.jsonld
- group: design
  href: https://artifacts.apis.io/nice/vocabulary/nice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nice/asyncapi/nice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nice-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nice/data-model/nice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nice-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nice.com/company/trust-center
- group: auth
  href: https://artifacts.apis.io/nice/authentication/nice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nice-authentication.yml
- group: design
  href: https://artifacts.apis.io/nice/conformance/nice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nice/llms/nice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nice-llms.txt
- group: auth
  href: https://artifacts.apis.io/nice/well-known/nice-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nice-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nice/well-known/nice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nice-well-known.yml
- group: other
  href: https://artifacts.apis.io/nice/hosts/nice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nice-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nice.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nice.com/company/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/nice/security/nice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nice/security/nice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nice.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.niceincontact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.niceincontact.com/Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.niceincontact.com/Documentation/GettingStarted
- group: company
  title: ''
  type: Blog
  url: https://www.nice.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nice.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.nice-incontact.com/Content/Home.htm
- group: docs
  title: ''
  type: APIReference
  url: https://developer.niceincontact.com/API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nice-devone
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.niceincontact.com/WhatsNew
- group: operate
  title: ''
  type: FAQ
  url: https://developer.niceincontact.com/FAQ
- group: build
  title: ''
  type: SDKs
  url: https://developer.niceincontact.com/Content/sdk-docs/index.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.nice.com/company/trust-center/availability-uptime
- group: other
  title: ''
  type: Marketplace
  url: https://cxexchange.niceincontact.com/en-US/home
- group: other
  href: https://artifacts.apis.io/nice/privacy/nice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nice-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/nice/terms/nice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nice/compliance/nice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nice-compliance.yml
- group: other
  href: https://artifacts.apis.io/nice/eligibility/nice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nice/ai-preferences/nice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nice/data-license/nice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nice-data-license.yml
created: '2026-10-14'
description: NiCE (NICE Ltd., formerly styled NICE and NICE inContact) provides a Customer Experience (CX) AI platform that orchestrates human and AI agents, automates service, and empowers workforces. Its CXone cloud contact center platform spans agent assist, automation, CX analytics, digital self-service, journey orchestration and workforce engagement. Developers build on CXone through the DEVone developer portal (developer.niceincontact.com), which documents REST APIs including Admin, Agent, Authentication, Reporting, Real-Time Data, Recording, Digital Engagement and WFM, alongside SDKs and the CXexchange integration marketplace.
finops:
- has_sources: true
  method: derived
  name: NiCE Finops
  primary_unit: agent per month / per session
  service_category: ''
  slug: nice-finops
  template: false
image: https://resources.nice.com/wp-content/uploads/2025/08/NiCE-logo.jpg
json_schemas:
- name: body_1
  property_count: 1
  slug: nice-body-1
- name: body
  property_count: 2
  slug: nice-body
- name: contactActive
  property_count: 3
  slug: nice-contact-active
- name: contactCompeleted
  property_count: 3
  slug: nice-contact-compeleted
- name: Contact
  property_count: 11
  slug: nice-contact
- name: contactsActive
  property_count: 5
  slug: nice-contacts-active
- name: contactsCompeleted
  property_count: 5
  slug: nice-contacts-compeleted
- name: CreateJobResponse
  property_count: 9
  slug: nice-create-job-response
- name: CustomCardRequest
  property_count: 4
  slug: nice-custom-card-request
- name: exportRequest
  property_count: 4
  slug: nice-export-request
- name: ExportScheduleRequest
  property_count: 3
  slug: nice-export-schedule-request
- name: ExportScheduleResponse
  property_count: 3
  slug: nice-export-schedule-response
- name: ExportStatusResponse
  property_count: 4
  slug: nice-export-status-response
- name: GdprErasureRequestAdmin
  property_count: 3
  slug: nice-gdpr-erasure-request-admin
- name: GdprErasureRequestResponse
  property_count: 1
  slug: nice-gdpr-erasure-request-response
- name: GdprErasureRequest
  property_count: 2
  slug: nice-gdpr-erasure-request
- name: accessKey
  property_count: 1
  slug: nice-get-access-key-idresponse
- name: getAccessKeysResponse
  property_count: 3
  slug: nice-get-access-keys-response
- name: response
  property_count: 1
  slug: nice-get-address-books-response
- name: response
  property_count: 2
  slug: nice-get-campaign-address-books-response
- name: GetCustomCardResponse
  property_count: 2
  slug: nice-get-custom-card-response
- name: response
  property_count: 4
  slug: nice-get-skill-address-books-response
- name: GetStatusRequestidResponse
  property_count: 2
  slug: nice-get-status-requestid-response
- name: response
  property_count: 2
  slug: nice-get-team-address-books-response
- name: GetWellKnownOpenidConfigurationResponse
  property_count: 16
  slug: nice-get-well-known-openid-configuration-response
- name: HealthCheckResponse
  property_count: 2
  slug: nice-health-check-response
- name: InitiateExportRequest
  property_count: 3
  slug: nice-initiate-export-request
- name: InteractionContextDataRequest
  property_count: 5
  slug: nice-interaction-context-data-request
- name: InteractionContextRequest
  property_count: 4
  slug: nice-interaction-context-request
- name: InteractionWrapper
  property_count: 3
  slug: nice-interaction-wrapper
- name: JobInteractionsPage
  property_count: 3
  slug: nice-job-interactions-page
- name: jobResponse
  property_count: 1
  slug: nice-job-response
- name: Job
  property_count: 6
  slug: nice-job
- name: jobsResponse
  property_count: 1
  slug: nice-jobs-response
- name: MediaDownloadRequestIdResponse
  property_count: 1
  slug: nice-media-download-request-id-response
- name: MediaDownloadRequest
  property_count: 1
  slug: nice-media-download-request
- name: MediaDownloadResponse
  property_count: 6
  slug: nice-media-download-response
- name: PolicyCreationRequest
  property_count: 9
  slug: nice-policy-creation-request
- name: PolicyCreationResponse
  property_count: 5
  slug: nice-policy-creation-response
- name: PolicyInstanceRetrievalResponse
  property_count: 26
  slug: nice-policy-instance-retrieval-response
- name: PolicyInstancesActivitySearchRequest
  property_count: 2
  slug: nice-policy-instances-activity-search-request
- name: PolicyInstancesActivitySearchResponse
  property_count: 3
  slug: nice-policy-instances-activity-search-response
- name: PolicyRetrievalResponse
  property_count: 17
  slug: nice-policy-retrieval-response
- name: accessKey
  property_count: 1
  slug: nice-post-access-keys-response
- name: PostChannelsRequest
  property_count: 1
  slug: nice-post-channels-request
- name: PostContactsResponse
  property_count: 1
  slug: nice-post-contacts-response
- name: PostSegmentsResponse
  property_count: 1
  slug: nice-post-segments-response
- name: request
  property_count: 1
  slug: nice-put-address-book-dynamic-entries-request
- name: request
  property_count: 1
  slug: nice-put-address-book-entries-request
- name: SearchExportRequest
  property_count: 2
  slug: nice-search-export-request
- name: SearchExportResponse
  property_count: 5
  slug: nice-search-export-response
- name: SegmentsResponse
  property_count: 2
  slug: nice-segments-response
- name: SelfServiceSummaryGenerateRequest
  property_count: 8
  slug: nice-self-service-summary-generate-request
- name: SelfServiceSummaryRetrieveRequest
  property_count: 4
  slug: nice-self-service-summary-retrieve-request
- name: VoiceBiometricAuthActionRequest
  property_count: 4
  slug: nice-voice-biometric-auth-action-request
- name: VoiceBiometricAuthActionResponse
  property_count: 5
  slug: nice-voice-biometric-auth-action-response
- name: VoiceBiometricPrintStatusResponse
  property_count: 6
  slug: nice-voice-biometric-print-status-response
- name: VoiceBiometricResultResponse
  property_count: 7
  slug: nice-voice-biometric-result-response
jsonld:
- class_count: 5
  name: Nice Context
  property_count: 20
  slug: nice-context
layout: provider
mcp_servers:
- description: NiCE documents a Model Context Protocol endpoint for NiCE Knowledge Management (KM, the "Expert" knowledge base product). Each customer KM site exposes its own endpoint at https://<your-site>/@api/dek
  name: NiCE Knowledge Management MCP endpoint
  slug: nice-knowledge-management-mcp-endpoint
modified: '2026-11-11'
name: NiCE
nav: Providers
network: true
overview: 'NiCE publishes 152 API contracts, indexed on the [APIs.io](https://apis.io/) network as 99 APIs, including Access Keys API, Agent Messaging API, Agent Phone API, and 96 more. Tagged areas include Company, Customer Experience, Artificial Intelligence, Cloud, and Integration.


  The NiCE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NiCE''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 45 more developer resources.'
plans:
- name: NiCE Plans Pricing
  plan_count: 10
  slug: nice-plans-pricing
- name: NiCE Price Estimates
  plan_count: 0
  slug: nice-price-estimates
random_paper: 15
rate_limits:
- limit_count: 1
  name: NiCE Rate Limits
  slug: nice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NiCE API Rules
  rule_count: 56
  severity_counts:
    error: 25
    hint: 0
    info: 3
    warn: 28
  slug: nice-rules
score:
  band: exemplar
  composite: 79.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 67.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.95
  coverage:
    artifact_dirs: 44
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 61.8
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 76.2
  previous_composite: 79.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 8.3
      derived: 8
      marker_coverage: 8.0
      total: 100
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/nice/nice-2026-11-03T140215.png
security:
- kind: authentication
  name: NiCE Authentication
  slug: nice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NiCE Domain Security
  slug: nice-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: NiCE Trust Center
  slug: nice-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP
skill_count: 5
skills:
- name: handle-agent-work-item
  slug: nice-handle-agent-work-item
  url: https://artifacts.apis.io/nice/skills/nice-handle-agent-work-item.md
- name: manage-skill-agent-assignments
  slug: nice-manage-skill-agent-assignments
  url: https://artifacts.apis.io/nice/skills/nice-manage-skill-agent-assignments.md
- name: monitor-realtime-contact-center
  slug: nice-monitor-realtime-contact-center
  url: https://artifacts.apis.io/nice/skills/nice-monitor-realtime-contact-center.md
- name: run-custom-report
  slug: nice-run-custom-report
  url: https://artifacts.apis.io/nice/skills/nice-run-custom-report.md
- name: send-digital-outbound-message
  slug: nice-send-digital-outbound-message
  url: https://artifacts.apis.io/nice/skills/nice-send-digital-outbound-message.md
slug: nice
tags:
- Company
- Customer Experience
- Artificial Intelligence
- Cloud
- Integration
- Contact Center
- CCaaS
- Workforce Engagement
website: https://www.nice.com
---
