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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 336
  human_in_the_loop: 2
  name: Scale AI Agentic Access
  operation_count: 598
  slug: scale-ai-agentic-access
  summary_line: 598 operations · 336 acting · 2 human-in-the-loop
api_count: 9
apis:
- description: The Scale REST API is the unified programmatic surface for Scale's data engine. It is built on REST principles with resource-oriented URLs, form-encoded request bodies, JSON responses, and standard HT
  name: Scale REST API
  slug: scale-rest-api
- description: The GenAI Data Engine is Scale's product surface for generating, curating, and reviewing data used to train and tune generative-AI foundation models, including RLHF, SFT, evaluation, and red-team data
  name: Scale GenAI Data Engine
  slug: scale-genai-data-engine
- description: Scale's Automotive Data Engine covers autonomy-grade data needs including LiDAR labeling, sensor fusion, multi-stage annotation, the customer dashboard, data hosting, and Nucleus for dataset managemen
  name: Scale Automotive Data Engine
  slug: scale-automotive-data-engine
- description: Nucleus is Scale's dataset management product for browsing, querying, and curating ML datasets at scale.
  name: Scale Nucleus
  slug: scale-nucleus
- description: Donovan is Scale's AI platform for defense and public-sector use cases, delivering decision-support and analytic capabilities to U.S. and allied government customers.
  name: Scale Donovan
  slug: scale-donovan
- baseURL: https://api.scale.com
  baseurl_source: declared
  description: The Batches API from Scale AI — 4 operation(s) for batches.
  name: Scale AI Batches API
  phrasing_intents:
  - id: createBatch
    intent: Create a data batch
    question: How do I create a new batch for a project?
  - id: listBatches
    intent: List data batches
    question: Which data batches have I created?
  - id: retrieveBatch
    intent: Get a data batch
    question: What are the details of one batch?
  - id: finalizeBatch
    intent: Finalize a data batch
    question: How do I finalize a batch so it can't be edited?
  - id: getBatchStatus
    intent: Check a data batch's status
    question: Is my batch ready or still processing?
  phrasing_ops: 5
  slug: scale-ai-batches-api
- baseURL: https://api.scale.com
  baseurl_source: declared
  description: The Projects API from Scale AI — 3 operation(s) for projects.
  name: Scale AI Projects API
  phrasing_intents:
  - id: create_project_v1_projects_post
    intent: Create a Document Understanding project
    question: How do I create a new Document Understanding project?
  - id: list_projects_v1_projects_get
    intent: List Document Understanding projects
    question: Which Document Understanding projects do I have?
  - id: get_project_v1_projects__project_id__get
    intent: Get a Document Understanding project
    question: What configuration does one of my Document Understanding projects have?
  - id: update_project_v1_projects__project_id__put
    intent: Update a Document Understanding project
    question: How do I rename an existing Document Understanding project?
  - id: listProjects
    intent: List document understanding projects
    question: What document understanding projects do we have?
  - id: createProject
    intent: Create a legacy project
    question: How do I create a project with the legacy projects endpoint?
  - id: retrieveProject
    intent: Get a legacy project by name
    question: Can I fetch a legacy project by its name?
  - id: updateProjectParams
    intent: Update a legacy project's parameters
    question: How do I change the parameters of a legacy project?
  phrasing_ops: 8
  slug: scale-ai-projects-api
