---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 286
  human_in_the_loop: 16
  name: Bluejay Agentic Access
  operation_count: 423
  slug: bluejay-agentic-access
  summary_line: 423 operations · 286 acting · 16 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Agents API from Bluejay — 9 operation(s) for agents.
  name: Bluejay Agents API
  phrasing_intents:
  - id: add_agent_v1_add_agent_post
    intent: Add a new agent to the system
    question: How do I create a new digital agent with a system prompt and goals?
  - id: update_agent_v1_update_agent_post
    intent: Update an existing agent
    question: How do I change an agent's system prompt or goals?
  - id: update_agent_by_external_id_v1_update_agent_by_external_id_put
    intent: Update an agent by external ID
    question: How do I rename an agent when I only know its external ID?
  - id: get_agent_v1_agents__agent_id__get
    intent: Get an agent by ID
    question: What are the details of a specific agent?
  - id: get_agent_by_external_id_v1_agent_by_external_id__external_id__get
    intent: Look up an agent by external ID
    question: How do I find the agent record when I only have an external ID?
  - id: get_all_agents_v1_all_agents_get
    intent: List all agents
    question: Which agents exist in my organization?
  - id: delete_agent_v1_agent__agent_id__delete
    intent: Delete an agent
    question: How do I delete an agent?
  - id: generate_http_webhook_key_v1_generate_http_webhook_key_post
    intent: Generate a signing key for an HTTP agent's webhook
    question: How do I get a new signing key for an HTTP agent's webhook?
  phrasing_ops: 12
  slug: bluejay-agents-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Alerts API from Bluejay — 3 operation(s) for alerts.
  name: Bluejay Alerts API
  phrasing_intents:
  - id: send_test_notification_v1_alerts_test_notification_post
    intent: Send a test notification to alert channels
    question: How do I send a test notification through an alert's channels?
  - id: get_alerts_v1_alerts_get
    intent: List alerts in the organization
    question: Which alerts are configured for my organization?
  - id: create_alert_v1_create_alert_post
    intent: Create an alert on a metric or field
    question: How do I create an alert that fires when a metric crosses a threshold?
  - id: update_alert_v1_update_alert__alert_id__put
    intent: Update an existing alert
    question: How do I change the threshold on an alert I already created?
  - id: delete_alert_v1_alert__alert_id__delete
    intent: Delete an alert
    question: How do I delete an alert and its agent associations?
  - id: get_alert_results_v1_alerts__alert_id__results_get
    intent: Get the events that fired an alert
    question: Which events triggered a particular alert?
  phrasing_ops: 6
  slug: bluejay-alerts-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Api Keys API from Bluejay — 2 operation(s) for api keys.
  name: Bluejay Api Keys API
  phrasing_intents:
  - id: create_api_key_v1_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key for my workspace?
  - id: revoke_key_v1_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  phrasing_ops: 2
  slug: bluejay-api-keys-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The bland API from Bluejay — 1 operation(s) for bland.
  name: Bluejay Bland API
  phrasing_intents:
  - id: create_bland_voice_session_v1_integrations_bland_voice_session_post
    intent: Start a Bland Persona voice session
    question: How do I get a websocket URL to speak to a Bland Persona in a call?
  - id: sync_bland_agents_v1_integrations_bland_sync_post
    intent: Sync Bland pathways into agents
    question: How do I pull Bland pathways into Bluejay agents?
  - id: sync_bland_knowledge_bases_only_v1_integrations_bland_knowledge_bases_sync_post
    intent: Sync Bland knowledge bases only
    question: How do I refresh only the Bland knowledge bases without touching agents?
  - id: bland_knowledge_base_changes_v1_integrations_bland_knowledge_bases_changes_get
    intent: List Bland KB changes since a time
    question: Which Bland knowledge bases changed recently?
  - id: handle_webhook_v1_integrations_bland_post
    intent: Handle Bland integration webhooks
    question: How do I process Bland webhooks?
  - id: list_bland_pathways_v1_integrations_bland_pathways_get
    intent: List Bland pathways for an org
    question: Which Bland pathways are available for my org?
  - id: list_bland_agent_versions_v1_integrations_bland_agents__agent_id__versions_get
    intent: List versions of a Bland agent
    question: Which versions of a Bland agent exist and which environment uses which?
  - id: bland_dial_v1_integrations_bland_dial__simulation_result_id__post
    intent: Dial a Bland simulation result
    question: How do I send a caller's call body to a ready Bland simulation result?
  phrasing_ops: 8
  slug: bluejay-bland-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Call Logs API from Bluejay — 8 operation(s) for call logs.
  name: Bluejay Call Logs API
  phrasing_intents:
  - id: record_call_log_click_v1_call_log_access__call_log_id__post
    intent: Record a user opening a call log
    question: How do I log that an agent clicked into a call log?
  - id: retrieve_call_logs_index_v1_retrieve_call_logs_get
    intent: List call logs for the organization
    question: What call logs exist in my organization?
  - id: retrieve_call_logs_v1_retrieve_call_logs__agent_id__get
    intent: List an agent's call logs (deprecated)
    question: How do I list call logs for one agent, using the older endpoint?
  - id: retrieve_call_log_index_v1_retrieve_call_log_get
    intent: List call logs for the current user
    question: Which call logs has the current user accessed?
  - id: retrieve_call_log_v1_retrieve_call_log__call_id__get
    intent: Retrieve one call log
    question: How do I fetch a single call log by its ID?
  - id: delete_call_log_index_v1_call_log_delete
    intent: Delete the call log index
    question: Can I clear the entire call log index?
  - id: delete_call_log_v1_call_log__call_id__delete
    intent: Delete a call log
    question: How do I delete one call log by its ID?
  - id: delete_call_log_v1_log__call_id__delete
    intent: Delete a call log via the /log path
    question: Is there a /log path for deleting a call log?
  phrasing_ops: 9
  slug: bluejay-call-logs-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Communities API from Bluejay — 5 operation(s) for communities.
  name: Bluejay Communities API
  phrasing_intents:
  - id: create_community_v1_create_community_post
    intent: Create a community
    question: How do I create a new community for my organization?
  - id: get_community_v1_community__community_id__get
    intent: Get a community
    question: What is the title and description of one community?
  - id: delete_community_v1_community__community_id__delete
    intent: Delete a community
    question: How do I delete a community I no longer need?
  - id: get_communities_v1_communities_get
    intent: List communities
    question: Which communities exist in my organization?
  - id: update_community_v1_update_community__community_id__put
    intent: Update a community
    question: How do I rename an existing community?
  - id: add_digital_humans_to_community_v1_add_to_community__community_id__put
    intent: Add digital humans to a community
    question: How do I add more digital humans to an existing community?
  - id: remove_digital_humans_from_community_v1_remove_from_community__community_id__put
    intent: Remove digital humans from a community
    question: How do I detach digital humans from a community without deleting them?
  phrasing_ops: 7
  slug: bluejay-communities-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Compare Experiment Runs API from Bluejay — 1 operation(s) for compare experiment runs.
  name: Bluejay Compare Experiment Runs API
  phrasing_intents:
  - id: compare_experiment_runs_v1_compare_experiment_runs_post
    intent: Compare several experiment runs
    question: How do I compare multiple experiment runs and see their differences?
  phrasing_ops: 1
  slug: bluejay-compare-experiment-runs-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Create Schedule API from Bluejay — 1 operation(s) for create schedule.
  name: Bluejay Create Schedule API
  phrasing_intents:
  - id: create_schedule_v1_create_schedule_post
    intent: Create a cron schedule for a simulation
    question: How do I schedule a recurring job for a simulation?
  phrasing_ops: 1
  slug: bluejay-create-schedule-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Custom Metrics API from Bluejay — 7 operation(s) for custom metrics.
  name: Bluejay Custom Metrics API
  phrasing_intents:
  - id: create_custom_metric_v1_create_custom_metric_post
    intent: Create a custom metric via the create-custom-metric endpoint
    question: How do I create a custom metric using the create-custom-metric path?
  - id: create_custom_metric_v1_create_metric_post
    intent: Create a custom metric via the create-metric endpoint
    question: What does the create-metric endpoint accept for a new custom metric?
  - id: create_custom_metrics_v1_create_custom_metrics_post
    intent: Create several custom metrics in one request
    question: Can I insert multiple custom metrics in a single bulk create request?
  - id: create_custom_metrics_v1_create_metrics_post
    intent: Create custom metrics in bulk
    question: Can I insert many custom metrics at once with a single request?
  - id: get_custom_metric_v1_custom_metric__metric_id__get
    intent: Get a custom metric by ID
    question: How do I fetch a custom metric by its ID?
  - id: delete_custom_metric_v1_custom_metric__metric_id__delete
    intent: Delete a custom metric by ID
    question: How do I delete a custom metric by its ID?
  - id: get_custom_metric_v1_metric__metric_id__get
    intent: Get a custom metric by ID (legacy path)
    question: How do I fetch a custom metric by its ID using the legacy /metric path?
  - id: delete_custom_metric_v1_metric__metric_id__delete
    intent: Delete a custom metric
    question: How do I permanently delete one custom metric using the /v1/metric path?
  phrasing_ops: 21
  slug: bluejay-custom-metrics-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Customer Personas API from Bluejay — 4 operation(s) for customer personas.
  name: Bluejay Customer Personas API
  phrasing_intents:
  - id: create_customer_persona_v1_create_customer_persona_post
    intent: Create a customer persona
    question: How do I define a new customer persona with a goal?
  - id: get_customer_personas_by_agent_v1_customer_personas_by_agent__agent_id__get
    intent: List an agent's customer personas
    question: Which personas have been defined for a given agent?
  - id: get_customer_persona_v1_customer_persona__persona_id__get
    intent: Get a customer persona
    question: What goal and description does a specific persona have?
  - id: delete_customer_persona_v1_customer_persona__persona_id__delete
    intent: Delete a customer persona
    question: How do I remove a persona I no longer use?
  - id: update_customer_persona_v1_update_customer_persona__persona_id__put
    intent: Update a customer persona
    question: Can I change the goal of an existing persona?
  phrasing_ops: 5
  slug: bluejay-customer-personas-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Customer Traits API from Bluejay — 5 operation(s) for customer traits.
  name: Bluejay Customer Traits API
  phrasing_intents:
  - id: create_customer_trait_v1_create_customer_trait_post
    intent: Create a customer trait
    question: How do I define a new trait for a digital human agent?
  - id: get_customer_trait_v1_customer_trait__trait_id__get
    intent: Get a customer trait
    question: What data type and default value does a customer trait have?
  - id: delete_customer_trait_v1_customer_trait__trait_id__delete
    intent: Delete a customer trait
    question: How do I remove a customer trait definition?
  - id: get_customer_traits_v1_customer_traits_get
    intent: List customer traits
    question: Which customer traits exist for my agents?
  - id: update_customer_trait_v1_update_customer_trait__trait_id__put
    intent: Update a customer trait
    question: How do I change the data type of an existing customer trait?
  - id: generate_trait_values_endpoint_v1_generate_trait_values_post
    intent: Generate trait values for scenarios
    question: How do I generate trait values for each scenario a digital human might face?
  phrasing_ops: 6
  slug: bluejay-customer-traits-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Delete Schedule API from Bluejay — 1 operation(s) for delete schedule.
  name: Bluejay Delete Schedule API
  phrasing_intents:
  - id: delete_schedule_v1_delete_schedule__schedule_id__delete
    intent: Delete a schedule
    question: How do I delete a schedule I no longer need?
  phrasing_ops: 1
  slug: bluejay-delete-schedule-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Digital Humans API from Bluejay — 8 operation(s) for digital humans.
  name: Bluejay Digital Humans API
  phrasing_intents:
  - id: create_digital_human_v1_create_digital_human_post
    intent: Create a digital human
    question: How do I create a digital human for a simulation?
  - id: bulk_create_digital_humans_v1_create_digital_humans_post
    intent: Create many digital humans at once
    question: Can I create a batch of digital humans in one request?
  - id: get_digital_human_v1_digital_human__digital_human_id__get
    intent: Get a digital human
    question: What language and gender does a given digital human have?
  - id: delete_digital_human_v1_digital_human__digital_human_id__delete
    intent: Delete a digital human
    question: How do I delete a digital human I no longer need?
  - id: get_digital_human_by_test_name_v1_digital_human_by_test_name__test_name__get
    intent: Find a digital human by test name
    question: How do I find a digital human when I only know its test name?
  - id: get_digital_humans_by_simulation_v1_digital_humans_by_simulation__simulation_id__get
    intent: List digital humans for a simulation
    question: Which digital humans are assigned to a particular simulation?
  - id: get_all_digital_humans_v1_digital_humans_get
    intent: List all digital humans
    question: What digital humans do I have across my org?
  - id: get_digital_human_run_history_v1_digital_human__digital_human_id__run_history_get
    intent: Get a digital human's call history
    question: How has a digital human performed on its calls?
  phrasing_ops: 22
  slug: bluejay-digital-humans-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The ElevenLabs API from Bluejay — 1 operation(s) for elevenlabs.
  name: Bluejay ElevenLabs API
  phrasing_intents:
  - id: handle_webhook_v1_integrations_ElevenLabs_post
    intent: Relay ElevenLabs webhook deliveries
    question: How does Bluejay relay ElevenLabs webhook deliveries to my service?
  - id: list_elevenlabs_agents_v1_integrations_elevenlabs_agents_get
    intent: List ElevenLabs agents in the org
    question: Which ElevenLabs agents are stored in my organization?
  - id: list_elevenlabs_branches_v1_integrations_elevenlabs_agents__bluejay_agent_id__branches_get
    intent: List branches of an ElevenLabs agent
    question: What branches exist for an ElevenLabs agent?
  - id: merge_elevenlabs_branches_v1_integrations_elevenlabs_agents__bluejay_agent_id__merge_post
    intent: Merge an ElevenLabs branch into another
    question: How do I merge an ElevenLabs experiment branch into Main?
  - id: sync_eleven_labs_agents_v1_integrations_eleven_labs_sync_post
    intent: Sync all ElevenLabs agents into Bluejay
    question: How do I bring all my ElevenLabs agents into Bluejay?
  - id: sync_single_agent_from_eleven_labs_v1_integrations_eleven_labs_sync_agent_post
    intent: Sync one ElevenLabs agent into Bluejay
    question: Can I sync just one ElevenLabs agent's prompt and workflow?
  phrasing_ops: 6
  slug: bluejay-elevenlabs-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The End Conversations API from Bluejay — 1 operation(s) for end conversations.
  name: Bluejay End Conversations API
  phrasing_intents:
  - id: end_conversations_v1_end_conversations_post
    intent: End several running conversations
    question: How do I end multiple conversations that are still running?
  phrasing_ops: 1
  slug: bluejay-end-conversations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Evaluate API from Bluejay — 2 operation(s) for evaluate.
  name: Bluejay Evaluate API
  phrasing_intents:
  - id: evaluate_v1_evaluate_call_post
    intent: Evaluate a call or chat recording
    question: How do I submit a call recording for evaluation?
  - id: evaluate_v1_evaluate_post
    intent: Evaluate a call or chat for quality
    question: How do I score a call or chat for quality?
  phrasing_ops: 2
  slug: bluejay-evaluate-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Folders API from Bluejay — 6 operation(s) for folders.
  name: Bluejay Folders API
  phrasing_intents:
  - id: create_folder_v1_create_folder_post
    intent: Create a folder for agents
    question: How do I create a folder to organize my agents?
  - id: get_all_folders_v1_all_folders_get
    intent: List all folders
    question: What folders exist in my organization?
  - id: get_folder_v1_folder__folder_id__get
    intent: Get a folder's details
    question: What are the details of one folder?
  - id: delete_folder_v1_folder__folder_id__delete
    intent: Delete a folder
    question: How do I delete a folder?
  - id: move_agent_to_folder_v1_folders_move_agent_put
    intent: Move an agent to a folder
    question: How do I put an agent into a folder?
  - id: update_folder_v1_update_folder__folder_id__put
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: get_agents_by_folder_v1_get_agents_by_folder__folder_id__get
    intent: List agents in a folder
    question: Which agents are in a particular folder?
  - id: move_simulation_to_folder_v1_folders_move_simulation_put
    intent: Move a simulation to a folder
    question: How do I put a simulation into a simulation-kind folder?
  phrasing_ops: 8
  slug: bluejay-folders-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Generate Customer Personas API from Bluejay — 1 operation(s) for generate customer personas.
  name: Bluejay Generate Customer Personas API
  phrasing_intents:
  - id: generate_customer_personas_v1_generate_customer_personas_post
    intent: Generate custom personas for an agent
    question: How do I generate custom personas for an agent from its knowledge base?
  phrasing_ops: 1
  slug: bluejay-generate-customer-personas-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Generate Test Scenarios API from Bluejay — 1 operation(s) for generate test scenarios.
  name: Bluejay Generate Test Scenarios API
  phrasing_intents:
  - id: generate_test_scenarios_v1_generate_test_scenarios_post
    intent: Generate test scenarios for a simulation
    question: How do I generate test scenarios for a simulation in Bluejay?
  - id: start_generate_test_scenarios_job_v1_generate_test_scenarios_jobs_post
    intent: Start a background job to generate test scenarios
    question: How do I kick off a long-running job that generates test scenarios?
  - id: get_generate_test_scenarios_job_v1_generate_test_scenarios_jobs__job_id__get
    intent: Get a test scenario generation job
    question: Has my test scenario generation job finished?
  phrasing_ops: 3
  slug: bluejay-generate-test-scenarios-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Generate Translated Transcript API from Bluejay — 1 operation(s) for generate translated transcript.
  name: Bluejay Generate Translated Transcript API
  phrasing_intents:
  - id: generate_translated_transcript_v1_generate_translated_transcript__sim_conversation_id__post
    intent: Generate a translated transcript for a test result
    question: How do I get a translated transcript of a simulated conversation?
  phrasing_ops: 1
  slug: bluejay-generate-translated-transcript-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Goals API from Bluejay — 1 operation(s) for goals.
  name: Bluejay Goals API
  phrasing_intents:
  - id: generate_goals_endpoint_v1_generate_goals_post
    intent: Generate jobs an agent should be tested on
    question: How do I generate the test jobs for an agent from its system prompt?
  phrasing_ops: 1
  slug: bluejay-goals-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The HTTP Text Agent API from Bluejay — 2 operation(s) for http text agent.
  name: Bluejay HTTP Text Agent API
  phrasing_intents:
  - id: queue_http_simulation_run_v1_queue_http_text_simulation_run_post
    intent: Queue a simulation run for an HTTP text agent
    question: How do I test an HTTP text agent against a prompt with a knowledge base?
  - id: kore_webhook_v1_kore_webhook__agent_id__post
    intent: Receive inbound webhook calls from a Kore.ai bot
    question: How does a Kore.ai bot send messages back to Bluejay?
  - id: send_http_text_message_v1_send_http_text_message_post
    intent: Send an HTTP text message to an agent
    question: Can I send a text message to an agent over HTTP and get a reply?
  phrasing_ops: 3
  slug: bluejay-http-text-agent-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Integration Keys API from Bluejay — 3 operation(s) for integration keys.
  name: Bluejay Integration Keys API
  phrasing_intents:
  - id: get_integrations_v1_integrations_get
    intent: List integrations for my org
    question: Which integrations are set up for my organization?
  - id: patch_integrations_v1_integrations_patch
    intent: Update integration fields
    question: How do I change the configuration of an integration?
  - id: get_integration_key_v1_get_integration_key_post
    intent: Get an encrypted integration secret field
    question: How do I decrypt a single integration key value?
  - id: update_integrations_v1_update_integrations_post
    intent: Update integration fields (typed)
    question: Is there a typed endpoint for updating integration fields?
  - id: regenerate_livekit_webhook_token_v1_regenerate_livekit_webhook_token_post
    intent: Rotate a LiveKit webhook token
    question: How do I rotate the LiveKit webhook token for a workspace?
  phrasing_ops: 5
  slug: bluejay-integration-keys-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Knowledge Bases API from Bluejay — 5 operation(s) for knowledge bases.
  name: Bluejay Knowledge Bases API
  phrasing_intents:
  - id: create_knowledge_base_v1_knowledge_base_post
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: list_knowledge_bases_v1_knowledge_base_get
    intent: List knowledge bases
    question: Which knowledge bases exist in my organization?
  - id: get_knowledge_base_v1_knowledge_base__knowledge_base_id__get
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  - id: update_knowledge_base_v1_knowledge_base__knowledge_base_id__put
    intent: Update a knowledge base
    question: Can I rename an existing knowledge base?
  - id: delete_knowledge_base_v1_knowledge_base__knowledge_base_id__delete
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: attach_agent_to_knowledge_base_v1_knowledge_base__knowledge_base_id__agents__agent_id__post
    intent: Attach an agent to a knowledge base
    question: How do I let an agent use a knowledge base?
  - id: detach_agent_from_knowledge_base_v1_knowledge_base__knowledge_base_id__agents__agent_id__delete
    intent: Detach an agent from a knowledge base
    question: How do I stop an agent from using a knowledge base?
  phrasing_ops: 7
  slug: bluejay-knowledge-bases-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Labels API from Bluejay — 2 operation(s) for labels.
  name: Bluejay Labels API
  phrasing_intents:
  - id: create_label_v1_agents__agent_id__labels_post
    intent: Create a free-standing label
    question: How do I create a new label that isn't attached to a prompt or knowledge base?
  - id: list_labels_v1_agents__agent_id__labels_get
    intent: List an agent's labels
    question: What labels are defined for one of my agents?
  - id: get_label_by_id_v1_agents__agent_id__labels__label_id__get
    intent: Get a label
    question: What text is in a particular label?
  - id: update_label_v1_agents__agent_id__labels__label_id__put
    intent: Rename a label
    question: How do I rename an existing label?
  - id: delete_label_v1_agents__agent_id__labels__label_id__delete
    intent: Delete a label
    question: How do I delete a free-standing label?
  phrasing_ops: 5
  slug: bluejay-labels-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Metrics Lab API from Bluejay — 8 operation(s) for metrics lab.
  name: Bluejay Metrics Lab API
  phrasing_intents:
  - id: evaluate_conversation_v1_metrics_lab_evaluate_conversation_post
    intent: Queue a conversation for Metrics Lab evaluation
    question: How do I queue a conversation for evaluation in Metrics Lab?
  - id: create_lab_v1_metrics_lab_lab_post
    intent: Create a Metrics Lab
    question: How do I create a new lab to compare metrics?
  - id: update_lab_v1_metrics_lab_lab__lab_id__put
    intent: Rename or redescribe a Metrics Lab
    question: Can I rename a lab I already created?
  - id: delete_lab_v1_metrics_lab_lab__lab_id__delete
    intent: Delete a Metrics Lab
    question: How do I delete a lab?
  - id: get_lab_detail_v1_metrics_lab_lab__lab_id__get
    intent: Get a Metrics Lab's full state
    question: What conversations, metrics and labels does a lab contain?
  - id: add_metrics_to_lab_v1_metrics_lab_lab__lab_id__metrics_post
    intent: Add metrics to an existing lab
    question: How do I add new metrics to a lab that already exists?
  - id: add_conversations_to_lab_v1_metrics_lab_lab__lab_id__conversations_post
    intent: Add conversations to an existing lab
    question: How do I add more conversations to a lab?
  - id: remove_conversations_from_lab_v1_metrics_lab_lab__lab_id__conversations_delete
    intent: Remove conversations from a lab
    question: How do I take conversations out of a lab?
  phrasing_ops: 12
  slug: bluejay-metrics-lab-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Move Regen Test Scenarios API from Bluejay — 1 operation(s) for move regen test scenarios.
  name: Bluejay Move Regen Test Scenarios API
  phrasing_intents:
  - id: move_regen_test_scenarios_endpoint_v1_move_regen_test_scenarios_post
    intent: Regenerate test scenarios with a new goal
    question: Can I regenerate my test scenarios around a new goal without losing their descriptions?
  phrasing_ops: 1
  slug: bluejay-move-regen-test-scenarios-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Optimize API from Bluejay — 2 operation(s) for optimize.
  name: Bluejay Optimize API
  phrasing_intents:
  - id: optimize_metric_prompt_v1_optimize_metric_prompt_post
    intent: Optimize a custom metric prompt
    question: How do I get an LLM to rewrite my custom metric prompt so evaluators apply it more consistently?
  - id: optimize_metric_prompt_with_diff_v1_optimize_metric_prompt_with_diff_post
    intent: Optimize a metric prompt using human vs AI diffs
    question: Can I optimize a metric prompt by showing it to evaluators who already compared human and AI answers?
  phrasing_ops: 2
  slug: bluejay-optimize-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Phone Number Management API from Bluejay — 2 operation(s) for phone number management.
  name: Bluejay Phone Number Management API
  phrasing_intents:
  - id: add_phone_number_v1_phone_numbers_add_post
    intent: Buy a new phone number
    question: How do I buy a new phone number for my organization?
  - id: get_sms_enabled_phone_numbers_v1_phone_numbers_sms_enabled_get
    intent: List phone numbers that can text
    question: Which of my phone numbers can send and receive text messages?
  - id: release_phone_number_v1_phone_numbers__phone_number__release_delete
    intent: Release a phone number
    question: How do I release a phone number I no longer need?
  phrasing_ops: 3
  slug: bluejay-phone-number-management-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Phone Numbers API from Bluejay — 1 operation(s) for phone numbers.
  name: Bluejay Phone Numbers API
  phrasing_intents:
  - id: get_phone_numbers_v1_phone_numbers_get
    intent: List phone numbers
    question: Which phone numbers are assigned to my organization?
  phrasing_ops: 1
  slug: bluejay-phone-numbers-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Ping API from Bluejay — 1 operation(s) for ping.
  name: Bluejay Ping API
  phrasing_intents:
  - id: pong_v1_ping_get
    intent: Ping the API to check it's up
    question: Is the Bluejay API up right now?
  phrasing_ops: 1
  slug: bluejay-ping-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Prompts API from Bluejay — 6 operation(s) for prompts.
  name: Bluejay Prompts API
  phrasing_intents:
  - id: get_agent_version_by_label_v1_agents__agent_id__prompts_get
    intent: Get one prompt version by label
    question: How do I fetch a single prompt version from an agent by its label?
  - id: create_agent_version_v1_agents__agent_id__prompts_versions_post
    intent: Create a new prompt version
    question: How do I add a new version of a prompt to an agent?
  - id: list_agent_versions_v1_agents__agent_id__prompts_versions_get
    intent: List an agent's prompt versions
    question: Which prompt versions exist for an agent?
  - id: delete_agent_version_by_label_v1_agents__agent_id__prompts_versions_delete
    intent: Delete a prompt version by label
    question: Can I delete a prompt version using its label?
  - id: promote_production_label_v1_agents__agent_id__prompts_promote_post
    intent: Promote a prompt version to production
    question: How do I make a prompt version the production version?
  - id: get_agent_version_v1_agents__agent_id__prompts_versions__version__get
    intent: Get a prompt version by number
    question: How do I fetch a prompt version by its version number?
  - id: delete_agent_version_v1_agents__agent_id__prompts_versions__version__delete
    intent: Delete a prompt version by number
    question: How do I delete a prompt version using its version number?
  - id: get_agent_version_by_id_v1_agents__agent_id__prompts__prompt_id__get
    intent: Get an agent prompt version by its ID
    question: How do I look up an agent's prompt using its prompt ID?
  phrasing_ops: 12
  slug: bluejay-prompts-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Queue Simulation Run API from Bluejay — 1 operation(s) for queue simulation run.
  name: Bluejay Queue Simulation Run API
  phrasing_intents:
  - id: queue_simulation_run_endpoint_v1_queue_simulation_run_post
    intent: Queue a simulation run
    question: How do I queue a simulation run for processing?
  phrasing_ops: 1
  slug: bluejay-queue-simulation-run-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Re-evaluate API from Bluejay — 2 operation(s) for re-evaluate.
  name: Bluejay Re-evaluate API
  phrasing_intents:
  - id: re_evaluate_v1_re_evaluate__conversation_id__post
    intent: Re-evaluate a call by its conversation ID
    question: Can I re-evaluate a call using its conversation ID?
  - id: re_evaluate_simulation_result_v1_re_evaluate_simulation_result__simulation_result_id__post
    intent: Re-evaluate a simulation result
    question: Can I ask for a re-evaluation of a simulation result?
  phrasing_ops: 2
  slug: bluejay-re-evaluate-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Regen Test Scenarios API from Bluejay — 1 operation(s) for regen test scenarios.
  name: Bluejay Regen Test Scenarios API
  phrasing_intents:
  - id: regen_test_scenarios_endpoint_v1_regen_test_scenarios_post
    intent: Regenerate test scenarios from custom instructions
    question: Can I rewrite a batch of existing test scenarios with my own instructions and keep their style and structure?
  phrasing_ops: 1
  slug: bluejay-regen-test-scenarios-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Regeneration API from Bluejay — 1 operation(s) for regeneration.
  name: Bluejay Regeneration API
  phrasing_intents:
  - id: regenerate_test_scenarios_from_community_v1_regenerate_test_scenarios_from_community_post
    intent: Regenerate test scenarios from the community
    question: Can I refresh my test scenarios from the community library?
  phrasing_ops: 1
  slug: bluejay-regeneration-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The retell API from Bluejay — 1 operation(s) for retell.
  name: Bluejay Retell API
  phrasing_intents:
  - id: handle_webhook_v1_integrations_retell_post
    intent: Handle Retell webhook events
    question: How does Bluejay verify Retell webhook signatures?
  - id: sync_single_agent_from_retell_v1_integrations_retell_sync_agent_post
    intent: Sync one Retell agent into Bluejay
    question: How do I bring a single Retell agent into Bluejay?
  - id: sync_retell_agents_v1_integrations_retell_sync_post
    intent: Sync all Retell agents into Bluejay
    question: How do I sync every Retell agent into Bluejay at once?
  - id: list_available_retell_agents_v1_integrations_retell_available_agents_get
    intent: List Retell agents available to sync
    question: Which Retell agents can my API key see before syncing?
  phrasing_ops: 4
  slug: bluejay-retell-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Retrieve Simulation Results API from Bluejay — 1 operation(s) for retrieve simulation results.
  name: Bluejay Retrieve Simulation Results API
  phrasing_intents:
  - id: retrieve_simulation_results_v1_retrieve_simulation_results__simulation_run_id__get
    intent: Get the results of a simulation run
    question: How do I see the results of a completed simulation run?
  - id: retrieve_simulation_result_v1_retrieve_simulation_result__test_result_id__get
    intent: Get one simulation result with custom metrics
    question: How do I fetch a single test result and its custom metrics?
  phrasing_ops: 2
  slug: bluejay-retrieve-simulation-results-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulation Results API from Bluejay — 1 operation(s) for simulation results.
  name: Bluejay Simulation Results API
  phrasing_intents:
  - id: update_simulation_result_v1_update_simulation_result_post
    intent: Record events and tool calls for a simulation result
    question: How do I log events and tool calls for a simulated call?
  phrasing_ops: 1
  slug: bluejay-simulation-results-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulation Runs API from Bluejay — 2 operation(s) for simulation runs.
  name: Bluejay Simulation Runs API
  phrasing_intents:
  - id: cancel_simulation_run_v1_simulation_runs__simulation_run_id__cancel_post
    intent: Cancel an in-flight simulation run
    question: How do I stop a simulation run that is still running?
  - id: delete_simulation_result_v1_simulation_result__simulation_result_id__delete
    intent: Delete one simulation result
    question: How do I remove a single test result from a simulation run?
  - id: delete_simulation_run_v1_simulation_run__simulation_run_id__delete
    intent: Delete a simulation run and its results
    question: How do I delete a whole simulation run and all of its test results?
  phrasing_ops: 3
  slug: bluejay-simulation-runs-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulations API from Bluejay — 3 operation(s) for simulations.
  name: Bluejay Simulations API
  phrasing_intents:
  - id: delete_simulation_v1_simulation__simulation_id__delete
    intent: Delete a simulation
    question: How do I delete a simulation I no longer need?
  - id: update_simulation_v1_simulation__simulation_id__put
    intent: Update a simulation
    question: How do I rename a simulation or change its settings?
  - id: get_simulation_v1_simulation__simulation_id__get
    intent: Get a simulation
    question: How do I look up one simulation by its ID?
  - id: add_digital_humans_to_simulation_v1_simulation__simulation_id__add_digital_humans_post
    intent: Add digital humans to a simulation
    question: How do I add existing digital humans to a simulation?
  - id: remove_digital_humans_from_simulation_v1_simulation__simulation_id__remove_digital_humans_post
    intent: Remove digital humans from a simulation
    question: How do I detach digital humans from a simulation?
  - id: set_simulation_always_on_v1_simulations__simulation_id__always_on_post
    intent: Set a simulation always-on
    question: How do I make a simulation always-on and cascade it to its digital humans?
  - id: create_simulation_v1_create_simulation_post
    intent: Create a new simulation for an agent
    question: How do I set up a brand-new simulation for one of my agents?
  - id: get_all_simulations_v1_get_all_simulations_get
    intent: List all simulations
    question: Which simulations do I have across my organization?
  phrasing_ops: 10
  slug: bluejay-simulations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Subscription API from Bluejay — 4 operation(s) for subscription.
  name: Bluejay Subscription API
  phrasing_intents:
  - id: signup_v1_subscription_signup_post
    intent: Sign up for a paid subscription
    question: How do I create a paid subscription for a customer?
  - id: start_contract_v1_subscription_start_contract_post
    intent: Collect card and start a custom plan
    question: How do I collect a customer's card and start their custom plan?
  - id: start_trial_v1_subscription_start_trial_post
    intent: Start a 7-day free trial
    question: How do I start a 7-day free trial for a new account?
  - id: get_active_package_v1_subscription_active_package_get
    intent: Get the active subscription package
    question: Which package is my org currently subscribed to?
  - id: cancel_subscription_v1_subscription_cancel_post
    intent: Cancel a subscription
    question: How do I cancel my subscription so it ends at the end of the billing period?
  - id: buy_credits_v1_subscription_buy_credits_post
    intent: Buy prepaid credits
    question: How do I add prepaid credits to my account?
  - id: update_autoreload_v1_subscription_update_autoreload_put
    intent: Update auto-reload settings
    question: How do I turn on auto-reload when my credits run low?
  - id: redeem_code_v1_subscription_redeem_code_post
    intent: Redeem a credit code
    question: How do I redeem a credit code to get free credits?
  phrasing_ops: 11
  slug: bluejay-subscription-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Text Simulations API from Bluejay — 2 operation(s) for text simulations.
  name: Bluejay Text Simulations API
  phrasing_intents:
  - id: queue_sms_simulation_run_v1_queue_sms_simulation_run_post
    intent: Queue a simulated SMS conversation
    question: How do I start a simulated SMS conversation with a digital human?
  - id: sms_status_callback_v1_sms_status_post
    intent: Report SMS delivery failures
    question: How do I report failed SMS deliveries from a simulation?
  - id: receive_text_message_v1_receive_text_message_post
    intent: Receive a text message in a simulation
    question: How does a simulated SMS conversation receive a text message?
  phrasing_ops: 3
  slug: bluejay-text-simulations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Traces API from Bluejay — 3 operation(s) for traces.
  name: Bluejay Traces API
  phrasing_intents:
  - id: get_trace_v1_traces__trace_id__post
    intent: Get one trace
    question: Can I fetch a single trace by its ID?
  - id: get_span_v1_spans__trace_id___span_id__post
    intent: Get one span in a trace
    question: Can I read a single span inside a trace?
  - id: get_all_traces_v1_traces_get
    intent: List all traces
    question: How do I list every trace in my organization?
  - id: get_traces_v1_traces_post
    intent: Get several traces by ID or session
    question: Can I fetch all traces of a conversation in one request?
  - id: search_traces_route_v1_traces_search_get
    intent: Search traces
    question: Which traces contain a span that errored with a given name?
  phrasing_ops: 5
  slug: bluejay-traces-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Translation API from Bluejay — 1 operation(s) for translation.
  name: Bluejay Translation API
  phrasing_intents:
  - id: translate_transcript_v1_translate_transcript_post
    intent: Translate a call transcript
    question: How do I translate a customer call transcript into another language?
  phrasing_ops: 1
  slug: bluejay-translation-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Twilio SIP Webhook API from Bluejay — 1 operation(s) for twilio sip webhook.
  name: Bluejay Twilio SIP Webhook API
  phrasing_intents:
  - id: handle_call_webhook_v1_call_webhook_post
    intent: Handle SIP call webhook events
    question: What triggers the SIP call webhook when a call comes in?
  phrasing_ops: 1
  slug: bluejay-twilio-sip-webhook-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Update Schedule API from Bluejay — 1 operation(s) for update schedule.
  name: Bluejay Update Schedule API
  phrasing_intents:
  - id: update_schedule_v1_update_schedule__schedule_id__put
    intent: Update a cron job schedule
    question: How do I change the cron schedule of a cron job?
  phrasing_ops: 1
  slug: bluejay-update-schedule-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The vapi API from Bluejay — 3 operation(s) for vapi.
  name: Bluejay Vapi API
  phrasing_intents:
  - id: handle_webhook_v1_integrations_vapi_post
    intent: Handle VAPI webhook events
    question: How does Bluejay receive VAPI webhook events?
  - id: create_vapi_squad_v1_integrations_vapi_squad_post
    intent: Create a Vapi squad
    question: How do I group several Vapi agents into a squad?
  - id: sync_vapi_agents_v1_integrations_vapi_sync_post
    intent: Sync all Vapi assistants into Bluejay agents
    question: How do I bring all my Vapi assistants into Bluejay?
  - id: sync_single_agent_from_vapi_v1_integrations_vapi_sync_agent_post
    intent: Sync one Vapi agent into Bluejay
    question: How do I bring just one Vapi agent into Bluejay?
  - id: list_vapi_tools_v1_integrations_vapi_tools_get
    intent: List Vapi tools available to my org
    question: Which Vapi tools can my organization use?
  - id: list_vapi_assistant_tools_v1_integrations_vapi_agents__agent_id__tools_get
    intent: List tools on a Vapi assistant
    question: Which tools are attached to a Vapi assistant?
  - id: add_vapi_assistant_tool_v1_integrations_vapi_agents__agent_id__tools_post
    intent: Add a Vapi tool to an assistant
    question: How do I give a Vapi assistant access to a new tool?
  - id: remove_vapi_assistant_tool_v1_integrations_vapi_agents__agent_id__tools__tool_id__delete
    intent: Remove a Vapi tool from an assistant
    question: How do I take a tool away from a Vapi assistant?
  phrasing_ops: 9
  slug: bluejay-vapi-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Webhook Management API from Bluejay — 2 operation(s) for webhook management.
  name: Bluejay Webhook Management API
  phrasing_intents:
  - id: generate_signing_key_v1_generate_signing_key_post
    intent: Generate a signing key for a webhook
    question: How do I get a signing key to verify webhook payloads?
  - id: get_signing_key_v1_get_signing_key_post
    intent: Get a webhook's signing key
    question: What signing key does a webhook use to verify payloads?
  - id: reducto_webhook_v1_webhooks_reducto_post
    intent: Send a Reducto webhook
    question: How do I send a webhook to Reducto?
  - id: firecrawl_webhook_v1_webhooks_firecrawl_post
    intent: Send a Firecrawl webhook
    question: How do I send a webhook to Firecrawl?
  phrasing_ops: 4
  slug: bluejay-webhook-management-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Weekly notifications API from Bluejay — 1 operation(s) for weekly notifications.
  name: Bluejay Weekly notifications API
  phrasing_intents:
  - id: post_weekly_notifications_v1_weekly_notifications_post
    intent: Set weekly digest notification targets
    question: How do I get my weekly digest sent to a list of people?
  phrasing_ops: 1
  slug: bluejay-weekly-notifications-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Agent Versions API from Bluejay — 5 operation(s) for agent versions.
  name: Bluejay Agent Versions API
  phrasing_intents:
  - id: create_agent_version_v1_agents__agent_id__versions_post
    intent: Create a prompt version for an agent
    question: How do I add a new prompt version to an agent?
  - id: list_agent_versions_v1_agents__agent_id__versions_get
    intent: List an agent's prompt versions
    question: Which prompt versions exist for my agent?
  - id: delete_agent_version_by_label_v1_agents__agent_id__versions_delete
    intent: Delete an agent version by label
    question: Can I delete an agent prompt version by its label?
  - id: promote_production_label_v1_agents__agent_id__versions_promote_post
    intent: Promote a version to production
    question: How do I make a prompt version the production version?
  - id: get_agent_version_v1_agents__agent_id__versions__version__get
    intent: Get an agent prompt version by number
    question: What does a particular prompt version of my agent contain?
  - id: delete_agent_version_v1_agents__agent_id__versions__version__delete
    intent: Delete an agent prompt version by number
    question: Can I delete a prompt version by its version number?
  - id: get_agent_version_by_id_v1_agents__agent_id__versions__prompt_id__get
    intent: Get an agent prompt version by its ID
    question: How do I look up an agent's prompt version using its prompt ID?
  - id: delete_agent_version_by_id_v1_agents__agent_id__versions__prompt_id__delete
    intent: Delete an agent prompt version by UUID
    question: Can I delete a prompt version using its UUID?
  phrasing_ops: 11
  slug: bluejay-agent-versions-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Agent Workflow API from Bluejay — 14 operation(s) for agent workflow.
  name: Bluejay Agent Workflow API
  phrasing_intents:
  - id: save_agent_workflow_v1_agents__agent_id__workflow_put
    intent: Save an imported workflow to an agent
    question: How do I attach a parsed IVR diagram to an agent?
  - id: get_workflow_summary_v1_agents__agent_id__workflow_summary_get
    intent: Flatten an agent's stored workflow
    question: What does the stored workflow of my agent look like?
  - id: patch_workflow_node_v1_agents__agent_id__workflow_nodes__node_id__patch
    intent: Edit a workflow node's prompt or name
    question: Can I change the prompt or name of a single workflow node?
  - id: delete_workflow_node_v1_agents__agent_id__workflow_nodes__node_id__delete
    intent: Delete a node from an agent's workflow
    question: How do I remove a node from my agent's workflow?
  - id: add_workflow_node_v1_agents__agent_id__workflow_nodes_post
    intent: Add a node to an agent's workflow
    question: How do I add a new node to an agent's workflow?
  - id: list_workflow_nodes_v1_agents__agent_id__workflow_nodes_get
    intent: List an agent's workflow nodes
    question: Which nodes make up my agent's workflow?
  - id: add_workflow_edge_v1_agents__agent_id__workflow_edges_post
    intent: Connect two workflow nodes with an edge
    question: How do I connect two nodes in an agent's workflow?
  - id: delete_workflow_edge_v1_agents__agent_id__workflow_edges__edge_id__delete
    intent: Delete a workflow edge
    question: How do I remove an edge between two workflow nodes?
  phrasing_ops: 16
  slug: bluejay-agent-workflow-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Aligned Diff API from Bluejay — 1 operation(s) for aligned diff.
  name: Bluejay Aligned Diff API
  phrasing_intents:
  - id: recalculate_aligned_diff_v1_recalculate_aligned_diff__sim_conversation_id__post
    intent: Recompute aligned diff for a conversation
    question: How do I fix a conversation missing its aligned diff?
  phrasing_ops: 1
  slug: bluejay-aligned-diff-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Amelia API from Bluejay — 4 operation(s) for amelia.
  name: Bluejay Amelia API
  phrasing_intents:
  - id: list_amelia_domains_v1_integrations_amelia_domains_get
    intent: List Amelia domains
    question: Which Amelia domains can my credentials see?
  - id: list_amelia_flows_v1_integrations_amelia_flows_get
    intent: List Amelia flows in a domain
    question: What Amelia flows are available in a domain?
  - id: list_amelia_agents_v1_integrations_amelia_agents_get
    intent: List Amelia agents in a domain
    question: Which Amelia agents exist in a domain?
  - id: sync_amelia_agents_v1_integrations_amelia_sync_post
    intent: Sync Amelia agents with Bluejay
    question: How do I import my Amelia cognitive agents into Bluejay?
  phrasing_ops: 4
  slug: bluejay-amelia-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The BBB API from Bluejay — 2 operation(s) for bbb.
  name: Bluejay BBB API
  phrasing_intents:
  - id: seed_bbb_agents_endpoint_v1_seed_bbb_agents_post
    intent: Seed the BBB LiveKit agents
    question: How do I seed the BBB LiveKit agents for a new organization?
  - id: bbb_livekit_token_v1_bbb_livekit_token__secret__post
    intent: Mint a BBB LiveKit room token
    question: How do I mint a LiveKit room token for a BBB agent?
  phrasing_ops: 2
  slug: bluejay-bbb-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Bluejay as Code API from Bluejay — 2 operation(s) for bluejay as code.
  name: Bluejay Bluejay as Code API
  phrasing_intents:
  - id: pull_bluejay_as_code_v1_bluejay_as_code__root_type___root_id__get
    intent: Pull Bluejay As Code
    question: Can I fetch the Bluejay As Code for an agent or simulation?
  - id: push_bluejay_as_code_v1_bluejay_as_code_post
    intent: Push Bluejay As Code
    question: How do I upload agents, simulations and digital humans as Bluejay As Code?
  phrasing_ops: 2
  slug: bluejay-bluejay-as-code-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The BluejayAI References API from Bluejay — 2 operation(s) for bluejayai references.
  name: Bluejay BluejayAI References API
  phrasing_intents:
  - id: search_references_v1_bluejay_ai_search_references_get
    intent: Search references in my org
    question: How do I find references in my organization by keyword?
  - id: resolve_references_v1_bluejay_ai_resolve_references_post
    intent: Fetch full data for reference mentions
    question: How do I get the full row data for every {type, id} mention in my org?
  phrasing_ops: 2
  slug: bluejay-bluejayai-references-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Custom Metric Templates API from Bluejay — 8 operation(s) for custom metric templates.
  name: Bluejay Custom Metric Templates API
  phrasing_intents:
  - id: list_custom_metric_templates_v1_custom_metric_templates_get
    intent: List custom metric templates (v1 path)
    question: Which custom metric templates are in the global library?
  - id: list_custom_metric_templates_v1_metric_templates_get
    intent: List the metric templates library
    question: What custom metric templates are in the library?
  - id: get_custom_metric_template_v1_custom_metric_template__template_id__get
    intent: Get a custom metric template (v1 path)
    question: How do I read one custom-metric-template by ID?
  - id: get_custom_metric_template_v1_metric_template__template_id__get
    intent: Get a custom metric template
    question: Can I look up a single custom metric template by ID?
  - id: admin_create_bluejay_template_v1_admin_custom_metric_templates_post
    intent: Seed the library with a custom metric template (v1 path)
    question: How do I seed the global library with a new custom-metric-template?
  - id: admin_create_bluejay_template_v1_admin_metric_templates_post
    intent: Create a custom metric template
    question: How do I create a custom metric template for the library?
  - id: admin_delete_template_v1_admin_custom_metric_template__template_id__delete
    intent: Delete a custom metric template (v1 path)
    question: How do I delete a custom-metric-template from the library?
  - id: admin_delete_template_v1_admin_metric_template__template_id__delete
    intent: Delete a metric template as an admin
    question: How do I permanently delete a metric template using the admin endpoint?
  phrasing_ops: 8
  slug: bluejay-custom-metric-templates-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Dashboards API from Bluejay — 4 operation(s) for dashboards.
  name: Bluejay Dashboards API
  phrasing_intents:
  - id: list_dashboards_v1_dashboards_get
    intent: List organization dashboards
    question: Which dashboards exist in my organization?
  - id: create_dashboard_v1_dashboards_post
    intent: Create an empty dashboard
    question: How do I create a blank dashboard to add widgets to?
  - id: get_dashboard_v1_dashboards__dashboard_id__get
    intent: Get a dashboard with its widgets
    question: What widgets and layout does a dashboard have?
  - id: update_dashboard_v1_dashboards__dashboard_id__put
    intent: Rename or clear a dashboard's description
    question: Can I rename a dashboard?
  - id: delete_dashboard_v1_dashboards__dashboard_id__delete
    intent: Delete a dashboard and its widgets
    question: Can I delete a dashboard and everything on it?
  - id: duplicate_dashboard_v1_dashboards__dashboard_id__duplicate_post
    intent: Make a copy of a dashboard
    question: How do I copy a dashboard so my team can customize it?
  - id: update_dashboard_layout_v1_dashboards__dashboard_id__layout_put
    intent: Reposition or resize dashboard widgets
    question: How do I move widgets around on a dashboard?
  phrasing_ops: 7
  slug: bluejay-dashboards-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Documents API from Bluejay — 6 operation(s) for documents.
  name: Bluejay Documents API
  phrasing_intents:
  - id: get_upload_url_v1_document_get_upload_url_post
    intent: Get a presigned upload URL for a document
    question: How do I get a presigned URL to upload a document file before creating the document row?
  - id: create_document_v1_document_post
    intent: Create a document row and start ingestion
    question: How do I create a document row and kick off ingestion after uploading the file?
  - id: get_document_v1_document__document_id__get
    intent: Get a document
    question: How do I look up a document by its ID?
  - id: delete_document_v1_document__document_id__delete
    intent: Delete a document
    question: How do I delete a document?
  - id: get_document_content_v1_document__document_id__content_get
    intent: Get a typed-text document's parsed content
    question: How do I get the parsed markdown of a typed-text document?
  - id: update_document_content_v1_document__document_id__content_put
    intent: Overwrite a typed-text document's content
    question: How do I edit the content of a typed-text document?
  - id: get_document_download_url_v1_document__document_id__download_get
    intent: Get a download URL for a document
    question: How do I download the original file a user uploaded?
  - id: retry_document_ingestion_v1_document__document_id__retry_post
    intent: Retry a document's ingestion job
    question: How do I re-run ingestion for a document that failed?
  phrasing_ops: 8
  slug: bluejay-documents-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Email Simulations API from Bluejay — 2 operation(s) for email simulations.
  name: Bluejay Email Simulations API
  phrasing_intents:
  - id: queue_email_simulation_run_v1_queue_email_simulation_run_post
    intent: Run an email simulation
    question: How do I start an email simulation for a prompt?
  - id: email_sns_webhook_v1_email_sns_post
    intent: Handle inbound and outbound email events
    question: How do I receive inbound email receipt notifications?
  phrasing_ops: 2
  slug: bluejay-email-simulations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The google_agents API from Bluejay — 3 operation(s) for google_agents.
  name: Bluejay Google Agents API
  phrasing_intents:
  - id: list_available_google_agents_v1_integrations_google_agents_available_get
    intent: List Google Agents visible to the org
    question: Which Google Conversational Engagement Service and Dialogflow CX agents can my organization see?
  - id: verify_google_connection_v1_integrations_google_agents_test_connection_post
    intent: Verify the Google Agents connection
    question: Can I check that Bluejay can reach Google Conversational Engagement Service and Dialogflow CX?
  - id: sync_google_agents_v1_integrations_google_agents_sync_post
    intent: Sync Google Agents with Bluejay
    question: How do I bring all my Google Conversational Engagement Service and Dialogflow CX agents into Bluejay?
  phrasing_ops: 3
  slug: bluejay-google-agents-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The google_ces API from Bluejay — 2 operation(s) for google_ces.
  name: Bluejay Google Ces API
  phrasing_intents:
  - id: mint_token_v1_integrations_google_ces_mint_token_post
    intent: Mint a Google CES token for a conversation
    question: How do I mint a Google CES token for a simulated conversation?
  - id: resolve_tool_response_endpoint_v1_integrations_google_ces_resolve_tool_response_post
    intent: Resolve a tool response for Google CES
    question: How do I send a tool response back to Google CES?
  phrasing_ops: 2
  slug: bluejay-google-ces-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The google_dfcx API from Bluejay — 1 operation(s) for google_dfcx.
  name: Bluejay Google Dfcx API
  phrasing_intents:
  - id: mint_token_v1_integrations_google_dfcx_mint_token_post
    intent: Mint a Google Dialogflow CX webhook token
    question: How do I get a webhook token for a Dialogflow CX integration?
  phrasing_ops: 1
  slug: bluejay-google-dfcx-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Bluejay — 2 operation(s) for health.
  name: Bluejay Health API
  phrasing_intents:
  - id: check_health_health_get
    intent: Check the service health
    question: Is the Bluejay service up and responding?
  - id: check_health_deps_health_deps_get
    intent: Check the health of dependencies
    question: Are the service's dependencies healthy?
  phrasing_ops: 2
  slug: bluejay-health-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Human Edits API from Bluejay — 12 operation(s) for human edits.
  name: Bluejay Human Edits API
  phrasing_intents:
  - id: override_custom_metric_result_v1_evaluation__evaluation_id__custom_metric__custom_metric_id__patch
    intent: Override a custom metric result (v1)
    question: How do I manually override a custom metric result on an evaluation?
  - id: override_custom_metric_result_v1_evaluation__evaluation_id__metric__custom_metric_id__patch
    intent: Override a custom metric result (v1, metric path)
    question: Is there a metric path for overriding a custom metric result?
  - id: override_goal_result_v1_evaluation__evaluation_id__goal_patch
    intent: Override a goal result
    question: How do I override the goal success result on an evaluation?
  - id: override_hallucination_result_v1_evaluation__evaluation_id__hallucination_patch
    intent: Override a hallucination verdict
    question: How do I override the hallucination verdict on an evaluation?
  - id: override_redundancy_result_v1_evaluation__evaluation_id__redundancy_patch
    intent: Override a redundancy verdict
    question: How do I override the redundancy verdict on an evaluation?
  - id: override_pronunciation_result_v1_evaluation__evaluation_id__pronunciation_patch
    intent: Override a pronunciation score
    question: How do I override the pronunciation score on an evaluation?
  - id: revert_custom_metric_override_v1_evaluation__evaluation_id__custom_metric__custom_metric_id__override_delete
    intent: Revert a custom metric override (v1)
    question: How do I undo a custom metric override on an evaluation?
  - id: revert_custom_metric_override_v1_evaluation__evaluation_id__metric__custom_metric_id__override_delete
    intent: Revert a custom metric override (v1, metric path)
    question: Is there a metric path for reverting a custom metric override?
  phrasing_ops: 12
  slug: bluejay-human-edits-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Internal API from Bluejay — 5 operation(s) for internal.
  name: Bluejay Internal API
  phrasing_intents:
  - id: run_scheduled_simulation_v1_internal_run_scheduled_simulation_post
    intent: Run a scheduled simulation
    question: How do I trigger a scheduled simulation run from the cron service?
  - id: internal_spend_allowed_v1_internal_spend_allowed__agent_id__get
    intent: Check if an agent can spend
    question: Is new billable work allowed for this agent?
  - id: run_autosync_v1_internal_run_autosync_post
    intent: Run an autosync for a provider
    question: How do I fire an autosync for a provider?
  - id: purge_recently_deleted_tick_v1_internal_purge_recently_deleted_post
    intent: Purge recently deleted items
    question: How do I purge items that were recently deleted?
  - id: sweep_journeys_tick_v1_internal_sweep_journeys_post
    intent: Sweep the journey scheduler
    question: How does the journey scheduler sweep tick work?
  - id: run_uptime_check_v1_internal_uptime_checks__check_id__run_post
    intent: Run an uptime check
    question: How does the uptime engine start a v2 uptime check?
  phrasing_ops: 6
  slug: bluejay-internal-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Issues API from Bluejay — 2 operation(s) for issues.
  name: Bluejay Issues API
  phrasing_intents:
  - id: list_issues_deprecated_v1_issues_get
    intent: List observability issues (deprecated)
    question: What observability issues are open in my organization?
  - id: get_issue_deprecated_v1_issues__issue_id__get
    intent: Get one observability issue (deprecated)
    question: What's the status of a specific v1 issue?
  - id: update_issue_deprecated_v1_issues__issue_id__put
    intent: Update an observability issue (deprecated)
    question: How do I resolve a deprecated v1 issue?
  phrasing_ops: 3
  slug: bluejay-issues-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Journey Steps API from Bluejay — 1 operation(s) for journey steps.
  name: Bluejay Journey Steps API
  phrasing_intents:
  - id: generate_journey_steps_endpoint_v1_generate_journey_steps_post
    intent: Draft journey steps from a plain description
    question: Can I turn a plain-language agent journey description into a step-by-step plan?
  phrasing_ops: 1
  slug: bluejay-journey-steps-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Live Transcripts API from Bluejay — 1 operation(s) for live transcripts.
  name: Bluejay Live Transcripts API
  phrasing_intents:
  - id: get_live_transcript_history_v1_live_transcript__sim_conversation_id__history_get
    intent: Get the buffered transcript of a conversation
    question: Can I fetch the conversation transcript from Redis even if the WebSocket dropped?
  phrasing_ops: 1
  slug: bluejay-live-transcripts-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The livekit API from Bluejay — 1 operation(s) for livekit.
  name: Bluejay Livekit API
  phrasing_intents:
  - id: handle_webhook_v1_integrations_livekit__token__post
    intent: Handle a LiveKit integration webhook
    question: How does Bluejay receive a LiveKit room event webhook?
  phrasing_ops: 1
  slug: bluejay-livekit-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Metronome Webhook API from Bluejay — 1 operation(s) for metronome webhook.
  name: Bluejay Metronome Webhook API
  phrasing_intents:
  - id: receive_metronome_webhook_v1_metronome_webhook_post
    intent: Receive the Metronome usage webhook
    question: How does Metronome send usage alerts to my app?
  phrasing_ops: 1
  slug: bluejay-metronome-webhook-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Observability Conversations API from Bluejay — 2 operation(s) for observability conversations.
  name: Bluejay Observability Conversations API
  phrasing_intents:
  - id: query_observability_conversations_v1_observability_conversations_get
    intent: Query production conversations
    question: How do I see every production conversation flagged by a metric?
  - id: get_observability_conversation_v1_observability_conversations__conversation_id__get
    intent: Get one observability conversation
    question: How do I read the transcript of a flagged conversation?
  phrasing_ops: 2
  slug: bluejay-observability-conversations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Observability Issues API from Bluejay — 2 operation(s) for observability issues.
  name: Bluejay Observability Issues API
  phrasing_intents:
  - id: list_observability_issues_v1_observability_issues_get
    intent: List observability issues
    question: Which observability issues are open in my org?
  - id: get_observability_issue_v1_observability_issues__issue_id__get
    intent: Get an observability issue
    question: What is the status of a specific observability issue?
  - id: update_observability_issue_v1_observability_issues__issue_id__put
    intent: Update an observability issue
    question: How do I mark an observability issue as resolved?
  phrasing_ops: 3
  slug: bluejay-observability-issues-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The oidc API from Bluejay — 2 operation(s) for oidc.
  name: Bluejay Oidc API
  phrasing_intents:
  - id: openid_configuration__well_known_openid_configuration_get
    intent: Get the OpenID configuration
    question: Where do I find the OpenID issuer and token endpoints for Bluejay?
  - id: jwks__well_known_jwks_json_get
    intent: Get the public signing keys
    question: Where are the public keys I need to verify ID tokens?
  phrasing_ops: 2
  slug: bluejay-oidc-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The OpenAI API from Bluejay — 1 operation(s) for openai.
  name: Bluejay Open AI API
  phrasing_intents:
  - id: create_openai_realtime_session_v1_integrations_openai_realtime_session_post
    intent: Start an OpenAI Realtime session
    question: How do I get the Realtime URL and auth headers for a simulated call?
  phrasing_ops: 1
  slug: bluejay-openai-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Personalities API from Bluejay — 3 operation(s) for personalities.
  name: Bluejay Personalities API
  phrasing_intents:
  - id: list_personalities_v1_personalities_get
    intent: List the personality library
    question: What personalities are in my organization's library?
  - id: create_personalities_v1_personalities_post
    intent: Create a personality for a user
    question: How do I create a digital personality for a user?
  - id: update_personality_v1_personalities__personality_id__patch
    intent: Update a personality
    question: Can I change a personality's accent or voice speed?
  - id: delete_personality_v1_personalities__personality_id__delete
    intent: Delete a personality
    question: How do I remove a personality from the library?
  - id: list_simulation_personalities_v1_simulations__simulation_id__personalities_get
    intent: List personalities in a simulation
    question: Which personalities does a given simulation run against?
  - id: set_simulation_personalities_v1_simulations__simulation_id__personalities_put
    intent: Set the personalities a simulation runs against
    question: How do I change which personalities a simulation runs against?
  phrasing_ops: 6
  slug: bluejay-personalities-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Preview Chat API from Bluejay — 1 operation(s) for preview chat.
  name: Bluejay Preview Chat API
  phrasing_intents:
  - id: preview_chat_v1_agents__agent_id__preview_chat_post
    intent: Send a message to a draft agent
    question: How do I test one turn of a draft agent before saving it?
  phrasing_ops: 1
  slug: bluejay-preview-chat-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Recently Deleted API from Bluejay — 2 operation(s) for recently deleted.
  name: Bluejay Recently Deleted API
  phrasing_intents:
  - id: restore_recently_deleted_v1_recently_deleted_restore_post
    intent: Restore something recently deleted
    question: Can I bring back a record that was recently deleted?
  - id: hard_delete_recently_deleted_v1_recently_deleted__entity_type___entity_id__delete
    intent: Delete a recently deleted item now
    question: Can I purge a recently deleted item before the scheduled cleanup?
  phrasing_ops: 2
  slug: bluejay-recently-deleted-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Red-Team Simulations API from Bluejay — 4 operation(s) for red-team simulations.
  name: Bluejay Red-Team Simulations API
  phrasing_intents:
  - id: get_entitlements_v1_red_team_simulations_entitlements_get
    intent: Check red-team simulation entitlements
    question: Which red-team simulations can my organization run?
  - id: start_simulation_v1_red_team_simulations_post
    intent: Start a red-team simulation
    question: How do I start a red-team test against an agent?
  - id: list_simulations_v1_red_team_simulations_get
    intent: List red-team simulations
    question: What red-team simulations are running or have run?
  - id: get_simulation_v1_red_team_simulations__test_id__get
    intent: Get a red-team simulation
    question: What is the status of a red-team simulation?
  - id: stop_simulation_v1_red_team_simulations__test_id__stop_post
    intent: Stop a red-team simulation
    question: How do I stop a red-team simulation early?
  phrasing_ops: 5
  slug: bluejay-red-team-simulations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Rerun Simulation Results API from Bluejay — 1 operation(s) for rerun simulation results.
  name: Bluejay Rerun Simulation Results API
  phrasing_intents:
  - id: rerun_simulation_results_v1_rerun_simulation_results_post
    intent: Rerun failed conversations in a simulation run
    question: How do I rerun a batch of failed conversations in a simulation run?
  phrasing_ops: 1
  slug: bluejay-rerun-simulation-results-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Scenario Builder API from Bluejay — 6 operation(s) for scenario builder.
  name: Bluejay Scenario Builder API
  phrasing_intents:
  - id: create_workflow_v2_v1_scenario_post
    intent: Create a scenario workflow
    question: How do I create a new scenario workflow from a React Flow graph?
  - id: list_workflows_v2_v1_scenario_get
    intent: List scenario workflows
    question: Which scenario workflows exist in my organization?
  - id: validate_workflow_definition_v1_scenario_validate_definition_post
    intent: Validate a scenario workflow definition
    question: Can I check a React Flow graph for a scenario workflow without saving it?
  - id: generate_workflow_from_prompt_v1_scenario_generate_from_prompt_post
    intent: Generate a scenario workflow from a prompt
    question: Can I turn a natural language prompt into a scenario workflow?
  - id: generate_workflow_definition_v1_scenario_generate_definition_post
    intent: Generate a scenario workflow definition (deprecated)
    question: Is there an older endpoint that generates a scenario workflow definition?
  - id: duplicate_workflow_v2_v1_scenario__workflow_id__duplicate_post
    intent: Duplicate a scenario workflow
    question: Can I make a copy of an existing scenario workflow?
  - id: get_workflow_v2_v1_scenario__workflow_id__get
    intent: Get a scenario workflow
    question: How do I view one scenario workflow by ID?
  - id: update_workflow_v2_v1_scenario__workflow_id__put
    intent: Update a scenario workflow
    question: Can I change the name or agents on an existing scenario workflow?
  phrasing_ops: 9
  slug: bluejay-scenario-builder-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Schedule API from Bluejay — 1 operation(s) for schedule.
  name: Bluejay Schedule API
  phrasing_intents:
  - id: get_schedule_v1_schedule__schedule_id__get
    intent: Get a schedule
    question: How do I look up one schedule by its ID?
  phrasing_ops: 1
  slug: bluejay-schedule-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Schedules API from Bluejay — 1 operation(s) for schedules.
  name: Bluejay Schedules API
  phrasing_intents:
  - id: list_schedules_v1_schedules_get
    intent: List schedules
    question: What recurring schedules are set up for my organization?
  phrasing_ops: 1
  slug: bluejay-schedules-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The SCIM API from Bluejay — 6 operation(s) for scim.
  name: Bluejay SCIM API
  phrasing_intents:
  - id: create_scim_token_v1_scim_token_post
    intent: Mint a SCIM token for user provisioning
    question: How do I generate a new SCIM token for provisioning users?
  - id: revoke_scim_token_v1_scim_token_delete
    intent: Revoke the SCIM token
    question: How do I invalidate the SCIM token?
  - id: get_service_provider_config_v1_scim_ServiceProviderConfig_get
    intent: Get SCIM service provider configuration
    question: What SCIM capabilities does the service provider support?
  - id: get_resource_types_v1_scim_ResourceTypes_get
    intent: List SCIM resource types
    question: Which resource types can I provision over SCIM?
  - id: get_schemas_v1_scim_Schemas_get
    intent: List SCIM schemas
    question: What schemas does SCIM use for users and groups?
  - id: list_users_v1_scim_Users_get
    intent: List users provisioned over SCIM
    question: How do I list users provisioned through SCIM?
  - id: create_user_v1_scim_Users_post
    intent: Provision a user over SCIM
    question: How do I provision a new user through SCIM?
  - id: get_user_v1_scim_Users__scim_user_id__get
    intent: Get a SCIM user
    question: How do I look up one provisioned user by ID?
  phrasing_ops: 11
  slug: bluejay-scim-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Self-Improve API from Bluejay — 3 operation(s) for self-improve.
  name: Bluejay Self Improve API
  phrasing_intents:
  - id: start_run_v1_self_improve_runs_post
    intent: Start a self-improve run
    question: How do I let an agent improve itself through simulation?
  - id: list_runs_v1_self_improve_runs_get
    intent: List self-improve runs
    question: Which self-improve runs have I started?
  - id: get_run_v1_self_improve_runs__run_id__get
    intent: Get a self-improve run
    question: What's the status of a self-improve run?
  - id: stop_run_v1_self_improve_runs__run_id__stop_post
    intent: Stop a self-improve run
    question: How do I stop a self-improve run early?
  phrasing_ops: 4
  slug: bluejay-self-improve-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Sierra API from Bluejay — 1 operation(s) for sierra.
  name: Bluejay Sierra API
  phrasing_intents:
  - id: create_sierra_voice_session_v1_integrations_sierra_voice_session_post
    intent: Get the LiveKit URL for a Sierra call
    question: How does the LiveKit bridge connect to a simulated Sierra call?
  phrasing_ops: 1
  slug: bluejay-sierra-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulation Issues API from Bluejay — 2 operation(s) for simulation issues.
  name: Bluejay Simulation Issues API
  phrasing_intents:
  - id: list_simulation_issues_v1_simulations_issues_get
    intent: List simulation issues
    question: Which issues are open in my simulations?
  - id: get_simulation_issue_v1_simulations_issues__issue_id__get
    intent: Get one simulation issue
    question: What's the status of a specific simulation issue?
  - id: update_simulation_issue_v1_simulations_issues__issue_id__put
    intent: Update a simulation issue
    question: How do I close a simulation issue?
  phrasing_ops: 3
  slug: bluejay-simulation-issues-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Slack Assistant API from Bluejay — 2 operation(s) for slack assistant.
  name: Bluejay Slack Assistant API
  phrasing_intents:
  - id: slack_assistant_events_v1_slack_assistant_events_post
    intent: Send events to the Slack Assistant
    question: How does the Slack Assistant receive events from my app?
  - id: slack_assistant_interactions_v1_slack_assistant_interactions_post
    intent: Approve or cancel Slack Assistant interactions
    question: How do I approve or cancel a Slack Assistant interaction?
  phrasing_ops: 2
  slug: bluejay-slack-assistant-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The SMS Testing API from Bluejay — 4 operation(s) for sms testing.
  name: Bluejay SMS Testing API
  slug: bluejay-sms-testing-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Stripe Webhook API from Bluejay — 1 operation(s) for stripe webhook.
  name: Bluejay Stripe Webhook API
  phrasing_intents:
  - id: receive_stripe_webhook_v1_stripe_webhook_post
    intent: Receive Stripe webhook events
    question: How does Bluejay receive Stripe payment events over webhook?
  phrasing_ops: 1
  slug: bluejay-stripe-webhook-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The twins API from Bluejay — 2 operation(s) for twins.
  name: Bluejay Twins API
  phrasing_intents:
  - id: screen_task_v1_internal_twins_screen_post
    intent: Screen a task for twins
    question: How do I screen a task for a twin?
  - id: check_consent_audio_v1_internal_twins_consent_post
    intent: Check consent audio
    question: How do I check whether a consent audio matches the expected phrase?
  phrasing_ops: 2
  slug: bluejay-twins-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Uptime API from Bluejay — 7 operation(s) for uptime.
  name: Bluejay Uptime API
  phrasing_intents:
  - id: list_uptime_monitors_v1_uptime_monitors_get
    intent: List uptime monitors (v1)
    question: Which uptime monitors are set up in my organization?
  - id: create_uptime_monitor_v1_uptime_monitors_post
    intent: Create an uptime monitor (v1)
    question: How do I set up a new uptime monitor with the v1 endpoint?
  - id: get_uptime_monitor_v1_uptime_monitors__monitor_id__get
    intent: Get an uptime monitor (v1)
    question: What frequency and checks does a v1 uptime monitor have?
  - id: update_uptime_monitor_v1_uptime_monitors__monitor_id__put
    intent: Update an uptime monitor (v1)
    question: How do I change the checks on an existing v1 uptime monitor?
  - id: delete_uptime_monitor_v1_uptime_monitors__monitor_id__delete
    intent: Delete an uptime monitor (v1)
    question: How do I delete a v1 uptime monitor?
  - id: get_uptime_monitor_series_v1_uptime_monitors__monitor_id__series_get
    intent: Get uptime series for a monitor (v1)
    question: What has a v1 uptime monitor's uptime been over the last 30 days?
  - id: resolve_uptime_incidents_v1_uptime_monitors__monitor_id__incidents_resolve_post
    intent: Resolve all incidents on a monitor (v1)
    question: How do I clear every unresolved DOWN check on a v1 monitor?
  - id: resolve_uptime_check_v1_uptime_monitors__monitor_id__checks__check_id__resolve_post
    intent: Resolve one check on a monitor (v1)
    question: How do I mark just one DOWN check as resolved without clearing the rest?
  phrasing_ops: 24
  slug: bluejay-uptime-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Usage Alerts API from Bluejay — 2 operation(s) for usage alerts.
  name: Bluejay Usage Alerts API
  phrasing_intents:
  - id: create_usage_alert_endpoint_v1_usage_alerts_post
    intent: Create a usage alert
    question: How do I get an alert when my usage is running low?
  - id: list_usage_alerts_endpoint_v1_usage_alerts_get
    intent: List usage alerts
    question: Which usage alerts are set up for my organization?
  - id: update_usage_alert_endpoint_v1_usage_alerts__usage_alert_id__put
    intent: Update a usage alert
    question: Can I change the threshold of an existing usage alert?
  - id: delete_usage_alert_endpoint_v1_usage_alerts__usage_alert_id__delete
    intent: Delete a usage alert
    question: How do I remove a usage alert I no longer need?
  phrasing_ops: 4
  slug: bluejay-usage-alerts-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Voice Clones API from Bluejay — 3 operation(s) for voice clones.
  name: Bluejay Voice Clones API
  phrasing_intents:
  - id: create_voice_clone_v1_voice_clones_post
    intent: Clone a voice from audio clips
    question: How do I clone a voice from my own audio clips?
  - id: list_voice_clones_v1_voice_clones_get
    intent: List cloned voices
    question: Which cloned voices does my organization own?
  - id: preview_voice_clone_v1_voice_clones__voice_id__preview_post
    intent: Preview a voice clone
    question: Can I hear a sample of a voice clone before using it?
  - id: delete_voice_clone_v1_voice_clones__voice_id__delete
    intent: Delete a voice clone
    question: How do I delete a voice clone I no longer need?
  - id: update_voice_clone_v1_voice_clones__voice_id__patch
    intent: Rename or set gender of a voice clone
    question: Can I rename a voice clone or change its gender?
  phrasing_ops: 5
  slug: bluejay-voice-clones-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Voice Generation API from Bluejay — 1 operation(s) for voice generation.
  name: Bluejay Voice Generation API
  phrasing_intents:
  - id: generate_voice_v1_voice_generation_post
    intent: Generate a reusable voice from a description
    question: How do I create a reusable voice from a description?
  phrasing_ops: 1
  slug: bluejay-voice-generation-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Widgets API from Bluejay — 3 operation(s) for widgets.
  name: Bluejay Widgets API
  phrasing_intents:
  - id: list_widgets_v1_widgets_get
    intent: List widgets on dashboards
    question: Which widgets are on my dashboards?
  - id: create_widget_v1_widgets_post
    intent: Create a widget on a dashboard
    question: How do I add a chart widget to a dashboard?
  - id: get_widget_v1_widgets__widget_id__get
    intent: Get a widget with its metrics
    question: What metrics does a particular widget show?
  - id: update_widget_v1_widgets__widget_id__put
    intent: Replace a widget's configuration
    question: How do I change the chart type of an existing widget?
  - id: delete_widget_v1_widgets__widget_id__delete
    intent: Delete a widget and its metrics
    question: How do I remove a widget from a dashboard?
  - id: duplicate_widget_v1_widgets__widget_id__duplicate_post
    intent: Copy a widget to another dashboard
    question: Can I duplicate a widget onto a different dashboard?
  phrasing_ops: 6
  slug: bluejay-widgets-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Workflow Extraction API from Bluejay — 4 operation(s) for workflow extraction.
  name: Bluejay Workflow Extraction API
  phrasing_intents:
  - id: presign_upload_v1_workflow_extraction_uploads_post
    intent: Get a presigned URL to upload a document
    question: How do I get a presigned URL to upload a file before running workflow extraction?
  - id: presign_download_v1_workflow_extraction_uploads_download_url_post
    intent: Presign a download for workflow extraction
    question: How does the frontend get read access to an uploaded document for workflow extraction?
  - id: submit_extraction_job_v1_workflow_extraction_jobs_post
    intent: Submit a workflow extraction job
    question: How do I kick off workflow extraction on a document?
  - id: get_extraction_job_v1_workflow_extraction_jobs__provider_job_id__get
    intent: Get a workflow extraction job
    question: Has my workflow extraction job finished?
  phrasing_ops: 4
  slug: bluejay-workflow-extraction-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Workspaces API from Bluejay — 8 operation(s) for workspaces.
  name: Bluejay Workspaces API
  phrasing_intents:
  - id: get_workspaces_v1_workspaces_get
    intent: List workspaces I can act in
    question: Which workspaces can I act in?
  - id: create_workspace_v1_workspaces_post
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: get_workspace_budget_v1_workspaces_budget_get
    intent: Get the org's workspace credit budget
    question: What is my organization's credit ceiling for workspaces?
  - id: get_workspace_spend_v1_workspaces_spend_get
    intent: Get workspace spend
    question: How much has a workspace actually spent this billing period?
  - id: select_workspace_v1_workspaces__workspace_id__select_post
    intent: Select a workspace
    question: How do I record which workspace I'm acting in?
  - id: update_workspace_v1_workspaces__workspace_id__patch
    intent: Update a workspace
    question: How do I rename a workspace?
  - id: delete_workspace_v1_workspaces__workspace_id__delete
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: get_workspace_members_v1_workspaces__workspace_id__members_get
    intent: List a workspace's members
    question: Who are the members of a workspace?
  phrasing_ops: 12
  slug: bluejay-workspaces-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Azure DevOps API from Bluejay, for azure devops.
  name: Bluejay Azure DevOps API
  phrasing_intents:
  - id: azure_devops_webhook_v1_azure_devops_webhook_post
    intent: Send an Azure DevOps webhook
    question: How do I send a webhook notification to Azure DevOps?
  phrasing_ops: 1
  slug: bluejay-azure-devops-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The BOG API from Bluejay, for bog.
  name: Bluejay BOG API
  phrasing_intents:
  - id: get_bog_connections_v1_bog_connections_get
    intent: List GitHub connections with BOG settings
    question: Which GitHub installations have BOG set up for my organization?
  - id: patch_bog_settings_v1_bog_connections__connection_id__settings_patch
    intent: Change a connection's BOG settings
    question: How do I change which branches BOG scans for one GitHub connection?
  - id: get_bog_branches_v1_bog_connections__connection_id__branches_get
    intent: List branches BOG scans for a repo
    question: Which branches does BOG scan for a particular repository?
  - id: get_bog_scans_v1_bog_scans_get
    intent: List recent BOG scans
    question: What BOG scans have run recently?
  - id: post_bog_scan_v1_bog_scans_post
    intent: Start a BOG scan now
    question: How do I kick off a BOG scan of specific repositories right away?
  - id: get_bog_suggestions_v1_bog_suggestions_get
    intent: List BOG code suggestions
    question: What agents and changes has BOG found in my code?
  - id: get_bog_suggestion_v1_bog_suggestions__suggestion_id__get
    intent: Get one BOG suggestion
    question: What does a specific BOG suggestion want me to do?
  - id: confirm_bog_suggestion_v1_bog_suggestions__suggestion_id__confirm_post
    intent: Confirm a BOG suggestion
    question: How do I create the agent, tests and simulation for a BOG suggestion?
  phrasing_ops: 11
  slug: bluejay-bog-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The CI Integrations API from Bluejay, for ci integrations.
  name: Bluejay CI Integrations API
  phrasing_intents:
  - id: get_install_url_v1_ci_github_install_url_get
    intent: Get the GitHub install URL
    question: How do I get a link to install the GitHub app for my organization?
  - id: connect_github_v1_ci_github_connect_post
    intent: Connect a GitHub installation
    question: How do I finish connecting a GitHub installation after the user approves it?
  - id: connect_azure_devops_v1_ci_azure_devops_connect_post
    intent: Connect an Azure DevOps organization
    question: How do I connect my Azure DevOps organization to Bluejay?
  - id: get_gitlab_authorize_url_v1_ci_gitlab_authorize_url_get
    intent: Get the GitLab authorize URL
    question: How do I get a link to authorize GitLab for my organization?
  - id: connect_gitlab_v1_ci_gitlab_connect_post
    intent: Connect GitLab with an authorization code
    question: How do I finish connecting GitLab after the user approves it?
  - id: connect_gitlab_token_v1_ci_gitlab_connect_token_post
    intent: Connect GitLab with a personal access token
    question: How do I connect GitLab using a personal access token instead of the OAuth flow?
  - id: get_connections_v1_ci_connections_get
    intent: List connected CI accounts
    question: Which GitHub, Azure DevOps or GitLab accounts are connected to my organization?
  - id: remove_connection_v1_ci_connections__connection_id__delete
    intent: Disconnect a CI connection
    question: How do I disconnect a GitHub, Azure DevOps or GitLab account from Bluejay?
  phrasing_ops: 14
  slug: bluejay-ci-integrations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Custom Metrics v2 API from Bluejay, for custom metrics v2.
  name: Bluejay Custom Metrics v2 API
  phrasing_intents:
  - id: create_metrics_v2_v2_create_metrics_post
    intent: Create custom metrics in bulk
    question: How do I add several custom metrics to Bluejay in one request?
  - id: bulk_delete_metrics_v2_v2_delete_metrics_post
    intent: Delete custom metrics by ID
    question: How do I delete several custom metrics at once?
  phrasing_ops: 2
  slug: bluejay-custom-metrics-v2-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Datasets API from Bluejay, for datasets.
  name: Bluejay Datasets API
  phrasing_intents:
  - id: post_run_item_transcript_v1_datasets_run_items__run_item_id__transcript_post
    intent: Save a running run item's transcript
    question: How do I save the transcriber's transcript for a CHIRP run item while it runs?
  - id: create_dataset_v1_datasets_post
    intent: Create a speech dataset
    question: How do I create a new speech-to-text dataset?
  - id: list_datasets_v1_datasets_get
    intent: List speech datasets
    question: What speech-to-text datasets do I have?
  - id: list_samples_v1_datasets_samples_get
    intent: List sample datasets
    question: What sample datasets of real recordings are ready to run?
  - id: add_sample_v1_datasets_samples__sample_id__post
    intent: Add a sample dataset to my workspace
    question: How do I add a sample dataset to my workspace?
  - id: get_dataset_v1_datasets__dataset_id__get
    intent: Get a speech dataset
    question: What are the name, description and vocabulary of a dataset?
  - id: update_dataset_v1_datasets__dataset_id__put
    intent: Replace a dataset's name, description and vocabulary
    question: How do I change a dataset's vocabulary?
  - id: delete_dataset_v1_datasets__dataset_id__delete
    intent: Delete a speech dataset
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 26
  slug: bluejay-datasets-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Digital Humans v2 API from Bluejay, for digital humans v2.
  name: Bluejay Digital Humans v2 API
  phrasing_intents:
  - id: bulk_create_digital_humans_v2_v2_create_digital_humans_post
    intent: Create digital humans in bulk
    question: How do I create many digital humans in one request?
  - id: get_digital_human_v2_v2_digital_humans__digital_human_id__get
    intent: Get a digital human
    question: How do I look up one digital human by ID?
  - id: get_digital_humans_v2_v2_digital_humans_get
    intent: List digital humans
    question: Which digital humans do I have?
  phrasing_ops: 3
  slug: bluejay-digital-humans-v2-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The GitLab API from Bluejay, for gitlab.
  name: Bluejay GitLab API
  phrasing_intents:
  - id: gitlab_webhook_v1_gitlab_webhook__trigger_id__post
    intent: Trigger a GitLab webhook
    question: How do I fire a GitLab webhook from Bluejay?
  phrasing_ops: 1
  slug: bluejay-gitlab-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Load Tests API from Bluejay, for load tests.
  name: Bluejay Load Tests API
  phrasing_intents:
  - id: create_load_test_v1_load_tests_post
    intent: Create a load test
    question: How do I create a load test with a caller mix and profile?
  - id: list_load_tests_v1_load_tests_get
    intent: List load tests
    question: Which load tests have I created?
  - id: availability_v1_load_tests_availability_get
    intent: Check load test availability
    question: Is a load test available for a given peak and call duration?
  - id: capacity_v1_load_tests_capacity_get
    intent: Measure system capacity with a load test
    question: What is the capacity of my system under load?
  - id: estimate_load_test_v1_load_tests_estimate_post
    intent: Estimate a load test
    question: How many agents would a load test need?
  - id: get_load_test_v1_load_tests__load_test_id__get
    intent: Get a load test
    question: What agent, profile and caller mix does a load test use?
  - id: update_load_test_v1_load_tests__load_test_id__patch
    intent: Update a load test
    question: Can I change the agent or caller mix of an existing load test?
  - id: delete_load_test_v1_load_tests__load_test_id__delete
    intent: Delete a load test
    question: How do I delete a load test I no longer need?
  phrasing_ops: 14
  slug: bluejay-load-tests-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Model Configs API from Bluejay, for model configs.
  name: Bluejay Model Configs API
  phrasing_intents:
  - id: list_model_configs_v1_model_configs_get
    intent: List model configuration templates
    question: Which model config templates are available for my organization?
  - id: create_model_config_v1_model_configs_post
    intent: Create a model configuration template
    question: How do I save a custom model config template for my organization?
  - id: get_model_config_v1_model_configs__config_id__get
    intent: Get a model configuration template
    question: What settings does a particular model config template have?
  - id: update_model_config_v1_model_configs__config_id__put
    intent: Replace a model configuration template
    question: How do I change the settings of an existing model config template?
  - id: delete_model_config_v1_model_configs__config_id__delete
    intent: Delete a model configuration template
    question: How do I remove a model config template I no longer use?
  phrasing_ops: 5
  slug: bluejay-model-configs-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Personas API from Bluejay, for personas.
  name: Bluejay Personas API
  phrasing_intents:
  - id: list_personas_v1_personas_get
    intent: List digital human personas
    question: Which digital human personas have I created?
  - id: create_persona_v1_personas_post
    intent: Create a digital human persona
    question: How do I create a digital human persona with a custom voice?
  - id: read_persona_v1_personas__persona_id__get
    intent: Get a digital human persona
    question: What voice and personality settings does one persona have?
  - id: update_persona_v1_personas__persona_id__patch
    intent: Update a digital human persona
    question: Can I change the voice speed of an existing persona?
  - id: delete_persona_v1_personas__persona_id__delete
    intent: Delete a digital human persona
    question: How do I delete a persona I no longer use?
  phrasing_ops: 5
  slug: bluejay-personas-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Phone Provider Accounts API from Bluejay, for phone provider accounts.
  name: Bluejay Phone Provider Accounts API
  phrasing_intents:
  - id: list_provider_accounts_v1_phone_provider_accounts_get
    intent: List phone provider accounts
    question: Which phone provider accounts are saved in my organization?
  - id: list_provider_numbers_v1_phone_provider_accounts__provider___account_id__numbers_get
    intent: List numbers in a phone provider account
    question: Which phone numbers are in a provider account, and which are already imported?
  - id: import_phone_numbers_v1_phone_numbers_import_post
    intent: Import phone numbers from a provider account
    question: How do I point numbers from a phone provider account at Bluejay?
  phrasing_ops: 3
  slug: bluejay-phone-provider-accounts-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Queue Simulation Run v2 API from Bluejay, for queue simulation run v2.
  name: Bluejay Queue Simulation Run v2 API
  phrasing_intents:
  - id: queue_simulation_run_v2_v2_queue_simulation_run_post
    intent: Queue a simulation run
    question: How do I queue a simulation run for processing?
  phrasing_ops: 1
  slug: bluejay-queue-simulation-run-v2-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Retrieve Simulation Results v2 API from Bluejay, for retrieve simulation results v2.
  name: Bluejay Retrieve Simulation Results v2 API
  phrasing_intents:
  - id: retrieve_simulation_results_v2_v2_retrieve_simulation_results__simulation_run_id__get
    intent: Get all results of a simulation run
    question: How do I fetch every result from one simulation run?
  - id: retrieve_simulation_result_v2_v2_retrieve_simulation_result__test_result_id__get
    intent: Get one simulation test result
    question: How do I read a single test result from a simulation?
  phrasing_ops: 2
  slug: bluejay-retrieve-simulation-results-v2-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Sessions API from Bluejay, for sessions.
  name: Bluejay Sessions API
  phrasing_intents:
  - id: start_session_v1_sessions__session_id__start_post
    intent: Start or resume a session
    question: How do I start a session and get its audio upload policy?
  - id: end_session_v1_sessions__session_id__end_post
    intent: Mark a session done and build its conversation
    question: How do I mark a call as done and build its conversation?
  phrasing_ops: 2
  slug: bluejay-sessions-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulated Conversations API from Bluejay, for simulated conversations.
  name: Bluejay Simulated Conversations API
  phrasing_intents:
  - id: query_simulated_conversations_v1_simulated_conversations_get
    intent: Count simulated conversations
    question: How many simulated conversations ended in a given status?
  phrasing_ops: 1
  slug: bluejay-simulated-conversations-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Simulations v2 API from Bluejay, for simulations v2.
  name: Bluejay Simulations v2 API
  phrasing_intents:
  - id: get_simulation_v2_v2_simulations__simulation_id__get
    intent: Get a simulation (v2)
    question: What does a simulation I already created include?
  - id: get_simulations_v2_simulations_get
    intent: List simulations
    question: Which simulations exist in my organization?
  phrasing_ops: 2
  slug: bluejay-simulations-v2-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Telnyx API from Bluejay, for telnyx.
  name: Bluejay Telnyx API
  phrasing_intents:
  - id: create_telnyx_voice_session_v1_integrations_telnyx_voice_session_post
    intent: Create a Telnyx voice session
    question: How do I start a Telnyx voice session for an agent?
  phrasing_ops: 1
  slug: bluejay-telnyx-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Tool mocks API from Bluejay, for tool mocks.
  name: Bluejay Tool mocks API
  slug: bluejay-tool-mocks-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Voices API from Bluejay, for voices.
  name: Bluejay Voices API
  phrasing_intents:
  - id: list_voices_v1_voices_get
    intent: List available voices
    question: Which TTS voices are available in my workspace?
  phrasing_ops: 1
  slug: bluejay-voices-api
