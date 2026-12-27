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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 7
  name: Structify Agentic Access
  operation_count: 281
  slug: structify-agentic-access
  summary_line: 281 operations · 168 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: All the accessible information about your account through our API
  name: Structify Account API
  phrasing_intents:
  - id: api_keys_list
    intent: List my API keys
    question: Which API keys have I created?
  - id: api_keys_create
    intent: Create an API key
    question: How do I generate a new API key?
  - id: api_keys_revoke
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  - id: api_keys_get
    intent: Get an API key
    question: What are the details of one API key?
  - id: user_info
    intent: Get my user profile
    question: What user profile details are stored for me?
  - id: user_jwt_to_api_token
    intent: Convert a JWT to an API token
    question: How do I turn a short-lived JWT into a long-lived API token?
  - id: get_onboarding_answers
    intent: Get my onboarding answers
    question: What did I answer in the onboarding survey?
  - id: save_onboarding_answers
    intent: Save onboarding answers
    question: How do I save my answers to the onboarding survey?
  phrasing_ops: 10
  slug: structify-account-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Admin endpoints
  name: Structify Admin API
  phrasing_intents:
  - id: admin_list_chat_templates
    intent: List chat session templates
    question: Which chat session templates are available for my team?
  - id: admin_create_chat_template
    intent: Create a chat session template
    question: How do I save a reusable chat session template?
  - id: admin_update_chat_template
    intent: Update a chat session template
    question: Can I deactivate a chat session template?
  - id: admin_create_connector_catalog
    intent: Add a connector to the catalog
    question: How do I add a new connector to the catalog?
  - id: admin_create_connector_auth_method
    intent: Add an auth method to a connector
    question: How do I add an OAuth or API key auth method to a connector?
  - id: admin_update_connector_auth_method
    intent: Update a connector auth method
    question: Can I rename an existing connector auth method?
  - id: admin_create_connector_credential_field
    intent: Add a credential field to an auth method
    question: How do I add a credential field like username or password to an auth method?
  - id: admin_batch_create_connector_credential_fields
    intent: Add many credential fields to an auth method
    question: Can I add several credential fields to an auth method in one request?
  phrasing_ops: 55
  slug: structify-admin-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Chat session management endpoints
  name: Structify Chat API
  phrasing_intents:
  - id: chat_add_code
    intent: Add code files to a chat session
    question: How do I add a new code file to a chat session?
  - id: chat_copy_session
    intent: Copy a chat session with workflows and files
    question: How do I duplicate a chat session with its workflows and git files?
  - id: chat_load_files
    intent: Load a chat session's git files
    question: How do I load the files from a chat session's git repository?
  - id: delete_input_files
    intent: Delete input files from a chat session
    question: How do I remove input files from a chat session?
  - id: download_all_input_files
    intent: Download all input files of a chat
    question: How do I download every input file from a chat session?
  - id: download_input_file
    intent: Download one input file from a chat
    question: How do I download a single file from a chat session?
  - id: list_input_files
    intent: List input files in a chat session
    question: Which input files have been uploaded to a chat session?
  - id: upload_input_files
    intent: Upload an input file to a chat
    question: How do I upload a file to a chat session?
  phrasing_ops: 33
  slug: structify-chat-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The chat_templates API from Structify — 2 operation(s) for chat_templates.
  name: Structify Chat Templates API
  phrasing_intents:
  - id: list_chat_templates
    intent: List chat templates for the chat page
    question: Which chat templates are active for the chat page?
  - id: get_chat_template
    intent: Get a chat template
    question: How do I view the prompt and settings of one chat template?
  phrasing_ops: 2
  slug: structify-chat-templates-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Code generation endpoints
  name: Structify Code API
  phrasing_intents:
  - id: apply_manual_edit
    intent: Apply a manual edit to generated code
    question: How do I fix a typo in code that was already generated?
  - id: generate_code
    intent: Generate code from a prompt
    question: How do I get Structify to write code from a prompt?
  - id: interrupt_generation
    intent: Stop an ongoing code generation
    question: How do I stop a code generation that is still running?
  phrasing_ops: 3
  slug: structify-code-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The connector_catalog API from Structify — 3 operation(s) for connector_catalog.
  name: Structify Connector Catalog API
  phrasing_intents:
  - id: list_connector_catalog
    intent: List all connectors with auth methods and logos
    question: Which connectors are available to connect to, and what auth methods do they support?
  - id: get_connector_catalog
    intent: Get a connector's catalog entry
    question: What auth methods does a particular connector support?
  - id: get_connector_logo
    intent: Get a connector's logo
    question: Can I download the logo image for a connector?
  phrasing_ops: 3
  slug: structify-connector-catalog-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The connectors API from Structify — 24 operation(s) for connectors.
  name: Structify Connectors API
  phrasing_intents:
  - id: upsert_connector_type_snippet
    intent: Save a usage snippet for a connector type
    question: How do I give a connector type a reusable usage snippet?
  - id: list_connectors
    intent: List connectors
    question: Which connectors are set up in Structify?
  - id: create_connector
    intent: Create a connector
    question: How do I add a new connector to Structify?
  - id: resolve_clarification
    intent: Mark a connector clarification request as resolved
    question: How do I close a clarification request on a connector?
  - id: update_column
    intent: Add notes to a connector column
    question: How do I annotate a column in a connector's table?
  - id: search_tables
    intent: Search a connector's tables by name
    question: Which connector tables match a search term?
  - id: list_connector_stores
    intent: List connector stores
    question: What connector stores exist?
  - id: list_connector_summaries
    intent: Get summaries for several connectors
    question: Can I get summaries for a batch of connectors at once?
  phrasing_ops: 29
  slug: structify-connectors-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Dataset management endpoints
  name: Structify Dataset API
  phrasing_intents:
  - id: dataset_add_property
    intent: Add a property to a dataset table
    question: How do I add a new column to a table in my dataset schema?
  - id: dataset_count_missing_embeddings
    intent: Count missing embeddings in a dataset
    question: How many records in my dataset are missing embeddings?
  - id: dataset_create
    intent: Create a dataset from tables and relationships
    question: How do I create a new dataset from my tables and relationships?
  - id: dataset_delete
    intent: Permanently delete a dataset
    question: How do I permanently delete a dataset and all its contents?
  - id: dataset_enrichment_progress
    intent: Get enrichment progress for a dataset
    question: How far along is the enrichment of my dataset?
  - id: dataset_entity_ws
    intent: Watch dataset entity updates over WebSocket
    question: How do I get real-time updates on entities in a dataset?
  - id: dataset_evaluate_delete
    intent: Delete a dataset evaluation result
    question: How do I delete a specific dataset evaluation result?
  - id: dataset_evaluate_get
    intent: Get a dataset evaluation result
    question: How do I fetch one dataset evaluation result by ID?
  phrasing_ops: 25
  slug: structify-dataset-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The documents API from Structify — 4 operation(s) for documents.
  name: Structify Documents API
  phrasing_intents:
  - id: documents_delete
    intent: Delete a file from the database
    question: How do I remove a file from the Structify database?
  - id: documents_download
    intent: Download a file from the database
    question: How do I download a file from the database?
  - id: documents_list
    intent: List files in my database account
    question: Which files are in my database account?
  - id: documents_upload
    intent: Add a file to the database
    question: How do I upload a new document to the database?
  phrasing_ops: 4
  slug: structify-documents-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The entity API from Structify — 21 operation(s) for entity.
  name: Structify Entity API
  phrasing_intents:
  - id: entity_add
    intent: Add one entity graph to a dataset
    question: How do I add a single knowledge graph as an entity to a dataset?
  - id: entity_add_batch
    intent: Add many entity graphs to a dataset
    question: Can I bulk-load several knowledge graphs into a dataset at once?
  - id: entity_add_relationship
    intent: Add a relationship between two entities
    question: How do I connect two existing entities with a relationship?
  - id: entity_delete
    intent: Delete an entity from a dataset
    question: How do I remove an entity I added by mistake?
  - id: entity_delete_relationship
    intent: Delete a relationship between two entities
    question: How do I sever the link between two entities?
  - id: entity_derive
    intent: Derive a property value for one entity
    question: Can I have an LLM derive a new property value for one entity?
  - id: entity_derive_all
    intent: Derive a property for all entities in a table
    question: Can I derive a property across every row of a table in one call?
  - id: entity_get
    intent: Get one entity by ID
    question: How do I fetch a single entity by its ID?
  phrasing_ops: 21
  slug: structify-entity-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The jobs API from Structify — 5 operation(s) for jobs.
  name: Structify Jobs API
  phrasing_intents:
  - id: cancel_job
    intent: Cancel a scheduled job
    question: How do I stop a job that is still running?
  - id: get_job
    intent: Get a job's details
    question: What is the status of a particular job?
  - id: jobs_list
    intent: List job executions
    question: Which jobs have run on a particular dataset?
  - id: schedule_job
    intent: Schedule a new job
    question: How do I schedule a job that runs every day?
  - id: get_job_events
    intent: Get the events of a job
    question: What happened during a job's execution?
  phrasing_ops: 5
  slug: structify-jobs-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The match API from Structify — 2 operation(s) for match.
  name: Structify Match API
  phrasing_intents:
  - id: create_match_jobs
    intent: Match every row in a table against another
    question: How do I match all rows in a source table against a target table with an LLM?
  - id: list_match_results
    intent: List record match results
    question: Which records in a source table matched entities in target tables?
  phrasing_ops: 2
  slug: structify-match-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Nango API from Structify — 2 operation(s) for nango.
  name: Structify Nango API
  phrasing_intents:
  - id: list_integrations
    intent: List integrations
    question: Which integrations are available to connect?
  - id: nango_create_session
    intent: Start a connection session
    question: How do I begin connecting a new account?
  phrasing_ops: 2
  slug: structify-nango-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Project management endpoints
  name: Structify Project API
  phrasing_intents:
  - id: project_delete
    intent: Delete a project
    question: How do I delete a Structify project?
  - id: project_get
    intent: Get a project
    question: How do I look up one Structify project by its ID?
  - id: project_update
    intent: Update a project
    question: How do I rename a project or change its description?
  - id: project_list
    intent: List a team's projects
    question: Which projects exist in my team?
  - id: project_create
    intent: Create a project
    question: How do I create a new project in a team?
  phrasing_ops: 5
  slug: structify-project-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The public_sessions API from Structify — 2 operation(s) for public_sessions.
  name: Structify Public Sessions API
  phrasing_intents:
  - id: get_public_latest_workflow
    intent: Get the latest workflow of a public chat session
    question: What is the latest workflow step in a public chat session?
  - id: get_public_node_output_data
    intent: Get output data from a public workflow node
    question: What output did a public workflow node produce?
  phrasing_ops: 2
  slug: structify-public-sessions-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Sandbox management endpoints
  name: Structify Sandbox API
  slug: structify-sandbox-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The scrape API from Structify — 2 operation(s) for scrape.
  name: Structify Scrape API
  phrasing_intents:
  - id: scrape
    intent: Scrape a URL into a dataset
    question: How do I extract structured data from a website into a dataset?
  - id: scrape_list
    intent: Scrape a list of URLs into a table
    question: Can I scrape a list of URLs into a single table?
  phrasing_ops: 2
  slug: structify-scrape-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The server API from Structify — 1 operation(s) for server.
  name: Structify Server API
  phrasing_intents:
  - id: server_version
    intent: Get the server version
    question: Which version of the Structify server is running?
  phrasing_ops: 1
  slug: structify-server-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The sessions API from Structify — 16 operation(s) for sessions.
  name: Structify Sessions API
  phrasing_intents:
  - id: create_session
    intent: Start a workflow session
    question: How do I kick off a new workflow session?
  - id: estimate_cost
    intent: Estimate the cost of a workflow operation
    question: How much will a given workflow operation cost?
  - id: get_node
    intent: Get a workflow node
    question: What does a specific workflow node contain?
  - id: update_workflow_node
    intent: Update a workflow node's execution status
    question: How do I mark a workflow node as failed or succeeded?
  - id: confirm_node
    intent: Confirm a workflow node's output
    question: How do I confirm a workflow node's output?
  - id: edit_workflow_node_output
    intent: Edit a workflow node's output
    question: How do I correct a workflow node's output?
  - id: get_node_events
    intent: List events for a workflow node
    question: What jobs ran on a workflow node and what were their statuses?
  - id: get_workflow_node_output_data
    intent: Get a workflow node's output data
    question: What output did a workflow node produce?
  phrasing_ops: 19
  slug: structify-sessions-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The slack API from Structify — 1 operation(s) for slack.
  name: Structify Slack API
  phrasing_intents:
  - id: slack_events
    intent: Handle @structify mentions in Slack
    question: How does Structify respond when someone mentions @structify in a Slack channel?
  phrasing_ops: 1
  slug: structify-slack-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The source API from Structify — 3 operation(s) for source.
  name: Structify Source API
  phrasing_intents:
  - id: delete_source_entity
    intent: Delete a source entity
    question: How do I remove a source entity?
  - id: source_get_sources
    intent: List sources for an entity
    question: Which sources are attached to an entity?
  - id: delete_source_relationship
    intent: Delete a source relationship
    question: How do I delete a source relationship?
  phrasing_ops: 3
  slug: structify-source-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The structure API from Structify — 8 operation(s) for structure.
  name: Structify Structure API
  phrasing_intents:
  - id: jobs_status_aggregated
    intent: Count jobs by status
    question: How many of my data jobs have failed or are still running?
  - id: structure_enhance_property
    intent: Find missing properties on an entity
    question: How do I find missing properties on a single entity?
  - id: structure_enhance_relationship
    intent: Find missing connections between entities
    question: How do I find missing relationships between two entities?
  - id: structure_find_relationship
    intent: Attempt to find a relation between two entities
    question: Can I check whether two entities are related?
  - id: structure_is_complete
    intent: Wait for async structure tasks to finish
    question: How do I know when all my async structure tasks are done?
  - id: structure_job_status
    intent: Get detailed status of structure jobs
    question: What is the detailed status of my structure jobs?
  - id: structure_pdf
    intent: Structure a PDF into a dataset
    question: How do I turn a PDF into structured data?
  - id: structure_run_async
    intent: Structure unstructured data asynchronously
    question: How do I structure unstructured data without waiting for it to finish?
  phrasing_ops: 8
  slug: structify-structure-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Team management endpoints
  name: Structify Team API
  phrasing_intents:
  - id: team_create
    intent: Create a data team
    question: How do I create a new data team?
  - id: team_accept_invitation
    intent: Accept a team invitation
    question: How do I accept an invitation to join a data team?
  - id: team_invitation_details
    intent: Get a team invitation's details
    question: Is a team invitation still valid, and who sent it?
  - id: team_list
    intent: List my data teams
    question: Which data teams am I a member of?
  - id: team_get
    intent: Get a data team
    question: What are the details of one data team?
  - id: team_update
    intent: Update a data team
    question: How do I rename a team or change its sandbox provider?
  - id: team_credits_usage
    intent: Report a team's credit usage
    question: How many credits has my team used this month?
  - id: team_cancel_invitation
    intent: Cancel a team invitation
    question: How do I withdraw an invitation to a data team?
  phrasing_ops: 13
  slug: structify-team-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The teams API from Structify — 2 operation(s) for teams.
  name: Structify Teams API
  phrasing_intents:
  - id: download_teams_file
    intent: Download a Teams file
    question: How do I download a file shared in a Teams chat?
  - id: teams_messages
    intent: Handle Teams bot messages
    question: How does my bot receive messages from users in Teams?
  phrasing_ops: 2
  slug: structify-teams-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The transactions API from Structify — 3 operation(s) for transactions.
  name: Structify Transactions API
  phrasing_intents:
  - id: create_stripe_portal_session
    intent: Open the Stripe billing portal for a team
    question: How does a team member pay their Stripe bill through the portal?
  - id: create_stripe_session
    intent: Charge a team for credits
    question: How do I charge a team for a credit purchase?
  - id: create_stripe_subscription
    intent: Subscribe a team to a plan
    question: How do I subscribe a team to a plan?
  phrasing_ops: 3
  slug: structify-transactions-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The usage API from Structify — 2 operation(s) for usage.
  name: Structify Usage API
  phrasing_intents:
  - id: user_transactions
    intent: List a user's transactions
    question: What transactions has a user made?
  - id: user_usage
    intent: Get a user's usage statistics
    question: How much has a user used the platform?
  phrasing_ops: 2
  slug: structify-usage-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The user API from Structify — 2 operation(s) for user.
  name: Structify User API
  phrasing_intents:
  - id: user_enrich
    intent: Enrich a user record from an email
    question: Can I get a full user profile from just an email address?
  - id: user_update
    intent: Update a user's permissions and type
    question: Can I change a user's role and permissions in one call?
  phrasing_ops: 2
  slug: structify-user-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The webhook API from Structify — 1 operation(s) for webhook.
  name: Structify Webhook API
  phrasing_intents:
  - id: webhook_trigger
    intent: Trigger a workflow by schedule
    question: How do I fire a scheduled workflow from a webhook?
  phrasing_ops: 1
  slug: structify-webhook-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Whitelabeled service proxy endpoints
  name: Structify Whitelabel API
  phrasing_intents:
  - id: whitelabel_estimate_cost
    intent: Estimate the cost of a whitelabel path
    question: How much would it cost to proxy a request to a whitelabel service?
  - id: whitelabel_proxy_get
    intent: Proxy a GET request to a whitelabel service
    question: Can I fetch a whitelabel resource through the proxy?
  - id: whitelabel_proxy_post
    intent: Proxy a POST request to a whitelabel service
    question: Can I send a POST body to a whitelabel service through the proxy?
  phrasing_ops: 3
  slug: structify-whitelabel-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: Team wiki page management endpoints
  name: Structify Wiki API
  phrasing_intents:
  - id: list_wiki_pages
    intent: List a team's wiki pages
    question: What pages exist in our team wiki?
  - id: create_wiki_page
    intent: Create a wiki page
    question: How do I add a new page to our team wiki?
  - id: delete_wiki_page
    intent: Delete a wiki page
    question: How do I remove a page from our team wiki?
  - id: get_wiki_page
    intent: Get a wiki page
    question: How do I read the content of one wiki page?
  - id: update_wiki_page
    intent: Update a wiki page
    question: How do I edit the markdown of an existing wiki page?
  phrasing_ops: 5
  slug: structify-wiki-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The workflow API from Structify — 3 operation(s) for workflow.
  name: Structify Workflow API
  phrasing_intents:
  - id: get_node_logs
    intent: Get terminal logs for a workflow node
    question: How do I see the terminal output of a single workflow node?
  - id: run_workflow
    intent: Run a workflow session
    question: How do I start a workflow session with my chat session?
  - id: stop_workflow
    intent: Stop a running workflow session
    question: How do I stop a workflow that is still running?
  phrasing_ops: 3
  slug: structify-workflow-api