- baseURL: https://api.scale.com
  baseurl_source: declared
  description: The Tasks API from Scale AI — 5 operation(s) for tasks.
  name: Scale AI Tasks API
  phrasing_intents:
  - id: get_task_tasks__task_id__get
    intent: Get a task by ID
    question: How do I look up a task's details when I have its task ID?
  - id: delete_task_tasks__task_id__delete
    intent: Delete a task by ID
    question: How do I delete a task when I have its task ID?
  - id: update_task_tasks__task_id__put
    intent: Update a task by ID
    question: How do I change the metadata of a task I know by ID?
  - id: get_task_by_name_tasks_name__task_name__get
    intent: Look up a task by name
    question: Which task is identified by a given name?
  - id: delete_task_by_name_tasks_name__task_name__delete
    intent: Delete a task by name
    question: How do I delete a task when I only know its name?
  - id: update_task_by_name_tasks_name__task_name__put
    intent: Update a task by name
    question: Can I change the metadata of a task using just its name?
  - id: list_tasks_tasks_get
    intent: List tasks
    question: Which tasks are running or completed right now?
  - id: complete_task_tasks__task_id__complete_post
    intent: Mark a running task as completed
    question: How do I mark a running task as completed?
  phrasing_ops: 20
  slug: scale-ai-tasks-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The account groups API from Scale AI — 1 operation(s) for account groups.
  name: Scale AI account groups API
  phrasing_intents:
  - id: PUT-V4-/account-groups/general-role-restrictions/{role}
    intent: Set a general role restriction
    question: How do I restrict what a general role can do in my account group?
  phrasing_ops: 1
  slug: scale-ai-account-groups-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Accounts API from Scale AI — 1 operation(s) for accounts.
  name: Scale AI Accounts API
  phrasing_intents:
  - id: POST-V4-/accounts
    intent: Create an account
    question: How do I create a new account with myself as admin?
  phrasing_ops: 1
  slug: scale-ai-accounts-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Agent APIKeys API from Scale AI — 5 operation(s) for agent apikeys.
  name: Scale AI Agent APIKeys API
  phrasing_intents:
  - id: create_api_key_agent_api_keys_post
    intent: Create an API key for an agent
    question: How do I generate a new API key for an agent?
  - id: list_agent_api_keys_agent_api_keys_get
    intent: List an agent's API keys
    question: Which API keys have been issued to an agent?
  - id: create_webhook_trigger_agent_api_keys_webhook_trigger_post
    intent: Wire a webhook trigger for an agent
    question: How do I set up a webhook trigger that forwards to an agent?
  - id: get_agent_api_key_by_name_agent_api_keys_name__name__get
    intent: Get an agent API key by name
    question: What are the details of a named API key for an agent?
  - id: get_agent_api_key_agent_api_keys__id__get
    intent: Look up an agent API key
    question: Can I see the details of a specific agent API key?
  - id: delete_agent_api_key_agent_api_keys__id__delete
    intent: Revoke an agent API key by ID
    question: How do I revoke an agent API key using its ID?
  - id: delete_agent_api_key_by_name_agent_api_keys_name__api_key_name__delete
    intent: Revoke an agent API key by name
    question: Can I delete an agent API key when I only know its name?
  phrasing_ops: 7
  slug: scale-ai-agent-apikeys-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Agent Configs API from Scale AI — 3 operation(s) for agent configs.
  name: Scale AI Agent Configs API
  phrasing_intents:
  - id: POST-V5-/v5/agent_configs
    intent: Create an agent configuration
    question: How do I save a reusable system prompt and model as an agent config?
  - id: GET-V5-/v5/agent_configs
    intent: List agent configurations
    question: Which reusable agent configs have I saved?
  - id: DELETE-V5-/v5/agent_configs/agent_config_id
    intent: Delete an agent configuration
    question: How do I permanently delete an agent config?
  - id: GET-V5-/v5/agent_configs/agent_config_id
    intent: Get an agent configuration
    question: What system prompt and model does a saved agent config use?
  - id: PATCH-V5-/v5/agent_configs/agent_config_id
    intent: Update an agent configuration
    question: Can I change the allowed tools on an existing agent config?
  - id: GET-V5-/v5/agent_configs/mcp_tools
    intent: List MCP server tool names
    question: Which tools route to MCP servers rather than harness tools?
  phrasing_ops: 6
  slug: scale-ai-agent-configs-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Agent Task Tracker API from Scale AI — 2 operation(s) for agent task tracker.
  name: Scale AI Agent Task Tracker API
  phrasing_intents:
  - id: get_agent_task_tracker_tracker__tracker_id__get
    intent: Get an agent task tracker
    question: What is the current status of a particular agent task tracker?
  - id: update_agent_task_tracker_tracker__tracker_id__put
    intent: Update an agent task tracker
    question: How do I mark an agent task tracker as done?
  - id: filter_agent_task_tracker_tracker_get
    intent: List agent task trackers
    question: Which agent task trackers are processing a given task?
  phrasing_ops: 3
  slug: scale-ai-agent-task-tracker-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Agentex Agent API from Scale AI — 1 operation(s) for agentex agent.
  name: Scale AI Agentex Agent API
  phrasing_intents:
  - id: DELETE-V5-/agentex/agents/agent_id
    intent: Delete an agent and reclaim its resources
    question: How do I tear down an agent and reclaim its deployments and builds?
  phrasing_ops: 1
  slug: scale-ai-agentex-agent-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Agentex Cloud Build API from Scale AI — 5 operation(s) for agentex cloud build.
  name: Scale AI Agentex Cloud Build API
  phrasing_intents:
  - id: POST-V5-/builds/build_id/cancel
    intent: Cancel a container image build
    question: How do I stop a container image build that is still queued or running?
  - id: GET-V5-/builds/build_id
    intent: Get a container image build
    question: What is the current status of a container image build?
  - id: GET-V5-/builds/undeployed
    intent: List agents built but not deployed
    question: Which agents have been built but still need a healthy deployment?
  - id: GET-V5-/builds
    intent: List container image builds
    question: Which container image builds have been submitted to my account?
  - id: POST-V5-/builds
    intent: Submit a container image build
    question: How do I build a container image from a build context archive?
  - id: GET-V5-/builds/build_id/logs
    intent: Stream a build's logs
    question: Can I stream the build logs as they come out of the cloud provider?
  phrasing_ops: 6
  slug: scale-ai-agentex-cloud-build-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Agentex Cloud Deploy API from Scale AI — 3 operation(s) for agentex cloud deploy.
  name: Scale AI Agentex Cloud Deploy API
  phrasing_intents:
  - id: DELETE-V5-/agentex/deployments/deployment_id
    intent: Delete an agent deployment
    question: How do I tear down an agent deployment and its Kubernetes resources?
  - id: GET-V5-/agentex/deployments/deployment_id
    intent: Get an agent deployment
    question: Is my agent deployment healthy, and what Kubernetes events happened during it?
  - id: POST-V5-/agentex/deployments
    intent: Deploy an agent image to Kubernetes
    question: How do I deploy a built agent image to Kubernetes?
  - id: GET-V5-/agentex/deployments
    intent: List agent deployments
    question: Which agent deployments exist in my account?
  - id: GET-V5-/agentex/deployments/deployment_id/logs
    intent: Get agent deployment logs
    question: How do I stream the raw logs of an agent deployment?
  phrasing_ops: 5
  slug: scale-ai-agentex-cloud-deploy-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Agents API from Scale AI — 11 operation(s) for agents.
  name: Scale AI Agents API
  phrasing_intents:
  - id: get_agent_by_id_agents__agent_id__get
    intent: Get an agent by ID
    question: How do I look up an agent's details when I know its unique ID?
  - id: delete_agent_by_id_agents__agent_id__delete
    intent: Delete an agent by ID
    question: How do I remove an agent when I know its unique ID?
  - id: get_agent_by_name_agents_name__agent_name__get
    intent: Get an agent by name
    question: Can I look up an agent's details using just its unique name?
  - id: delete_agent_by_name_agents_name__agent_name__delete
    intent: Delete an agent by name
    question: Can I remove an agent using its unique name?
  - id: list_agents_agents_get
    intent: List registered agents
    question: Which agents are registered in the agent registry?
  - id: register_agent_agents_register_post
    intent: Register or update an agent
    question: How do I register a new agent so it can be called over the agent API?
  - id: register_build_agents_register_build_post
    intent: Register an agent at build time
    question: How do I register an agent before it is deployed so it can be permissioned ahead of time?
  - id: get_registration_policy_agents__agent_id__registration_policy_get
    intent: Get an agent's registration policy
    question: Does this agent need its own credential to be re-registered?
  phrasing_ops: 15
  slug: scale-ai-agents-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Annotation Tasks API from Scale AI — 1 operation(s) for annotation tasks.
  name: Scale AI Annotation Tasks API
  phrasing_intents:
  - id: PATCH-V5-/v5/annotation-tasks/batch
    intent: Update or assign annotation tasks in bulk
    question: How do I reassign many annotation tasks to a different reviewer at once?
  phrasing_ops: 1
  slug: scale-ai-annotation-tasks-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Application Specs API from Scale AI — 2 operation(s) for application specs.
  name: Scale AI Application Specs API
  phrasing_intents:
  - id: POST-V4-/application-specs
    intent: Create an application spec
    question: How do I create an application spec for a theme?
  - id: GET-V4-/application-specs
    intent: List application specs
    question: Which application specs have I created?
  - id: DELETE-V4-/application-specs/{application_spec_id}
    intent: Delete an application spec
    question: Can I delete an application spec I no longer use?
  - id: GET-V4-/application-specs/{application_spec_id}
    intent: Get an application spec
    question: What theme and settings does an application spec use?
  - id: PATCH-V4-/application-specs/{application_spec_id}
    intent: Update an application spec
    question: Can I edit the description of an application spec?
  phrasing_ops: 5
  slug: scale-ai-application-specs-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Applications API from Scale AI — 19 operation(s) for applications.
  name: Scale AI Applications API
  phrasing_intents:
  - id: POST-V4-/application-test-case-outputs/batch
    intent: Create many application test case outputs at once
    question: Can I create a batch of test case outputs in one call instead of one per request?
  - id: POST-V4-/application-deployments
    intent: Deploy an application variant
    question: How do I deploy an application variant to an endpoint?
  - id: GET-V4-/application-deployments
    intent: List application deployments
    question: Which endpoints are my applications deployed to?
  - id: POST-V4-/application-variant-reports
    intent: Create an application variant report
    question: How do I generate a report for an application variant?
  - id: GET-V4-/application-variant-reports
    intent: List application variant reports
    question: What evaluation reports exist for my application variants?
  - id: POST-V4-/application-variants
    intent: Create an application variant
    question: How do I create a new variant of my application?
  - id: GET-V4-/application-variants
    intent: List application variants
    question: What variants of my application exist?
  - id: POST-V4-/application-with-variant
    intent: Create an application with a variant in one call
    question: Can I create an application and its variant in a single transaction?
  phrasing_ops: 26
  slug: scale-ai-applications-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Async Tasks API from Scale AI — 2 operation(s) for async tasks.
  name: Scale AI Async Tasks API
  phrasing_intents:
  - id: create_async_inference_task_v1_async_tasks_post
    intent: Run an async inference prediction
    question: How do I send an image to a model endpoint for async inference?
  - id: get_async_inference_task_v1_async_tasks__task_id__get
    intent: Check an async inference task
    question: Has my async inference prediction finished?
  phrasing_ops: 2
  slug: scale-ai-async-tasks-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Batch Completions API from Scale AI — 3 operation(s) for batch completions.
  name: Scale AI Batch Completions API
  phrasing_intents:
  - id: batch_completions_v2_batch_completions_post
    intent: Submit a batch completion job
    question: How do I run a large batch of completions on my data?
  - id: get_batch_completion_v2_batch_completions__batch_completion_id__get
    intent: Get a batch completion job
    question: Has my batch completion finished?
  - id: update_batch_completion_v2_batch_completions__batch_completion_id__post
    intent: Change a batch completion's priority
    question: Can I bump the priority of a batch completion job?
  - id: cancel_batch_completion_v2_batch_completions__batch_completion_id__actions_cancel_post
    intent: Cancel a batch completion
    question: How do I stop a batch completion I started?
  phrasing_ops: 4
  slug: scale-ai-batch-completions-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Batch Jobs API from Scale AI — 2 operation(s) for batch jobs.
  name: Scale AI Batch Jobs API
  phrasing_intents:
  - id: create_batch_job_v1_batch_jobs_post
    intent: Run a batch job
    question: How do I run a large batch of predictions on a model bundle?
  - id: get_batch_job_v1_batch_jobs__batch_job_id__get
    intent: Get a batch job
    question: What is the status of a batch job I submitted?
  - id: update_batch_job_v1_batch_jobs__batch_job_id__put
    intent: Cancel a batch job
    question: How do I cancel a batch job that is still running?
  phrasing_ops: 3
  slug: scale-ai-batch-jobs-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Beta API from Scale AI — 5 operation(s) for beta.
  name: Scale AI Beta API
  phrasing_intents:
  - id: DELETE-V4-beta-/files/{file_id}
    intent: Delete a file
    question: How do I permanently remove a file from my account?
  - id: GET-V4-beta-/files/{file_id}
    intent: Get a file's metadata
    question: What is the filename, size and MIME type of a stored file?
  - id: PATCH-V4-beta-/files/{file_id}
    intent: Update a file's tags
    question: Can I change the tags on a file I already uploaded?
  - id: GET-V4-beta-/files/{file_id}/content
    intent: Download a file's bytes
    question: How do I download the actual bytes of a stored file?
  - id: POST-V4-beta-/v5/completions
    intent: Generate a legacy text completion
    question: How do I get a text completion from a raw prompt with the legacy completion endpoint?
  - id: POST-V4-beta-/v5/chat/completions
    intent: Generate a chat completion
    question: How do I send a chat message array to a model and get a chat completion?
  - id: GET-V4-beta-/files
    intent: List uploaded files
    question: Which files have I uploaded to my account?
  - id: POST-V4-beta-/files
    intent: Upload file bytes
    question: How do I upload a file's raw bytes and create a file record?
  phrasing_ops: 8
  slug: scale-ai-beta-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Chat Completions API from Scale AI — 1 operation(s) for chat completions.
  name: Scale AI Chat Completions API
  phrasing_intents:
  - id: chat_completion_v2_chat_completions_post
    intent: Send a chat message and get a model reply
    question: How do I send a chat message to a large language model and get its reply?
  - id: POST-V4-/v2/chat-completions
    intent: Send a chat message with a memory strategy
    question: Can I keep a chat history that remembers earlier turns?
  phrasing_ops: 2
  slug: scale-ai-chat-completions-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Chat Themes API from Scale AI — 2 operation(s) for chat themes.
  name: Scale AI Chat Themes API
  phrasing_intents:
  - id: POST-V4-/themes
    intent: Create a chat theme
    question: How do I create a custom chat theme?
  - id: GET-V4-/themes
    intent: List chat themes
    question: Which chat themes have I created?
  - id: GET-V4-/themes/{theme_id}
    intent: Get a chat theme
    question: What variables and logo does a theme use?
  phrasing_ops: 3
  slug: scale-ai-chat-themes-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The ChatThreads API from Scale AI — 5 operation(s) for chatthreads.
  name: Scale AI Chat Threads API
  phrasing_intents:
  - id: POST-V4-/applications/{application_variant_id}/threads
    intent: Create a chat thread in an application variant
    question: How do I start a new chat thread for an application variant?
  - id: GET-V4-/applications/{application_variant_id}/threads
    intent: List chat threads in an application variant
    question: What chat threads exist in my EGP application variant?
  - id: PUT-V4-/threads/{thread_id}/messages/{application_interaction_id}/feedback
    intent: Rate a chat thread message
    question: How do I give a thumbs-up or thumbs-down to a chat message?
  - id: DELETE-V4-/threads/{thread_id}/messages/{application_interaction_id}/feedback
    intent: Remove feedback on a chat message
    question: Can I take back a rating I gave on a chat message?
  - id: DELETE-V4-/threads/{thread_id}
    intent: Delete a chat thread
    question: How do I delete a chat thread I no longer need?
  - id: PATCH-V4-/threads/{thread_id}
    intent: Rename or archive a chat thread
    question: How do I rename a chat thread?
  - id: GET-V4-/threads/{thread_id}/messages
    intent: Get the messages in a chat thread
    question: What messages were exchanged in a chat thread?
  - id: PATCH-V4-/threads/{thread_id}/messages/{application_interaction_id}
    intent: Edit a chat thread message
    question: How do I correct the output text of a message in a chat thread?
  phrasing_ops: 8
  slug: scale-ai-chatthreads-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Checkpoints API from Scale AI — 5 operation(s) for checkpoints.
  name: Scale AI Checkpoints API
  phrasing_intents:
  - id: get_checkpoint_tuple_checkpoints_get_tuple_post
    intent: Get a checkpoint tuple
    question: How do I fetch a checkpoint tuple for a thread?
  - id: put_checkpoint_checkpoints_put_post
    intent: Save a checkpoint
    question: How do I save a new checkpoint on a thread?
  - id: put_writes_checkpoints_put_writes_post
    intent: Save writes to a checkpoint
    question: How do I record writes to a checkpoint?
  - id: list_checkpoints_checkpoints_list_post
    intent: List a thread's checkpoints
    question: What checkpoints exist on a thread?
  - id: delete_thread_checkpoints_delete_thread_post
    intent: Delete a thread's checkpoints
    question: How do I delete all checkpoints for a thread?
  phrasing_ops: 5
  slug: scale-ai-checkpoints-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Chunks API from Scale AI — 1 operation(s) for chunks.
  name: Scale AI Chunks API
  phrasing_intents:
  - id: POST-V4-/v2/chunks/rank
    intent: Re-rank text chunks by relevance
    question: How do I rank a batch of text chunks against a query?
  phrasing_ops: 1
  slug: scale-ai-chunks-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Completions API from Scale AI — 2 operation(s) for completions.
  name: Scale AI Completions API
  phrasing_intents:
  - id: completion_v2_completions_post
    intent: Generate text completions from a prompt
    question: How do I get a model to finish a prompt I give it?
  - id: POST-V4-/v2/completions
    intent: Run LLM inference on a prompt
    question: How do I run a large language model on a prompt?
  phrasing_ops: 2
  slug: scale-ai-completions-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Credentials API from Scale AI — 5 operation(s) for credentials.
  name: Scale AI Credentials API
  phrasing_intents:
  - id: POST-V5-/v5/credentials
    intent: Store a new credential
    question: How do I store an API key or token as a credential?
  - id: GET-V5-/v5/credentials
    intent: List credentials
    question: Which API keys and secrets are stored in my account?
  - id: DELETE-V5-/v5/credentials/credential_id
    intent: Delete a credential
    question: How do I permanently delete a credential?
  - id: GET-V5-/v5/credentials/credential_id
    intent: Get a credential by ID
    question: What type and payload does a credential with a given ID hold?
  - id: PATCH-V5-/v5/credentials/credential_id
    intent: Update a credential
    question: Can I change the name or description of an existing credential?
  - id: GET-V5-/v5/credentials/name/credential_name
    intent: Get a credential by name
    question: Can I look up a credential by its name?
  - id: POST-V5-/v5/credentials/credential_id/secret
    intent: Read a credential's plaintext payload
    question: How do I read the actual secret stored in a credential?
  - id: POST-V5-/v5/credentials/name/credential_name/secret
    intent: Get a credential's secret by name
    question: How do I fetch the plaintext payload of a credential from its name?
  phrasing_ops: 8
  slug: scale-ai-credentials-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Project-scoped integration with the Data Sources service
  name: Scale AI Data sources API
  phrasing_intents:
  - id: link_project_data_source_v1_projects__project_id__data_sources_post
    intent: Link an existing data source to a project
    question: How do I connect an existing data source to my project?
  - id: list_project_data_sources_v1_projects__project_id__data_sources_get
    intent: List data sources linked to a project
    question: Which data sources are linked to my project?
  - id: get_project_data_source_v1_projects__project_id__data_sources__data_source_id__get
    intent: Get a linked data source
    question: What are the details of one data source linked to my project?
  - id: unlink_project_data_source_v1_projects__project_id__data_sources__data_source_id__delete
    intent: Unlink a data source from a project
    question: How do I disconnect a data source from my project?
  - id: resync_data_source_deltas_v1_projects__project_id__data_sources__data_source_id__resync_post
    intent: Resync a data source's changes
    question: How do I force a data source to resync its changes?
  phrasing_ops: 5
  slug: scale-ai-data-sources-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Dataset Items API from Scale AI — 3 operation(s) for dataset items.
  name: Scale AI Dataset Items API
  phrasing_intents:
  - id: POST-V5-/v5/dataset-items/batch
    intent: Add items to an existing dataset
    question: How do I append new items to a dataset I already created?
  - id: DELETE-V5-/v5/dataset-items/dataset_item_id
    intent: Soft-delete a dataset item
    question: How do I remove an item from a dataset without deleting it from the database?
  - id: GET-V5-/v5/dataset-items/dataset_item_id
    intent: Get a dataset item
    question: How do I fetch one item from a dataset?
  - id: PATCH-V5-/v5/dataset-items/dataset_item_id
    intent: Update a dataset item
    question: How do I replace the data and files of an existing dataset item?
  - id: GET-V5-/v5/dataset-items
    intent: List dataset items
    question: Which items belong to my account's datasets?
  phrasing_ops: 5
  slug: scale-ai-dataset-items-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Datasets API from Scale AI — 2 operation(s) for datasets.
  name: Scale AI Datasets API
  phrasing_intents:
  - id: DELETE-V5-/v5/datasets/dataset_id
    intent: Archive a dataset
    question: How do I soft-delete a dataset I no longer use?
  - id: GET-V5-/v5/datasets/dataset_id
    intent: Get a dataset
    question: How do I look up one dataset by its id?
  - id: PATCH-V5-/v5/datasets/dataset_id
    intent: Restore or update a dataset
    question: How do I bring back a dataset I archived?
  - id: POST-V5-/v5/datasets
    intent: Create a dataset with items
    question: How do I create a dataset and seed it with items in one call?
  - id: GET-V5-/v5/datasets
    intent: List datasets
    question: Which datasets exist in my account?
  phrasing_ops: 5
  slug: scale-ai-datasets-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Deployment History API from Scale AI — 2 operation(s) for deployment history.
  name: Scale AI Deployment History API
  phrasing_intents:
  - id: get_deployment_by_id_deployment_history__deployment_id__get
    intent: Get one deployment history record
    question: How do I look up a single deployment by its ID?
  - id: list_deployments_deployment_history_get
    intent: List an agent's deployment history
    question: What deployments has an agent had over time?
  phrasing_ops: 2
  slug: scale-ai-deployment-history-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Deployments API from Scale AI — 4 operation(s) for deployments.
  name: Scale AI Deployments API
  phrasing_intents:
  - id: create_deployment_agents__agent_id__deployments_post
    intent: Deploy an agent image
    question: How do I deploy a new Docker image for an agent?
  - id: list_deployments_agents__agent_id__deployments_get
    intent: List an agent's deployments
    question: What deployments exist for my agent?
  - id: get_deployment_agents__agent_id__deployments__deployment_id__get
    intent: Get an agent deployment
    question: What status is a particular deployment in?
  - id: delete_deployment_agents__agent_id__deployments__deployment_id__delete
    intent: Delete a non-production deployment
    question: Can I delete a staging deployment that isn't in production?
  - id: promote_deployment_agents__agent_id__deployments__deployment_id__promote_post
    intent: Promote a deployment to production
    question: How do I promote a staging deployment to production?
  - id: handle_deployment_rpc_agents__agent_id__deployments__deployment_id__rpc_post
    intent: Preview an RPC call on a deployment
    question: Can I test an RPC call against a staging deployment before promoting it?
  phrasing_ops: 6
  slug: scale-ai-deployments-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Docker Image Batch Job Bundles API from Scale AI — 3 operation(s) for docker image batch job bundles.
  name: Scale AI Docker Image Batch Job Bundles API
  phrasing_intents:
  - id: create_docker_image_batch_job_bundle_v1_docker_image_batch_job_bundles_post
    intent: Create a Docker image batch job bundle
    question: How do I bundle a Docker image and command for batch jobs?
  - id: list_docker_image_batch_job_model_bundles_v1_docker_image_batch_job_bundles_get
    intent: List Docker image batch job bundles
    question: Which Docker image batch job bundles have I created?
  - id: get_latest_docker_image_batch_job_bundle_v1_docker_image_batch_job_bundles_latest_get
    intent: Get the latest Docker image batch job bundle
    question: What is the most recent version of a batch job bundle?
  - id: get_docker_image_batch_job_model_bundle_v1_docker_image_batch_job_bundles__docker_image_batch_job_bundle_id__get
    intent: Get a Docker image batch job bundle
    question: How do I see the details of one batch job bundle?
  phrasing_ops: 4
  slug: scale-ai-docker-image-batch-job-bundles-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Docker Image Batch Jobs API from Scale AI — 2 operation(s) for docker image batch jobs.
  name: Scale AI Docker Image Batch Jobs API
  phrasing_intents:
  - id: create_docker_image_batch_job_v1_docker_image_batch_jobs_post
    intent: Run a batch of Docker image jobs
    question: How do I run a batch of Docker image jobs?
  - id: list_docker_image_batch_jobs_v1_docker_image_batch_jobs_get
    intent: List Docker image batch jobs
    question: Which Docker image batch jobs were spawned by a trigger?
  - id: get_docker_image_batch_job_v1_docker_image_batch_jobs__batch_job_id__get
    intent: Get a Docker image batch job
    question: What is the status of one Docker image batch job?
  - id: update_docker_image_batch_job_v1_docker_image_batch_jobs__batch_job_id__put
    intent: Cancel a Docker image batch job
    question: How do I cancel a Docker image batch job?
  phrasing_ops: 4
  slug: scale-ai-docker-image-batch-jobs-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Charts API from Scale AI — 2 operation(s) for evaluation charts.
  name: Scale AI Evaluation Charts API
  phrasing_intents:
  - id: POST-V5-/v5/evaluation-charts
    intent: Create an evaluation chart (deprecated)
    question: Can I still create an evaluation chart for an evaluation group?
  - id: GET-V5-/v5/evaluation-charts
    intent: List evaluation charts (deprecated)
    question: Can I still list evaluation charts by evaluation ID?
  - id: DELETE-V5-/v5/evaluation-charts/chart_id
    intent: Delete an evaluation chart (deprecated)
    question: Can I still delete an evaluation chart?
  - id: GET-V5-/v5/evaluation-charts/chart_id
    intent: Get an evaluation chart (deprecated)
    question: Can I still fetch one evaluation chart by ID?
  - id: PATCH-V5-/v5/evaluation-charts/chart_id
    intent: Rename an evaluation chart (deprecated)
    question: Can I still rename an evaluation chart without touching its columns?
  - id: PUT-V5-/v5/evaluation-charts/chart_id
    intent: Replace an evaluation chart (deprecated)
    question: Can I still replace an evaluation chart's columns?
  phrasing_ops: 6
  slug: scale-ai-evaluation-charts-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Configs API from Scale AI — 2 operation(s) for evaluation configs.
  name: Scale AI Evaluation Configs API
  phrasing_intents:
  - id: POST-V4-/evaluation-configs
    intent: Create an evaluation config
    question: How do I create a new evaluation config?
  - id: GET-V4-/evaluation-configs
    intent: List evaluation configs
    question: Which evaluation configs do I have access to?
  - id: DELETE-V4-/evaluation-configs/{evaluation_config_id}
    intent: Delete an evaluation config
    question: How do I delete an evaluation config?
  - id: GET-V4-/evaluation-configs/{evaluation_config_id}
    intent: Get an evaluation config
    question: How do I look up one evaluation config by ID?
  phrasing_ops: 4
  slug: scale-ai-evaluation-configs-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Dashboards API from Scale AI — 4 operation(s) for evaluation dashboards.
  name: Scale AI Evaluation Dashboards API
  phrasing_intents:
  - id: POST-V5-/v5/evaluation-dashboards/dashboard_id/widgets
    intent: Add a widget to an evaluation dashboard
    question: How do I add a new chart widget to an evaluation dashboard?
  - id: POST-V5-/v5/evaluation-dashboards
    intent: Create an evaluation dashboard
    question: How do I create a dashboard for one evaluation?
  - id: GET-V5-/v5/evaluation-dashboards
    intent: List evaluation dashboards
    question: Which evaluation dashboards exist in my account?
  - id: DELETE-V5-/v5/evaluation-dashboards/dashboard_id
    intent: Archive an evaluation dashboard
    question: How do I archive a dashboard without deleting it?
  - id: GET-V5-/v5/evaluation-dashboards/dashboard_id
    intent: Get an evaluation dashboard
    question: What widgets and results does a dashboard have?
  - id: PATCH-V5-/v5/evaluation-dashboards/dashboard_id
    intent: Rename or reorder dashboard widgets
    question: Can I rename a dashboard or change its widget order?
  - id: DELETE-V5-/v5/evaluation-dashboards/dashboard_id/widgets/widget_id
    intent: Remove a widget from a dashboard
    question: How do I take a widget off a dashboard without deleting it?
  - id: PATCH-V5-/v5/evaluation-dashboards/dashboard_id/widgets/widget_id
    intent: Update a widget on a dashboard
    question: Can I change the query or title of a widget on a dashboard?
  phrasing_ops: 8
  slug: scale-ai-evaluation-dashboards-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Datasets API from Scale AI — 19 operation(s) for evaluation datasets.
  name: Scale AI Evaluation Datasets API
  phrasing_intents:
  - id: POST-V4-/approve-batch
    intent: Approve a batch of auto-generated test cases
    question: How do I approve a whole batch of auto-generated test cases at once?
  - id: POST-V4-/autogenerated-draft-test-cases/{autogenerated_draft_test_case_id}/approve
    intent: Approve one auto-generated draft test case
    question: How do I approve a single generated test case that failed?
  - id: POST-V4-/evaluation-datasets/{evaluation_dataset_id}/test-cases/batch
    intent: Create many test cases in one call
    question: Can I create a batch of test cases without one network call per test case?
  - id: POST-V4-/generation-jobs/{generation_job_id}/cancel
    intent: Cancel an evaluation dataset generation job
    question: How do I stop a generation job that is still running?
  - id: POST-V4-/evaluation-datasets/{evaluation_dataset_id}/autogenerated-draft-test-cases
    intent: Create an auto-generated draft test case
    question: How do I create a draft test case that will be auto-generated?
  - id: GET-V4-/autogenerated-draft-test-cases
    intent: List auto-generated draft test cases
    question: Which auto-generated test cases are still drafts in my dataset?
  - id: POST-V4-/generation-jobs
    intent: Create an evaluation dataset generation job
    question: How do I generate test cases for an evaluation dataset?
  - id: GET-V4-/generation-jobs
    intent: List evaluation dataset generation jobs
    question: What generation jobs are running or completed for my evaluation dataset?
  phrasing_ops: 31
  slug: scale-ai-evaluation-datasets-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Groups API from Scale AI — 3 operation(s) for evaluation groups.
  name: Scale AI Evaluation Groups API
  phrasing_intents:
  - id: DELETE-V5-/v5/evaluation-groups/group_id
    intent: Archive an evaluation group
    question: How do I archive an evaluation group so it stops showing up in lists?
  - id: GET-V5-/v5/evaluation-groups/group_id
    intent: Get an evaluation group
    question: How do I look up one evaluation group by its ID?
  - id: PATCH-V5-/v5/evaluation-groups/group_id
    intent: Partially update an evaluation group
    question: How do I change just the description of an evaluation group without touching its membership?
  - id: PUT-V5-/v5/evaluation-groups/group_id
    intent: Replace an evaluation group's attributes and membership
    question: How do I overwrite every attribute of an evaluation group and its membership in one request?
  - id: POST-V5-/v5/evaluation-groups
    intent: Create an evaluation group from existing evaluations
    question: How do I bundle several existing evaluations into one evaluation group?
  - id: GET-V5-/v5/evaluation-groups
    intent: List evaluation groups
    question: Which evaluation groups does my account have?
  - id: GET-V5-/v5/evaluation-groups/group_id/schema
    intent: Get each member evaluation's column schema
    question: What column schema does each evaluation in a group have?
  phrasing_ops: 7
  slug: scale-ai-evaluation-groups-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluation Items API from Scale AI — 3 operation(s) for evaluation items.
  name: Scale AI Evaluation Items API
  phrasing_intents:
  - id: POST-V5-/v5/evaluation-items/export
    intent: Export evaluation items to a file
    question: How do I download all items from one evaluation as CSV or JSON?
  - id: GET-V5-/v5/evaluation-items/evaluation_item_id
    intent: Get one evaluation item
    question: How do I see the input and task results for a single evaluation item?
  - id: GET-V5-/v5/evaluation-items
    intent: List evaluation items
    question: Which evaluation items have task errors?
  phrasing_ops: 3
  slug: scale-ai-evaluation-items-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Evaluations API from Scale AI — 25 operation(s) for evaluations.
  name: Scale AI Evaluations API
  phrasing_intents:
  - id: PATCH-V4-/tasks/batch-assign
    intent: Batch assign evaluation tasks to a user
    question: How do I assign several evaluation tasks to one reviewer at once?
  - id: POST-V4-/evaluations/{evaluation_id}/test-case-results/batch
    intent: Create many test case results in one call
    question: Can I submit a whole batch of test case results in a single request?
  - id: POST-V4-/claim-task
    intent: Claim an evaluation task
    question: How do I claim a single evaluation task for myself?
  - id: POST-V4-/evaluations
    intent: Create an evaluation
    question: How do I create a new evaluation?
  - id: GET-V4-/evaluations
    intent: List evaluation tasks across accounts
    question: Which evaluation tasks do I have access to across all my accounts?
  - id: POST-V4-/evaluations/{evaluation_id}/test-case-results
    intent: Submit a test case result
    question: How do I submit a single labeled test case result?
  - id: GET-V4-/evaluations/{evaluation_id}/test-case-results
    intent: List test case results for an evaluation
    question: What labels have been submitted for an evaluation?
  - id: DELETE-V4-/evaluations/{evaluation_id}
    intent: Delete an evaluation
    question: How do I delete an evaluation I no longer need?
  phrasing_ops: 33
  slug: scale-ai-evaluations-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Events API from Scale AI — 2 operation(s) for events.
  name: Scale AI Events API
  phrasing_intents:
  - id: get_event_events__event_id__get
    intent: Get an event
    question: How do I fetch one event by its ID?
  - id: list_events_events_get
    intent: List events for an agent's task
    question: What events has an agent produced for a task?
  phrasing_ops: 2
  slug: scale-ai-events-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Operations related to starting extract jobs and accessing their results
  name: Scale AI Extract API
  phrasing_intents:
  - id: create_extract_job_v1_projects__project_id__extract_post
    intent: Create a single-pass extract job
    question: How do I run LLM extraction on a parse result in my project?
  - id: get_extraction_v1_projects__project_id__extract__extraction_id__result_get
    intent: Get one extraction result
    question: What did a specific extraction job return?
  - id: list_extractions_v1_projects__project_id__extract_results_get
    intent: List successful extractions in a project
    question: Which extractions in my project succeeded?
  phrasing_ops: 3
  slug: scale-ai-extract-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: Operations related to file upload and access
  name: Scale AI Files API
  phrasing_intents:
  - id: list_files_v1_projects__project_id__files_get
    intent: List files in a project
    question: Which files are stored in one of my projects?
  - id: upload_file_v1_projects__project_id__files_post
    intent: Upload a file to a project
    question: How do I upload a document into a project?
  - id: get_by_id_v1_projects__project_id__files__file_id__get
    intent: Get a file in a project
    question: How do I look up one file by id in a project?
  - id: delete_file_v1_projects__project_id__files__file_id__delete
    intent: Delete a file from a project
    question: How do I delete a file from a project?
  - id: get_file_download_url_v1_projects__project_id__files__file_id__download_url_get
    intent: Get a download link for a project file
    question: How do I get a time-limited link to download a file in a project?
  - id: stream_file_content_v1_projects__project_id__files__file_id__stream_get
    intent: Stream a project file's raw bytes
    question: How do I stream the raw bytes of a file in a project?
  - id: list_files_v1_files_get
    intent: List files via the v1 API
    question: Can I list my files using the older v1 endpoint?
  - id: upload_file_v1_files_post
    intent: Upload a file to my account
    question: How do I upload a file to my account?
  phrasing_ops: 18
  slug: scale-ai-files-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Fine Tuning Jobs V3 (Beta) API from Scale AI — 3 operation(s) for fine tuning jobs v3 (beta).
  name: Scale AI Fine Tuning Jobs V3 (Beta) API
  phrasing_intents:
  - id: POST-V4-/fine-tuning-jobs
    intent: Start a fine tuning job
    question: How do I fine tune a model on my training data?
  - id: GET-V4-/fine-tuning-jobs
    intent: List fine tuning jobs
    question: Which fine tuning jobs have I run?
  - id: DELETE-V4-/fine-tuning-jobs/{fine_tuning_job_id}
    intent: Delete a fine tuning job
    question: Can I cancel a fine tuning job I started?
  - id: GET-V4-/fine-tuning-jobs/{fine_tuning_job_id}
    intent: Get a fine tuning job
    question: What's the status of a fine tuning job I started?
  - id: GET-V4-/fine-tuning-jobs/{fine_tuning_job_id}/events
    intent: List events of a fine tuning job
    question: What happened during a fine tuning job?
  phrasing_ops: 5
  slug: scale-ai-fine-tuning-jobs-v3-beta-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Healthz API from Scale AI — 1 operation(s) for healthz.
  name: Scale AI Healthz API
  phrasing_intents:
  - id: healthcheck_healthz_get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: scale-ai-healthz-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: The Indexes API from Scale AI — 5 operation(s) for indexes.
  name: Scale AI Indexes API
  phrasing_intents:
  - id: create_index_v1_projects__project_id__indexes_post
    intent: Create an empty AI document index
    question: How do I create an empty AI document index?
  - id: list_indexes_v1_projects__project_id__indexes_get
    intent: List an AI document index
    question: Which AI document indexes exist in my project?
  - id: get_index_v1_projects__project_id__indexes__index_id__get
    intent: Get an AI document index
    question: What are the nodes of a document index?
  - id: delete_index_v1_projects__project_id__indexes__index_id__delete
    intent: Delete an AI document index
    question: How do I delete a document index and its files?
  - id: batch_upsert_files_to_index_v1_projects__project_id__indexes__index_id__files_post
    intent: Add or update files in an index
    question: How do I add new files to an existing document index?
  - id: batch_delete_files_from_index_v1_projects__project_id__indexes__index_id__files_delete
    intent: Delete files from an index
    question: How do I remove files from a document index?
  - id: search_index_v1_projects__project_id__indexes__index_id__search_post
    intent: Search a document index
    question: Which documents in an index match a query?
  - id: navigate_index_v1_projects__project_id__indexes__index_id__navigate_post
    intent: Navigate a document index hierarchy
    question: How do I browse the folder hierarchy of a document index?
  phrasing_ops: 8
  slug: scale-ai-indexes-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Inference API from Scale AI — 5 operation(s) for inference.
  name: Scale AI Inference API
  phrasing_intents:
  - id: POST-V5-/v5/completions
    intent: Generate a legacy text completion from a prompt
    question: How do I get a simple text completion from a raw prompt without a chat messages array?
  - id: POST-V5-/v5/chat/completions
    intent: Generate a chat completion from a messages array
    question: How do I send a chat conversation as a messages array and get a chat completion back?
  - id: GET-V5-/v5/chat/completions/models
    intent: List chat completion models
    question: Which models can I use for chat completions?
  - id: POST-V5-/v5/inference
    intent: Run inference with a free-form payload
    question: How do I send a vendor-native request to a model that doesn't fit the OpenAI chat or responses schema?
  - id: POST-V5-/v5/responses
    intent: Run the OpenAI Responses API contract
    question: How do I use the OpenAI Responses API to chain responses with a previous response ID?
  phrasing_ops: 5
  slug: scale-ai-inference-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Integrations API from Scale AI — 1 operation(s) for integrations.
  name: Scale AI Integrations API
  phrasing_intents:
  - id: slack_link_page_integrations_slack_link_get
    intent: Confirm a Slack identity link
    question: How do I confirm a Slack identity link before completing it?
  - id: slack_link_confirm_integrations_slack_link_post
    intent: Complete a Slack identity link
    question: How do I finish linking my Slack identity to SGP?
  phrasing_ops: 2
  slug: scale-ai-integrations-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Interactions API from Scale AI — 2 operation(s) for interactions.
  name: Scale AI Interactions API
  phrasing_intents:
  - id: POST-V4-/
    intent: Record an application interaction
    question: How do I log a user's interaction with an application variant?
  - id: GET-V4-/{application_interaction_id}/feedback
    intent: Get feedback on an interaction
    question: What feedback was given on a specific interaction?
  phrasing_ops: 2
  slug: scale-ai-interactions-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Operations related to monitoring jobs and their status
  name: Scale AI Jobs API
  phrasing_intents:
  - id: get_job_v1_projects__project_id__jobs__job_id__get
    intent: Get a document understanding job
    question: How do I check the status of one document understanding job?
  - id: list_jobs_v1_projects__project_id__jobs_get
    intent: List document understanding jobs
    question: Which document understanding jobs have I run in a project?
  - id: cancel_job_v1_projects__project_id__jobs__job_id__cancel_post
    intent: Cancel a document understanding job
    question: How do I stop a document understanding job that's still running?
  - id: stream_job_updates_v1_projects__project_id__jobs__job_id__updates_get
    intent: Stream trace updates for a job
    question: Can I watch the trace spans of a document understanding job in real time?
  phrasing_ops: 4
  slug: scale-ai-jobs-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Knowledge Base Data Sources API from Scale AI — 2 operation(s) for knowledge base data sources.
  name: Scale AI Knowledge Base Data Sources API
  phrasing_intents:
  - id: POST-V4-/knowledge-base-data-sources
    intent: Create a knowledge base data source
    question: How do I add a new data source to my knowledge base?
  - id: GET-V4-/knowledge-base-data-sources
    intent: List knowledge base data sources
    question: Which knowledge base data sources do I have access to?
  - id: DELETE-V4-/knowledge-base-data-sources/{knowledge_base_data_source_id}
    intent: Delete a knowledge base data source
    question: How do I remove a knowledge base data source?
  - id: GET-V4-/knowledge-base-data-sources/{knowledge_base_data_source_id}
    intent: Get a knowledge base data source
    question: What are the details of one knowledge base data source?
  - id: PATCH-V4-/knowledge-base-data-sources/{knowledge_base_data_source_id}
    intent: Update a knowledge base data source
    question: Can I rename or re-authenticate an existing knowledge base data source?
  phrasing_ops: 5
  slug: scale-ai-knowledge-base-data-sources-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Knowledge Bases API from Scale AI — 19 operation(s) for knowledge bases.
  name: Scale AI Knowledge Bases API
  phrasing_intents:
  - id: POST-V4-/knowledge-bases/{knowledge_base_id}/artifacts/batch-delete
    intent: Delete many locally stored artifacts at once
    question: Can I remove several local files from a knowledge base in one call?
  - id: POST-V4-/v2/knowledge-bases/{knowledge_base_id}/uploads/{upload_id}/cancel
    intent: Cancel an in-progress upload
    question: Can I stop a file upload that is still running?
  - id: POST-V4-/knowledge-bases/{knowledge_base_id}/artifacts/{artifact_id}/chunks
    intent: Add a chunk to a local-chunks artifact
    question: How do I add a new text chunk to an artifact that was uploaded as local chunks?
  - id: GET-V4-/knowledge-bases/{knowledge_base_id}/artifacts/{artifact_id}/chunks
    intent: List the chunks of an artifact
    question: What text chunks make up a particular document in my knowledge base?
  - id: POST-V4-/v2/knowledge-bases
    intent: Create a knowledge base
    question: How do I create a new knowledge base for my EGP models?
  - id: GET-V4-/knowledge-bases
    intent: List knowledge bases
    question: Which knowledge bases do I have access to?
  - id: POST-V4-/knowledge-bases/{knowledge_base_id}/upload-schedules
    intent: Schedule a recurring upload
    question: How do I schedule a data source to upload into my knowledge base on a recurring basis?
  - id: GET-V4-/knowledge-bases/{knowledge_base_id}/upload-schedules
    intent: List upload schedules for a knowledge base
    question: What scheduled uploads are set up for a knowledge base?
  phrasing_ops: 31
  slug: scale-ai-knowledge-bases-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Linear API from Scale AI — 1 operation(s) for linear.
  name: Scale AI Linear API
  phrasing_intents:
  - id: linear_events_linear_events_post
    intent: Receive Linear webhook events
    question: How does the @agentex app receive Linear webhook events?
  phrasing_ops: 1
  slug: scale-ai-linear-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Llm API from Scale AI — 10 operation(s) for llm.
  name: Scale AI Llm API
  phrasing_intents:
  - id: create_model_endpoint_v1_llm_model_endpoints_post
    intent: Create an LLM model endpoint
    question: How do I create a new model endpoint for my LLM?
  - id: list_model_endpoints_v1_llm_model_endpoints_get
    intent: List LLM model endpoints
    question: Which LLM model endpoints do I own?
  - id: get_model_endpoint_v1_llm_model_endpoints__model_endpoint_name__get
    intent: Describe an LLM model endpoint
    question: What model and settings does a given model endpoint use?
  - id: update_model_endpoint_v1_llm_model_endpoints__model_endpoint_name__put
    intent: Update an LLM model endpoint
    question: Can I change the settings of an existing model endpoint?
  - id: delete_llm_model_endpoint_v1_llm_model_endpoints__model_endpoint_name__delete
    intent: Delete an LLM model endpoint
    question: How do I delete a model endpoint I no longer use?
  - id: create_completion_sync_task_v1_llm_completions_sync_post
    intent: Run a sync completion on an LLM
    question: How do I get a full LLM completion back immediately?
  - id: create_completion_stream_task_v1_llm_completions_stream_post
    intent: Stream an LLM completion
    question: Can I stream an LLM completion token by token?
  - id: list_fine_tunes_v1_llm_fine_tunes_get
    intent: List my fine-tuned models
    question: Which fine-tuned models have I trained?
  phrasing_ops: 14
  slug: scale-ai-llm-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Messages API from Scale AI — 4 operation(s) for messages.
  name: Scale AI Messages API
  phrasing_intents:
  - id: batch_update_messages_messages_batch_put
    intent: Update several messages at once
    question: How do I edit multiple messages in a task in one request?
  - id: batch_create_messages_messages_batch_post
    intent: Create several messages at once
    question: How do I add a batch of new messages to a task?
  - id: create_message_messages_post
    intent: Add a message to a task
    question: How do I send a new message into a task?
  - id: list_messages_messages_get
    intent: List messages for a task
    question: What messages have been sent in a task so far?
  - id: update_message_messages__message_id__put
    intent: Edit a message
    question: How do I correct a message I already sent?
  - id: get_message_messages__message_id__get
    intent: Get a message
    question: What did a specific message in a task say?
  - id: list_messages_paginated_messages_paginated_get
    intent: List messages with cursor pagination
    question: How do I load older messages for a task in an infinite scroll?
  phrasing_ops: 7
  slug: scale-ai-messages-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Model Bundles API from Scale AI — 8 operation(s) for model bundles.
  name: Scale AI Model Bundles API
  phrasing_intents:
  - id: create_model_bundle_v1_model_bundles_post
    intent: Create a v1 model bundle
    question: How do I package a model into a bundle with the v1 API?
  - id: list_model_bundles_v1_model_bundles_get
    intent: List v1 model bundles
    question: Which model bundles do I own in the v1 API?
  - id: clone_model_bundle_with_changes_v1_model_bundles_clone_with_changes_post
    intent: Clone a v1 model bundle with changes
    question: Can I copy an existing model bundle and change its app config?
  - id: get_latest_model_bundle_v1_model_bundles_latest_get
    intent: Get the latest v1 model bundle
    question: What is the newest version of a model bundle I own?
  - id: get_model_bundle_v1_model_bundles__model_bundle_id__get
    intent: Get a v1 model bundle
    question: How do I look up one v1 model bundle by ID?
  - id: create_model_bundle_v2_model_bundles_post
    intent: Create a v2 model bundle
    question: How do I package a model into a bundle with the v2 API?
  - id: list_model_bundles_v2_model_bundles_get
    intent: List v2 model bundles
    question: Which model bundles do I own in the v2 API?
  - id: clone_model_bundle_with_changes_v2_model_bundles_clone_with_changes_post
    intent: Clone a v2 model bundle with changes
    question: How do I make a customized copy of an existing model bundle using the v2 API?
  phrasing_ops: 10
  slug: scale-ai-model-bundles-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Model Endpoints Api API from Scale AI — 1 operation(s) for model endpoints api.
  name: Scale AI Model Endpoints API
  phrasing_intents:
  - id: get_model_endpoints_api_v1_model_endpoints_api_get
    intent: List my model endpoints
    question: Which model endpoints do I own?
  phrasing_ops: 1
  slug: scale-ai-model-endpoints-api-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Model Endpoints API from Scale AI — 3 operation(s) for model endpoints.
  name: Scale AI Model Endpoints API
  phrasing_intents:
  - id: create_model_endpoint_v1_model_endpoints_post
    intent: Deploy a model endpoint
    question: How do I deploy a model bundle as an endpoint?
  - id: list_model_endpoints_v1_model_endpoints_get
    intent: List my model endpoints
    question: Which model endpoints have I deployed?
  - id: get_model_endpoint_v1_model_endpoints__model_endpoint_id__get
    intent: Describe a model endpoint
    question: What are the settings of one of my endpoints?
  - id: update_model_endpoint_v1_model_endpoints__model_endpoint_id__put
    intent: Update a model endpoint
    question: How do I change the number of workers on an existing endpoint?
  - id: delete_model_endpoint_v1_model_endpoints__model_endpoint_id__delete
    intent: Delete a model endpoint
    question: How do I delete a model endpoint I no longer need?
  - id: restart_model_endpoint_v1_model_endpoints__model_endpoint_id__restart_post
    intent: Restart a model endpoint
    question: How do I restart an endpoint without redeploying it?
  phrasing_ops: 6
  slug: scale-ai-model-endpoints-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Model Endpoints Schema.json API from Scale AI — 1 operation(s) for model endpoints schema.json.
  name: Scale AI Model Endpoints Schema.json API
  phrasing_intents:
  - id: get_model_endpoints_schema_v1_model_endpoints_schema_json_get
    intent: Get the model endpoints schema
    question: What does the model endpoints schema look like?
  phrasing_ops: 1
  slug: scale-ai-model-endpoints-schema-json-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Model server API from Scale AI — 10 operation(s) for model server.
  name: Scale AI Model server API
  phrasing_intents:
  - id: POST-V4-/v4/serving
    intent: Create a model server
    question: How do I spin up a new model server for my deployment?
  - id: PUT-V4-/v4/serving/{model_server_id}/backend
    intent: Swap a model server's backend
    question: How do I point an existing model server at a different model deployment?
  - id: POST-V4-/v4/serving/a/{alias}/executeAsync
    intent: Run async inference on a model server by alias
    question: Can I send a long-running inference request to a model server and get the result later?
  - id: POST-V4-/v4/serving/{model_server_id}/executeAsync
    intent: Run async inference on a fixed model server
    question: Can I send a prompt to a fixed inference server and get the response later?
  - id: POST-V4-/v4/serving/a/{alias}/execute
    intent: Run a synchronous inference on a model server by alias
    question: Can I send a synchronous inference request to a server I reach by alias?
  - id: POST-V4-/v4/serving/{model_server_id}/execute
    intent: Run a synchronous inference on a model server
    question: How do I send a synchronous inference request to a specific model server?
  - id: GET-V4-/v4/serving/{model_server_id}/deployment
    intent: Get a model server's current deployment
    question: Which model deployment is a given server currently serving?
  - id: GET-V4-/v4/serving/a/{alias}/pollAsync/{async_task_id}
    intent: Poll an async inference by server alias
    question: How do I check the result of an async inference I sent to a server by alias?
  phrasing_ops: 10
  slug: scale-ai-model-server-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Model Templates V3 (Beta) API from Scale AI — 2 operation(s) for model templates v3 (beta).
  name: Scale AI Model Templates V3 (Beta) API
  phrasing_intents:
  - id: POST-V4-/model-templates
    intent: Create a model template
    question: How do I create a template for a custom model endpoint?
  - id: GET-V4-/model-templates
    intent: List model templates
    question: Which model templates can I use to launch models?
  - id: DELETE-V4-/model-templates/{model_template_id}
    intent: Delete a model template
    question: How do I delete a model template?
  - id: GET-V4-/model-templates/{model_template_id}
    intent: Get a model template
    question: What endpoint type and vendor config does a model template use?
  phrasing_ops: 4
  slug: scale-ai-model-templates-v3-beta-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: Model API.
  name: Scale AI Models API
  phrasing_intents:
  - id: POST-V4-/v3/model-groups/{model_group_id}/models/{model_instance_id}
    intent: Add a model instance to a model group
    question: How do I group several model instances together?
  - id: POST-V4-/model-groups
    intent: Create a model group
    question: How do I group models that share the same base model?
  - id: GET-V4-/model-groups
    intent: List model groups
    question: Which model groups do I have access to?
  - id: POST-V4-/models
    intent: Host a model from a template
    question: How do I host a model from a model template?
  - id: GET-V4-/models
    intent: List models
    question: What models have I created?
  - id: DELETE-V4-/models/{model_instance_id}/deployments/{deployment_id}
    intent: Delete a model deployment
    question: How do I delete a model deployment?
  - id: GET-V4-/models/{model_instance_id}/deployments/{deployment_id}
    intent: Get a model deployment
    question: What are the details of one model deployment?
  - id: PATCH-V4-/models/{model_instance_id}/deployments/{deployment_id}
    intent: Update a model deployment
    question: How do I rename a model deployment?
  phrasing_ops: 32
  slug: scale-ai-models-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The MonitoringDashboard API from Scale AI — 3 operation(s) for monitoringdashboard.
  name: Scale AI Monitoring Dashboard API
  phrasing_intents:
  - id: GET-V4-/dashboards/{dashboard_id}
    intent: Get a monitoring dashboard
    question: How do I fetch the schema of a monitoring dashboard?
  - id: GET-V4-/metrics/scalar/{metric_id}
    intent: Get a scalar monitoring metric
    question: How do I read a single scalar metric value?
  - id: GET-V4-/metrics/timeseries/{metric_id}
    intent: Get a time-series monitoring metric
    question: How do I pull a time-series metric over time?
  phrasing_ops: 3
  slug: scale-ai-monitoringdashboard-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Organizations API from Scale AI — 1 operation(s) for organizations.
  name: Scale AI Organizations API
  phrasing_intents:
  - id: GET-V4-/organizations/by-domain/{domain}
    intent: Look up an organization by its domain
    question: Which organization is registered to a given domain name?
  phrasing_ops: 1
  slug: scale-ai-organizations-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The package deployments API from Scale AI — 4 operation(s) for package deployments.
  name: Scale AI package deployments API
  phrasing_intents:
  - id: POST-V4-/deployment-packages/{account_id}/copy-to-control-plane-hook
    intent: Copy a deployment package to the control plane
    question: How do I copy a deployment package to the control plane for a workspace?
  - id: POST-V4-/deployment-packages/{account_id}/install_async
    intent: Install a deployment package asynchronously
    question: Can I install a deployment package and get a result later?
  - id: POST-V4-/deployment-packages/{account_id}/install
    intent: Install a deployment package synchronously
    question: Can I install a deployment package and wait for it to finish?
  - id: POST-V4-/deployment-packages/{account_id}/verify-install-prerequisites-met
    intent: Check prerequisites for a package version install
    question: Do the prerequisites for installing a specific package version pass?
  phrasing_ops: 4
  slug: scale-ai-package-deployments-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Operations related to starting parse jobs and accessing their results
  name: Scale AI Parse API
  phrasing_intents:
  - id: create_parse_job_v1_projects__project_id__parse_post
    intent: Parse one document asynchronously
    question: How do I parse a single uploaded document with Reducto?
  - id: create_batch_parse_job_v1_projects__project_id__parse_batch_post
    intent: Parse many documents at once
    question: Can I parse every uploaded file in a project in one batch?
  - id: list_parse_results_v1_projects__project_id__parse_results_get
    intent: List parsed document results
    question: Which documents in my project have been parsed?
  - id: get_parse_result_v1_projects__project_id__parse__parse_result_id__result_get
    intent: Get one parsed document result
    question: What did parsing return for a specific file?
  - id: upload_parse_result_v1_projects__project_id__parse_upload_result_post
    intent: Ingest a parsed result from another tool
    question: How do I import parse results from an external tool?
  - id: create_chunk_job_v1_projects__project_id__parse__parse_result_id__rechunk_post
    intent: Rechunk an existing parse result
    question: Can I split an existing parsed result into different chunks?
  phrasing_ops: 6
  slug: scale-ai-parse-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Question Sets API from Scale AI — 2 operation(s) for question sets.
  name: Scale AI Question Sets API
  phrasing_intents:
  - id: POST-V4-/question-sets
    intent: Create a question set
    question: How do I create a question set from a list of questions?
  - id: GET-V4-/question-sets
    intent: List question sets
    question: Which question sets do I have access to?
  - id: DELETE-V4-/question-sets/{question_set_id}
    intent: Delete a question set
    question: How do I delete a question set I no longer need?
  - id: GET-V4-/v2/question-sets/{question_set_id}
    intent: Get a question set
    question: What questions are in a particular question set?
  - id: PATCH-V4-/question-sets/{question_set_id}
    intent: Update a question set
    question: Can I change the questions in an existing question set?
  phrasing_ops: 5
  slug: scale-ai-question-sets-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Questions API from Scale AI — 5 operation(s) for questions.
  name: Scale AI Questions API
  phrasing_intents:
  - id: POST-V4-/questions
    intent: Create a question (v4)
    question: How do I create a new question with a prompt and choices in v4?
  - id: GET-V4-/questions
    intent: List questions across accounts
    question: How do I list every question I have access to across all my accounts?
  - id: GET-V4-/questions/{question_id}
    intent: Get a question (v4)
    question: How do I fetch one question's details by ID in v4?
  - id: DELETE-V5-/v5/questions/question_id
    intent: Archive a question
    question: How do I archive a question so it's excluded from listings?
  - id: GET-V5-/v5/questions/question_id
    intent: Get a question by ID
    question: How do I fetch a single question by its ID in v5?
  - id: PATCH-V5-/v5/questions/question_id
    intent: Rename a question
    question: How do I rename a question's display name?
  - id: POST-V5-/v5/questions
    intent: Create a question
    question: How do I create a new question in my account?
  - id: GET-V5-/v5/questions
    intent: List account questions
    question: What questions have I defined in my account?
  phrasing_ops: 9
  slug: scale-ai-questions-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Readyz API from Scale AI — 1 operation(s) for readyz.
  name: Scale AI Readyz API
  phrasing_intents:
  - id: healthcheck_readyz_get
    intent: Check that the app is healthy
    question: Is the app up and responding?
  phrasing_ops: 1
  slug: scale-ai-readyz-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Dex Research agent kickoff and results.
  name: Scale AI Research API
  phrasing_intents:
  - id: create_research_job_v1_projects__project_id__research_post
    intent: Start a research job over a project's documents
    question: How do I ask an agent to research a question over my project's documents?
  - id: list_research_results_v1_projects__project_id__research_results_get
    intent: List research jobs in a project
    question: Which research jobs have run in my project?
  phrasing_ops: 2
  slug: scale-ai-research-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Rubrics API from Scale AI — 5 operation(s) for rubrics.
  name: Scale AI Rubrics API
  phrasing_intents:
  - id: POST-V5-/v5/rubrics/rubric_id/criteria
    intent: Add a criterion to a rubric
    question: How do I add a new criterion to an existing rubric?
  - id: DELETE-V5-/v5/rubrics/rubric_id
    intent: Archive a rubric
    question: How do I archive a rubric without deleting its criteria?
  - id: GET-V5-/v5/rubrics/rubric_id
    intent: Get a rubric with its criteria
    question: What does a rubric contain, including all of its current criteria?
  - id: PATCH-V5-/v5/rubrics/rubric_id
    intent: Update or restore a rubric
    question: How do I restore a rubric I archived?
  - id: POST-V5-/v5/rubrics
    intent: Create a rubric
    question: How do I create a new rubric for my account?
  - id: GET-V5-/v5/rubrics
    intent: List rubrics
    question: Which rubrics exist in my account?
  - id: GET-V5-/v5/rubrics/rubric_id/criteria/rubric_criteria_id/versions
    intent: List a criterion's version history
    question: What changes have been made to a criterion over time?
  - id: PATCH-V5-/v5/rubrics/rubric_id/criteria/rubric_criteria_id
    intent: Update a criterion
    question: How do I change the wording or weight of an existing criterion?
  phrasing_ops: 8
  slug: scale-ai-rubrics-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Schedules API from Scale AI — 11 operation(s) for schedules.
  name: Scale AI Schedules API
  phrasing_intents:
  - id: create_run_schedule_agents__agent_id__schedules_post
    intent: Schedule an agent to run on a cadence
    question: How do I make my agent run automatically every day at a set time?
  - id: list_run_schedules_agents__agent_id__schedules_get
    intent: List an agent's run schedules
    question: Which recurring schedules are set up to start fresh runs of my agent?
  - id: get_run_schedule_by_name_agents__agent_id__schedules_name__name__get
    intent: Look up a schedule by its name
    question: What cron expression and timezone does a schedule with a given name use?
  - id: update_run_schedule_by_name_agents__agent_id__schedules_name__name__patch
    intent: Change a schedule's cadence or input
    question: Can I change the cron expression of a schedule I already created?
  - id: delete_run_schedule_by_name_agents__agent_id__schedules_name__name__delete
    intent: Delete a schedule by its name
    question: How do I remove a schedule from my agent using its name?
  - id: get_run_schedule_agents__agent_id__schedules__schedule_id__get
    intent: Get a schedule by id
    question: What are the details of a schedule when I only have its id?
  - id: update_run_schedule_agents__agent_id__schedules__schedule_id__patch
    intent: Update a run schedule's cadence or window
    question: How do I change when an existing agent schedule runs?
  - id: delete_run_schedule_agents__agent_id__schedules__schedule_id__delete
    intent: Delete a schedule by id
    question: How do I permanently remove a schedule from my agent?
  phrasing_ops: 16
  slug: scale-ai-schedules-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Serving API from Scale AI — 3 operation(s) for serving.
  name: Scale AI Serving API
  phrasing_intents:
  - id: DELETE-V4-/v4/serving/{model_server_id}
    intent: Delete a model server
    question: How do I remove a model server I no longer use?
  - id: GET-V4-/v4/serving/{model_server_id}
    intent: Get a model server by ID
    question: How do I check the status of a specific model server?
  - id: GET-V4-/v4/serving/a/{alias}
    intent: Get a model server by alias
    question: How do I find which model server a named alias points to?
  - id: GET-V4-/v4/serving
    intent: List model servers
    question: Which model servers are available for inference?
  phrasing_ops: 4
  slug: scale-ai-serving-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Sessions API from Scale AI — 2 operation(s) for sessions.
  name: Scale AI Sessions API
  phrasing_intents:
  - id: POST-V4-/sessions
    intent: Create a session
    question: How do I create a session with a title and state?
  - id: GET-V4-/sessions
    intent: List sessions
    question: Which sessions have I created across my accounts?
  - id: DELETE-V4-/sessions/{session_id}
    intent: Delete a session
    question: How do I delete a session?
  - id: GET-V4-/sessions/{session_id}
    intent: Get a session
    question: What are the details of one session?
  - id: PATCH-V4-/sessions/{session_id}
    intent: Update a session
    question: Can I rename an existing EGP session?
  phrasing_ops: 5
  slug: scale-ai-sessions-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The SGP Cloud Secrets API from Scale AI — 2 operation(s) for sgp cloud secrets.
  name: Scale AI SGP Cloud Secrets API
  phrasing_intents:
  - id: POST-V5-/sgp/secrets
    intent: Create an account-level secret
    question: How do I store a cloud provider secret at the account level?
  - id: GET-V5-/sgp/secrets
    intent: List account-level secrets
    question: Which secrets are stored at the account level?
  - id: DELETE-V5-/sgp/secrets/secret_id
    intent: Delete an account-level secret
    question: How do I delete an account-level secret?
  - id: GET-V5-/sgp/secrets/secret_id
    intent: Get an account-level secret's metadata
    question: Can I look up one account-level secret by ID?
  - id: PATCH-V5-/sgp/secrets/secret_id
    intent: Update an account-level secret
    question: Can I rotate the value of an existing account-level secret?
  phrasing_ops: 5
  slug: scale-ai-sgp-cloud-secrets-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The Slack API from Scale AI — 3 operation(s) for slack.
  name: Scale AI Slack API
  phrasing_intents:
  - id: slack_events_slack_events_post
    intent: Send events to the @agent app
    question: How does the @agent app receive events from Slack?
  - id: slack_commands_slack_commands_post
    intent: Send slash commands to the @agent app
    question: How does the @agent app receive slash commands like /agents?
  - id: slack_interactions_slack_interactions_post
    intent: Send interactivity to the @agent app
    question: How does the @agent app receive modals and shortcuts?
  phrasing_ops: 3
  slug: scale-ai-slack-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Span Assessment API from Scale AI — 2 operation(s) for span assessment.
  name: Scale AI Span Assessment API
  phrasing_intents:
  - id: POST-V5-/v5/span-assessments
    intent: Assess a span's output
    question: How do I rate a model's output on a single span?
  - id: GET-V5-/v5/span-assessments
    intent: List span or trace assessments
    question: Which feedback assessments exist on a particular span?
  - id: GET-V5-/v5/span-assessments/span_assessment_id
    intent: Get a span assessment
    question: What type and content does a specific span assessment have?
  - id: DELETE-V5-/v5/span-assessments/span_assessment_id
    intent: Delete a span assessment
    question: How do I permanently remove a span assessment?
  - id: PATCH-V5-/v5/span-assessments/span_assessment_id
    intent: Update a span assessment
    question: Can I edit the comment on a span assessment I already submitted?
  phrasing_ops: 5
  slug: scale-ai-span-assessment-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Spans API from Scale AI — 14 operation(s) for spans.
  name: Scale AI Spans API
  phrasing_intents:
  - id: create_span_spans_post
    intent: Create a span in a trace
    question: How do I record a new span inside an existing trace?
  - id: list_spans_spans_get
    intent: List spans in a trace
    question: How do I list all spans recorded in a trace?
  - id: partial_update_span_spans__span_id__patch
    intent: Mark a trace span as complete with output data
    question: How do I finish a trace span by adding its output data?
  - id: get_span_spans__span_id__get
    intent: Get a span by ID
    question: How do I fetch one span's details from its ID?
  - id: POST-V5-/v5/spans
    intent: Ingest a single span
    question: How do I send one span into the tracing service?
  - id: POST-V5-/v5/spans/batch
    intent: Create many spans in one request
    question: How do I create up to 1000 spans in a single request?
  - id: PUT-V5-/v5/spans/batch
    intent: Upsert many spans in one request
    question: How do I insert or replace up to 1000 spans in a single request?
  - id: POST-V5-/v5/spans/deletions
    intent: Request deletion of trace spans
    question: How do I delete traces for a migrated account?
  phrasing_ops: 19
  slug: scale-ai-spans-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The States API from Scale AI — 2 operation(s) for states.
  name: Scale AI States API
  phrasing_intents:
  - id: create_task_state_states_post
    intent: Record a task state
    question: How do I record the current state of an agent's task?
  - id: filter_states_states_get
    intent: List agent task states
    question: Which states exist for a particular agent's tasks?
  - id: get_state_states__state_id__get
    intent: Get a task state
    question: What state is a particular task in?
  - id: update_task_state_states__state_id__put
    intent: Update a task state
    question: Can I change the state an agent's task is in?
  - id: delete_task_state_states__state_id__delete
    intent: Delete a task state
    question: Can I remove a task state record?
  phrasing_ops: 5
  slug: scale-ai-states-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Streaming Tasks API from Scale AI — 1 operation(s) for streaming tasks.
  name: Scale AI Streaming Tasks API
  phrasing_intents:
  - id: create_streaming_inference_task_v1_streaming_tasks_post
    intent: Run a streaming inference prediction
    question: How do I run a model endpoint's inference with streaming output?
  phrasing_ops: 1
  slug: scale-ai-streaming-tasks-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Studio Projects API from Scale AI — 2 operation(s) for studio projects.
  name: Scale AI Studio Projects API
  phrasing_intents:
  - id: POST-V4-/studio-projects
    intent: Create a Studio Project
    question: How do I create a new Studio Project?
  - id: GET-V4-/studio-projects
    intent: List Studio Projects
    question: Which Studio Projects do I have access to?
  - id: DELETE-V4-/studio-projects/{studio_project_id}
    intent: Delete a Studio Project
    question: How do I delete a Studio Project?
  - id: GET-V4-/studio-projects/{studio_project_id}
    intent: Get a Studio Project
    question: What are the details of one Studio Project?
  - id: PATCH-V4-/studio-projects/{studio_project_id}
    intent: Update a Studio Project
    question: Can I rename or redescribe a Studio Project?
  phrasing_ops: 5
  slug: scale-ai-studio-projects-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Sync Tasks API from Scale AI — 1 operation(s) for sync tasks.
  name: Scale AI Sync Tasks API
  phrasing_intents:
  - id: create_sync_inference_task_v1_sync_tasks_post
    intent: Run a sync inference prediction
    question: How do I run a prediction synchronously on a model endpoint?
  phrasing_ops: 1
  slug: scale-ai-sync-tasks-api