- baseURL: https://api.getbluejay.ai
  baseurl_source: declared
  description: The Bluejay API API from Bluejay, for bluejay api.
  name: Bluejay Bluejay API
  slug: bluejay-bluejay-api-api
artifact_total: 430
asyncapis:
- description: ''
  name: Bluejay Webhooks
  slug: bluejay-webhooks
collections:
- collection_type: open
  name: Bluejay Agents API
  slug: open-bluejay-agents-api
- collection_type: open
  name: Bluejay Agents Alerts API
  slug: open-bluejay-alerts-api
- collection_type: open
  name: Bluejay Agents Api Keys API
  slug: open-bluejay-api-keys-api
- collection_type: open
  name: Bluejay Agents bland API
  slug: open-bluejay-bland-api
- collection_type: open
  name: Bluejay Agents Call Logs API
  slug: open-bluejay-call-logs-api
- collection_type: open
  name: Bluejay Agents Check Queue Simulation Run API
  slug: open-bluejay-check-queue-simulation-run-api
- collection_type: open
  name: Bluejay Agents Communities API
  slug: open-bluejay-communities-api
- collection_type: open
  name: Bluejay Agents Compare Experiment Runs API
  slug: open-bluejay-compare-experiment-runs-api
- collection_type: open
  name: Bluejay Agents Create Schedule API
  slug: open-bluejay-create-schedule-api