- baseURL: https://api.structify.ai
  baseurl_source: declared
  description: The workflow_schedule API from Structify — 6 operation(s) for workflow_schedule.
  name: Structify Workflow Schedule API
  phrasing_intents:
  - id: get_workflow_schedules_for_user
    intent: List workflow schedules for a user
    question: Which workflows are scheduled for my user account?
  - id: get_workflow_schedules_for_chat
    intent: List workflow schedules for a chat session
    question: What workflows are scheduled in a particular chat session?
  - id: create_workflow_schedule
    intent: Schedule a workflow for a chat session
    question: How do I schedule a workflow to run on a cron schedule in a chat session?
  - id: delete_workflow_schedule
    intent: Delete a workflow schedule
    question: How do I remove a workflow schedule I no longer need?
  - id: update_workflow_schedule
    intent: Update a workflow schedule
    question: Can I change the cron schedule of an existing workflow?
  - id: pause_workflow_schedule
    intent: Pause a workflow schedule
    question: Can I temporarily stop a scheduled workflow from running?
  - id: run_workflow_schedule
    intent: Run a workflow schedule now
    question: Can I trigger a scheduled workflow immediately instead of waiting for its cron time?
  - id: get_workflow_schedule_sessions
    intent: List runs of a workflow schedule
    question: Which runs have been executed for a scheduled workflow?
  phrasing_ops: 8
  slug: structify-workflow-schedule-api