- baseURL: https://agentex.sgp.scale.com
  baseurl_source: declared
  description: The task-retention API from Scale AI — 3 operation(s) for task-retention.
  name: Scale AI Task Retention API
  phrasing_intents:
  - id: export_task_tasks__task_id__export_get
    intent: Export a task's content surfaces
    question: How do I get a snapshot of a task's content surfaces?
  - id: export_task_to_url_tasks__task_id__export_post
    intent: Export a task to a presigned URL
    question: How do I export a large task to a presigned URL?
  - id: clean_task_tasks__task_id__clean_post
    intent: Clean a stale task's content
    question: How do I delete the content-bearing rows of a stale task?
  - id: rehydrate_task_tasks__task_id__rehydrate_post
    intent: Rehydrate a cleaned task from a snapshot
    question: How do I restore a cleaned task from a snapshot?
  phrasing_ops: 4
  slug: scale-ai-task-retention-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Training Datasets V3 (Beta) API from Scale AI — 3 operation(s) for training datasets v3 (beta).
  name: Scale AI Training Datasets V3 (Beta) API
  phrasing_intents:
  - id: POST-V4-/training-datasets
    intent: Create a training dataset
    question: How do I upload a file as a training dataset?
  - id: GET-V4-/training-datasets
    intent: List training datasets
    question: Which training datasets do I have access to?
  - id: DELETE-V4-/training-datasets/{training_dataset_id}
    intent: Delete a training dataset
    question: How do I delete a training dataset?
  - id: GET-V4-/training-datasets/{training_dataset_id}
    intent: Get a training dataset
    question: What are the details of one training dataset?
  - id: GET-V4-/training-datasets/{training_dataset_id}/contents
    intent: Get a training dataset's contents
    question: What does the file inside a training dataset contain?
  phrasing_ops: 5
  slug: scale-ai-training-datasets-v3-beta-api