- collection_type: open
  name: Bluejay Agents Create Simulation API
  slug: open-bluejay-create-simulation-api
- collection_type: open
  name: Bluejay Agents Custom Metrics API
  slug: open-bluejay-custom-metrics-api
- collection_type: open
  name: Bluejay Agents Customer Personas API
  slug: open-bluejay-customer-personas-api
- collection_type: open
  name: Bluejay Agents Customer Traits API
  slug: open-bluejay-customer-traits-api
- collection_type: open
  name: Bluejay Agents Delete Schedule API
  slug: open-bluejay-delete-schedule-api
- collection_type: open
  name: Bluejay Agents Digital Humans API
  slug: open-bluejay-digital-humans-api
- collection_type: open
  name: Bluejay Agents ElevenLabs API
  slug: open-bluejay-elevenlabs-api
- collection_type: open
  name: Bluejay Agents End Conversations API
  slug: open-bluejay-end-conversations-api
- collection_type: open
  name: Bluejay Agents Evaluate API
  slug: open-bluejay-evaluate-api
- collection_type: open
  name: Bluejay Agents Folders API
  slug: open-bluejay-folders-api
- collection_type: open
  name: Bluejay Agents Generate Custom Metrics API
  slug: open-bluejay-generate-custom-metrics-api
- collection_type: open
  name: Bluejay Agents Generate Customer Personas API
  slug: open-bluejay-generate-customer-personas-api
