---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: Syllable Agentic Access
  operation_count: 176
  slug: syllable-agentic-access
  summary_line: 176 operations · 98 acting
api_count: 1
apis:
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: 'Operations related to agent configuration. When a user interacts with the Syllable system, they do so by communicating with an agent. An agent is linked to a prompt, a custom message, and one or more '
  name: Syllable Agents API
  phrasing_intents:
  - id: agent_list
    intent: List agents
    question: Which AI agents have I created?
  - id: agent_create
    intent: Create an agent
    question: How do I create a new AI agent?
  - id: agent_update
    intent: Update an agent
    question: How do I change the prompt an agent uses?
  - id: agent_list_active_labels
    intent: List labels used by agents
    question: What labels are in use across my agents?
  - id: agent_get_by_id
    intent: Get an agent
    question: What prompt and variables does a specific agent use?
  - id: agent_delete
    intent: Delete an agent
    question: How do I delete an agent?
  - id: agent_get_available_voices
    intent: List agent voices
    question: Which voices can I assign to an agent?
  phrasing_ops: 7
  slug: syllable-agents-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations for testing agents with live text. These endpoints allow sending messages to an agent and receiving its responses.
  name: Syllable Agents.test API
  phrasing_intents:
  - id: send_test_message
    intent: Send a test message to an agent
    question: How do I send a test message to an agent for local testing?
  phrasing_ops: 1
  slug: syllable-agents-test-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The bridge_phrases API from Syllable — 2 operation(s) for bridge_phrases.
  name: Syllable Bridge Phrases API
  phrasing_intents:
  - id: bridge_phrases_list
    intent: List bridge phrases configs
    question: Which bridge phrases configs exist for my suborg?
  - id: bridge_phrases_create
    intent: Create a bridge phrases config
    question: How do I add a new set of default phrases for my tools?
  - id: bridge_phrases_update
    intent: Update a bridge phrases config
    question: How do I change the phrases in an existing bridge phrases config?
  - id: bridge_phrases_get_by_id
    intent: Get a bridge phrases config
    question: What phrases are in a specific bridge phrases config?
  - id: bridge_phrases_delete
    intent: Delete a bridge phrases config
    question: How do I delete a bridge phrases config?
  phrasing_ops: 5
  slug: syllable-bridge-phrases-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to channel configuration. A channel is an organization-level point of communication, like a phone number or a web chat. A channel can be associated with an agent by creating a chann
  name: Syllable Channels API
  phrasing_intents:
  - id: channels_list
    intent: List communication channels
    question: Which communication channels are configured in my organization?
  - id: channels_create
    intent: Create a communication channel
    question: How do I add a new channel for sending messages?
  - id: channels_update
    intent: Update a communication channel
    question: How do I change the config of an existing channel?
  - id: channel_targets_delete
    intent: Delete a channel target
    question: How do I remove a target from a channel?
  phrasing_ops: 4
  slug: syllable-channels-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: 'Operations related to channel target configuration. A channel target links a channel to an agent, allowing users to communicate with the agent through that channel. For more information, see [Console '
  name: Syllable Channels.targets API
  phrasing_intents:
  - id: available_targets
    intent: List available phone numbers
    question: Which phone numbers can I assign to my channels?
  - id: channel_targets_list
    intent: List channel targets
    question: Which agents are assigned to my channels?
  - id: channel_targets_create
    intent: Assign an agent to a channel target
    question: How do I route Slack messages to an AI agent through a channel?
  - id: channel_targets_get_by_id
    intent: Get a channel target
    question: What agent and mode is a specific channel target using?
  - id: channel_targets_update
    intent: Edit a channel target
    question: Can I change the agent on an existing channel target?
  phrasing_ops: 5
  slug: syllable-channels-targets-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to Twilio channel configuration.
  name: Syllable Channels.twilio API
  phrasing_intents:
  - id: channels_twilio_get_by_id
    intent: Get a Twilio channel
    question: How do I look up a Twilio channel by its ID?
  - id: channels_twilio_update
    intent: Update a Twilio channel
    question: How do I change the configuration of an existing Twilio channel?
  - id: channels_twilio_create
    intent: Create a Twilio channel
    question: How do I connect a new Twilio number as a channel?
  phrasing_ops: 3
  slug: syllable-channels-twilio-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to setting up phone numbers in Twilio for use in channels.
  name: Syllable Channels.twilio.numbers API
  phrasing_intents:
  - id: channels_twilio_numbers_a2p_compliance_check
    intent: Check a number's US A2P compliance
    question: Is a given phone number approved for US A2P messaging?
  - id: channels_twilio_numbers_add
    intent: Buy and link a Twilio number
    question: How do I buy a new phone number for my channel?
  - id: channels_twilio_numbers_update
    intent: Update a Twilio number on a channel
    question: How do I change the friendly name of a number on my channel?
  - id: channels_twilio_numbers_list
    intent: List a channel's Twilio numbers
    question: Which Twilio numbers are linked to my channel?
  phrasing_ops: 4
  slug: syllable-channels-twilio-numbers-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The conversation-config API from Syllable — 1 operation(s) for conversation-config.
  name: Syllable Conversation Config API
  phrasing_intents:
  - id: get_bridge_phrases_config
    intent: Get the bridge phrases config
    question: What bridge phrases does my agent use?
  - id: update_bridge_phrases_config
    intent: Update the bridge phrases config
    question: How do I change the bridge phrases my agent says?
  phrasing_ops: 2
  slug: syllable-conversation-config-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to conversations. A conversation is a record of messages between a user and an agent, and is composed of one or more sessions.
  name: Syllable Conversations API
  phrasing_intents:
  - id: conversations_list
    intent: List conversations
    question: Which conversations have been started since a given date?
  phrasing_ops: 1
  slug: syllable-conversations-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to custom message configuration. A custom message is a pre-configured message delivered by an agent as a greeting at the beginning of a conversation. Multiple agents can use the sam
  name: Syllable Custom Messages API
  phrasing_intents:
  - id: custom_messages_list
    intent: List custom messages
    question: Which custom messages have I saved for the agent?
  - id: custom_messages_create
    intent: Create a custom message
    question: How do I add a new custom message for the agent?
  - id: custom_messages_update
    intent: Update a custom message
    question: How do I change the text of an existing custom message?
  - id: custom_message_get_by_id
    intent: Get a custom message
    question: What text does a specific custom message contain?
  - id: custom_messages_delete
    intent: Delete a custom message
    question: How do I delete a custom message?
  phrasing_ops: 5
  slug: syllable-custom-messages-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to dashboards. Currently the API/SDK only supports fetching basic information about dashboards.
  name: Syllable Dashboards API
  phrasing_intents:
  - id: post_list_dashboard
    intent: List dashboards
    question: Which dashboards exist in my Syllable account?
  - id: post_get_dashboard
    intent: Fetch dashboard info for embedding
    question: How do I get the info for one dashboard to embed it?
  - id: post_session_events_dashboard
    intent: Get session events dashboard (deprecated)
    question: Is there a deprecated endpoint for session events?
  - id: post_session_summary_dashboard
    intent: Get session summary dashboard (deprecated)
    question: Is there a deprecated endpoint for session summaries?
  - id: post_session_transfers_dashboard
    intent: Get session transfers dashboard (deprecated)
    question: Is there a deprecated endpoint for session transfers?
  - id: post_sessions_dashboard
    intent: Get sessions dashboard (deprecated)
    question: Is there a deprecated endpoint for sessions?
  phrasing_ops: 6
  slug: syllable-dashboards-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: 'Operations related to data sources. A data source is a blob of text that can be made available to an agent''s general info tools to provide more context to the agent when generating its responses. For '
  name: Syllable Data Sources API
  phrasing_intents:
  - id: data_sources_list
    intent: List data sources
    question: Which data sources have I uploaded?
  - id: data_sources_create
    intent: Create a data source
    question: How do I upload a new data source?
  - id: data_sources_update
    intent: Update a data source
    question: How do I change the text in a data source?
  - id: data_sources_get_by_id
    intent: Get a data source
    question: What text is in a specific data source?
  - id: data_sources_delete
    intent: Delete a data source
    question: How do I delete a data source?
  phrasing_ops: 5
  slug: syllable-data-sources-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to directory
  name: Syllable Directory API
  phrasing_intents:
  - id: directory_member_list
    intent: List directory members
    question: How do I list all contacts in the directory?
  - id: directory_member_create
    intent: Add a directory member
    question: How do I add a new contact to the directory?
  - id: directory_member_history
    intent: View a member's edit history
    question: How do I see the version history of a directory member?
  - id: directory_member_get_by_id
    intent: Get a directory member
    question: How do I look up one contact by ID?
  - id: directory_member_update
    intent: Update a directory member
    question: How do I change a contact's name or type in the directory?
  - id: directory_member_delete
    intent: Delete a directory member
    question: How do I remove a contact from the directory?
  - id: directory_member_test_extension
    intent: Test a member's extension at a time
    question: How do I test what a contact's extension returns at a past time?
  - id: directory_member_restore
    intent: Restore a deleted member
    question: How do I bring back a contact I deleted from the directory?
  phrasing_ops: 10
  slug: syllable-directory-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to events. An event represents a specific occurrence during a session. Currently the API/SDK only supports fetching logged events.
  name: Syllable Events API
  phrasing_intents:
  - id: events_list
    intent: List events
    question: How do I see the events recorded in my account?
  phrasing_ops: 1
  slug: syllable-events-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to incidents.
  name: Syllable Incidents API
  phrasing_intents:
  - id: incident_list
    intent: List service incidents
    question: Which service incidents have happened in my organization?
  - id: incident_create
    intent: Create a service incident
    question: How do I log a new service incident?
  - id: incident_update
    intent: Update an existing incident
    question: How do I record the resolution time of an incident I already logged?
  - id: incident_get_organizations
    intent: List incident organizations
    question: Which organizations can I report incidents against?
  - id: incident_get_by_id
    intent: Get a service incident
    question: How do I look up one incident by its ID?
  - id: incident_delete
    intent: Delete a service incident
    question: How do I delete an incident I logged by mistake?
  phrasing_ops: 6
  slug: syllable-incidents-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to insights results. An insight is a tool that processes conversation data to extract information and generate reports.
  name: Syllable Insights API
  phrasing_intents:
  - id: insights_list
    intent: List evaluated session insights
    question: What insights have been evaluated for my sessions?
  phrasing_ops: 1
  slug: syllable-insights-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to insights upload folders. An insight folder is used to upload call recordings for insight workflow analysis.
  name: Syllable Insights.folders API
  phrasing_intents:
  - id: insights_folder_list
    intent: List insights upload folders
    question: Which folders hold my call insights?
  - id: insights_folder_create
    intent: Create an insights upload folder
    question: How do I create a folder to group call insights?
  - id: insights_folder_get_by_id
    intent: Get an insights folder
    question: What are the details of one insights folder?
  - id: insights_folder_delete
    intent: Delete an insights folder
    question: How do I delete an insights folder?
  - id: insights_folder_update
    intent: Rename or relabel an insights folder
    question: How do I rename an existing insights folder?
  - id: insights_folder_upload_file
    intent: Upload a call file to an insights folder
    question: How do I upload a call recording to an insights folder?
  - id: insights_upload_list_files
    intent: List files in an insights folder
    question: Which files are in an insights folder?
  - id: insights_upload_move_files
    intent: Move insight files into another folder
    question: How do I move insight files into a different folder?
  phrasing_ops: 8
  slug: syllable-insights-folders-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to insights tool configurationss. An insight is a tool that processes conversation data to extract information and generate reports.
  name: Syllable Insights.tools API
  phrasing_intents:
  - id: insight_tool_list
    intent: List insight tool configurations
    question: Which insight tools are configured in my agent?
  - id: insights_tool_create
    intent: Create an insight tool configuration
    question: How do I add a new insight tool to my agent?
  - id: insight_tool_get_by_id
    intent: Get an insight tool configuration
    question: What are the settings of one insight tool configuration?
  - id: insights_tool_delete
    intent: Delete an insight tool configuration
    question: How do I remove an insight tool from my agent?
  - id: insights_tool_update
    intent: Update an insight tool configuration
    question: How do I change the arguments of an existing insight tool?
  - id: insights_tool_test
    intent: Test an insight tool against a session
    question: Can I run an insight tool against a session to see its output?
  - id: insight_tool_get_definitions
    intent: List insight tool definitions
    question: What insight tool definitions are available to build configurations?
  phrasing_ops: 7
  slug: syllable-insights-tools-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to insights workflows. An workflow is series of tool invocations that processes conversation data to extract information and generate reports.
  name: Syllable Insights.workflows API
  phrasing_intents:
  - id: insights_workflow_list
    intent: List insight workflows
    question: Which insight workflows are set up to score sessions?
  - id: insights_workflow_create
    intent: Create an insight workflow
    question: How do I create a new workflow that scores sessions with my tools?
  - id: insights_workflow_get_by_id
    intent: Get an insight workflow
    question: What tools and conditions does a specific insight workflow use?
  - id: insights_workflow_update
    intent: Update an insight workflow
    question: How do I change the tools or conditions of an existing insight workflow?
  - id: insights_workflow_delete
    intent: Delete an insight workflow
    question: How do I permanently remove an insight workflow?
  - id: insights_workflow_inactivate
    intent: Inactivate an insight workflow
    question: How do I pause an insight workflow without deleting it?
  - id: insights_workflow_activate
    intent: Activate an insight workflow
    question: How do I turn an insight workflow back on?
  - id: insights_workflow_queue_work
    intent: Queue sessions for an insight workflow
    question: How do I manually queue sessions for an insight workflow to score?
  phrasing_ops: 8
  slug: syllable-insights-workflows-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to language groups. A language group is a collection of language, voice, and DTMF configuration that can be linked to an agent to define the languages and voices it supports. For mo
  name: Syllable Language Groups API
  phrasing_intents:
  - id: language_groups_list
    intent: List language groups
    question: Which language groups are configured for my agent?
  - id: language_groups_create
    intent: Create a language group
    question: How do I create a language group that speaks several languages?
  - id: language_groups_update
    intent: Update a language group
    question: How do I change the languages and DTMF settings in an existing language group?
  - id: language_groups_get_by_id
    intent: Get a language group
    question: What languages and DTMF settings does a particular language group have?
  - id: language_groups_delete
    intent: Delete a language group
    question: How do I delete a language group I no longer use?
  - id: language_groups_create_voice_sample
    intent: Generate a voice sample for a language group
    question: Can I hear how a language group sounds before I use it?
  phrasing_ops: 6
  slug: syllable-language-groups-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to organizations.
  name: Syllable Organizations API
  phrasing_intents:
  - id: organizations_get
    intent: Get the current organization
    question: What is the name and logo of the organization I'm signed in to?
  - id: organizations_update
    intent: Update the current organization
    question: How do I change the logo or description of my organization?
  - id: organizations_create
    intent: Create a new organization
    question: How do I create an organization with a logo and display name?
  - id: organizations_delete
    intent: Delete the current organization
    question: How do I delete my organization and all its users?
  phrasing_ops: 4
  slug: syllable-organizations-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The organizations.sip_ip_ranges API from Syllable — 2 operation(s) for organizations.sip_ip_ranges.
  name: Syllable Organizations.sip Ip Ranges API
  phrasing_intents:
  - id: organization_sip_ip_ranges_list
    intent: List SIP IP ranges
    question: Which IP ranges does my organization use for SIP signaling and media?
  - id: organization_sip_ip_ranges_create
    intent: Add an unverified SIP IP range
    question: How do I add an IP range for SIP traffic?
  - id: organization_sip_ip_ranges_update
    intent: Update a SIP IP range
    question: Can I change the IP range or type of an existing SIP range?
  - id: organization_sip_ip_ranges_delete
    intent: Delete a SIP IP range
    question: How do I remove a SIP IP range?
  phrasing_ops: 4
  slug: syllable-organizations-sip-ip-ranges-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to outbound campaign batches
  name: Syllable Outbound.batches API
  phrasing_intents:
  - id: outbound_batch_list
    intent: List outbound communication batches
    question: Which outbound batches have I created?
  - id: outbound_batch_create
    intent: Create an outbound communication batch
    question: How do I send a batch of outbound messages?
  - id: outbound_batch_get_by_id
    intent: Get an outbound communication batch
    question: What are the details of one outbound batch?
  - id: outbound_batch_update
    intent: Pause or extend an outbound batch
    question: Can I pause an outbound batch so it stops sending?
  - id: outbound_batch_delete
    intent: Delete an outbound communication batch
    question: How do I delete an outbound batch I no longer need?
  - id: outbound_batch_upload
    intent: Upload contacts for an outbound batch
    question: How do I load a list of contacts into an outbound batch?
  - id: outbound_batch_results
    intent: Get results of an outbound batch
    question: What were the results of an outbound batch?
  - id: outbound_batch_add
    intent: Add a request to an outbound batch
    question: How do I add a single contact to an outbound batch?
  phrasing_ops: 9
  slug: syllable-outbound-batches-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to outbound message campaigns
  name: Syllable Outbound.campaigns API
  phrasing_intents:
  - id: outbound_campaign_list
    intent: List outbound calling campaigns
    question: Which outbound calling campaigns are set up in my account?
  - id: outbound_campaign_create
    intent: Create an outbound calling campaign
    question: How do I set up a new outbound calling campaign?
  - id: outbound_campaign_get_by_id
    intent: Get an outbound calling campaign
    question: What are the settings of one outbound calling campaign?
  - id: outbound_campaign_update
    intent: Update an outbound calling campaign
    question: How do I change the caller ID on an existing outbound campaign?
  - id: outbound_campaign_delete
    intent: Delete an outbound calling campaign
    question: How do I delete an outbound calling campaign?
  phrasing_ops: 5
  slug: syllable-outbound-campaigns-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to permissions. A permission is a specific capability or access level granted to a user within the Syllable system. Permissions are used to control access to various features and fu
  name: Syllable Permissions API
  phrasing_intents:
  - id: permissions_list
    intent: List all available permissions
    question: Which permissions can I assign to users?
  phrasing_ops: 1
  slug: syllable-permissions-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to prompts. A prompt defines the behavior of an agent by delivering instructions to the LLM about how the agent should behave. A prompt can be linked to one or more agents. A prompt
  name: Syllable Prompts API
  phrasing_intents:
  - id: prompts_list
    intent: List saved prompts
    question: Which system prompts have I saved?
  - id: prompts_create
    intent: Create a new prompt
    question: How do I create a new system prompt for my agents?
  - id: prompts_update
    intent: Update a saved prompt
    question: How do I change the system message of a prompt I already saved?
  - id: prompts_get_by_id
    intent: Get a prompt by ID
    question: What context and tools does a particular prompt have?
  - id: prompts_delete
    intent: Delete a prompt
    question: How do I delete a prompt I no longer use?
  - id: prompts_history
    intent: View a prompt's version history
    question: What changes have been made to a prompt over time?
  - id: prompt_get_supported_llms
    intent: List LLM configs a prompt can use
    question: Which LLM configurations can a prompt be assigned?
  phrasing_ops: 7
  slug: syllable-prompts-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The pronunciations API from Syllable — 3 operation(s) for pronunciations.
  name: Syllable Pronunciations API
  phrasing_intents:
  - id: pronunciations_get
    intent: Get the pronunciation dictionary
    question: What pronunciations are in the dictionary?
  - id: pronunciations_get_metadata
    intent: Get pronunciation dictionary metadata
    question: When was the pronunciation dictionary last updated?
  - id: pronunciations_download_csv
    intent: Download the pronunciation dictionary as CSV
    question: Can I download the pronunciation dictionary as a CSV file?
  - id: pronunciations_upload_csv
    intent: Upload a pronunciation CSV
    question: How do I add custom syllable pronunciations?
  - id: pronunciations_delete_csv
    intent: Delete the pronunciation dictionary
    question: Can I clear all syllable pronunciations?
  phrasing_ops: 5
  slug: syllable-pronunciations-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to roles. A role is a collection of permissions that can be assigned to users to control their access to various features within the Syllable system.
  name: Syllable Roles API
  phrasing_intents:
  - id: roles_list
    intent: List roles
    question: What roles are defined in my Syllable organization?
  - id: roles_create
    intent: Create a role
    question: How do I create a new role with a set of permissions?
  - id: roles_update
    intent: Update a role
    question: How do I change the permissions on an existing role?
  - id: roles_get_by_id
    intent: Get a role
    question: What permissions does a particular role grant?
  - id: roles_delete
    intent: Delete a role
    question: How do I delete a role?
  phrasing_ops: 5
  slug: syllable-roles-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to service configuration. A service is a collection of tools. You can specify an authentication method and values on a service, and any linked tools will use that auth information t
  name: Syllable Services API
  phrasing_intents:
  - id: service_list
    intent: List services
    question: Which services are configured in my Syllable account?
  - id: service_create
    intent: Create a new service
    question: How do I add a new service with its own authentication?
  - id: service_update
    intent: Update a service's name and description
    question: How do I rename an existing service and update its description?
  - id: services_get_by_id
    intent: Get a service by ID
    question: What are the details of one specific service?
  - id: service_delete
    intent: Delete a service
    question: How do I delete a service I no longer use?
  phrasing_ops: 5
  slug: syllable-services-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The session_debug API from Syllable — 3 operation(s) for session_debug.
  name: Syllable Session Debug API
  phrasing_intents:
  - id: get_session_data_by_sid
    intent: Get debug data for a channel manager session
    question: How do I see the debug session data for a channel manager session?
  - id: get_session_data_by_session_id
    intent: Get debug data for a session
    question: How do I fetch the debug data for a session by its session ID?
  - id: get_session_tool_call_result_by_id
    intent: Get a tool call result from a session
    question: How do I fetch the result of a specific tool call made in a session?
  phrasing_ops: 3
  slug: syllable-session-debug-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to labeling sessions with evaluations of quality and descriptions of issues the user encountered or other details. For more information, see [Console docs](https://docs.syllable.ai/
  name: Syllable Session Labels API
  phrasing_intents:
  - id: session_label_get_by_id
    intent: Get a session label
    question: How do I fetch one session label by its ID?
  - id: session_label_create
    intent: Label a session with a rating
    question: How do I mark a session as good, okay or bad?
  - id: session_labels_list
    intent: List session labels
    question: What labels have been applied to my session recordings?
  phrasing_ops: 3
  slug: syllable-session-labels-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: Operations related to sessions. A session is a building block of a conversation. For more information, see [Console docs](https://docs.syllable.ai/workspaces/Sessions).
  name: Syllable Sessions API
  phrasing_intents:
  - id: sessions_list
    intent: List agent sessions
    question: Which agent sessions were created between two dates?
  - id: session_get_by_id
    intent: Get an agent session
    question: What are the details of one agent session?
  - id: generate_session_recording_urls
    intent: Generate URLs for a session's recording
    question: How do I get download links for an agent session's recording?
  - id: session_recording_stream
    intent: Stream an agent session's recording
    question: Can I stream an agent session's recording with a token?
  phrasing_ops: 4
  slug: syllable-sessions-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The sessions.full-summary API from Syllable — 1 operation(s) for sessions.full-summary.
  name: Syllable Sessions.full Summary API
  phrasing_intents:
  - id: session_full_summary_get_by_id
    intent: Get a session's full summary
    question: Can I get the full summary of a session by its ID?
  phrasing_ops: 1
  slug: syllable-sessions-full-summary-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The sessions.latency API from Syllable — 1 operation(s) for sessions.latency.
  name: Syllable Sessions.latency API
  phrasing_intents:
  - id: session_latency_get_by_id
    intent: Inspect latency for a session
    question: How long did a particular session take to respond?
  phrasing_ops: 1
  slug: syllable-sessions-latency-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The sessions.timeline API from Syllable — 1 operation(s) for sessions.timeline.
  name: Syllable Sessions.timeline API
  phrasing_intents:
  - id: session_timeline_get_by_id
    intent: Get a session's timeline of events
    question: What happened in a session over time?
  phrasing_ops: 1
  slug: syllable-sessions-timeline-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The sessions.transcript API from Syllable — 1 operation(s) for sessions.transcript.
  name: Syllable Sessions.transcript API
  phrasing_intents:
  - id: session_transcript_get_by_id
    intent: Get a session's transcript
    question: Can I pull the transcript for a recorded session?
  phrasing_ops: 1
  slug: syllable-sessions-transcript-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The takeouts API from Syllable — 3 operation(s) for takeouts.
  name: Syllable Takeouts API
  phrasing_intents:
  - id: takeouts_create
    intent: Request a data takeout
    question: How do I request a copy of my data for export?
  - id: takeouts_get_by_job_id
    intent: Check a takeout job
    question: Has my data export finished?
  - id: takeouts_get_file
    intent: Download a file from a takeout
    question: How do I download one file from my data export?
  phrasing_ops: 3
  slug: syllable-takeouts-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: 'Operations related to tool configuration. A tool is a function that an agent can call to perform actions like accessing databases, making API calls, or processing data. For an agent to have access to '
  name: Syllable Tools API
  phrasing_intents:
  - id: tool_list
    intent: List tools
    question: Which tools are available to my service?
  - id: tool_create
    intent: Create a tool
    question: How do I add a new tool to a service?
  - id: tool_update
    intent: Update a tool
    question: How do I change the definition of an existing tool?
  - id: tool_history
    intent: View a tool's version history
    question: Which versions has a tool had over time?
  - id: tool_get_by_name
    intent: Get a tool's details
    question: What definition does a particular tool have?
  - id: tool_delete
    intent: Delete a Tool
    question: How do I delete a Tool I no longer need?
  phrasing_ops: 6
  slug: syllable-tools-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The users API from Syllable — 4 operation(s) for users.
  name: Syllable Users API
  phrasing_intents:
  - id: users_list
    intent: List users
    question: How do I find all the users in my account?
  - id: users_create
    intent: Create a user
    question: How do I add a new user to my account?
  - id: users_update
    intent: Update a user's role
    question: How do I change a user's role?
  - id: users_delete
    intent: Delete a user
    question: How do I delete a user from my account?
  - id: users_get_by_email
    intent: Get a user
    question: How do I look up a user by email?
  - id: users_send_email
    intent: Send a welcome email to a user
    question: How do I send a welcome email to a new user?
  - id: users_delete_account
    intent: Remove my own trial account
    question: How do I remove my trial account?
  phrasing_ops: 7
  slug: syllable-users-api
- baseURL: https://api.syllable.cloud
  baseurl_source: declared
  description: The voice_groups API from Syllable — 3 operation(s) for voice_groups.
  name: Syllable Voice Groups API
  phrasing_intents:
  - id: voice_groups_list
    intent: List voice groups
    question: Which language voice groups exist in my account?
  - id: voice_groups_create
    intent: Create a voice group
    question: How do I create a new language voice group?
  - id: voice_groups_update
    intent: Update a voice group
    question: How do I change the language configs of an existing voice group?
  - id: voice_groups_get_by_id
    intent: Get a voice group
    question: What language configs does a specific voice group have?
  - id: voice_groups_delete
    intent: Delete a voice group
    question: How do I delete a voice group?
  - id: voice_groups_create_voice_sample
    intent: Generate a voice sample
    question: How do I generate a sample of a synthetic voice?
  phrasing_ops: 6
  slug: syllable-voice-groups-api
artifact_total: 96
asyncapis:
- description: ''
  name: Syllable Outbound Webhooks
  slug: syllable-outbound-webhooks
collections:
- collection_type: open
  name: SyllableSDK Agents API
  slug: open-syllable-agents-api
- collection_type: open
  name: SyllableSDK Agents.test API
  slug: open-syllable-agents-test-api
- collection_type: open
  name: SyllableSDK Bridge Phrases API
  slug: open-syllable-bridge-phrases-api
- collection_type: open
  name: SyllableSDK Channels API
  slug: open-syllable-channels-api
- collection_type: open
  name: SyllableSDK Channels.targets API
  slug: open-syllable-channels-targets-api
- collection_type: open
  name: SyllableSDK Channels.twilio API
  slug: open-syllable-channels-twilio-api
- collection_type: open
  name: SyllableSDK Channels.twilio.numbers API
  slug: open-syllable-channels-twilio-numbers-api
- collection_type: open
  name: SyllableSDK Conversation Config API
  slug: open-syllable-conversation-config-api
- collection_type: open
  name: SyllableSDK Conversations API
  slug: open-syllable-conversations-api
- collection_type: open
  name: SyllableSDK Custom Messages API
  slug: open-syllable-custom-messages-api
- collection_type: open
  name: SyllableSDK Dashboards API
  slug: open-syllable-dashboards-api
- collection_type: open
  name: SyllableSDK Data Sources API
  slug: open-syllable-data-sources-api
- collection_type: open
  name: SyllableSDK Directory API
  slug: open-syllable-directory-api
- collection_type: open
  name: SyllableSDK Events API
  slug: open-syllable-events-api
- collection_type: open
  name: SyllableSDK Incidents API
  slug: open-syllable-incidents-api
- collection_type: open
  name: SyllableSDK Insights API
  slug: open-syllable-insights-api
- collection_type: open
  name: SyllableSDK Insights.folders API
  slug: open-syllable-insights-folders-api
- collection_type: open
  name: SyllableSDK Insights.tools API
  slug: open-syllable-insights-tools-api
- collection_type: open
  name: SyllableSDK Insights.workflows API
  slug: open-syllable-insights-workflows-api
- collection_type: open
  name: SyllableSDK Language Groups API
  slug: open-syllable-language-groups-api
- collection_type: open
  name: SyllableSDK Organizations API
  slug: open-syllable-organizations-api
- collection_type: open
  name: SyllableSDK Organizations.sip Ip Ranges API
  slug: open-syllable-organizations-sip-ip-ranges-api
- collection_type: open
  name: SyllableSDK Outbound.batches API
  slug: open-syllable-outbound-batches-api
- collection_type: open
  name: SyllableSDK Outbound.campaigns API
  slug: open-syllable-outbound-campaigns-api
- collection_type: open
  name: SyllableSDK Permissions API
  slug: open-syllable-permissions-api
- collection_type: open
  name: SyllableSDK Prompts API
  slug: open-syllable-prompts-api
- collection_type: open
  name: SyllableSDK Pronunciations API
  slug: open-syllable-pronunciations-api
- collection_type: open
  name: SyllableSDK Roles API
  slug: open-syllable-roles-api
- collection_type: open
  name: SyllableSDK Services API
  slug: open-syllable-services-api
- collection_type: open
  name: SyllableSDK Session Debug API
  slug: open-syllable-session-debug-api
- collection_type: open
  name: SyllableSDK Session Labels API
  slug: open-syllable-session-labels-api
- collection_type: open
  name: SyllableSDK Sessions API
  slug: open-syllable-sessions-api
- collection_type: open
  name: SyllableSDK Sessions.full Summary API
  slug: open-syllable-sessions-full-summary-api
- collection_type: open
  name: SyllableSDK Sessions.latency API
  slug: open-syllable-sessions-latency-api
- collection_type: open
  name: SyllableSDK Sessions.timeline API
  slug: open-syllable-sessions-timeline-api
- collection_type: open
  name: SyllableSDK Sessions.transcript API
  slug: open-syllable-sessions-transcript-api
- collection_type: open
  name: SyllableSDK Takeouts API
  slug: open-syllable-takeouts-api
- collection_type: open
  name: SyllableSDK Tools API
  slug: open-syllable-tools-api
- collection_type: open
  name: SyllableSDK Users API
  slug: open-syllable-users-api
- collection_type: open
  name: SyllableSDK V1 API
  slug: open-syllable-v1-api
- collection_type: open
  name: SyllableSDK Voice Groups API
  slug: open-syllable-voice-groups-api
common:
- group: commercial
  href: https://artifacts.apis.io/syllable/plans/syllable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syllable-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/syllable/capabilities/syllable-capability-edges.yml
  title: Syllable Business Capability Map
  type: CapabilityMap
  url: capabilities/syllable-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/syllable/overlays/syllable-sdk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syllable-sdk-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/syllable/agentic-access/syllable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syllable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/syllable/security/syllable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/syllable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/syllable/security/syllable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syllable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syllable.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.syllable.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.syllable.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.syllable.ai/api-reference/agents/agent-list
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.syllable.ai/sdk-guides/Overview
- group: operate
  title: ''
  type: Support
  url: https://syllable.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://syllable.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asksyllable
- group: commercial
  title: ''
  type: Pricing
  url: https://syllable.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://syllable.cloud/sign-up
- group: start
  title: ''
  type: Login
  url: https://syllable.cloud/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syllable.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syllable.ai/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://syllable.statuspage.io
- group: auth
  title: ''
  type: Compliance
  url: https://trust.syllable.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://syllable.ai/release-notes/
- group: build
  href: https://artifacts.apis.io/syllable/packages/syllable-packages.yml
  title: ''
  type: Packages
  url: packages/syllable-packages.yml
- group: build
  href: https://artifacts.apis.io/syllable/packages/syllable-packages.yml
  title: ''
  type: SDKs
  url: packages/syllable-packages.yml
- group: build
  href: https://artifacts.apis.io/syllable/cli/syllable-cli.yml
  title: ''
  type: CLI
  url: cli/syllable-cli.yml
- group: agent
  href: https://artifacts.apis.io/syllable/mcp/syllable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/syllable-mcp.yml
- group: build
  href: https://artifacts.apis.io/syllable/mcp/syllable-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/syllable-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/syllable/a2a/syllable-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/syllable-a2a.yml
- group: agent
  href: https://artifacts.apis.io/syllable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/syllable/llms/syllable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syllable-llms.txt
- group: agent
  href: https://artifacts.apis.io/syllable/well-known/syllable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syllable-well-known.yml
- group: auth
  href: https://artifacts.apis.io/syllable/authentication/syllable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syllable-authentication.yml
- group: design
  href: https://artifacts.apis.io/syllable/conventions/syllable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syllable-conventions.yml
- group: design
  href: https://artifacts.apis.io/syllable/errors/syllable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syllable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syllable/lifecycle/syllable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/syllable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/syllable/conformance/syllable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syllable-conformance.yml
- group: design
  href: https://artifacts.apis.io/syllable/data-model/syllable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/syllable-data-model.yml
- group: start
  href: https://artifacts.apis.io/syllable/sandbox/syllable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/syllable-sandbox.yml
- group: design
  href: https://artifacts.apis.io/syllable/components/syllable-components.yml
  title: ''
  type: Components
  url: components/syllable-components.yml
- group: design
  href: https://artifacts.apis.io/syllable/asyncapi/syllable-outbound-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/syllable-outbound-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/syllable/changelog/syllable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/syllable-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/syllable/terms/syllable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syllable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syllable/privacy/syllable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syllable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syllable/eligibility/syllable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syllable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/syllable/ai-preferences/syllable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/syllable-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/asksyllable/syllable-cli
created: '2026-08-05'
description: Syllable is a Mountain View, California company (founded 2017) that operates an agentic platform for building, deploying and optimizing AI voice, SMS, email, web-chat and WhatsApp agents, with a strong focus on healthcare patient experience and contact-center automation. The Syllable Platform SDK exposes a REST API at api.syllable.cloud covering agents, prompts, tools, services, data sources, channels and channel targets, sessions and transcripts, outbound campaigns and batches, insights workflows, directory, dashboards, incidents, organizations, roles, permissions and users. First-party TypeScript and Python SDKs, a Go CLI, a documentation MCP server and a published A2A agent card make it an unusually agent-forward developer surface.
finops:
- has_sources: true
  method: derived
  name: Syllable Finops
  primary_unit: 60 seconds
  service_category: ''
  slug: syllable-finops
  template: false
image: https://syllable.ai/figma/assets/syllable-social-share.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.syllable.ai over HTTP; 3 tools listed.
  name: Syllable MCP Server
  slug: syllable-sdk-docs
modified: '2026-08-05'
name: Syllable
nav: Providers
network: true
overview: 'Syllable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Agents API, Agents.test API, Bridge Phrases API, and 37 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Voice, and Conversational AI.


  The Syllable catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Syllable''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Syllable Plans Pricing
  plan_count: 12
  slug: syllable-plans-pricing
- name: Syllable Price Estimates
  plan_count: 0
  slug: syllable-price-estimates
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Syllable API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 13
  slug: syllable-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 20.4
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.08
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 86.0
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/syllable/syllable-2026-08-17T082225.png
security:
- kind: authentication
  name: Syllable Authentication
  slug: syllable-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Syllable Domain Security
  slug: syllable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Syllable Trust Center
  slug: syllable-trust-center
  summary_line: SOC 2 Type 2, HIPAA, HITRUST, GDPR
skill_count: 5
skills:
- name: Analyze Syllable sessions and debug a bad call
  slug: syllable-analyze-sessions
  url: https://artifacts.apis.io/syllable/skills/syllable-analyze-sessions.md
- name: Build and deploy a Syllable voice agent
  slug: syllable-build-and-deploy-agent
  url: https://artifacts.apis.io/syllable/skills/syllable-build-and-deploy-agent.md
- name: syllable-cli
  slug: syllable-cli-skill
  url: https://artifacts.apis.io/syllable/skills/syllable-cli-skill.md
- name: Actiumhealth
  slug: syllable-docs-agent-skill
  url: https://artifacts.apis.io/syllable/skills/syllable-docs-agent-skill.md
- name: Run a Syllable outbound campaign
  slug: syllable-run-outbound-campaign
  url: https://artifacts.apis.io/syllable/skills/syllable-run-outbound-campaign.md
slug: syllable
tags:
- Company
- Artificial Intelligence
- AI Agents
- Voice
- Conversational AI
- Contact Center
- Healthcare
- Telephony
- SMS
- Customer Experience
- A2A
website: https://syllable.ai/
---