- baseURL: https://api.spellbook.scale.com/llm-engine
  baseurl_source: declared
  description: The Triggers API from Scale AI — 2 operation(s) for triggers.
  name: Scale AI Triggers API
  phrasing_intents:
  - id: list_triggers_v1_triggers_get
    intent: List scheduled triggers
    question: Which scheduled triggers are set up in my account?
  - id: create_trigger_v1_triggers_post
    intent: Create and run a scheduled trigger
    question: How do I schedule a trigger to run a bundle on a cron schedule?
  - id: get_trigger_v1_triggers__trigger_id__get
    intent: Get a scheduled trigger
    question: What cron schedule and bundle does a specific trigger use?
  - id: update_trigger_v1_triggers__trigger_id__put
    intent: Update a scheduled trigger
    question: How do I suspend a scheduled trigger?
  - id: delete_trigger_v1_triggers__trigger_id__delete
    intent: Delete a scheduled trigger
    question: How do I stop and remove a scheduled trigger?
  phrasing_ops: 5
  slug: scale-ai-triggers-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: The Users API from Scale AI — 3 operation(s) for users.
  name: Scale AI Users API
  phrasing_intents:
  - id: GET-V4-/users/{user_id}
    intent: Get a user's basic information
    question: How do I look up a user's basic profile?
  - id: PATCH-V4-/user-preferences
    intent: Update my user preferences
    question: How do I change my own preferences on the platform?
  - id: GET-V4-/user-info
    intent: Get my own user info and preferences
    question: What basic info is available for the logged-in user?
  phrasing_ops: 3
  slug: scale-ai-users-api