- collection_type: open
  name: Bluejay Agents Generate Digital Humans API
  slug: open-bluejay-generate-digital-humans-api
- collection_type: open
  name: Bluejay Agents Generate Test Scenarios API
  slug: open-bluejay-generate-test-scenarios-api
- collection_type: open
  name: Bluejay Agents Generate Translated Transcript API
  slug: open-bluejay-generate-translated-transcript-api
- collection_type: open
  name: Bluejay Agents Get All Simulations API
  slug: open-bluejay-get-all-simulations-api
- collection_type: open
  name: Bluejay Agents Get Simulation Runs API
  slug: open-bluejay-get-simulation-runs-api
- collection_type: open
  name: Bluejay Agents Get Simulations By Agent API
  slug: open-bluejay-get-simulations-by-agent-api
- collection_type: open
  name: Bluejay Agents Goals API
  slug: open-bluejay-goals-api
- collection_type: open
  name: Bluejay Agents HTTP Text Agent API
  slug: open-bluejay-http-text-agent-api
- collection_type: open
  name: Bluejay Agents Integration Keys API
  slug: open-bluejay-integration-keys-api
- collection_type: open
  name: Bluejay Agents Knowledge Bases API
  slug: open-bluejay-knowledge-bases-api
- collection_type: open
  name: Bluejay Agents Labels API
  slug: open-bluejay-labels-api