artifact_total: 76
asyncapis:
- description: ''
  name: Structify Events Webhooks
  slug: structify-events-webhooks
collections:
- collection_type: open
  name: Structify account API
  slug: open-structify-account-api
- collection_type: open
  name: Structify account admin API
  slug: open-structify-admin-api
- collection_type: open
  name: Structify account chat API
  slug: open-structify-chat-api
- collection_type: open
  name: Structify account chat_templates API
  slug: open-structify-chat-templates-api
- collection_type: open
  name: Structify account code API
  slug: open-structify-code-api
- collection_type: open
  name: Structify account connector_catalog API
  slug: open-structify-connector-catalog-api
- collection_type: open
  name: Structify account connectors API
  slug: open-structify-connectors-api
- collection_type: open
  name: Structify account dataset API
  slug: open-structify-dataset-api
- collection_type: open
  name: Structify account documents API
  slug: open-structify-documents-api
- collection_type: open
  name: Structify account entity API
  slug: open-structify-entity-api
- collection_type: open
  name: Structify account jobs API
  slug: open-structify-jobs-api
- collection_type: open
  name: Structify account match API
  slug: open-structify-match-api
- collection_type: open
  name: Structify account Nango API
  slug: open-structify-nango-api
- collection_type: open
  name: Structify account project API
  slug: open-structify-project-api