- baseURL: https://api.egp.scale.com
  baseurl_source: declared
  description: Operations related to vector store creation and management
  name: Scale AI Vector Stores API
  phrasing_intents:
  - id: create_vector_store_v1_projects__project_id__vector_stores_post
    intent: Create a vector store
    question: How do I create a vector store for my project?
  - id: list_vector_stores_v1_projects__project_id__vector_stores_get
    intent: List vector stores in a project
    question: Which vector stores exist in my Scale AI project?
  - id: get_vector_store_v1_projects__project_id__vector_stores__vector_store_id__get
    intent: Get a vector store's details
    question: What engine and configuration does a vector store have?
  - id: delete_vector_store_v1_projects__project_id__vector_stores__vector_store_id__delete
    intent: Delete a vector store
    question: How do I permanently delete a vector store and its data?
  - id: add_files_to_vector_store_v1_projects__project_id__vector_stores__vector_store_id__files_post
    intent: Add parsed files to a vector store
    question: How do I index parsed documents into a vector store?
  - id: list_files_from_vector_store_v1_projects__project_id__vector_stores__vector_store_id__files_get
    intent: List files in a vector store
    question: Which files are indexed in a vector store?
  - id: remove_files_from_vector_store_v1_projects__project_id__vector_stores__vector_store_id__files_delete
    intent: Remove files from a vector store
    question: How do I remove files from a vector store?
  - id: search_in_vector_store_v1_projects__project_id__vector_stores__vector_store_id__search_post
    intent: Search a vector store
    question: How do I find the most relevant content in a vector store?
  phrasing_ops: 20
  slug: scale-ai-vector-stores-api