- collection_type: open
  name: Bluejay Agents Metrics Lab API
  slug: open-bluejay-metrics-lab-api
- collection_type: open
  name: Bluejay Agents Move Regen Test Scenarios API
  slug: open-bluejay-move-regen-test-scenarios-api
- collection_type: open
  name: Bluejay Agents Optimize API
  slug: open-bluejay-optimize-api
- collection_type: open
  name: Bluejay Agents Phone Number Management API
  slug: open-bluejay-phone-number-management-api
- collection_type: open
  name: Bluejay Agents Phone Numbers API
  slug: open-bluejay-phone-numbers-api
- collection_type: open
  name: Bluejay Agents Ping API
  slug: open-bluejay-ping-api
- collection_type: open
  name: Bluejay Agents Prompts API
  slug: open-bluejay-prompts-api
- collection_type: open
  name: Bluejay Agents Queue Simulation Run API
  slug: open-bluejay-queue-simulation-run-api
- collection_type: open
  name: Bluejay Agents Re-evaluate API
  slug: open-bluejay-re-evaluate-api
- collection_type: open
  name: Bluejay Agents Regen Test Scenarios API
  slug: open-bluejay-regen-test-scenarios-api
- collection_type: open
  name: Bluejay Agents Regeneration API
  slug: open-bluejay-regeneration-api