- collection_type: open
  name: Structify account public_sessions API
  slug: open-structify-public-sessions-api
- collection_type: open
  name: Structify account sandbox API
  slug: open-structify-sandbox-api
- collection_type: open
  name: Structify account scrape API
  slug: open-structify-scrape-api
- collection_type: open
  name: Structify account server API
  slug: open-structify-server-api
- collection_type: open
  name: Structify account sessions API
  slug: open-structify-sessions-api
- collection_type: open
  name: Structify account slack API
  slug: open-structify-slack-api
- collection_type: open
  name: Structify account source API
  slug: open-structify-source-api
- collection_type: open
  name: Structify account structure API
  slug: open-structify-structure-api
- collection_type: open
  name: Structify account team API
  slug: open-structify-team-api
- collection_type: open
  name: Structify account teams API
  slug: open-structify-teams-api
- collection_type: open
  name: Structify account transactions API
  slug: open-structify-transactions-api
- collection_type: open
  name: Structify account usage API
  slug: open-structify-usage-api
- collection_type: open
  name: Structify account user API
  slug: open-structify-user-api
- collection_type: open
  name: Structify account webhook API
  slug: open-structify-webhook-api
- collection_type: open
  name: Structify account whitelabel API
  slug: open-structify-whitelabel-api
- collection_type: open
  name: Structify account wiki API
  slug: open-structify-wiki-api