- baseURL: https://dex.sgp.scale.com
  baseurl_source: declared
  description: Callbacks from external services
  name: Scale AI Webhooks API
  phrasing_intents:
  - id: ingest_data_sources_change_event_v1_webhooks_data_sources_post
    intent: Verify and queue a data source change event
    question: How does a webhook verify a data source change event?
  phrasing_ops: 1
  slug: scale-ai-webhooks-api
- baseURL: https://api.scale.com
  baseurl_source: declared
  description: The Health Check API from Scale AI — 1 operation(s) for health check.
  name: Scale AI Health Check API
  phrasing_intents:
  - id: healthcheck_healthcheck_get
    intent: Check the app's health
    question: Is the app up and responding?
  phrasing_ops: 1
  slug: scale-ai-health-check-api
artifact_total: 231
collections:
- collection_type: open
  name: Scale AI REST Batches API
  slug: open-scale-ai-batches-api
- collection_type: open
  name: Scale AI REST Batches Projects API
  slug: open-scale-ai-projects-api
- collection_type: open
  name: Scale AI REST Batches Tasks API
  slug: open-scale-ai-tasks-api
- collection_type: open
  name: Scale AI REST API
  slug: open-scale-ai
common:
- group: other
  href: https://artifacts.apis.io/scale-ai/capabilities/scale-ai-capability-edges.yml
  title: Scale AI Business Capability Map
  type: CapabilityMap
  url: capabilities/scale-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/well-known/scale-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scale-ai-status-security.txt