- collection_type: open
  name: Bluejay Agents retell API
  slug: open-bluejay-retell-api
- collection_type: open
  name: Bluejay Agents Retrieve Simulation Result API
  slug: open-bluejay-retrieve-simulation-result-api
- collection_type: open
  name: Bluejay Agents Retrieve Simulation Results API
  slug: open-bluejay-retrieve-simulation-results-api
- collection_type: open
  name: Bluejay Agents Send Text API
  slug: open-bluejay-send-text-api
- collection_type: open
  name: Bluejay Agents Simulation Results API
  slug: open-bluejay-simulation-results-api
- collection_type: open
  name: Bluejay Agents Simulation Runs API
  slug: open-bluejay-simulation-runs-api
- collection_type: open
  name: Bluejay Agents Simulations API
  slug: open-bluejay-simulations-api
- collection_type: open
  name: Bluejay Agents Subscription API
  slug: open-bluejay-subscription-api
- collection_type: open
  name: Bluejay Agents Text Simulations API
  slug: open-bluejay-text-simulations-api
- collection_type: open
  name: Bluejay Agents Traces API
  slug: open-bluejay-traces-api
- collection_type: open
  name: Bluejay Agents Translation API
  slug: open-bluejay-translation-api
- collection_type: open
  name: Bluejay Agents Twilio SIP Webhook API
  slug: open-bluejay-twilio-sip-webhook-api