- collection_type: open
  name: Structify account workflow API
  slug: open-structify-workflow-api
- collection_type: open
  name: Structify account workflow_schedule API
  slug: open-structify-workflow-schedule-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.structify.ai/concepts/api-overview
- group: other
  href: https://artifacts.apis.io/structify/capabilities/structify-capability-edges.yml
  title: Structify Business Capability Map
  type: CapabilityMap
  url: capabilities/structify-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/structify/overlays/structify-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/structify-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.structify.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.structify.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.structify.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.structify.ai/api-reference/quickstart
- group: company
  title: ''
  type: Blog
  url: https://structify.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StructifyAI
- group: start
  title: ''
  type: SignUp
  url: https://app.structify.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.structify.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://structify.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://structify.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://structify.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/structify/authentication/structify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/structify-authentication.yml
- group: build
  href: https://artifacts.apis.io/structify/packages/structify-packages.yml
  title: ''
  type: Packages
  url: packages/structify-packages.yml
- group: build
  href: https://artifacts.apis.io/structify/packages/structify-packages.yml
  title: ''
  type: SDKs
  url: packages/structify-packages.yml
- group: agent
  href: https://artifacts.apis.io/structify/llms/structify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/structify-llms.txt
- group: design
  href: https://artifacts.apis.io/structify/conventions/structify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/structify-conventions.yml
