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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 44.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: An OpenRPC 1.3.2 contract for real-time control of live calls over RELAY — 8 methods (calling.dial, calling.update, calling.end, calling.ai_hold, calling.ai_unhold, calling.ai_message, calling.live_tr
  name: SignalWire Calling API (JSON-RPC)
  slug: signalwire-calling-rpc
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage SignalWire projects and subprojects.
  name: SignalWire Accounts API
  phrasing_intents:
  - id: list_accounts
    intent: List projects and subprojects
    question: Which projects and subprojects do I have access to?
  - id: create_subprojects
    intent: Create a subproject
    question: How do I create a subproject under my main project?
  - id: get_account
    intent: Get a project by ID
    question: How do I look up a project's details from its ID?
  - id: update_account
    intent: Rename a project
    question: Can I rename an existing project?
  phrasing_ops: 4
  slug: signalwire-accounts-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: 'Client-side endpoints for listing and retrieving resource addresses using [subscriber](/docs/platform/subscribers) access tokens (SAT). Intended for use with the Browser SDK to resolve addresses from '
  name: SignalWire Addresses API
  phrasing_intents:
  - id: list_resource_addresses_client
    intent: List addresses visible to the subscriber
    question: Which resource addresses can my subscriber access?
  - id: get_resource_address_client
    intent: Get one resource address by ID
    question: How do I look up a single address by its ID?
  - id: list_resource_addresses
    intent: List addresses of a resource
    question: What addresses are attached to a particular resource?
  phrasing_ops: 3
  slug: signalwire-addresses-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing SignalWire AI Agents
  name: 'SignalWire AI Agents: Custom API'
  phrasing_intents:
  - id: list_ai_agents
    intent: List AI agents
    question: Which AI agents have I created?
  - id: create_ai_agent
    intent: Create an AI agent
    question: How do I create an AI agent that answers customer questions?
  - id: list_ai_agent_addresses
    intent: List addresses of an AI agent
    question: Which phone numbers are attached to an AI agent?
  - id: get_ai_agent
    intent: Get an AI agent
    question: What prompt and name does a specific AI agent have?
  - id: update_ai_agent
    intent: Update an AI agent
    question: Can I change the prompt of an existing AI agent?
  - id: delete_ai_agent
    intent: Delete an AI agent
    question: How do I delete an AI agent I no longer use?
  phrasing_ops: 6
  slug: signalwire-ai-agents-custom-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing Dialogflow Agents
  name: 'SignalWire AI Agents: Dialogflow API'
  phrasing_intents:
  - id: list_dialogflow_agents
    intent: List Dialogflow agents
    question: Which Dialogflow agents exist in my SignalWire account?
  - id: get_dialogflow_agent
    intent: Get a Dialogflow agent
    question: How do I look up one Dialogflow agent by ID?
  - id: update_dialogflow_agent
    intent: Update a Dialogflow agent
    question: Can I change the name or voice of a Dialogflow agent?
  - id: delete_dialogflow_agent
    intent: Delete a Dialogflow agent
    question: How do I delete a Dialogflow agent?
  - id: list_dialogflow_agent_addresses
    intent: List addresses of a Dialogflow agent
    question: Which addresses are attached to a Dialogflow agent?
  phrasing_ops: 5
  slug: signalwire-ai-agents-dialogflow-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to holding a text conversation with an AI agent
  name: SignalWire AI Chat API
  phrasing_intents:
  - id: chat_methods
    intent: Hold a text conversation with an AI agent
    question: How do I send a message to an AI agent over the REST API?
  phrasing_ops: 1
  slug: signalwire-ai-chat-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Callbacks an AI agent sends to your server. The same payloads apply to every surface an agent runs on — voice calls, Amazon Bedrock agents, sidecar agents, and text conversations.
  name: SignalWire AI Webhooks API
  slug: signalwire-ai-webhooks-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage cXML applications for handling voice and messaging.
  name: SignalWire Applications API
  phrasing_intents:
  - id: list_applications
    intent: List voice and messaging applications
    question: Which voice and messaging applications are configured on my account?
  - id: create_application
    intent: Create a voice or messaging application
    question: How do I create an application that answers incoming calls?
  - id: get_application
    intent: Get a voice or messaging application
    question: What URLs does a particular application use for calls and SMS?
  - id: update_application
    intent: Update a voice or messaging application
    question: How do I change the URL a call application responds to?
  - id: delete_application
    intent: Delete a voice or messaging application
    question: How do I remove an application I no longer use?
  phrasing_ops: 5
  slug: signalwire-applications-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Search for available phone numbers to purchase.
  name: SignalWire Available Phone Numbers API
  phrasing_intents:
  - id: list_available_phone_number_resources
    intent: List available phone numbers by country
    question: Which phone numbers are available to buy in a given country?
  - id: list_available_phone_number_resources_by_country
    intent: List available phone numbers in one country
    question: What local and toll-free numbers are available in a specific country?
  - id: search_local_available_phone_numbers
    intent: Search available local phone numbers
    question: Can I find a local phone number that contains a certain area code or digits?
  - id: search_toll_free_available_phone_numbers
    intent: Find toll-free phone numbers
    question: Which toll-free numbers are available to buy?
  phrasing_ops: 4
  slug: signalwire-available-phone-numbers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing Call Flows
  name: SignalWire Call Flows API
  phrasing_intents:
  - id: list_call_flow_addresses
    intent: List addresses of a call flow
    question: Which addresses are attached to a call flow?
  - id: list_call_flow_versions
    intent: List versions of a call flow
    question: What versions exist for a call flow?
  - id: deploy_call_flow_version
    intent: Deploy a version of a call flow
    question: How do I deploy a new version of a call flow?
  - id: list_call_flows
    intent: List call flows
    question: What call flows do I have?
  - id: create_call_flow
    intent: Create a call flow
    question: How do I create a call flow from a SWML document?
  - id: get_call_flow
    intent: Get a call flow
    question: How do I look up one call flow by ID?
  - id: update_call_flow
    intent: Update a call flow
    question: How do I edit an existing call flow?
  - id: delete_call_flow
    intent: Delete a call flow
    question: How do I delete a call flow?
  phrasing_ops: 8
  slug: signalwire-call-flows-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: 'Callbacks about a call: the SWML document request sent when a call arrives, and the progress of work you started on it such as a transcription or a background audio stream.'
  name: SignalWire Calling Webhooks API
  slug: signalwire-calling-webhooks-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage voice calls and call recordings.
  name: SignalWire Calls API
  phrasing_intents:
  - id: list_all_calls
    intent: List calls in an account
    question: Which calls have been made to or from a particular number?
  - id: create_a_call
    intent: Dial a phone number
    question: How do I make an outbound phone call from my SignalWire account?
  - id: retrieve_a_call
    intent: Get a call's details
    question: What happened during a specific call?
  - id: update_a_call
    intent: Update an active call
    question: Can I change the URL handling an active call?
  - id: delete_a_call
    intent: Delete a call record
    question: Can I remove a call record from my account?
  - id: call-commands
    intent: Send commands to an active call
    question: How do I hang up an active call without deleting its record?
  phrasing_ops: 6
  slug: signalwire-calls-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Register and manage brands for 10DLC campaign registration.
  name: 'SignalWire Campaign Registry: Brands API'
  phrasing_intents:
  - id: list_brands
    intent: List registered 10DLC brands
    question: Which brands have I registered for 10DLC?
  - id: create_brand
    intent: Register a brand for 10DLC
    question: How do I register a new brand for 10DLC?
  - id: retrieve_brand
    intent: Get a registered brand
    question: What are the details of one of my registered brands?
  phrasing_ops: 3
  slug: signalwire-campaign-registry-brands-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Create and manage 10DLC campaigns for A2P messaging compliance.
  name: 'SignalWire Campaign Registry: Campaigns API'
  phrasing_intents:
  - id: list_campaigns
    intent: List a brand's 10DLC registration campaigns
    question: Which 10DLC campaigns has my brand submitted for registration?
  - id: create_campaign
    intent: Create a 10DLC registration campaign
    question: How do I register a new 10DLC campaign for my brand?
  - id: retrieve_campaign
    intent: Get a 10DLC campaign's details
    question: What are the details of a specific 10DLC campaign?
  - id: update_campaign
    intent: Rename a 10DLC campaign
    question: Can I rename an existing 10DLC campaign?
  phrasing_ops: 4
  slug: signalwire-campaign-registry-campaigns-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Assign and manage phone numbers within 10DLC campaigns.
  name: 'SignalWire Campaign Registry: Phone Number Assignments API'
  phrasing_intents:
  - id: list_number_assignments
    intent: List phone numbers assigned to a campaign
    question: Which phone numbers are assigned to my 10DLC campaign?
  - id: list_orders
    intent: List phone number assignment orders
    question: What number assignment orders have I placed for a campaign?
  - id: create_order
    intent: Place a phone number assignment order
    question: How do I order phone numbers for a campaign?
  - id: delete_number_assignment
    intent: Remove a phone number from a campaign
    question: How do I take a phone number off a campaign?
  - id: retrieve_order
    intent: Get a phone number assignment order
    question: What's the status of a specific number assignment order?
  phrasing_ops: 5
  slug: signalwire-campaign-registry-phone-number-assignments-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage Chat tokens.
  name: SignalWire Chat Tokens API
  phrasing_intents:
  - id: create_chat_token
    intent: Create a chat token
    question: How do I generate a chat token for a client to connect to the chat service?
  phrasing_ops: 1
  slug: signalwire-chat-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage chunks within Datasphere documents.
  name: SignalWire Chunks API
  phrasing_intents:
  - id: list_document_chunks
    intent: List chunks of a Datasphere document
    question: What chunks make up a Datasphere document?
  - id: get_document_chunk
    intent: Get one chunk of a Datasphere document
    question: How do I read a single chunk from a Datasphere document?
  - id: delete_document_chunk
    intent: Delete a chunk from a Datasphere document
    question: How do I remove a chunk from a Datasphere document?
  phrasing_ops: 3
  slug: signalwire-chunks-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage and query conference log data.
  name: SignalWire Conference Logs API
  phrasing_intents:
  - id: list_conferences
    intent: List conference logs
    question: Which conferences were logged in my account?
  phrasing_ops: 1
  slug: signalwire-conference-logs-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage participants in conference calls.
  name: SignalWire Conference Participants API
  phrasing_intents:
  - id: list_all_participants
    intent: List active participants in a conference
    question: Who is currently on my conference call?
  - id: retrieve_participant
    intent: Get one participant from a conference
    question: How do I look up a single participant by call sid?
  - id: update_participant
    intent: Mute, hold or coach a conference participant
    question: How do I mute a participant in a conference?
  - id: delete_participant
    intent: Remove a participant from a conference
    question: How do I kick a participant out of a conference?
  phrasing_ops: 4
  slug: signalwire-conference-participants-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage recordings for conference calls.
  name: SignalWire Conference Recordings API
  phrasing_intents:
  - id: list_conference_recordings
    intent: List recordings of a conference
    question: Which recordings exist for a conference call?
  - id: get_conference_recording
    intent: Get a conference recording
    question: How do I fetch the details of one conference recording?
  - id: update_conference_recording
    intent: Pause, resume or stop a conference recording
    question: How do I pause a conference recording?
  - id: delete_conference_recording
    intent: Delete a conference recording
    question: How do I delete a conference recording?
  phrasing_ops: 4
  slug: signalwire-conference-recordings-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing Conference Rooms
  name: SignalWire Conference Rooms API
  phrasing_intents:
  - id: list_conference_room_addresses
    intent: List a conference room's addresses
    question: Which dial-in numbers and URLs are set up for a conference room?
  - id: list_conference_rooms
    intent: List conference rooms
    question: What conference rooms do I have?
  - id: create_conference_room
    intent: Create a conference room
    question: How do I create a video conference room?
  - id: get_conference_room
    intent: Get a conference room
    question: What are the settings of one conference room?
  - id: update_conference_room
    intent: Update a conference room
    question: How do I change the maximum members or layout of an existing conference room?
  - id: delete_conference_room
    intent: Delete a conference room
    question: How do I delete a conference room?
  phrasing_ops: 6
  slug: signalwire-conference-rooms-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage media streams for conferences.
  name: SignalWire Conference Streams API
  phrasing_intents:
  - id: create_conference_stream
    intent: Stream a conference to a WebSocket
    question: How do I send a conference's audio to a WebSocket server?
  - id: update_conference_stream
    intent: Stop a conference stream
    question: How do I stop a conference stream I already created?
  phrasing_ops: 2
  slug: signalwire-conference-streams-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage conference tokens
  name: SignalWire Conference Tokens API
  phrasing_intents:
  - id: get_conference_token
    intent: Get a conference token
    question: How do I look up one conference token by ID?
  - id: reset_conference_token
    intent: Reset a conference token
    question: How do I rotate a conference token's secret?
  - id: list_conference_tokens
    intent: List a conference's tokens
    question: Which conference tokens exist for a video conference?
  phrasing_ops: 3
  slug: signalwire-conference-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage conference calls.
  name: SignalWire Conferences API
  phrasing_intents:
  - id: list_all_conferences
    intent: List conference rooms
    question: Which conference rooms exist in my account?
  - id: retrieve_conference
    intent: Get a conference room
    question: What is the status of one conference room?
  - id: update_conference
    intent: Update a conference room
    question: How do I end a conference by setting its status to completed?
  phrasing_ops: 3
  slug: signalwire-conferences-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing cXML Applications
  name: SignalWire cXML Applications API
  phrasing_intents:
  - id: list_cxml_applications
    intent: List cXML applications
    question: Which cXML applications are configured for my account?
  - id: get_cxml_application
    intent: Get a cXML application
    question: How do I look up one cXML application by ID?
  - id: update_cxml_application
    intent: Update a cXML application
    question: How do I change the voice URL on an existing cXML application?
  - id: delete_cxml_application
    intent: Delete a cXML application
    question: How do I remove a cXML application I no longer use?
  - id: list_cxml_application_addresses
    intent: List addresses of a cXML application
    question: Which addresses are associated with a cXML application?
  phrasing_ops: 5
  slug: signalwire-cxml-applications-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage cXML scripts for storing XML instructions.
  name: SignalWire CXML Scripts API
  phrasing_intents:
  - id: list_cxml_scripts
    intent: List cXML scripts in the legacy API
    question: Which cXML scripts are defined in my legacy account?
  - id: create_cxml_script
    intent: Create a cXML script in the legacy API
    question: How do I add a new cXML script to my account?
  - id: retrieve_cxml_script
    intent: Get a cXML script in the legacy API
    question: What does a specific cXML script contain?
  - id: update_cxml_script
    intent: Update a cXML script in the legacy API
    question: How do I change the name or contents of a cXML script?
  - id: delete_cxml_script
    intent: Delete a cXML script in the legacy API
    question: How do I remove a cXML script from my account?
  - id: getApiFabricResourcesCxmlScripts
    intent: List cXML scripts in the Fabric API
    question: Which cXML scripts exist in the Fabric API?
  - id: postApiFabricResourcesCxmlScripts
    intent: Create a cXML script in the Fabric API
    question: How do I create a cXML script through the Fabric API?
  - id: get_cxml_script
    intent: Get a cXML script in the Fabric API
    question: What does a Fabric cXML script contain?
  phrasing_ops: 11
  slug: signalwire-cxml-scripts-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing cXML Webhooks
  name: SignalWire cXML Webhook API
  phrasing_intents:
  - id: list_cxml_webhooks
    intent: List cXML webhooks
    question: Which cXML webhooks are configured for my account?
  - id: create_cxml_webhook
    intent: Create a cXML webhook
    question: How do I send cXML requests to my own server?
  - id: list_cxml_webhook_addresses
    intent: List addresses of a cXML webhook
    question: What addresses are attached to a cXML webhook?
  - id: get_cxml_webhook
    intent: Get a cXML webhook
    question: How do I look up one cXML webhook by ID?
  - id: update_cxml_webhook
    intent: Update a cXML webhook
    question: How do I change the URL of an existing cXML webhook?
  - id: delete_cxml_webhook
    intent: Delete a cXML webhook
    question: How do I remove a cXML webhook?
  phrasing_ops: 6
  slug: signalwire-cxml-webhook-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage Datasphere documents.
  name: SignalWire Documents API
  phrasing_intents:
  - id: list_documents
    intent: List Datasphere documents
    question: Which documents are stored in my Datasphere?
  - id: create_document
    intent: Create a Datasphere document
    question: How do I add a new document to Datasphere?
  - id: search_documents
    intent: Search Datasphere documents
    question: Can I find Datasphere documents by keyword?
  - id: get_document
    intent: Get a Datasphere document
    question: How do I read the content of one Datasphere document?
  - id: update_document
    intent: Update a Datasphere document's tags
    question: How do I change the tags on a Datasphere document?
  - id: delete_document
    intent: Delete a Datasphere document
    question: How do I remove a document from Datasphere?
  phrasing_ops: 6
  slug: signalwire-documents-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to managing Domain Applications
  name: SignalWire Domain Applications API
  phrasing_intents:
  - id: assign_resource_domain_application
    intent: Assign a resource to a domain application
    question: How do I route inbound calls to a resource by assigning a domain application?
  phrasing_ops: 1
  slug: signalwire-domain-applications-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage E911 addresses for regulatory compliance and phone number provisioning.
  name: SignalWire E911 Addresses API
  phrasing_intents:
  - id: list_addresses
    intent: List E911 addresses
    question: Which emergency addresses have I saved for my numbers?
  - id: create_address
    intent: Create an E911 address
    question: How do I register an emergency address for a phone number?
  - id: get_address
    intent: Get an E911 address
    question: What details are stored for one emergency address?
  - id: update_address
    intent: Update an E911 address
    question: Can I change the occupant name on an emergency address?
  - id: delete_address
    intent: Delete an E911 address
    question: Can I permanently remove an emergency address?
  phrasing_ops: 5
  slug: signalwire-e911-addresses-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to accessing fax logs
  name: SignalWire Fax Logs API
  phrasing_intents:
  - id: list_fax_logs
    intent: List fax logs
    question: Which fax jobs have been sent or received?
  - id: get_fax_log
    intent: Get a fax log
    question: What status did a particular fax job have?
  phrasing_ops: 2
  slug: signalwire-fax-logs-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage fax media files.
  name: SignalWire Fax Media API
  phrasing_intents:
  - id: list_all_fax_media
    intent: List media files attached to a fax
    question: What pages of media files were attached to a fax?
  - id: retrieve_medias
    intent: Get one media file from a fax
    question: How do I fetch a single media file from a fax?
  - id: delete_fax_media
    intent: Delete a media file from a fax
    question: Can I delete a media file attached to a fax?
  phrasing_ops: 3
  slug: signalwire-fax-media-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Send and manage faxes.
  name: SignalWire Faxes API
  phrasing_intents:
  - id: list_all_faxes
    intent: List faxes sent from an account
    question: What faxes have I sent to a particular number?
  - id: send_fax
    intent: Send a fax
    question: How do I send a document as a fax to a phone number?
  - id: retrieve_fax
    intent: Get the details of one fax
    question: What status is a specific fax in?
  - id: update_fax
    intent: Cancel a queued fax
    question: How do I cancel a fax that's still sitting in the queue?
  - id: delete_fax
    intent: Delete a fax
    question: Can I delete a fax that is still in progress?
  phrasing_ops: 5
  slug: signalwire-faxes-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing FreeSWITCH Connectors
  name: SignalWire FreeSWITCH Connector API
  phrasing_intents:
  - id: list_freeswitch_connectors
    intent: List FreeSWITCH connectors
    question: Which FreeSWITCH connectors are available in my Fabric account?
  - id: create_freeswitch_connector
    intent: Create a FreeSWITCH connector
    question: How do I connect a FreeSWITCH server to Fabric?
  - id: get_freeswitch_connector
    intent: Get a FreeSWITCH connector
    question: What is the caller ID and send-as setting of a FreeSWITCH connector?
  - id: update_freeswitch_connector
    intent: Update a FreeSWITCH connector
    question: Can I change the caller ID on a FreeSWITCH connector?
  - id: delete_freeswitch_connector
    intent: Delete a FreeSWITCH connector
    question: How do I remove a FreeSWITCH connector I no longer use?
  - id: list_freeswitch_connector_addresses
    intent: List addresses of a FreeSWITCH connector
    question: Which addresses are associated with a FreeSWITCH connector?
  phrasing_ops: 6
  slug: signalwire-freeswitch-connector-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Import phone numbers hosted elsewhere into your SignalWire Space.
  name: SignalWire Imported Phone Numbers API
  phrasing_intents:
  - id: create_imported_phone_number
    intent: Import a phone number you already own
    question: How do I import a phone number I already own into my SignalWire Space?
  - id: postApiRelayRestImportedPhoneNumbers
    intent: Import a phone number hosted elsewhere
    question: Can I import a number I host outside SignalWire into my Space?
  phrasing_ops: 2
  slug: signalwire-imported-phone-numbers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage phone numbers in your project.
  name: SignalWire Incoming Phone Numbers API
  phrasing_intents:
  - id: list_incoming_phone_numbers
    intent: List incoming phone numbers
    question: Which phone numbers are incoming in my SignalWire account?
  - id: create_incoming_phone_number
    intent: Purchase an incoming phone number
    question: How do I buy a new incoming phone number for SMS and calls?
  - id: retrieve_incoming_phone_number
    intent: Get an incoming phone number
    question: What are the settings of one incoming phone number?
  - id: update_incoming_phone_number
    intent: Update an incoming phone number
    question: How do I change the SMS URL on an existing incoming number?
  - id: delete_incoming_phone_number
    intent: Release an incoming phone number
    question: How do I release an incoming phone number I no longer need?
  phrasing_ops: 5
  slug: signalwire-incoming-phone-numbers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to accessing message logs
  name: SignalWire Message Logs API
  phrasing_intents:
  - id: list_message_logs
    intent: List messaging logs
    question: How do I see the text message logs for a number?
  - id: get_message_log
    intent: Get a messaging log
    question: How do I look up one text message log by ID?
  phrasing_ops: 2
  slug: signalwire-message-logs-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage media files attached to messages.
  name: SignalWire Message Media API
  phrasing_intents:
  - id: list_media
    intent: List media attached to a message
    question: Which images or files are attached to a text message?
  - id: retrieve_media
    intent: Get one media file from a message
    question: How do I download a single attachment from a message?
  - id: delete_message_media
    intent: Delete an attachment from a message
    question: Can I remove a photo from a message before it is sent?
  phrasing_ops: 3
  slug: signalwire-message-media-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Send and manage SMS/MMS messages.
  name: SignalWire Messages API
  phrasing_intents:
  - id: list_messages
    intent: List messages in an account
    question: How do I see all the messages sent or received in my account?
  - id: create_message
    intent: Send a text message
    question: How do I send a customer a text message from my project?
  - id: retrieve_message
    intent: Get a single message
    question: What is the status and body of one specific message?
  - id: update_message
    intent: Redact a sent message's body
    question: Can I erase the text of a message after it has been sent?
  - id: delete_message
    intent: Delete a message
    question: Can I delete a message that is still queued?
  - id: postApiMessagingMessages
    intent: Send a WhatsApp message
    question: How do I send a WhatsApp message from a WhatsApp number?
  - id: patchApiMessagingMessagesByMessageId
    intent: Redact a WhatsApp message's body
    question: Can I redact the text of a WhatsApp message after it was sent?
  phrasing_ops: 7
  slug: signalwire-messages-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: 'Callbacks about a message: the SWML document request sent when a message arrives, delivery state for messages you send, and 10DLC registration state.'
  name: SignalWire Messaging Webhooks API
  slug: signalwire-messaging-webhooks-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Multi-factor authentication adds security to your application by requesting a user to be verified via voice or via text message. It can also be used for One Time Password flows (OTP).
  name: SignalWire Multi-Factor Authentication API
  phrasing_intents:
  - id: request_mfa_call
    intent: Call a user with an MFA code
    question: How do I send a one-time password to a user by phone call?
  - id: request_mfa_sms
    intent: Text a user with an MFA code
    question: Can I send a one-time password to a user by text message?
  - id: verify_mfa_token
    intent: Verify an MFA code
    question: How do I check that the code a user gave me matches the one I sent?
  phrasing_ops: 3
  slug: signalwire-multi-factor-authentication-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage phone number memberships within number groups.
  name: SignalWire Number Group Membership API
  phrasing_intents:
  - id: retrieve_number_group_membership
    intent: Get a number group membership
    question: Which phone number is a member of a given number group membership?
  - id: delete_number_group_membership
    intent: Remove a number from a group
    question: How do I take a phone number out of a number group?
  - id: list_number_group_memberships
    intent: List numbers in a number group
    question: What phone numbers are in a number group?
  - id: create_number_group_membership
    intent: Add a number to a number group
    question: How do I add a phone number to a number group?
  phrasing_ops: 4
  slug: signalwire-number-group-membership-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage number groups for organizing phone numbers.
  name: SignalWire Number Groups API
  phrasing_intents:
  - id: list_number_groups
    intent: List number groups
    question: Which number groups do I have set up for my phone numbers?
  - id: create_number_group
    intent: Create a number group
    question: How do I group a set of phone numbers together?
  - id: retrieve_number_group
    intent: Get a number group
    question: What are the details of one number group?
  - id: update_number_group
    intent: Update a number group
    question: How do I rename an existing number group?
  - id: delete_number_group
    intent: Delete a number group
    question: How do I remove a number group I no longer use?
  phrasing_ops: 5
  slug: signalwire-number-groups-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Look up information about phone numbers.
  name: SignalWire Phone Number Lookup API
  phrasing_intents:
  - id: lookup_phone_number
    intent: Look up a phone number's validity and carrier
    question: Is this phone number valid and formatted correctly?
  phrasing_ops: 1
  slug: signalwire-phone-number-lookup-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage phone numbers for your SignalWire project.
  name: SignalWire Phone Numbers API
  phrasing_intents:
  - id: list_phone_numbers
    intent: List my phone numbers
    question: Which phone numbers do I own in SignalWire?
  - id: purchase_phone_number
    intent: Buy a phone number
    question: How do I buy a new phone number for my project?
  - id: search_available_phone_numbers
    intent: Search available phone numbers
    question: What local phone numbers are still available to buy?
  - id: retrieve_phone_number
    intent: Get a phone number's details
    question: What are the current settings of one of my phone numbers?
  - id: update_phone_number
    intent: Update a phone number's settings
    question: How do I change the call handler on a phone number?
  - id: release_phone_number
    intent: Release a phone number
    question: How do I release a phone number I no longer need?
  - id: assign_e911_address
    intent: Assign an E911 address to a number
    question: How do I assign an emergency address to a phone number?
  - id: remove_e911_address
    intent: Remove a phone number's E911 address
    question: How do I remove the emergency address from a phone number?
  phrasing_ops: 8
  slug: signalwire-phone-numbers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to managing Phone Routes
  name: SignalWire Phone Routes API
  phrasing_intents:
  - id: assign_resource_phone_route
    intent: Assign a resource to a phone route
    question: How do I route inbound calls to a specific resource?
  phrasing_ops: 1
  slug: signalwire-phone-routes-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage API tokens for authentication.
  name: SignalWire Project Tokens API
  phrasing_intents:
  - id: create_token
    intent: Create an API token for a project
    question: How do I generate an API token for my SignalWire project?
  - id: update_token
    intent: Rename or change an API token's permissions
    question: Can I change the permissions of an existing API token?
  - id: delete_token
    intent: Delete an API token
    question: How do I revoke an API token I no longer need?
  phrasing_ops: 3
  slug: signalwire-project-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage projects and subprojects under the authenticated root project.
  name: SignalWire Projects API
  phrasing_intents:
  - id: list_projects
    intent: List projects and subprojects
    question: Which projects and subprojects sit under my root project?
  - id: create_subproject
    intent: Create a subproject
    question: How do I create a subproject under my root project?
  - id: get_project
    intent: Retrieve a project
    question: What settings does a particular project have?
  - id: update_project
    intent: Update a project's settings
    question: Can I rename a project or change its settings?
  - id: delete_subproject
    intent: Delete a subproject
    question: How do I delete a subproject?
  - id: rotate_signing_key
    intent: Rotate a project's signing key
    question: How do I rotate a project's signing key?
  phrasing_ops: 6
  slug: signalwire-projects-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing PubSub Tokens
  name: SignalWire PubSub Tokens API
  phrasing_intents:
  - id: create_token
    intent: Create a PubSub access token
    question: How do I generate a token for a client to connect to the PubSub service?
  phrasing_ops: 1
  slug: signalwire-pubsub-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage members in call queues.
  name: SignalWire Queue Members API
  phrasing_intents:
  - id: list_all_queue_members
    intent: List members waiting in a queue
    question: Who is currently waiting in a queue, oldest first?
  - id: retrieve_queue_member
    intent: Get one member of a queue
    question: What are the details of a specific call waiting in a queue?
  - id: update_queue_member
    intent: Dequeue a member and redirect them
    question: How do I take a caller out of a queue and send them to a new URL?
  - id: list_queue_members
    intent: List members of a queue (relay API)
    question: Which callers are waiting in a queue through the relay API?
  - id: retrieve_next_queue_member
    intent: Preview the next caller in a queue
    question: Who is next in line in a queue without taking them out?
  - id: getApiRelayRestQueuesByQueueIdMembersById
    intent: Get a queue member (relay API)
    question: What are the details of one caller in a queue through the relay API?
  phrasing_ops: 6
  slug: signalwire-queue-members-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage call queues.
  name: SignalWire Queues API
  phrasing_intents:
  - id: list_queues
    intent: List call queues in an account
    question: Which call queues exist in my account?
  - id: create_queue
    intent: Create a call queue
    question: How do I create a new call queue?
  - id: retrieve_queue
    intent: Get a call queue
    question: What are the details of one call queue?
  - id: update_queue
    intent: Update a call queue
    question: How do I rename an existing call queue?
  - id: delete_queue
    intent: Delete a call queue
    question: How do I delete a call queue?
  - id: getApiRelayRestQueues
    intent: List queues via the API Relay REST endpoint
    question: Can I list my queues with the API Relay REST endpoint?
  - id: postApiRelayRestQueues
    intent: Create a queue via the API Relay REST endpoint
    question: How do I create a queue with the API Relay REST endpoint?
  - id: get_queue
    intent: Get a queue via the API Relay REST endpoint
    question: Can I fetch one queue by ID with the API Relay REST endpoint?
  phrasing_ops: 10
  slug: signalwire-queues-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage transcriptions of recordings.
  name: SignalWire Recording Transcriptions API
  phrasing_intents:
  - id: list_transcriptions
    intent: List recording transcriptions
    question: Which recordings have been transcribed in my account?
  - id: retrieve_transcription
    intent: Get a recording transcription
    question: What does a specific transcription say?
  - id: delete_transcription
    intent: Delete a recording transcription
    question: How do I remove a transcription I no longer need?
  phrasing_ops: 3
  slug: signalwire-recording-transcriptions-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage call recordings.
  name: SignalWire Recordings API
  phrasing_intents:
  - id: create_recording
    intent: Start recording a call
    question: How do I record a phone call from the moment it starts?
  - id: update_recording
    intent: Pause, resume or stop a recording
    question: How do I pause a recording that is already in progress?
  - id: list_recordings
    intent: List call recordings
    question: Which recordings were made on a particular call?
  - id: retrieve_recording
    intent: Get a recording's media or metadata
    question: How do I download the audio file of a recording?
  - id: delete_recording
    intent: Delete a recording
    question: How do I delete a call recording I no longer need?
  - id: list_call_recordings
    intent: List recordings via the Relay API
    question: Can I list all my recordings using the older Relay API?
  - id: get_call_recording
    intent: Get a recording via the Relay API
    question: How do I fetch one recording's details through the Relay API?
  - id: delete_call_recording
    intent: Delete a recording via the Relay API
    question: How do I delete a recording through the Relay API?
  phrasing_ops: 8
  slug: signalwire-recordings-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing Relay Applications
  name: SignalWire Relay Application API
  phrasing_intents:
  - id: list_relay_applications
    intent: List Relay applications
    question: Which Relay applications are set up for my SignalWire account?
  - id: create_relay_application
    intent: Create a Relay application
    question: How do I create a new Relay application for my account?
  - id: get_relay_application
    intent: Get a Relay application
    question: How do I look up one Relay application by ID?
  - id: update_relay_application
    intent: Update a Relay application
    question: Can I change the topic of an existing Relay application?
  - id: delete_relay_application
    intent: Delete a Relay application
    question: How do I delete a Relay application?
  - id: list_relay_application_addresses
    intent: List addresses on a Relay application
    question: Which phone numbers are attached to a Relay application?
  phrasing_ops: 6
  slug: signalwire-relay-application-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing Resources
  name: SignalWire Resources API
  phrasing_intents:
  - id: list_resources
    intent: List Fabric resources
    question: Which Fabric resources do I have?
  - id: get_resource
    intent: Get a Fabric resource
    question: How do I look up one Fabric resource by ID?
  - id: delete_resource
    intent: Delete a Fabric resource
    question: How do I delete a Fabric resource?
  phrasing_ops: 3
  slug: signalwire-resources-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage room recordings
  name: SignalWire Room Recordings API
  phrasing_intents:
  - id: list_room_recordings
    intent: List room recordings
    question: Which video recordings of my rooms exist?
  - id: get_room_recording
    intent: Get a room recording
    question: How do I get the details of one room recording?
  - id: delete_room_recording
    intent: Delete a room recording
    question: How do I delete a room recording?
  - id: list_room_recording_events
    intent: List events of a room recording
    question: What happened during a recorded room session?
  phrasing_ops: 4
  slug: signalwire-room-recordings-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage room sessions
  name: SignalWire Room Sessions API
  phrasing_intents:
  - id: list_room_sessions
    intent: List video room sessions
    question: Which video room sessions have been recorded?
  - id: get_room_session
    intent: Get a video room session
    question: How do I look up one video room session by ID?
  - id: list_room_session_events
    intent: List events for a room session
    question: What events happened during a video room session?
  - id: list_room_session_members
    intent: List members of a room session
    question: Who joined a video room session?
  - id: list_room_session_recordings
    intent: List recordings of a room session
    question: Where are the recordings of a video room session?
  phrasing_ops: 5
  slug: signalwire-room-sessions-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage room tokens
  name: SignalWire Room Tokens API
  phrasing_intents:
  - id: create_room_token
    intent: Generate a token to join a video room
    question: How do I let a participant join a video room with a token?
  phrasing_ops: 1
  slug: signalwire-room-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage video rooms
  name: SignalWire Rooms API
  phrasing_intents:
  - id: create_room
    intent: Create a video room
    question: How do I create a video room for a meeting?
  - id: list_rooms
    intent: List video rooms
    question: Which video rooms exist in my account?
  - id: get_room
    intent: Get a video room
    question: What are the settings of a specific video room?
  - id: update_room
    intent: Update a video room
    question: How do I change the maximum number of members in a room?
  - id: delete_room
    intent: Delete a video room
    question: How do I delete a video room I no longer need?
  - id: get_room_by_name
    intent: Get a video room by name
    question: Can I look up a room using its name instead of its ID?
  phrasing_ops: 6
  slug: signalwire-rooms-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage short codes for SMS and MMS messaging.
  name: SignalWire Short Codes API
  phrasing_intents:
  - id: list_short_codes
    intent: List short codes
    question: Which short codes do I have for SMS and MMS?
  - id: retrieve_short_code
    intent: Get a short code
    question: What is the message handler of a particular short code?
  - id: update_short_code
    intent: Update a short code's message handler
    question: How do I change the message handler of a short code?
  phrasing_ops: 3
  slug: signalwire-short-codes-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing SIP Addresses — the SIP configuration (username, Domain, codecs, ciphers, encryption, IP authentication, registration password) for the resource that handles c
  name: SignalWire SIP Addresses API
  phrasing_intents:
  - id: list_sip_addresses
    intent: List SIP addresses
    question: Which SIP addresses are configured in my project?
  - id: create_sip_address
    intent: Create a SIP address
    question: How do I create a SIP address that forwards calls to a phone number?
  - id: get_sip_address
    intent: Get a SIP address
    question: What username, codecs and encryption does a specific SIP address use?
  - id: update_sip_address
    intent: Update a SIP address
    question: Can I change the codecs or encryption on an existing SIP address?
  - id: delete_sip_address
    intent: Delete a SIP address
    question: How do I stop calls going to a SIP address by deleting it?
  phrasing_ops: 5
  slug: signalwire-sip-addresses-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage SIP credentials for authenticating SIP endpoints.
  name: SignalWire SIP Credentials API
  phrasing_intents:
  - id: list_sip_credentials
    intent: List SIP credentials
    question: Which SIP credentials are configured for my SIP endpoints?
  - id: create_sip_credential
    intent: Create a SIP credential
    question: How do I create a SIP endpoint with a username and caller ID?
  - id: get_sip_credential
    intent: Get a SIP credential
    question: What are the settings of one SIP credential?
  - id: update_sip_credential
    intent: Update a SIP credential
    question: How do I change the caller ID on an existing SIP credential?
  - id: delete_sip_credential
    intent: Delete a SIP credential
    question: How do I remove a SIP credential?
  - id: list_sip_credential_addresses
    intent: List addresses assigned to a SIP credential
    question: Which addresses are assigned to a SIP credential?
  - id: assign_resource_to_sip_credential
    intent: Assign a resource to a SIP credential
    question: How do I route inbound calls on a SIP endpoint to a resource?
  phrasing_ops: 7
  slug: signalwire-sip-credentials-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage SIP endpoints for voice communication. Use SIP Credentials for new integrations.
  name: SignalWire SIP Endpoints (Legacy) API
  phrasing_intents:
  - id: list_sip_endpoints
    intent: List SIP endpoints
    question: Which SIP endpoints do I have configured for inbound calls?
  - id: create_sip_endpoint
    intent: Create a SIP endpoint
    question: How do I set up a new SIP endpoint for inbound calls?
  - id: retrieve_sip_endpoint
    intent: Get a SIP endpoint
    question: What are the settings of one SIP endpoint?
  - id: update_sip_endpoint
    intent: Update a SIP endpoint
    question: Can I change the password or caller ID of an existing SIP endpoint?
  - id: delete_sip_endpoint
    intent: Delete a SIP endpoint
    question: How do I permanently remove a SIP endpoint?
  phrasing_ops: 5
  slug: signalwire-sip-endpoints-legacy-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing SIP Gateways
  name: SignalWire SIP Gateway API
  phrasing_intents:
  - id: list_sip_gateways
    intent: List SIP gateways
    question: Which SIP gateways are configured in my SignalWire project?
  - id: create_sip_gateway
    intent: Create a SIP gateway
    question: How do I dial external SIP entities through a SIP gateway?
  - id: get_sip_gateway
    intent: Get a SIP gateway
    question: What URI and encryption settings does a SIP gateway have?
  - id: update_sip_gateway
    intent: Update a SIP gateway
    question: Can I change the URI or codecs of an existing SIP gateway?
  - id: delete_sip_gateway
    intent: Delete a SIP gateway
    question: How do I remove a SIP gateway I no longer use?
  - id: list_sip_gateway_addresses
    intent: List addresses of a SIP gateway
    question: Which Fabric addresses are tied to a SIP gateway?
  phrasing_ops: 6
  slug: signalwire-sip-gateway-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage SIP profile settings.
  name: SignalWire SIP Profile API
  phrasing_intents:
  - id: retrieve_sip_profile
    intent: Get SIP profile settings
    question: What codecs and ciphers does my SIP profile support?
  - id: update_sip_profile
    intent: Update SIP profile settings
    question: How do I change the default codecs on my SIP profile?
  phrasing_ops: 2
  slug: signalwire-sip-profile-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage domain applications for call handling configuration.
  name: SignalWire Space Domain Applications API
  phrasing_intents:
  - id: list_domain_applications
    intent: List domain applications
    question: Which domain applications handle calls in my account?
  - id: create_domain_application
    intent: Create a domain application
    question: How do I create a domain application for inbound calls?
  - id: retrieve_domain_application
    intent: Get a domain application
    question: What call handling settings does a specific domain application use?
  - id: update_domain_application
    intent: Update a domain application
    question: Can I change the call handler of an existing domain application?
  - id: delete_domain_application
    intent: Delete a domain application
    question: How do I permanently remove a domain application?
  phrasing_ops: 5
  slug: signalwire-space-domain-applications-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage media streams for calls.
  name: SignalWire Streams API
  phrasing_intents:
  - id: create_stream
    intent: Stream audio from a call to a WebSocket
    question: How do I send a live audio stream from a phone call to my own WebSocket server?
  - id: update_stream
    intent: Stop or pause a call stream
    question: How do I stop an inbound or outbound stream on a call?
  - id: list_conference_streams
    intent: List streams of a video conference
    question: Which streams are currently active in a video conference?
  - id: create_conference_stream
    intent: Stream a video conference to an RTMP server
    question: How do I broadcast a video conference to an RTMP server?
  - id: list_room_streams
    intent: List streams of a video room
    question: Which streams are running in a video room?
  - id: create_room_stream
    intent: Stream a video room to an RTMP server
    question: How do I stream a video room to an RTMP server?
  - id: get_stream
    intent: Get a video stream
    question: What URL and status does a video stream have?
  - id: putApiVideoStreamsById
    intent: Change a video stream's RTMP URL
    question: How do I point an existing video stream at a different RTMP server?
  phrasing_ops: 9
  slug: signalwire-streams-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing [Subscriber](/docs/platform/subscribers) SIP Endpoints.
  name: SignalWire Subscriber SIP Credentials API
  phrasing_intents:
  - id: list_subscriber_sip_credentials
    intent: List SIP credentials for a subscriber
    question: What SIP credentials are set up for my subscriber?
  - id: create_subscriber_sip_credential
    intent: Create a SIP credential for a subscriber
    question: How do I add SIP credentials so my subscriber can make calls?
  - id: get_subscriber_sip_credential
    intent: Get a SIP credential for a subscriber
    question: What username and password are set on a specific SIP endpoint?
  - id: update_subscriber_sip_credential
    intent: Update a SIP credential for a subscriber
    question: Can I rotate the password on an existing SIP endpoint?
  - id: delete_subscriber_sip_credential
    intent: Delete a SIP credential for a subscriber
    question: How do I remove a SIP endpoint from a subscriber?
  phrasing_ops: 5
  slug: signalwire-subscriber-sip-credentials-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing [Subscriber](/docs/platform/subscribers) tokens.
  name: SignalWire Subscriber Tokens API
  phrasing_intents:
  - id: create_guest_embed_token
    intent: Create a guest embed token for a C2C widget
    question: How do I let a guest call through my Click-to-Call embed without a full account?
  - id: create_subscriber_guest_token
    intent: Create a guest token for a Fabric address
    question: Can I let a guest subscriber call a specific Fabric address?
  - id: create_subscriber_invite_token
    intent: Create an invite token for a subscriber address
    question: How do I invite a user to a subscriber address with a token?
  - id: create_subscriber_token
    intent: Create a subscriber access token
    question: How do I issue a subscriber access token for a user?
  - id: refresh_subscriber_token
    intent: Refresh a subscriber access token
    question: How do I get a new subscriber access token from a refresh token?
  phrasing_ops: 5
  slug: signalwire-subscriber-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing [Subscribers](/docs/platform/subscribers).
  name: SignalWire Subscribers API
  phrasing_intents:
  - id: list_subscribers
    intent: List subscribers
    question: Which subscribers are set up in my SignalWire account?
  - id: create_subscriber
    intent: Create a subscriber
    question: How do I add a new subscriber to my account?
  - id: get_subscriber
    intent: Get a subscriber
    question: What are the details of one subscriber?
  - id: update_subscriber
    intent: Update a subscriber
    question: How do I change an existing subscriber's details?
  - id: delete_subscriber
    intent: Delete a subscriber
    question: How do I remove a subscriber from my account?
  - id: list_subscriber_addresses
    intent: List a subscriber's addresses
    question: What addresses are registered to a subscriber?
  phrasing_ops: 6
  slug: signalwire-subscribers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing SWML Scripts
  name: SignalWire SWML Scripts API
  phrasing_intents:
  - id: list_swml_scripts
    intent: List SWML scripts
    question: Which SWML scripts are available for my SignalWire account?
  - id: create_swml_script
    intent: Create a SWML script
    question: How do I create a new SWML script for IVR or messaging?
  - id: get_swml_script
    intent: Get a SWML script
    question: What does a specific SWML script contain?
  - id: update_swml_script
    intent: Update a SWML script
    question: How do I change the content of an existing SWML script?
  - id: delete_swml_script
    intent: Delete a SWML script
    question: How do I delete a SWML script I no longer use?
  - id: list_swml_script_addresses
    intent: List addresses used by a SWML script
    question: Which addresses are associated with a SWML script?
  phrasing_ops: 6
  slug: signalwire-swml-scripts-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to creating & managing SWML Webhooks
  name: SignalWire SWML Webhook API
  phrasing_intents:
  - id: list_swml_webhooks
    intent: List SWML webhooks
    question: Which SWML webhooks are configured for my account?
  - id: create_swml_webhook
    intent: Create an SWML webhook
    question: How do I create a webhook that fetches SWML for inbound calls?
  - id: get_swml_webhook
    intent: Get an SWML webhook
    question: What URL and status callback does a given SWML webhook use?
  - id: update_swml_webhook
    intent: Update an SWML webhook
    question: Can I change the primary URL of an existing SWML webhook?
  - id: delete_swml_webhook
    intent: Delete an SWML webhook
    question: How do I remove an SWML webhook I no longer need?
  - id: list_swml_webhook_addresses
    intent: List addresses on an SWML webhook
    question: Which addresses are associated with a particular SWML webhook?
  phrasing_ops: 6
  slug: signalwire-swml-webhook-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage API tokens for authentication.
  name: SignalWire Tokens API
  phrasing_intents:
  - id: create_token
    intent: Generate a project API token
    question: How do I get an API token to authenticate requests to my SignalWire project?
  - id: update_token
    intent: Rename or change a project token's permissions
    question: Can I rotate the permissions on an existing project token?
  - id: delete_token
    intent: Delete a project API token
    question: How do I revoke a leaked project API token?
  phrasing_ops: 3
  slug: signalwire-tokens-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage verified caller IDs for phone numbers not purchased through SignalWire.
  name: SignalWire Verified Caller ID API
  phrasing_intents:
  - id: list_verified_caller_ids
    intent: List verified caller IDs
    question: Which phone numbers have I verified for caller ID?
  - id: create_verified_caller_id
    intent: Request verification for a caller ID
    question: How do I get a phone number verified for caller ID?
  - id: retrieve_verified_caller_id
    intent: Get a verified caller ID
    question: What name and status does a verified caller ID have?
  - id: update_verified_caller_id
    intent: Change a verified caller ID's name
    question: Can I change the name shown on a verified caller ID?
  - id: delete_verified_caller_id
    intent: Delete a verified caller ID
    question: Can I remove a verified caller ID?
  - id: redial_verification_call
    intent: Redial a caller ID verification call
    question: Can I get the verification call redialed?
  - id: validate_verification_code
    intent: Submit a caller ID verification code
    question: How do I confirm the code I received for a caller ID?
  phrasing_ops: 7
  slug: signalwire-verified-caller-id-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Manage video conferences
  name: SignalWire Video Conferences API
  phrasing_intents:
  - id: create_video_conference
    intent: Create a video conference
    question: How do I create a video conference with a custom layout and recording?
  - id: list_video_conferences
    intent: List video conferences
    question: Which video conferences are scheduled to start after a certain time?
  - id: get_video_conference
    intent: Get a video conference
    question: What are the details of one video conference?
  - id: update_video_conference
    intent: Update a video conference
    question: How do I change the layout or size of an existing video conference?
  - id: delete_video_conference
    intent: Delete a video conference
    question: How do I delete a video conference?
  phrasing_ops: 5
  slug: signalwire-video-conferences-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: View video logs
  name: SignalWire Video Logs API
  phrasing_intents:
  - id: list_logs
    intent: List video logs
    question: Which video calls have been recorded?
  - id: get_log
    intent: Get a video log
    question: What happened in a specific video call?
  phrasing_ops: 2
  slug: signalwire-video-logs-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Endpoints related to accessing voice logs
  name: SignalWire Voice Logs API
  phrasing_intents:
  - id: list_voice_logs
    intent: List voice call logs
    question: Can I see the voice call logs for a specific day?
  - id: get_voice_log
    intent: Get a voice call log
    question: Can I fetch one voice call log by its ID?
  - id: list_voice_log_events
    intent: List events for a voice call log
    question: What events happened during a voice call?
  phrasing_ops: 3
  slug: signalwire-voice-logs-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: List the WhatsApp Business Accounts connected to your Space.
  name: SignalWire WhatsApp Businesses API
  phrasing_intents:
  - id: list_whatsapp_businesses
    intent: List WhatsApp Business Accounts
    question: Which WhatsApp Business Accounts are connected to my SignalWire Space?
  phrasing_ops: 1
  slug: signalwire-whatsapp-businesses-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: List and retrieve the WhatsApp numbers connected to your Space.
  name: SignalWire WhatsApp Numbers API
  phrasing_intents:
  - id: list_whatsapp_numbers
    intent: List WhatsApp numbers
    question: Which WhatsApp numbers are connected to my SignalWire Space?
  - id: retrieve_whatsapp_number
    intent: Get a WhatsApp number
    question: How do I look up one WhatsApp number by its ID?
  phrasing_ops: 2
  slug: signalwire-whatsapp-numbers-api
- baseURL: https://{space_name}.signalwire.com
  baseurl_source: declared
  description: Create and manage the Meta-approved templates required to start WhatsApp conversations.
  name: SignalWire WhatsApp Templates API
  phrasing_intents:
  - id: list_whatsapp_templates
    intent: List WhatsApp message templates
    question: Which WhatsApp message templates have I created?
  - id: create_whatsapp_template
    intent: Create a WhatsApp message template
    question: How do I submit a WhatsApp template for Meta review?
  - id: retrieve_whatsapp_template
    intent: Get a WhatsApp message template
    question: What components and status does a WhatsApp template have?
  - id: update_whatsapp_template
    intent: Update a WhatsApp template
    question: Can I change the category of a WhatsApp template that is still pending approval?
  - id: delete_whatsapp_template
    intent: Delete a WhatsApp message template
    question: Can I delete a WhatsApp template I no longer use?
  phrasing_ops: 5
  slug: signalwire-whatsapp-templates-api
artifact_total: 98
asyncapis:
- description: ''
  name: Signalwire Webhooks
  slug: signalwire-webhooks
common:
- group: other
  href: https://artifacts.apis.io/signalwire/capabilities/signalwire-capability-edges.yml
  title: SignalWire Business Capability Map
  type: CapabilityMap
  url: capabilities/signalwire-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/signalwire/overlays/signalwire-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signalwire-rest-overlay.yaml
- group: other
  href: https://artifacts.apis.io/signalwire/overlays/signalwire-compatibility-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signalwire-compatibility-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://signalwire.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signalwire.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://signalwire.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://signalwire.com/docs/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://signalwire.com/docs/platform/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.signalwire.com/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://signalwire.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signalwire
- group: build
  title: ''
  type: Postman
  url: https://signalwire.com/docs/apis#try-it-in-postman
- group: commercial
  title: ''
  type: Pricing
  url: https://signalwire.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signalwire.com/signup
- group: start
  title: ''
  type: Login
  url: https://id.signalwire.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalwire.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalwire.com/legal
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signalwire.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.signalwire.com
- group: auth
  href: https://artifacts.apis.io/signalwire/security/signalwire-trust-center.yml
  title: ''
  type: Compliance
  url: security/signalwire-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signalwire/authentication/signalwire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signalwire-authentication.yml
- group: build
  href: https://artifacts.apis.io/signalwire/packages/signalwire-packages.yml
  title: ''
  type: Packages
  url: packages/signalwire-packages.yml
- group: build
  href: https://artifacts.apis.io/signalwire/packages/signalwire-packages.yml
  title: ''
  type: SDKs
  url: packages/signalwire-packages.yml
- group: build
  href: https://artifacts.apis.io/signalwire/cli/signalwire-cli.yml
  title: ''
  type: CLI
  url: cli/signalwire-cli.yml
- group: design
  href: https://artifacts.apis.io/signalwire/components/signalwire-components.yml
  title: ''
  type: Components
  url: components/signalwire-components.yml
- group: start
  href: https://artifacts.apis.io/signalwire/sandbox/signalwire-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signalwire-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/signalwire/mcp/signalwire-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signalwire-mcp.yml
- group: build
  href: https://artifacts.apis.io/signalwire/mcp/signalwire-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/signalwire-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signalwire/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/signalwire/llms/signalwire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalwire-llms.txt
- group: agent
  href: https://artifacts.apis.io/signalwire/llms/signalwire-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signalwire-docs-llms.txt
- group: design
  href: https://artifacts.apis.io/signalwire/conventions/signalwire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signalwire-conventions.yml
- group: design
  href: https://artifacts.apis.io/signalwire/errors/signalwire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signalwire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signalwire/data-model/signalwire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signalwire-data-model.yml
- group: design
  href: https://artifacts.apis.io/signalwire/asyncapi/signalwire-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signalwire-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signalwire/conformance/signalwire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signalwire-conformance.yml
- group: design
  href: https://artifacts.apis.io/signalwire/lifecycle/signalwire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signalwire-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/signalwire/changelog/signalwire-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signalwire-changelog.yml
- group: operate
  href: https://artifacts.apis.io/signalwire/rate-limits/signalwire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signalwire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signalwire/plans/signalwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signalwire-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/signalwire/security/signalwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalwire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signalwire/security/signalwire-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signalwire-vulnerability-disclosure.yml
- group: docs
  href: https://artifacts.apis.io/signalwire/json-schema/signalwire-swml.json
  title: ''
  type: JSONSchema
  url: json-schema/signalwire-swml.json
- group: other
  href: https://artifacts.apis.io/signalwire/openapi/signalwire-calling-openrpc.yml
  title: ''
  type: OpenRPC
  url: openapi/signalwire-calling-openrpc.yml
- group: other
  href: https://artifacts.apis.io/signalwire/compliance/signalwire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signalwire-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signalwire/swml_claude_skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signalwire/signalwire-claude
created: '2026-08-27'
description: SignalWire is a Programmable Unified Communications (PUC) platform for voice, messaging, video, fax, SIP and AI voice agents, built by the team behind FreeSWITCH. It publishes two first-party OpenAPI 3.1 contracts from its public documentation repository — a 253-operation SignalWire REST API covering calling, messaging, video rooms, phone number management, Campaign Registry/10DLC, WhatsApp, Datasphere, SIP resources, subscribers, AI agents and logs, and a 79-operation Twilio-compatible Compatibility (LaML) API at /api/laml/2010-04-01 — plus an OpenRPC 1.3.2 JSON-RPC contract for live call control, a JSON Schema for SWML (SignalWire Markup Language), and 19 OpenAPI 3.1 webhook definitions covering AI/SWAIG, calling and messaging callbacks. Every request is served from a per-customer Space subdomain, {space_name}.signalwire.com, over HTTPS only.
finops:
- has_sources: true
  method: derived
  name: SignalWire Finops
  primary_unit: minute
  service_category: ''
  slug: signalwire-finops
  template: false
image: https://framerusercontent.com/images/51HrN1SGYsDuDnTD4zDO4buJMM.png
json_schemas:
- name: SWML Object
  property_count: 2
  slug: signalwire-swml
layout: provider
mcp_servers:
- description: Remote MCP server at signalwire.com; 1 tool listed.
  name: SignalWire Documentation MCP Server
  slug: signalwire-documentation-mcp-server
modified: '2026-08-27'
name: SignalWire
nav: Providers
network: true
overview: 'SignalWire publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Accounts API, Addresses API, AI Agents: Custom API, and 77 more. Tagged areas include Company, Communications, CPaaS, Voice, and Messaging.


  The SignalWire catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SignalWire''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: SignalWire Plans Pricing
  plan_count: 64
  slug: signalwire-plans-pricing
- name: SignalWire Price Estimates
  plan_count: 0
  slug: signalwire-price-estimates
random_paper: 37
rate_limits:
- limit_count: 10
  name: SignalWire Rate Limits
  slug: signalwire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: SignalWire API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 17
  slug: signalwire-rules
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.76
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.5
    catalog_earned_first_party: 24.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 37.9
    contract_quality: 66.8
    developer_ergonomics: 90.7
    discoverability: 75.0
    operational_transparency: 76.2
  previous_composite: 74.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 79
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signalwire/signalwire-2026-09-02T155435.png
security:
- kind: authentication
  name: SignalWire Authentication
  slug: signalwire-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: SignalWire Domain Security
  slug: signalwire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SignalWire Vulnerability Disclosure
  slug: signalwire-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: SignalWire Trust Center
  slug: signalwire-trust-center
  summary_line: SOC 2 Type II, PCI DSS, HIPAA
skill_count: 6
skills:
- name: signalwire
  slug: signalwire-builder
  url: https://artifacts.apis.io/signalwire/skills/signalwire-builder.md
- name: signalwire-place-call
  slug: signalwire-place-call
  url: https://artifacts.apis.io/signalwire/skills/signalwire-place-call.md
- name: signalwire-provision-number
  slug: signalwire-provision-number
  url: https://artifacts.apis.io/signalwire/skills/signalwire-provision-number.md
- name: signalwire-send-sms
  slug: signalwire-send-sms
  url: https://artifacts.apis.io/signalwire/skills/signalwire-send-sms.md
- name: swml
  slug: signalwire-swml
  url: https://artifacts.apis.io/signalwire/skills/signalwire-swml.md
- name: signalwire-video-room
  slug: signalwire-video-room
  url: https://artifacts.apis.io/signalwire/skills/signalwire-video-room.md
slug: signalwire
tags:
- Company
- Communications
- CPaaS
- Voice
- Messaging
- SMS
- Video
- WebRTC
- SIP
- Telephony
- Fax
- AI Agents
- Conversational AI
- Contact Center
website: https://signalwire.com
---