- collection_type: open
  name: Bluejay Agents Update Schedule API
  slug: open-bluejay-update-schedule-api
- collection_type: open
  name: Bluejay Agents vapi API
  slug: open-bluejay-vapi-api
- collection_type: open
  name: Bluejay Agents Webhook Management API
  slug: open-bluejay-webhook-management-api
- collection_type: open
  name: Bluejay Agents Weekly notifications API
  slug: open-bluejay-weekly-notifications-api
- collection_type: open
  name: Bluejay Agents Workflows API
  slug: open-bluejay-workflows-api
common:
- group: start
  title: ''
  type: Login
  url: https://app.getbluejay.ai/auth/login
- group: commercial
  href: https://artifacts.apis.io/bluejay/finops/bluejay-finops.yml
  title: ''
  type: FinOps
  url: finops/bluejay-finops.yml
- group: design
  href: https://artifacts.apis.io/bluejay/rules/bluejay-rules.yml
  title: ''
  type: Spectral
  url: rules/bluejay-rules.yml
- group: design
  href: https://artifacts.apis.io/bluejay/json-ld/bluejay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluejay-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluejay/vocabulary/bluejay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluejay-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getbluejay.ai/security
- group: other
  href: https://artifacts.apis.io/bluejay/a2a/bluejay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bluejay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bluejay/well-known/bluejay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluejay-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluejay/hosts/bluejay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluejay-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluejay/vendors/bluejay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluejay-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getbluejay.ai/status/services
- group: auth
  title: ''
  type: Security
  url: https://getbluejay.ai/security
- group: auth
  href: https://artifacts.apis.io/bluejay/security/bluejay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bluejay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bluejay/security/bluejay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluejay-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bluejay/plans/bluejay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluejay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bluejay/capabilities/bluejay-capability-edges.yml
  title: Bluejay Business Capability Map
  type: CapabilityMap
  url: capabilities/bluejay-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://getbluejay.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getbluejay.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getbluejay.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getbluejay.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getbluejay.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://getbluejay.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://getbluejay.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbluejay.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbluejay.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.getbluejay.ai/
- group: operate
  href: https://artifacts.apis.io/bluejay/changelog/bluejay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bluejay-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bluejay/authentication/bluejay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluejay-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bluejay/mcp/bluejay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bluejay-mcp.yml
- group: design
  href: https://artifacts.apis.io/bluejay/asyncapi/bluejay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bluejay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bluejay/errors/bluejay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluejay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluejay/conventions/bluejay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluejay-conventions.yml
- group: design
  href: https://artifacts.apis.io/bluejay/lifecycle/bluejay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bluejay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bluejay/conformance/bluejay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluejay-conformance.yml
- group: design
  href: https://artifacts.apis.io/bluejay/data-model/bluejay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluejay-data-model.yml
- group: other
  href: https://artifacts.apis.io/bluejay/overlays/bluejay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bluejay-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bluejay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bluejay/agentic-access/bluejay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluejay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bluejay/security/bluejay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluejay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bluejay/llms/bluejay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluejay-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bluejay/terms/bluejay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluejay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluejay/privacy/bluejay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluejay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluejay/compliance/bluejay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bluejay-compliance.yml
- group: other
  href: https://artifacts.apis.io/bluejay/eligibility/bluejay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluejay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluejay/ai-preferences/bluejay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluejay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bluejay/data-license/bluejay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluejay-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getbluejay.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Bluejay is the testing, monitoring, and improvement layer for conversational AI agents. Enterprises, startups, and developers use Bluejay to evaluate voice and chat agents, run lifelike simulations with synthetic "digital humans" across voice, chat, SMS, and text channels, load-test and replay production calls, and catch regressions before they reach customers. The platform pairs a simulation engine with production observability - automated evaluation of tone, accuracy, task completion, and custom metrics, plus dashboards and alerts. It exposes a REST API (X-API-Key auth, /v1), a hosted MCP server, event webhooks, a first-party Python SDK, and integrations with Vapi, Retell, ElevenLabs, Bland, LiveKit, Google Dialogflow CX / CES, and Kore.ai. Backed by Homebrew.
finops:
- has_sources: true
  method: derived
  name: Bluejay Finops
  primary_unit: credits/minutes
  service_category: ''
  slug: bluejay-finops
  template: false
image: https://framerusercontent.com/assets/0eWRRDcsziAELTSPQghHwloyXH0.jpg
json_schemas:
- name: ActivePackageResponse
  property_count: 4
  slug: bluejay-active-package-response
- name: AddDigitalHumansToSimulationResponse
  property_count: 2
  slug: bluejay-add-digital-humans-to-simulation-response
- name: AddMetricsToLabResponse
  property_count: 6
  slug: bluejay-add-metrics-to-lab-response
- name: AddPhoneNumberRequest
  property_count: 2
  slug: bluejay-add-phone-number-request
- name: AddPhoneNumbersResponse
  property_count: 2
  slug: bluejay-add-phone-numbers-response
- name: AddToCommunityRequest
  property_count: 1
  slug: bluejay-add-to-community-request
- name: AddWorkspaceMembersResponse
  property_count: 2
  slug: bluejay-add-workspace-members-response
- name: AdminCreateTemplateRequest
  property_count: 25
  slug: bluejay-admin-create-template-request
- name: AgentPydantic
  property_count: 84
  slug: bluejay-agent-pydantic
- name: AgentRequest
  property_count: 72
  slug: bluejay-agent-request
- name: AgentResponse
  property_count: 4
  slug: bluejay-agent-response
- name: AgentUpdateRequest
  property_count: 72
  slug: bluejay-agent-update-request
- name: AgentUpdateResponse
  property_count: 3
  slug: bluejay-agent-update-response
- name: AgentUpdateWithExternalIdRequest
  property_count: 70
  slug: bluejay-agent-update-with-external-id-request
- name: AgentVersionResponse
  property_count: 7
  slug: bluejay-agent-version-response
- name: AlertResponse
  property_count: 28
  slug: bluejay-alert-response
- name: AlertResultsResponse
  property_count: 8
  slug: bluejay-alert-results-response
- name: AttachAgentResponse
  property_count: 4
  slug: bluejay-attach-agent-response
- name: AttachVapiToolRequest
  property_count: 1
  slug: bluejay-attach-vapi-tool-request
- name: AutoreloadRequest
  property_count: 3
  slug: bluejay-autoreload-request
- name: BbbTokenRequest
  property_count: 5
  slug: bluejay-bbb-token-request
- name: BlandVoiceSessionRequest
  property_count: 1
  slug: bluejay-bland-voice-session-request
- name: BluejayAsCodePayload
  property_count: 4
  slug: bluejay-bluejay-as-code-payload
- name: Body_check_consent_audio_v1_internal_twins_consent_post
  property_count: 2
  slug: bluejay-body-check-consent-audio-v1-internal-twins-consent-post
- name: Body_create_voice_clone_v1_voice_clones_post
  property_count: 2
  slug: bluejay-body-create-voice-clone-v1-voice-clones-post
- name: BulkDeleteCallLogsRequest
  property_count: 1
  slug: bluejay-bulk-delete-call-logs-request
- name: BulkDeleteCallLogsResponse
  property_count: 3
  slug: bluejay-bulk-delete-call-logs-response
- name: Call Request Using Bluejay Agent ID
  property_count: 23
  slug: bluejay-call-request-using-agent-id
- name: Call Request Using External Agent ID
  property_count: 23
  slug: bluejay-call-request-using-external-agent-id
- name: CancelSimulationRunResponse
  property_count: 5
  slug: bluejay-cancel-simulation-run-response
- name: CommunitiesListResponse
  property_count: 2
  slug: bluejay-communities-list-response
- name: CommunityResponse
  property_count: 5
  slug: bluejay-community-response
- name: ComparisonRequest
  property_count: 1
  slug: bluejay-comparison-request
- name: ComparisonResponse
  property_count: 2
  slug: bluejay-comparison-response
- name: ConsentResult
  property_count: 4
  slug: bluejay-consent-result
- name: ConversationDetailResponse
  property_count: 6
  slug: bluejay-conversation-detail-response
- name: ConversationsResponse
  property_count: 12
  slug: bluejay-conversations-response
- name: CreateAgentVersionBody
  property_count: 5
  slug: bluejay-create-agent-version-body
- name: CreateAlertRequest
  property_count: 18
  slug: bluejay-create-alert-request
- name: CreateCommunityRequest
  property_count: 3
  slug: bluejay-create-community-request
- name: CreateCronJobRequest
  property_count: 4
  slug: bluejay-create-cron-job-request
- name: CreateCronJobResponse
  property_count: 5
  slug: bluejay-create-cron-job-response
- name: CreateCustomerPersonaRequest
  property_count: 4
  slug: bluejay-create-customer-persona-request
- name: CreateCustomerTraitRequest
  property_count: 4
  slug: bluejay-create-customer-trait-request
- name: CreateDashboardBody
  property_count: 3
  slug: bluejay-create-dashboard-body
- name: CreateKeyIn
  property_count: 4
  slug: bluejay-create-key-in
- name: CreateKnowledgeBaseRequest
  property_count: 2
  slug: bluejay-create-knowledge-base-request
- name: CreateLabRequest
  property_count: 5
  slug: bluejay-create-lab-request
- name: CreateLabelBody
  property_count: 1
  slug: bluejay-create-label-body
- name: CreateMetricRequest
  property_count: 25
  slug: bluejay-create-metric-request
- name: CreateMetricRevisionRequest
  property_count: 8
  slug: bluejay-create-metric-revision-request
- name: CreateOrUpdateHumanEvaluationRequest
  property_count: 5
  slug: bluejay-create-or-update-human-evaluation-request
- name: CreatePersonalitiesRequest
  property_count: 1
  slug: bluejay-create-personalities-request
- name: CreateUptimeMonitorRequest
  property_count: 7
  slug: bluejay-create-uptime-monitor-request
- name: CreateUsageAlertRequest
  property_count: 4
  slug: bluejay-create-usage-alert-request
- name: CreateVapiSquadRequest
  property_count: 3
  slug: bluejay-create-vapi-squad-request
- name: CreateWidgetBody
  property_count: 18
  slug: bluejay-create-widget-body
- name: CreateWorkflowV2Request
  property_count: 4
  slug: bluejay-create-workflow-v2-request
- name: CreateWorkspaceRequest
  property_count: 3
  slug: bluejay-create-workspace-request
- name: CreditBalanceResponse
  property_count: 5
  slug: bluejay-credit-balance-response
- name: CustomerPersonaPydantic
  property_count: 6
  slug: bluejay-customer-persona-pydantic
- name: CustomerTraitResponse
  property_count: 6
  slug: bluejay-customer-trait-response
- name: CustomerTraitsListResponse
  property_count: 2
  slug: bluejay-customer-traits-list-response
- name: DashboardModel
  property_count: 10
  slug: bluejay-dashboard-model
- name: DashboardWithWidgetsModel
  property_count: 11
  slug: bluejay-dashboard-with-widgets-model
- name: DeleteAlertResponse
  property_count: 2
  slug: bluejay-delete-alert-response
- name: DeleteCallLogResponse
  property_count: 2
  slug: bluejay-delete-call-log-response
- name: DeleteCronJobResponse
  property_count: 2
  slug: bluejay-delete-cron-job-response
- name: DeleteCustomerTraitResponse
  property_count: 2
  slug: bluejay-delete-customer-trait-response
- name: DeleteSimulationResultResponse
  property_count: 2
  slug: bluejay-delete-simulation-result-response
- name: DeleteSimulationRunResponse
  property_count: 2
  slug: bluejay-delete-simulation-run-response
- name: DeleteTemplateResponse
  property_count: 1
  slug: bluejay-delete-template-response
- name: DigitalHumanRequest
  property_count: 16
  slug: bluejay-digital-human-request
- name: DigitalHumanResponseData
  property_count: 60
  slug: bluejay-digital-human-response-data
- name: DocumentDetailResponse
  property_count: 8
  slug: bluejay-document-detail-response
- name: DocumentUploadResult
  property_count: 4
  slug: bluejay-document-upload-result
- name: DuplicateWidgetBody
  property_count: 1
  slug: bluejay-duplicate-widget-body
- name: EdgeCreate
  property_count: 3
  slug: bluejay-edge-create
- name: EndConversationsRequest
  property_count: 1
  slug: bluejay-end-conversations-request
- name: EndConversationsResponse
  property_count: 5
  slug: bluejay-end-conversations-response
- name: EvaluateCallResponse
  property_count: 4
  slug: bluejay-evaluate-call-response
- name: FileDocumentRequest
  property_count: 5
  slug: bluejay-file-document-request
- name: FolderResponse
  property_count: 4
  slug: bluejay-folder-response
- name: GenerateCustomPersonasRequest
  property_count: 6
  slug: bluejay-generate-custom-personas-request
- name: GenerateGoalsRequest
  property_count: 4
  slug: bluejay-generate-goals-request
- name: GenerateJourneyStepsRequest
  property_count: 4
  slug: bluejay-generate-journey-steps-request
- name: GenerateMetricsRequest
  property_count: 6
  slug: bluejay-generate-metrics-request
- name: GeneratePromptSummaryResponse
  property_count: 4
  slug: bluejay-generate-prompt-summary-response
- name: GenerateTraitValuesRequest
  property_count: 4
  slug: bluejay-generate-trait-values-request
- name: GenerateVoiceRequest
  property_count: 2
  slug: bluejay-generate-voice-request
- name: GenerateWorkflowFromPromptRequest
  property_count: 2
  slug: bluejay-generate-workflow-from-prompt-request
- name: GeneratedVoice
  property_count: 3
  slug: bluejay-generated-voice
- name: GenerationJobStarted
  property_count: 2
  slug: bluejay-generation-job-started
- name: GetCronJobResponse
  property_count: 6
  slug: bluejay-get-cron-job-response
- name: GetUploadUrlResponse
  property_count: 5
  slug: bluejay-get-upload-url-response
- name: HttpSimulationRunRequest
  property_count: 6
  slug: bluejay-http-simulation-run-request
- name: HttpSimulationRunResponse
  property_count: 4
  slug: bluejay-http-simulation-run-response
- name: HttpTextMessageResponse
  property_count: 3
  slug: bluejay-http-text-message-response
- name: IntegrationKeyRequest
  property_count: 2
  slug: bluejay-integration-key-request
- name: IntegrationKeyResponse
  property_count: 1
  slug: bluejay-integration-key-response
- name: IntegrationsUpdateResponse
  property_count: 4
  slug: bluejay-integrations-update-response
- name: Issue
  property_count: 16
  slug: bluejay-issue