- group: operate
  href: https://artifacts.apis.io/structify/rate-limits/structify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/structify-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/structify/errors/structify-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/structify-error-codes.yml
- group: design
  href: https://artifacts.apis.io/structify/lifecycle/structify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/structify-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/structify/changelog/structify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/structify-changelog.yml
- group: design
  href: https://artifacts.apis.io/structify/conformance/structify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/structify-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.structify.ai/security
- group: auth
  href: https://artifacts.apis.io/structify/security/structify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/structify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/structify/security/structify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/structify-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/structify/mcp/structify-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/structify-mcp.yml
- group: design
  href: https://artifacts.apis.io/structify/asyncapi/structify-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/structify-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/structify/agentic-access/structify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/structify-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/structify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/structify/a2a/structify-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/structify-a2a.yml
- group: build
  href: https://artifacts.apis.io/structify/mcp/structify-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/structify-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/structify/well-known/structify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/structify-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/structify/plans/structify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/structify-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: mailto:team@structify.ai
- group: company
  title: ''
  type: Website
  url: https://structify.ai
- group: commercial
  href: https://artifacts.apis.io/structify/terms/structify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/structify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/structify/privacy/structify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/structify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/structify/compliance/structify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/structify-compliance.yml
- group: other
  href: https://artifacts.apis.io/structify/eligibility/structify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/structify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/structify/ai-preferences/structify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/structify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/structify/data-license/structify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/structify-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/structifyai/structify-plugins