- group: design
  href: https://artifacts.apis.io/scale-ai/rules/scale-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/scale-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/json-ld/scale-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scale-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/scale-ai/vocabulary/scale-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scale-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scale-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/data-model/scale-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scale-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/conventions/scale-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scale-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/conventions/scale-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scale-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://scale.com/security
- group: operate
  href: https://artifacts.apis.io/scale-ai/lifecycle/scale-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/scale-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/lifecycle/scale-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scale-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/errors/scale-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scale-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scale-ai/conformance/scale-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scale-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/overlays/scale-ai-agentex-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scale-ai-agentex-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scale-ai/llms/scale-ai-sgp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scale-ai-sgp-llms.txt
- group: agent
  href: https://artifacts.apis.io/scale-ai/llms/scale-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scale-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/scale-ai/a2a/scale-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scale-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/well-known/scale-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scale-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/scale-ai/well-known/scale-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scale-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/hosts/scale-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scale-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/scale-ai/integrations/scale-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scale-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/vendors/scale-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scale-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/scale-ai/packages/scale-ai-packages.yml
  title: ''
  type: Packages
  url: packages/scale-ai-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://scale.com/pricing
- group: operate
  href: https://artifacts.apis.io/scale-ai/rate-limits/scale-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scale-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scale-ai/finops/scale-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/scale-ai-finops.yml
- group: company
  title: ''
  type: Website
  url: https://scale.com/
- group: agent
  href: https://artifacts.apis.io/scale-ai/agentic-access/scale-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scale-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/security/scale-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scale-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/security/scale-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scale-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/security/scale-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scale-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scale-ai/authentication/scale-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scale-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://scale.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://scale.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api-reference.scale.com
- group: start
  title: ''
  type: GettingStarted
  url: https://api-reference.scale.com/docs/api-reference/introduction-to-scale-api.md
- group: auth
  title: ''
  type: Authentication
  url: https://api-reference.scale.com/docs/api-reference/authentication.md
- group: company
  title: ''
  type: Blog
  url: https://scale.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.scale.com/login
- group: start
  title: ''
  type: Console
  url: https://dashboard.scale.com
- group: build
  title: Scale Python SDK (scaleapi on PyPI)
  type: SDKs
  url: https://pypi.org/project/scaleapi/
- group: build
  title: Scale JavaScript SDK (scaleapi on npm)
  type: SDKs
  url: https://www.npmjs.com/package/scaleapi
- group: operate
  title: ''
  type: Support
  url: https://scale.com/docs/customer-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scaleapi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scale.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scale.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scale.com/
- group: auth
  title: ''
  type: Security
  url: https://scale.com/security
- group: company
  title: ''
  type: Twitter
  url: https://x.com/scale_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scaleai