- name: KeyOut
  property_count: 8
  slug: bluejay-key-out
- name: KnowledgeBaseDetailResponse
  property_count: 8
  slug: bluejay-knowledge-base-detail-response
- name: KnowledgeBaseListItem
  property_count: 8
  slug: bluejay-knowledge-base-list-item
- name: KnowledgeBaseResponse
  property_count: 7
  slug: bluejay-knowledge-base-response
- name: LabDetailResponse
  property_count: 7
  slug: bluejay-lab-detail-response
- name: LabelDeltaRequest
  property_count: 2
  slug: bluejay-label-delta-request
- name: LabelListResponse
  property_count: 1
  slug: bluejay-label-list-response
- name: LabelResponse
  property_count: 8
  slug: bluejay-label-response
- name: ListCronJobsResponse
  property_count: 1
  slug: bluejay-list-cron-jobs-response
- name: MetricResponse
  property_count: 32
  slug: bluejay-metric-response
- name: MetricRevisionResponse
  property_count: 12
  slug: bluejay-metric-revision-response
- name: Metric
  property_count: 30
  slug: bluejay-metric
- name: MetricsListResponse
  property_count: 7
  slug: bluejay-metrics-list-response
- name: MintTokenRequest
  property_count: 2
  slug: bluejay-mint-token-request
- name: NodeCreate
  property_count: 3
  slug: bluejay-node-create
- name: NodePatch
  property_count: 3
  slug: bluejay-node-patch
- name: OpenAIRealtimeSessionRequest
  property_count: 1
  slug: bluejay-open-airealtime-session-request
- name: OptimizeMetricPromptRequest
  property_count: 3
  slug: bluejay-optimize-metric-prompt-request
- name: OptimizeMetricPromptResponse
  property_count: 1
  slug: bluejay-optimize-metric-prompt-response
- name: OptimizeMetricPromptWithDiffRequest
  property_count: 5
  slug: bluejay-optimize-metric-prompt-with-diff-request
- name: OverrideHallucinationRequest
  property_count: 4
  slug: bluejay-override-hallucination-request
- name: OverridePronunciationRequest
  property_count: 4
  slug: bluejay-override-pronunciation-request
- name: OverrideRedundancyRequest
  property_count: 4
  slug: bluejay-override-redundancy-request
- name: PaginatedDigitalHumansResponse
  property_count: 5
  slug: bluejay-paginated-digital-humans-response
- name: PersonalityPydantic
  property_count: 21
  slug: bluejay-personality-pydantic
- name: PhoneNumberResponse
  property_count: 6
  slug: bluejay-phone-number-response
- name: PresignDownloadRequest
  property_count: 1
  slug: bluejay-presign-download-request
- name: PresignUploadRequest
  property_count: 3
  slug: bluejay-presign-upload-request
- name: PreviewChatBody
  property_count: 2
  slug: bluejay-preview-chat-body
- name: PromoteRequest
  property_count: 2
  slug: bluejay-promote-request
- name: PushResponse
  property_count: 4
  slug: bluejay-push-response
- name: ReEvaluateCallResponse
  property_count: 3
  slug: bluejay-re-evaluate-call-response
- name: ReEvaluateSimulationResultResponse
  property_count: 3
  slug: bluejay-re-evaluate-simulation-result-response
- name: RecalculateAlignedDiffResponse
  property_count: 3
  slug: bluejay-recalculate-aligned-diff-response
- name: RecentlyDeletedActionResponse
  property_count: 3
  slug: bluejay-recently-deleted-action-response
- name: RegenerateLiveKitTokenResponse
  property_count: 1
  slug: bluejay-regenerate-live-kit-token-response
- name: ReleasePhoneNumberResponse
  property_count: 2
  slug: bluejay-release-phone-number-response
- name: RerunSimulationResultsRequest
  property_count: 3
  slug: bluejay-rerun-simulation-results-request
- name: RerunSimulationResultsResponse
  property_count: 4
  slug: bluejay-rerun-simulation-results-response
- name: ResolveReferencesRequest
  property_count: 1
  slug: bluejay-resolve-references-request
- name: ResolveReferencesResponse
  property_count: 2
  slug: bluejay-resolve-references-response
- name: ResolveToolResponseRequest
  property_count: 3
  slug: bluejay-resolve-tool-response-request
- name: ResolveToolResponseResponse
  property_count: 1
  slug: bluejay-resolve-tool-response-response
- name: RestoreRequest
  property_count: 2
  slug: bluejay-restore-request
- name: RetrieveCallLogResponse
  property_count: 3
  slug: bluejay-retrieve-call-log-response
- name: RetrieveCallLogsResponse
  property_count: 5
  slug: bluejay-retrieve-call-logs-response
- name: RunAutosyncRequest
  property_count: 2
  slug: bluejay-run-autosync-request
- name: RunScheduledSimulationRequest
  property_count: 2
  slug: bluejay-run-scheduled-simulation-request
- name: SaveWorkflowRequest
  property_count: 1
  slug: bluejay-save-workflow-request
- name: ScreenRequest
  property_count: 5
  slug: bluejay-screen-request
- name: ScreenResult
  property_count: 6
  slug: bluejay-screen-result
- name: SearchReferencesResponse
  property_count: 1
  slug: bluejay-search-references-response
- name: SeedBbbRequest
  property_count: 1
  slug: bluejay-seed-bbb-request
- name: SendHttpTextMessageRequest
  property_count: 0
  slug: bluejay-send-http-text-message-request
- name: SetSimulationAlwaysOnRequest
  property_count: 2
  slug: bluejay-set-simulation-always-on-request
- name: SetSimulationAlwaysOnResponse
  property_count: 3
  slug: bluejay-set-simulation-always-on-response
- name: SetSimulationPersonalitiesRequest
  property_count: 1
  slug: bluejay-set-simulation-personalities-request
- name: SierraVoiceSessionRequest
  property_count: 1
  slug: bluejay-sierra-voice-session-request
- name: SimulationPydantic
  property_count: 18
  slug: bluejay-simulation-pydantic
- name: SimulationRequest
  property_count: 19
  slug: bluejay-simulation-request
- name: SimulationResultsResponse
  property_count: 3
  slug: bluejay-simulation-results-response
- name: SimulationRunRequestUsingBACId
  property_count: 16
  slug: bluejay-simulation-run-request-using-bacid
- name: SingleSimulationResultResponse
  property_count: 3
  slug: bluejay-single-simulation-result-response
- name: SmsEnabledPhoneNumbersResponse
  property_count: 1
  slug: bluejay-sms-enabled-phone-numbers-response
- name: SmsTestingRequestBody
  property_count: 2
  slug: bluejay-sms-testing-request-body
- name: SmsTestingRequestResponse
  property_count: 2
  slug: bluejay-sms-testing-request-response
- name: SmsTestingReviewBody
  property_count: 2
  slug: bluejay-sms-testing-review-body
- name: SmsTestingStatusResponse
  property_count: 3
  slug: bluejay-sms-testing-status-response
- name: MintTokenResponse
  property_count: 8
  slug: bluejay-src-api-integrations-google-ces-google-ces-mint-token-response
- name: MintTokenResponse
  property_count: 7
  slug: bluejay-src-api-integrations-google-dfcx-google-dfcx-mint-token-response
- name: SimulationRunRequest
  property_count: 16
  slug: bluejay-src-api-queue-simulation-run-simulation-run-request
- name: SimulationRunResponse
  property_count: 4
  slug: bluejay-src-api-queue-simulation-run-simulation-run-response
- name: UpdateSimulationRequest
  property_count: 28
  slug: bluejay-src-api-simulations-update-simulation-request
- name: UpdateSimulationRequest
  property_count: 10
  slug: bluejay-src-api-update-simulation-result-update-simulation-request
- name: CreateUptimeMonitorRequest
  property_count: 13
  slug: bluejay-src-api-uptime-v2-create-uptime-monitor-request
- name: UpdateUptimeMonitorRequest
  property_count: 13
  slug: bluejay-src-api-uptime-v2-update-uptime-monitor-request
- name: DigitalHumanResponse
  property_count: 5
  slug: bluejay-src-models-digital-humans-generate-digital-human-request-digital-human-response
- name: SimulationRunRequest
  property_count: 7
  slug: bluejay-src-text-agents-sms-text-agent-api-simulation-run-request
- name: SimulationRunResponse
  property_count: 5
  slug: bluejay-src-text-agents-sms-text-agent-api-simulation-run-response
- name: StartSelfImproveRequest
  property_count: 8
  slug: bluejay-start-self-improve-request
- name: StartSimulationRequest
  property_count: 3
  slug: bluejay-start-simulation-request
- name: SubmitExtractionRequest
  property_count: 3
  slug: bluejay-submit-extraction-request
- name: SyncBlandAgentsRequest
  property_count: 2
  slug: bluejay-sync-bland-agents-request
- name: SyncElevenLabsAgentsRequest
  property_count: 2
  slug: bluejay-sync-eleven-labs-agents-request
- name: SyncRetellAgentsRequest
  property_count: 2
  slug: bluejay-sync-retell-agents-request
- name: SyncSingleAgentFromElevenLabsRequest
  property_count: 1
  slug: bluejay-sync-single-agent-from-eleven-labs-request
- name: SyncSingleAgentFromRetellRequest
  property_count: 1
  slug: bluejay-sync-single-agent-from-retell-request
- name: SyncSingleAgentFromVapiRequest
  property_count: 1
  slug: bluejay-sync-single-agent-from-vapi-request
- name: SyncVapiAgentsRequest
  property_count: 2
  slug: bluejay-sync-vapi-agents-request
- name: TemplateListResponse
  property_count: 4
  slug: bluejay-template-list-response
- name: TemplateResponse
  property_count: 25
  slug: bluejay-template-response
- name: TestNotificationRequest
  property_count: 3
  slug: bluejay-test-notification-request
- name: TextDocumentRequest
  property_count: 4
  slug: bluejay-text-document-request
- name: TraceEnvelopeDoc
  property_count: 2
  slug: bluejay-trace-envelope-doc
- name: TraceSearchDoc
  property_count: 7
  slug: bluejay-trace-search-doc
- name: TracesRequest
  property_count: 4
  slug: bluejay-traces-request
- name: Translate Observability Transcript
  property_count: 2
  slug: bluejay-translate-observability-transcript-request
- name: Translate Simulation Transcript
  property_count: 2
  slug: bluejay-translate-simulation-transcript-request
- name: TranslateTranscriptResponse
  property_count: 3
  slug: bluejay-translate-transcript-response
- name: UpdateAlertRequest
  property_count: 18
  slug: bluejay-update-alert-request
- name: UpdateCommunityRequest
  property_count: 3
  slug: bluejay-update-community-request
- name: UpdateCronJobRequest
  property_count: 3
  slug: bluejay-update-cron-job-request
- name: UpdateCronJobResponse
  property_count: 6
  slug: bluejay-update-cron-job-response
- name: UpdateCustomerPersonaRequest
  property_count: 3
  slug: bluejay-update-customer-persona-request
- name: UpdateCustomerTraitRequest
  property_count: 4
  slug: bluejay-update-customer-trait-request
- name: UpdateDashboardBody
  property_count: 2
  slug: bluejay-update-dashboard-body
- name: UpdateDigitalHumanRequest
  property_count: 59
  slug: bluejay-update-digital-human-request
- name: UpdateIssueBody
  property_count: 4
  slug: bluejay-update-issue-body
- name: UpdateKnowledgeBaseRequest
  property_count: 2
  slug: bluejay-update-knowledge-base-request
- name: UpdateLabelBody
  property_count: 1
  slug: bluejay-update-label-body
- name: UpdateLayoutBody
  property_count: 1
  slug: bluejay-update-layout-body
- name: UpdateMetricRequest
  property_count: 23
  slug: bluejay-update-metric-request
- name: UpdatePersonalityRequest
  property_count: 16
  slug: bluejay-update-personality-request
- name: UpdateSimulationResponse
  property_count: 2
  slug: bluejay-update-simulation-response
- name: UpdateUptimeMonitorRequest
  property_count: 7
  slug: bluejay-update-uptime-monitor-request
- name: UpdateWidgetBody
  property_count: 16
  slug: bluejay-update-widget-body
- name: UpdateWorkflowV2Request
  property_count: 4
  slug: bluejay-update-workflow-v2-request
- name: UpdateWorkspaceRequest
  property_count: 3
  slug: bluejay-update-workspace-request
- name: UptimeNumberCheckRequest
  property_count: 3
  slug: bluejay-uptime-number-check-request
- name: UrlDocumentRequest
  property_count: 4
  slug: bluejay-url-document-request
- name: UsageAlertResponse
  property_count: 8
  slug: bluejay-usage-alert-response
- name: VoiceCloneUpdate
  property_count: 2
  slug: bluejay-voice-clone-update
- name: WebhookKeyRequest
  property_count: 1
  slug: bluejay-webhook-key-request
- name: WebhookKeyResponse
  property_count: 2
  slug: bluejay-webhook-key-response
- name: WeeklyNotificationsBody
  property_count: 4
  slug: bluejay-weekly-notifications-body
- name: WeeklyNotificationsPostResponse
  property_count: 4
  slug: bluejay-weekly-notifications-post-response
- name: WidgetModel
  property_count: 24
  slug: bluejay-widget-model
- name: WorkflowNodes
  property_count: 1
  slug: bluejay-workflow-nodes
- name: WorkflowV2Response
  property_count: 9
  slug: bluejay-workflow-v2-response
- name: WorkflowValidateDefinitionRequest
  property_count: 2
  slug: bluejay-workflow-validate-definition-request
- name: WorkflowsV2ListResponse
  property_count: 2
  slug: bluejay-workflows-v2-list-response
- name: WorkspaceMemberOut
  property_count: 4
  slug: bluejay-workspace-member-out
- name: WorkspaceOut
  property_count: 8
  slug: bluejay-workspace-out
- name: WorkspaceSpendResponse
  property_count: 8
  slug: bluejay-workspace-spend-response
jsonld:
- class_count: 120
  name: Bluejay Context
  property_count: 323
  slug: bluejay-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.getbluejay.ai over HTTP.
  name: Bluejay MCP Server
  slug: bluejay
modified: '2026-09-16'
name: Bluejay
nav: Providers
network: true
overview: 'Bluejay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 119 APIs, including Agents API, Alerts API, Api Keys API, and 116 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Voice AI, and Conversational AI.


  The Bluejay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bluejay''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, changelog, authentication, and 40 more developer resources.'
plans:
- name: Bluejay Plans Pricing
  plan_count: 3
  slug: bluejay-plans-pricing
- name: Bluejay Price Estimates
  plan_count: 0
  slug: bluejay-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Bluejay API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 15
  slug: bluejay-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 17.9
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.63
  coverage:
    artifact_dirs: 48
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 45.2
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 99.2
      total: 119
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/bluejay/bluejay-2026-07-25T203452.png
security:
- kind: authentication
  name: Bluejay Authentication
  slug: bluejay-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bluejay Domain Security
  slug: bluejay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bluejay Vulnerability Disclosure
  slug: bluejay-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Bluejay Trust Center
  slug: bluejay-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: create-an-agent-and-run-a-simulation
  slug: bluejay-create-agent-and-simulate
  url: https://artifacts.apis.io/bluejay/skills/bluejay-create-agent-and-simulate.md
- name: evaluate-production-calls-with-observability
  slug: bluejay-evaluate-production-calls
  url: https://artifacts.apis.io/bluejay/skills/bluejay-evaluate-production-calls.md
- name: get-started
  slug: bluejay-get-started
  url: https://artifacts.apis.io/bluejay/skills/bluejay-get-started.md
slug: bluejay
tags:
- Company
- Artificial Intelligence
- AI Agents
- Voice AI
- Conversational AI
- Agent Testing
- Quality Assurance
- Observability
- Simulation
- Evaluation
- Monitoring
website: https://getbluejay.ai
---