created: '2026-07-17'
description: Structify is an AI data platform that turns scattered, unstructured, and siloed sources into a living, structured knowledge graph. It connects to thousands of systems (HubSpot, Stripe, Snowflake, Postgres, and more), scrapes websites and PDFs, and organizes the results into datasets of typed entities and relationships that teams query in natural language and push back into their tools. The platform exposes a RESTful API (OpenAPI 3.0, 281 operations) plus official Python and JavaScript SDKs, covering datasets, entities, connectors, documents, jobs, chat/workflow sessions, and teams, with asynchronous jobs and real-time WebSocket updates. Backed by 8VC and Bain Capital Ventures.
finops:
- has_sources: true
  method: derived
  name: Structify Finops
  primary_unit: ''
  service_category: ''
  slug: structify-finops
  template: true
image: https://www.structify.ai/assets/site/structify-homepage-hero.png
layout: provider
modified: '2026-08-14'
name: Structify
nav: Providers
network: true
overview: 'Structify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Account API, Admin API, Chat API, and 29 more. Tagged areas include Company, Artificial Intelligence, Data, Web Scraping, and Data Extraction.


  The Structify catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Structify''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 37 more developer resources.'
plans:
- name: Structify Plans Pricing
  plan_count: 0
  slug: structify-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Structify Rate Limits
  slug: structify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Structify API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 9
  slug: structify-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.23
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: cmmc
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/structify/structify-2026-08-17T082142.png
security:
- kind: authentication
  name: Structify Authentication
  slug: structify-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Structify Domain Security
  slug: structify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Structify Trust Center
  slug: structify-trust-center
  summary_line: SOC 2 Type II, HIPAA, CMMC, GDPR
skill_count: 3
skills:
- name: Build a knowledge graph of entities and relationships
  slug: structify-build-knowledge-graph
  url: https://artifacts.apis.io/structify/skills/structify-build-knowledge-graph.md
- name: Structify
  slug: structify-provider-skill
  url: https://artifacts.apis.io/structify/skills/structify-provider-skill.md
- name: Scrape the web into a structured dataset
  slug: structify-scrape-to-dataset
  url: https://artifacts.apis.io/structify/skills/structify-scrape-to-dataset.md
slug: structify
tags:
- Company
- Artificial Intelligence
- Data
- Web Scraping
- Data Extraction
- Knowledge Graph
- ETL
- Data Enrichment
- A2A
website: https://structify.ai
---