- group: commercial
  href: https://artifacts.apis.io/scale-ai/terms/scale-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scale-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/privacy/scale-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scale-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/compliance/scale-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scale-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/scale-ai/eligibility/scale-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scale-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scale-ai/data-license/scale-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scale-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scaleapi/agentenv-framework
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scaleapi/rsi-benchmark
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scaleapi/vero
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://api-reference.scale.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://api-reference.scale.com/.well-known/skills/index.json
created: '2026-05-23'
description: Scale AI is the data engine for AI. The company turns raw data into training data by combining ML-powered pre-labeling with multi-tier human review, and ships an extensive REST API and SDKs for managing labeling, evaluation, and generative-AI data pipelines. The product portfolio spans the Scale Data Engine (foundational labeling and review), the GenAI Data Engine (data for foundation-model training and tuning), the Scale GenAI Platform (deployment and orchestration for generative AI), the Automotive Data Engine (LiDAR, sensor fusion, customer dashboards, Nucleus), and Donovan (Scale's defense / public-sector AI product). The REST API lives at api.scale.com/v1, supports live and sandbox modes, and is wrapped by official Python (scaleapi) and JavaScript (scaleapi) SDKs. The company serves enterprise, insurance, healthcare, and U.S. and global public-sector verticals.
features:
- description: Resource-oriented REST API with JSON responses, live and sandbox modes, and versioned v1 endpoints.
  name: REST API at api.scale.com/v1
- description: Create, retrieve, cancel, and tag individual labeling tasks with unique identifiers and metadata.
  name: Tasks API
- description: Create, finalize, prioritize, list, and retrieve status for batches of tasks.
  name: Batches API
- description: Create and manage labeling projects, including taxonomy service management.
  name: Projects API
- description: Image and video, sensor fusion, LiDAR, and multi-stage annotation task types.
  name: Specialized Annotation
- description: RLHF, SFT, evaluation, and red-team data for generative AI foundation models.
  name: GenAI Data Engine
- description: Deployment and orchestration product for enterprise and public-sector generative-AI workflows.
  name: GenAI Platform
- description: Scale's defense and public-sector AI product line.
  name: Donovan
- description: Dataset management for browsing, querying, and curating ML datasets.
  name: Nucleus
- description: Integrates with AWS S3, Azure, and Google Cloud Storage for data ingest and delivery.
  name: Cloud Storage Integration
- description: Asynchronous task completion callbacks and secure result URLs.
  name: Callbacks
finops:
- has_sources: false
  method: generated
  name: Scale AI Finops
  primary_unit: ''
  service_category: API
  slug: scale-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scale-ai.png
integrations:
- description: Cloud storage ingest and delivery for labeling jobs.
  name: AWS S3, Azure Blob, Google Cloud Storage
- description: Official Python client published on PyPI.
  name: Python SDK (scaleapi)
- description: Official Node.js client published on npm.
  name: JavaScript SDK (scaleapi)
- description: Test integrations safely against a sandbox environment that mirrors live behavior.
  name: Sandbox Mode
json_schemas:
- name: AgentAPIKey
  property_count: 5
  slug: scale-ai-agent-apikey
- name: AgentConfig
  property_count: 12
  slug: scale-ai-agent-config
- name: AgentRunScheduleResponse
  property_count: 23
  slug: scale-ai-agent-run-schedule-response
- name: AgentTaskTracker
  property_count: 8
  slug: scale-ai-agent-task-tracker
- name: AgentexCloudBuildLogLine
  property_count: 1
  slug: scale-ai-agentex-cloud-build-log-line
- name: AgentexCloudBuild
  property_count: 20
  slug: scale-ai-agentex-cloud-build
- name: AgentexCloudBuildSubmitRequest
  property_count: 13
  slug: scale-ai-agentex-cloud-build-submit-request
- name: AgentexCloudDeployCreateRequest
  property_count: 8
  slug: scale-ai-agentex-cloud-deploy-create-request
- name: AgentexCloudDeployLogsResponse
  property_count: 4
  slug: scale-ai-agentex-cloud-deploy-logs-response
- name: AgentexCloudDeploy
  property_count: 14
  slug: scale-ai-agentex-cloud-deploy
- name: AgentexDeleteAgentResponse
  property_count: 3
  slug: scale-ai-agentex-delete-agent-response
- name: AnnotationTaskBatchUpdateRequest
  property_count: 4
  slug: scale-ai-annotation-task-batch-update-request
- name: APIList_AnnotationTask_
  property_count: 2
  slug: scale-ai-apilist-annotation-task
- name: ApplicationInteractionResponse
  property_count: 14
  slug: scale-ai-application-interaction-response
- name: ApplicationProcessingRequest
  property_count: 5
  slug: scale-ai-application-processing-request
- name: ApplicationSpecRequest
  property_count: 5
  slug: scale-ai-application-spec-request
- name: ApplicationTestCaseOutputRequest
  property_count: 8
  slug: scale-ai-application-test-case-output-request
- name: ApplicationVariantReportWithScoresResponse
  property_count: 9
  slug: scale-ai-application-variant-report-with-scores-response
- name: ApplicationVariantReportWithScoresResponseWithViews
  property_count: 10
  slug: scale-ai-application-variant-report-with-scores-response-with-views
- name: ChatCompletionRequest
  property_count: 29
  slug: scale-ai-chat-completion-request
- name: ChatCompletionV2Request
  property_count: 58
  slug: scale-ai-chat-completion-v2-request
- name: ChatThreadFeedbackRequest
  property_count: 4
  slug: scale-ai-chat-thread-feedback-request
- name: ChatThreadFeedbackResponse
  property_count: 6
  slug: scale-ai-chat-thread-feedback-response
- name: ChatThreadRequest
  property_count: 4
  slug: scale-ai-chat-thread-request
- name: ChatThreadResponse
  property_count: 10
  slug: scale-ai-chat-thread-response
- name: CheckpointListItem
  property_count: 6
  slug: scale-ai-checkpoint-list-item
- name: CheckpointTupleResponse
  property_count: 8
  slug: scale-ai-checkpoint-tuple-response
- name: CompletionRequestV2
  property_count: 15
  slug: scale-ai-completion-request-v2
- name: CompletionV2Request
  property_count: 38
  slug: scale-ai-completion-v2-request
- name: CreateAccountRequest
  property_count: 1
  slug: scale-ai-create-account-request
- name: CreateAccountResponse
  property_count: 1
  slug: scale-ai-create-account-response
- name: CreateAgentConfigRequest
  property_count: 8
  slug: scale-ai-create-agent-config-request
- name: CreateAgentRunScheduleRequest
  property_count: 11
  slug: scale-ai-create-agent-run-schedule-request
- name: CreateAPIKeyRequest
  property_count: 5
  slug: scale-ai-create-apikey-request
- name: CreateAPIKeyResponse
  property_count: 6
  slug: scale-ai-create-apikey-response
- name: CreateAsyncTaskV1Response
  property_count: 1
  slug: scale-ai-create-async-task-v1-response
- name: CreateBatchCompletionsV1Request
  property_count: 15
  slug: scale-ai-create-batch-completions-v1-request
- name: CreateBatchCompletionsV2Request
  property_count: 15
  slug: scale-ai-create-batch-completions-v2-request
- name: CreateBatchJobV1Request
  property_count: 6
  slug: scale-ai-create-batch-job-v1-request
- name: CreateBatchJobV1Response
  property_count: 1
  slug: scale-ai-create-batch-job-v1-response
- name: CreateChatCompletionRequest
  property_count: 8
  slug: scale-ai-create-chat-completion-request
- name: CreateModelEndpointV1Request
  property_count: 26
  slug: scale-ai-create-model-endpoint-v1-request
- name: CreateSpanRequest
  property_count: 10
  slug: scale-ai-create-span-request
- name: CreateWebhookTriggerRequest
  property_count: 6
  slug: scale-ai-create-webhook-trigger-request
- name: CreateWebhookTriggerResponse
  property_count: 7
  slug: scale-ai-create-webhook-trigger-response
- name: DataSourceEntity
  property_count: 16
  slug: scale-ai-data-source-entity
- name: DeleteResponse_AgentConfig_
  property_count: 3
  slug: scale-ai-delete-response-agent-config
- name: DeleteResponse
  property_count: 2
  slug: scale-ai-delete-response
- name: ChatCompletionRequest
  property_count: 29
  slug: scale-ai-egp-api-backend-server-api-apps-public-routers-inference-inference-model-models-chat-completion-request
- name: ApplicationSpecResponse
  property_count: 10
  slug: scale-ai-egp-api-backend-server-api-models-application-models-no-gen-application-spec-response
- name: ChatCompletionRequest
  property_count: 16
  slug: scale-ai-egp-api-backend-server-utils-model-schemas-completions-chat-completion-request
- name: EndpointPredictV1Request
  property_count: 7
  slug: scale-ai-endpoint-predict-v1-request
- name: ExecuteAgentRequest
  property_count: 6
  slug: scale-ai-execute-agent-request
- name: FileEntity
  property_count: 17
  slug: scale-ai-file-entity
- name: GetAsyncTaskV1Response
  property_count: 5
  slug: scale-ai-get-async-task-v1-response
- name: GetBatchJobV1Response
  property_count: 5
  slug: scale-ai-get-batch-job-v1-response
- name: JobEntity
  property_count: 14
  slug: scale-ai-job-entity
- name: LegacyEvaluationResponseWithViews
  property_count: 24
  slug: scale-ai-legacy-evaluation-response-with-views
- name: ListCheckpointsRequest
  property_count: 5
  slug: scale-ai-list-checkpoints-request
- name: MaybePaginatedListResponse[ProjectEntity]
  property_count: 0
  slug: scale-ai-maybe-paginated-list-response-project-entity
- name: McpTool
  property_count: 0
  slug: scale-ai-mcp-tool
- name: PaginatedApplicationSpecResponse
  property_count: 4
  slug: scale-ai-paginated-application-spec-response
- name: PaginatedList_AgentConfig_
  property_count: 5
  slug: scale-ai-paginated-list-agent-config
- name: PaginatedList_AgentexCloudBuild_
  property_count: 5
  slug: scale-ai-paginated-list-agentex-cloud-build
- name: PaginatedList_AgentexCloudDeploy_
  property_count: 5
  slug: scale-ai-paginated-list-agentex-cloud-deploy
- name: PaginatedThemeResponse
  property_count: 4
  slug: scale-ai-paginated-theme-response
- name: ParseResultEntity
  property_count: 12
  slug: scale-ai-parse-result-entity
- name: ProjectCreateRequest
  property_count: 2
  slug: scale-ai-project-create-request
- name: ProjectEntity
  property_count: 7
  slug: scale-ai-project-entity
- name: ProjectUpdateRequest
  property_count: 3
  slug: scale-ai-project-update-request
- name: PutCheckpointRequest
  property_count: 7
  slug: scale-ai-put-checkpoint-request
- name: PutWritesRequest
  property_count: 5
  slug: scale-ai-put-writes-request
- name: RegisterAgentResponse
  property_count: 13
  slug: scale-ai-register-agent-response
- name: ResearchJobRequest
  property_count: 8
  slug: scale-ai-research-job-request
- name: ResponseObject
  property_count: 32
  slug: scale-ai-response-object
- name: ResponseRequest
  property_count: 17
  slug: scale-ai-response-request
- name: RestorablePartialApplicationSpecRequest
  property_count: 0
  slug: scale-ai-restorable-partial-application-spec-request
- name: RoleRestriction
  property_count: 2
  slug: scale-ai-role-restriction
- name: SGPVectorStoreCreateRequestBase
  property_count: 5
  slug: scale-ai-sgpvector-store-create-request-base
- name: Span
  property_count: 10
  slug: scale-ai-span
- name: SpansBySpanMetricsRequest
  property_count: 22
  slug: scale-ai-spans-by-span-metrics-request
- name: SpansExportRequest
  property_count: 23
  slug: scale-ai-spans-export-request
- name: SpansMetricsRequest
  property_count: 21
  slug: scale-ai-spans-metrics-request
- name: TaskResponse
  property_count: 10
  slug: scale-ai-task-response
- name: Task
  property_count: 9
  slug: scale-ai-task
- name: TaskStatusReasonRequest
  property_count: 1
  slug: scale-ai-task-status-reason-request
- name: TaskSummary
  property_count: 9
  slug: scale-ai-task-summary
- name: TestApplicationProcessingRequest
  property_count: 8
  slug: scale-ai-test-application-processing-request
- name: ThemeRequest
  property_count: 4
  slug: scale-ai-theme-request
- name: ThemeResponse
  property_count: 10
  slug: scale-ai-theme-response
- name: UndeployedAgent
  property_count: 3
  slug: scale-ai-undeployed-agent
- name: UpdateAgentConfigRequest
  property_count: 8
  slug: scale-ai-update-agent-config-request
- name: UpdateAgentRunScheduleRequest
  property_count: 11
  slug: scale-ai-update-agent-run-schedule-request
- name: UpdateAgentTaskTrackerRequest
  property_count: 3
  slug: scale-ai-update-agent-task-tracker-request
- name: UpdateBatchJobV1Request
  property_count: 1
  slug: scale-ai-update-batch-job-v1-request
- name: UpdateBatchJobV1Response
  property_count: 1
  slug: scale-ai-update-batch-job-v1-response
- name: UpdateChatThreadRequest
  property_count: 3
  slug: scale-ai-update-chat-thread-request
- name: UpdateModelEndpointV1Request
  property_count: 23
  slug: scale-ai-update-model-endpoint-v1-request
- name: UpdateTaskRequest
  property_count: 2
  slug: scale-ai-update-task-request
jsonld:
- class_count: 120
  name: Scale Ai Context
  property_count: 183
  slug: scale-ai-context
layout: provider
modified: '2026-10-27'
name: Scale AI
nav: Providers
network: true
overview: 'Scale AI publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 94 APIs, including Batches API, Projects API, Tasks API, and 91 more. Tagged areas include Data Engine, Labeling, RLHF, GenAI Platform, and Donovan.


  The Scale AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scale AI''s developer surface includes pricing, authentication, developer portal, documentation, API reference, getting-started guide, engineering blog, and 54 more developer resources.'
plans:
- name: Scale AI Plans Pricing
  plan_count: 0
  slug: scale-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Scale AI Rate Limits
  slug: scale-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Scale AI API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 4
  slug: scale-ai-rules
scopes:
- name: Scale AI Scopes
  scope_count: 0
  slug: scale-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 71.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 61.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.36
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 59.1
      derived: 0
      marker_coverage: 0.0
      total: 89
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/scale-ai/scale-ai-2026-06-20T193601.png
security:
- kind: authentication
  name: Scale AI Authentication
  slug: scale-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Scale AI Domain Security
  slug: scale-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Scale AI Vulnerability Disclosure
  slug: scale-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Scale AI Trust Center
  slug: scale-ai-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
skill_count: 3
skills:
- name: scale-ai-manage-tasks
  slug: scale-ai-manage-tasks
  url: https://artifacts.apis.io/scale-ai/skills/scale-ai-manage-tasks.md
- name: scale-ai-set-up-project
  slug: scale-ai-set-up-project
  url: https://artifacts.apis.io/scale-ai/skills/scale-ai-set-up-project.md
- name: scale-ai-submit-labeling-batch
  slug: scale-ai-submit-labeling-batch
  url: https://artifacts.apis.io/scale-ai/skills/scale-ai-submit-labeling-batch.md
slug: scale-ai
tags:
- Data Engine
- Labeling
- RLHF
- GenAI Platform
- Donovan
- Defense AI
- LiDAR
- Sensor Fusion
- REST API
use_cases:
- description: RLHF, SFT, evaluation, and red-team datasets for frontier model labs.
  name: Foundation Model Training Data
- description: LiDAR, camera, and sensor-fusion labeling for AV programs.
  name: Autonomous Vehicle Data
- description: Build and deploy generative-AI applications on the GenAI Platform.
  name: Enterprise GenAI Deployment
- description: Deliver Donovan-based analytic and decision-support workflows to defense and government customers.
  name: Public Sector Decision Support
- description: Browse, query, and curate ML datasets at scale with Nucleus.
  name: Dataset Curation
website: https://scale.com/
---
