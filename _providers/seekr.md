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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 0
  name: Seekr Agentic Access
  operation_count: 248
  slug: seekr-agentic-access
  summary_line: 248 operations · 122 acting
api_count: 4
apis:
- description: A hosted, anonymous, read-only MCP server that gives an AI assistant direct access to the SeekrFlow documentation and the four SeekrFlow OpenAPI specs, so the assistant can generate working authentica
  name: Seekr Documentation MCP Server
  slug: seekr-documentation-mcp-server
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Agents API from Seekr — 9 operation(s) for agents.
  name: Seekr Agents API
  phrasing_intents:
  - id: list_registered_agents_endpoint_v1_internal_agents_get
    intent: List agents registered with agents-router
    question: Which agents are currently registered with the agents-router?
  - id: list_agents_v2_flow_agents__get
    intent: List my flow agents
    question: What agents do I have access to in the flow?
  - id: get_agent_by_id_v2_flow_agents__agent_id__get
    intent: Get a flow agent
    question: How do I look up one flow agent by ID?
  - id: patch_v2_flow_agents__agent_id__patch
    intent: Partially update a flow agent
    question: Can I change just an agent's instructions without redeploying it?
  - id: delete_v2_flow_agents__agent_id__delete
    intent: Delete a flow agent
    question: How do I permanently delete a flow agent?
  - id: create_v2_flow_agents_create_post
    intent: Create a flow agent
    question: How do I create a new agent with a set of instructions?
  - id: update_v2_flow_agents__agent_id__update_put
    intent: Replace an agent's details
    question: How do I fully replace an agent's details in one call?
  - id: promote_v2_flow_agents__agent_id__promote_put
    intent: Promote a flow agent
    question: How do I promote a flow agent to production?
  phrasing_ops: 11
  slug: seekr-agents-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Agents v1 - legacy API from Seekr — 8 operation(s) for agents v1 - legacy.
  name: Seekr Agents v1 - legacy API
  phrasing_intents:
  - id: list_agents_v1_flow_agents__get
    intent: List my agents
    question: Which agents have I created?
  - id: get_agent_by_id_v1_flow_agents__agent_id__get
    intent: Get an agent
    question: What model and tools does a particular agent use?
  - id: patch_v1_flow_agents__agent_id__patch
    intent: Partially update an agent
    question: Can I change just the model an agent uses without resending everything?
  - id: delete_v1_flow_agents__agent_id__delete
    intent: Delete an agent
    question: How do I delete an agent I no longer use?
  - id: create_v1_flow_agents_create_post
    intent: Create an agent
    question: How do I create a new agent with a set of tools?
  - id: update_v1_flow_agents__agent_id__update_put
    intent: Replace an agent's configuration
    question: Can I replace an agent's whole configuration in one call?
  - id: promote_v1_flow_agents__agent_id__promote_put
    intent: Promote an agent
    question: How do I promote a draft agent to production?
  - id: demote_v1_flow_agents__agent_id__demote_put
    intent: Demote an agent
    question: How do I take a promoted agent back to draft?
  phrasing_ops: 10
  slug: seekr-agents-v1-legacy-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Alignment API from Seekr — 8 operation(s) for alignment.
  name: Seekr Alignment API
  phrasing_intents:
  - id: alignment_list_v1_flow_alignment_get
    intent: List deprecated alignment jobs
    question: Which alignment jobs did I create with the deprecated alignment endpoint?
  - id: ingestion_list_v1_flow_alignment_ingestion_get
    intent: List deprecated ingestion jobs
    question: Which ingestion jobs did I create with the deprecated ingestion endpoint?
  - id: ingest_files_v1_flow_alignment_ingestion_post
    intent: Convert PDFs to Markdown (deprecated)
    question: How do I convert PDF files to Markdown with the deprecated ingestion service?
  - id: ingestion_get_v1_flow_alignment_ingestion__ingestion_job_id__get
    intent: Get a deprecated ingestion job
    question: What are the file records and queue positions of an ingestion job from the deprecated endpoint?
  - id: alignment_get_v1_flow_alignment__alignment_job_id__get
    intent: Get a deprecated alignment job
    question: What is the status of an alignment job from the deprecated endpoint?
  - id: alignment_delete_v1_flow_alignment__alignment_job_id__delete
    intent: Delete a deprecated alignment job
    question: How do I delete an alignment job created with the deprecated endpoint?
  - id: alignment_generate_v1_flow_alignment_generate_post
    intent: Generate IFT pairs for alignment (deprecated)
    question: How do I generate instruction-following training pairs for alignment with the deprecated endpoint?
  - id: cancel_alignment_job_v1_flow_alignment__alignment_job_id__cancel_post
    intent: Cancel a deprecated alignment job
    question: How do I cancel an alignment job created with the deprecated endpoint?
  phrasing_ops: 10
  slug: seekr-alignment-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Batches API from Seekr — 2 operation(s) for batches.
  name: Seekr Batches API
  phrasing_intents:
  - id: route_batches_v1_batches_post
    intent: Submit a batch of files for processing
    question: How do I send a batch of files to be processed?
  - id: route_list_batches_v1_batches_get
    intent: List file processing batches
    question: Which file processing batches have I created?
  - id: route_get_batch_v1_batches__batch_id__get
    intent: Get a batch's status
    question: Has my file batch finished processing?
  - id: route_cancel_batch_v1_batches__batch_id__delete
    intent: Cancel a batch
    question: Can I cancel a file batch I no longer need?
  phrasing_ops: 4
  slug: seekr-batches-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Data jobs API from Seekr — 8 operation(s) for data jobs.
  name: Seekr Data jobs API
  phrasing_intents:
  - id: generate_system_prompt_v1_flow_data_jobs_gen_system_prompt_post
    intent: Generate a system prompt for a data job
    question: How do I generate a system prompt from my instructions without a data job?
  - id: submit_data_job_v1_flow_data_jobs_post
    intent: Submit a vector similarity search data job
    question: Can I generate a dataset for fine-tuning a model on similarity search?
  - id: get_data_jobs_v1_flow_data_jobs_get
    intent: List data jobs
    question: Which data jobs have I submitted?
  - id: get_data_job_v1_flow_data_jobs__data_job_id__get
    intent: Get a data job
    question: What are the details of one data job?
  - id: patch_data_job_v1_flow_data_jobs__data_job_id__patch
    intent: Update a data job
    question: Can I rename a data job or change its system prompt?
  - id: delete_data_job_v1_flow_data_jobs__data_job_id__delete
    intent: Delete a data job
    question: How do I delete a data job I no longer need?
  - id: add_files_to_data_job_v1_flow_data_jobs__data_job_id__add_files_post
    intent: Add files to a data job
    question: How do I attach more files to an existing data job?
  - id: remove_files_from_data_job_v1_flow_data_jobs__data_job_id__remove_files_post
    intent: Remove files from a data job
    question: How do I detach files from a data job?
  phrasing_ops: 11
  slug: seekr-data-jobs-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Deployments API from Seekr — 8 operation(s) for deployments.
  name: Seekr Deployments API
  phrasing_intents:
  - id: get_deployment_metrics_v1_flow_metrics_deployments_get
    intent: Get deployment metrics
    question: How do I see metrics for all my flow deployments?
  - id: get_deployment_events_by_id_v1_flow_events_deployments__deployment_id__get
    intent: Get events for a deployment
    question: What happened during a specific deployment?
  - id: get_deployments_v1_flow_deployments_get
    intent: List deployments
    question: Which flow deployments do I have?
  - id: deploy_v1_flow_deployments_post
    intent: Deploy a flow model
    question: How do I deploy a model as a flow deployment?
  - id: deployment_by_id_v1_flow_deployments__deployment_id__get
    intent: Get a deployment
    question: What are the details of one deployment?
  - id: update_deployment_v1_flow_deployments__deployment_id__patch
    intent: Update a deployment's name or description
    question: Can I rename a deployment?
  - id: promote_v1_flow_deployments__deployment_id__promote_put
    intent: Promote a deployment
    question: How do I promote a deployment to production?
  - id: demote_v1_flow_deployments__deployment_id__demote_put
    intent: Demote a deployment
    question: How do I demote a deployment?
  phrasing_ops: 10
  slug: seekr-deployments-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Engines API from Seekr — 1 operation(s) for engines.
  name: Seekr Engines API
  phrasing_intents:
  - id: get_engine_instances_engines_get
    intent: List available models
    question: Which models are available in the stack?
  phrasing_ops: 1
  slug: seekr-engines-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Evals API from Seekr — 2 operation(s) for evals.
  name: Seekr Evals API
  phrasing_intents:
  - id: create_case_route_v1_flow_evals_cases_post
    intent: Create an evaluation case
    question: How do I add a new evaluation case with a ground truth answer?
  - id: list_cases_route_v1_flow_evals_cases_get
    intent: List evaluation cases
    question: Which evaluation cases have been created in a time range?
  - id: get_case_route_v1_flow_evals_cases__case_id__get
    intent: Get an evaluation case
    question: What is the question and ground truth of a specific evaluation case?
  - id: update_case_route_v1_flow_evals_cases__case_id__put
    intent: Update an evaluation case
    question: Can I change the ground truth of an existing evaluation case?
  - id: delete_case_route_v1_flow_evals_cases__case_id__delete
    intent: Delete an evaluation case
    question: How do I remove an evaluation case?
  phrasing_ops: 5
  slug: seekr-evals-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Explainability API from Seekr — 10 operation(s) for explainability.
  name: Seekr Explainability API
  phrasing_intents:
  - id: get_context_attribution_v1_explainability_context_attributor_post
    intent: Attribute a model's response to its context
    question: Which parts of the context explain a model's answer?
  - id: get_context_attribution_from_run_v1_explainability_context_attributor_from_run_post
    intent: Attribute a run's response to its context
    question: How do I explain the answer an agent run gave?
  phrasing_ops: 2
  slug: seekr-explainability-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Feedback API from Seekr — 4 operation(s) for feedback.
  name: Seekr Feedback API
  phrasing_intents:
  - id: upload_feedback_route_v1_flow_feedback_upload_post
    intent: Upload feedback files for a model version
    question: How do I upload feedback files for a specific model version?
  - id: get_feedback_image_route_v1_flow_feedback_images__image_id__get
    intent: Get a feedback image
    question: How do I download a single image attached to feedback?
  - id: create_feedback_route_v1_flow_feedback__post
    intent: Create a feedback record
    question: How do I record a new feedback item for a model?
  - id: list_feedback_route_v1_flow_feedback__get
    intent: List feedback for a model
    question: Which feedback has been collected for a model?
  - id: get_feedback_route_v1_flow_feedback__feedback_id__get
    intent: Get a feedback record
    question: How do I read one feedback record?
  - id: delete_feedback_route_v1_flow_feedback__feedback_id__delete
    intent: Delete a feedback record
    question: How do I delete a feedback record?
  - id: update_feedback_route_v1_flow_feedback__feedback_id__put
    intent: Update a feedback record
    question: How do I edit an existing feedback record?
  phrasing_ops: 7
  slug: seekr-feedback-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Files API from Seekr — 14 operation(s) for files.
  name: Seekr Files API
  phrasing_intents:
  - id: list_files_v1_flow_files_get
    intent: List files uploaded to Flow
    question: Which files have I uploaded to Seekr Flow?
  - id: file_upload_v1_flow_files_put
    intent: Upload a file to Flow
    question: How do I upload a single document to Flow for vector storage?
  - id: file_token_counts_v1_flow_files_token_counts_get
    intent: Count tokens in files
    question: How many tokens are in each of my uploaded files?
  - id: delete_file_v1_flow_files__file_id__delete
    intent: Delete a file
    question: How do I delete a file from Flow?
  - id: file_download_v1_flow_files__file_id__get
    intent: Download a file by ID
    question: How do I download a file I uploaded to Flow?
  - id: bulk_file_upload_v1_flow_bulk_files_put
    intent: Upload many files to Flow
    question: Can I upload several files to Flow in one request?
  - id: file_download_content_v1_flow_files__file_id__content_get
    intent: Download a file's content
    question: How do I read the actual content of a file I uploaded to Flow?
  - id: file_validate_metadata_v1_flow_files_validate_metadata_post
    intent: Validate file metadata
    question: How do I check that a file's size and suffix are valid before uploading it?
  phrasing_ops: 16
  slug: seekr-files-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Fine-tuning API from Seekr — 12 operation(s) for fine-tuning.
  name: Seekr Fine Tuning API
  phrasing_intents:
  - id: fine_tune_v1_flow_fine_tune_post
    intent: Fine tune a flow model
    question: How do I fine tune a flow model with my own training data?
  - id: get_fine_tune_v1_flow_fine_tunes__fine_tune_id__get
    intent: Get a flow fine tune
    question: What's the status of a flow fine tune I started?
  - id: patch_fine_tune_v1_flow_fine_tunes__fine_tune_id__patch
    intent: Rename or redescribe a flow fine tune
    question: Can I rename a flow fine tune after creating it?
  - id: delete_fine_tune_v1_flow_fine_tunes__fine_tune_id__delete
    intent: Delete a flow fine tune
    question: How do I delete a flow fine tune I no longer need?
  - id: download_fine_tune_v1_flow_fine_tunes__fine_tune_id__download_get
    intent: Download a finished flow fine tune
    question: How do I download the model weights of a finished flow fine tune?
  - id: cancel_fine_tune_v1_flow_fine_tunes__fine_tune_id__cancel_put
    intent: Cancel a running flow fine tune
    question: How do I stop a flow fine tune that's still running?
  - id: fine_tune_workflow_phase_v1_flow_fine_tunes__fine_tune_id__workflow_phase_get
    intent: Check a flow fine tune's Argo workflow phase
    question: Is the Argo workflow for my flow fine tune still running?
  - id: demote_model_v1_flow_fine_tunes__fine_tune_id__demote_model_get
    intent: Demote a flow fine tune model
    question: How do I take a flow fine tune model back to the previous version?
  phrasing_ops: 16
  slug: seekr-fine-tuning-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Functions API from Seekr — 4 operation(s) for functions.
  name: Seekr Functions API
  phrasing_intents:
  - id: upload_python_function_v1_functions_post
    intent: Upload a Python function
    question: How do I upload a new Python function for my team?
  - id: list_python_function_endpoint_v1_functions_get
    intent: List a team's Python functions
    question: Which Python functions has my team uploaded?
  - id: get_python_function_endpoint_v1_functions__function_id__get
    intent: Get a Python function
    question: What code is in one of my team's Python functions?
  - id: delete_python_function_endpoint_v1_functions__function_id__delete
    intent: Delete a Python function
    question: How do I delete a Python function my team no longer uses?
  - id: update_python_function_endpoint_v1_functions__function_id__patch
    intent: Update a Python function
    question: Can I change the code of an existing Python function?
  - id: validate_function_ids_v1_internal_functions_validate_function_ids_post
    intent: Check that function IDs exist for a team
    question: Do these function IDs actually belong to my team?
  - id: get_functions_by_ids_v1_internal_functions_by_ids_post
    intent: Fetch several Python functions by ID
    question: Can I fetch multiple Python functions at once by their IDs?
  phrasing_ops: 7
  slug: seekr-functions-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Seekr — 6 operation(s) for health.
  name: Seekr Health API
  phrasing_intents:
  - id: version_version_get
    intent: Get the deployed agent router version
    question: Which agent router version is deployed right now?
  - id: health_check_v1_health_get
    intent: Check tracker status
    question: Is the tracker up and running?
  - id: agent_health_check_v1_health__agent_id__get
    intent: Check an agent's status
    question: Is a specific agent healthy?
  - id: get_health_external_v1_flow_health_get
    intent: Check external flow health
    question: Is the external flow health endpoint responding?
  - id: get_health_internal_v1_flow_internal_health_get
    intent: Check internal flow health
    question: Is the internal flow healthy?
  - id: health_health_get
    intent: Check overall service health
    question: Are service discovery and the engine stats scraper up?
  phrasing_ops: 6
  slug: seekr-health-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Images API from Seekr — 3 operation(s) for images.
  name: Seekr Images API
  phrasing_intents:
  - id: get_image_route_v1_flow_internal_images__image_id__get
    intent: Get metadata for an internal image
    question: What metadata is stored for an image I uploaded to SeekrFlow?
  - id: delete_image_route_v1_flow_internal_images__image_id__delete
    intent: Delete an internal image
    question: How do I delete an image I uploaded to SeekrFlow?
  - id: get_image_content_route_v1_flow_internal_images__image_id__content_get
    intent: Proxy an internal image
    question: How do I fetch the raw image bytes for an internal image?
  - id: create_images_route_v1_flow_internal_images_post
    intent: Upload images to SeekrFlow
    question: How do I upload images to SeekrFlow?
  phrasing_ops: 4
  slug: seekr-images-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Inference API from Seekr — 12 operation(s) for inference.
  name: Seekr Inference API
  phrasing_intents:
  - id: route_chat_completion_v1_inference_chat_completions_post
    intent: Route a chat completion request to the inference server
    question: How do I send a chat completion request to the inference server?
  - id: route_chat_completion_v1_inference_internal_chat_completions_post
    intent: Route a chat completion to the internal inference server
    question: Is there an internal endpoint for routing chat completions?
  - id: route_completion_v1_inference_completions_post
    intent: Route a completion request
    question: How do I send a completion request to SeekrFlow for routing?
  - id: route_embeddings_v1_inference_embeddings_post
    intent: Route an embedding request to the inference server
    question: How do I send an embedding request to the inference server?
  - id: route_embeddings_v1_inference_internal_embeddings_post
    intent: Route an embedding request to the internal inference server
    question: Is there an internal endpoint for routing embeddings?
  - id: route_tokenize_inference_tokenize_post
    intent: Route a tokenization request to the inference server
    question: How do I tokenize text on the inference server?
  - id: route_detokenize_inference_detokenize_post
    intent: Route a detokenization request to the inference server
    question: How do I detokenize text on the inference server?
  - id: route_v1_rerank_v1_inference_rerank_post
    intent: Route a rerank request to the inference server
    question: How do I rerank results with the inference server?
  phrasing_ops: 12
  slug: seekr-inference-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Ingestion API from Seekr — 2 operation(s) for ingestion.
  name: Seekr Ingestion API
  phrasing_intents:
  - id: ingestion_list_v1_flow_ingestion_get
    intent: List my ingestion jobs
    question: Which ingestion jobs have I started?
  - id: ingest_files_v1_flow_ingestion_post
    intent: Convert PDFs to Markdown
    question: How do I turn my PDFs into Markdown?
  - id: ingestion_get_v1_flow_ingestion__ingestion_job_id__get
    intent: Get an ingestion job
    question: What files and queue positions does an ingestion job have?
  phrasing_ops: 3
  slug: seekr-ingestion-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Insights API from Seekr — 1 operation(s) for insights.
  name: Seekr Insights API
  phrasing_intents:
  - id: populate_explainability_index_route_v1_flow_internal_explain_populate_index_post
    intent: Populate an explainability index from training files
    question: How do I build an explainability index from my training files?
  phrasing_ops: 1
  slug: seekr-insights-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Internal API from Seekr — 39 operation(s) for internal.
  name: Seekr Internal API
  phrasing_intents:
  - id: list_agent_latest_runs_endpoint_v1_internal_runs_latest_post
    intent: Get each agent's latest run
    question: Which agent ran most recently?
  - id: list_registered_agents_endpoint_v1_internal_agents_get
    intent: List agents registered with agents-router
    question: Which agents are currently registered with agents-router?
  - id: validate_function_ids_v1_internal_functions_validate_function_ids_post
    intent: Check that function IDs exist for a team
    question: How do I confirm a list of function IDs belong to my team?
  - id: get_functions_by_ids_v1_internal_functions_by_ids_post
    intent: Retrieve Python functions by ID
    question: How do I fetch the actual Python code for a function by its ID?
  - id: version_version_get
    intent: Get the API version
    question: Which version of the Seekr API is running?
  - id: read_root_v1_explainability__get
    intent: Read the explainability service root
    question: What does the explainability service return at its root path?
  - id: check_status_v1_explainability_status_get
    intent: Check the explainability retriever status
    question: Is the explainability retriever service up and running?
  - id: create_index_v1_explainability_create_index_post
    intent: Create an explainability index
    question: How do I create a hybrid search index for explainability?
  phrasing_ops: 46
  slug: seekr-internal-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Is Sleeping API from Seekr — 1 operation(s) for is sleeping.
  name: Seekr Is Sleeping API
  phrasing_intents:
  - id: route_is_sleeping_is_sleeping_get
    intent: Check whether the route is sleeping
    question: Is the route currently sleeping?
  phrasing_ops: 1
  slug: seekr-is-sleeping-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Metrics API from Seekr — 1 operation(s) for metrics.
  name: Seekr Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get vLLM router metrics
    question: How many queries per second is my vLLM router handling?
  phrasing_ops: 1
  slug: seekr-metrics-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Models API from Seekr — 8 operation(s) for models.
  name: Seekr Models API
  phrasing_intents:
  - id: ml_models_v1_flow_models_get
    intent: List flow models
    question: Which flow models are available for my agent?
  - id: ml_model_by_model_id_v1_flow_models_info_get
    intent: Get flow model info by ID
    question: What is the info for a flow model by its ID?
  - id: ml_model_hf_revision_by_model_name_v1_flow_models_hf_revision_get
    intent: Get a flow model's Hugging Face revision
    question: Which Hugging Face revision does a flow model use?
  - id: ml_models_v1_flow_internal_models_get
    intent: List internal flow models
    question: Which internal flow models exist?
  - id: deployments_v1_flow_internal_deployments_get
    intent: List internal deployments
    question: Which internal deployments exist for my team?
  - id: ml_model_by_model_id_v1_flow_internal_models_info_get
    intent: Get internal model info by ID
    question: What is the info for an internal model by its ID?
  - id: ml_model_hf_revision_by_model_name_v1_flow_internal_models_hf_revision_get
    intent: Get an internal model's Hugging Face revision
    question: Which Hugging Face revision does an internal model use?
  - id: show_models_v1_models_get
    intent: List all models in the stack
    question: What models are available across the whole stack?
  phrasing_ops: 8
  slug: seekr-models-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Observability API from Seekr — 2 operation(s) for observability.
  name: Seekr Observability API
  phrasing_intents:
  - id: query_spans_v1_observability_spans_post
    intent: Query observability spans
    question: How do I find the spans for a particular trace or thread?
  - id: retrieve_span_v1_observability_spans__span_id__get
    intent: Get one observability span
    question: How do I fetch a single span by its ID?
  phrasing_ops: 2
  slug: seekr-observability-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Pricing API from Seekr — 3 operation(s) for pricing.
  name: Seekr Pricing API
  phrasing_intents:
  - id: generate_price_estimate_for_serverless_inference_v1_flow_pricing_inference_serverless_post
    intent: Estimate cost of serverless inference
    question: How much would it cost to run a base model in a serverless deployment?
  - id: generate_price_estimate_for_finetuning_v1_flow_pricing_fine_tuning_post
    intent: Estimate cost of a fine-tuning job
    question: How do I estimate the price of a fine-tuning job?
  - id: generate_price_estimate_for_dedicated_inference_v1_flow_pricing_inference_dedicated_post
    intent: Estimate cost of dedicated inference
    question: What will I pay to run inference on a dedicated deployment?
  phrasing_ops: 3
  slug: seekr-pricing-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Rerank API from Seekr — 1 operation(s) for rerank.
  name: Seekr Rerank API
  phrasing_intents:
  - id: route_rerank_rerank_post
    intent: Route rerank a search result
    question: How do I rerank a search result in SeekrFlow?
  phrasing_ops: 1
  slug: seekr-rerank-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Runs API from Seekr — 7 operation(s) for runs.
  name: Seekr Runs API
  phrasing_intents:
  - id: run_agent_v1_threads__thread_id__runs_post
    intent: Run an agent in a thread
    question: How do I make an agent in a thread think through a prompt?
  - id: list_runs_endpoint_v1_threads__thread_id__runs_get
    intent: List runs in a thread
    question: What runs have been run in a thread so far?
  - id: run_agent_stream_v1_threads__thread_id__runs_stream_post
    intent: Stream an agent's output in a thread
    question: Can I stream an agent's output in real time as it runs in a thread?
  - id: run_agent_stream_vercel_v1_threads__thread_id__runs_stream_vercel_post
    intent: Stream an agent's output to Vercel
    question: Can I stream an agent's output to Vercel for a real-time UI?
  - id: cancel_run_v1_threads__thread_id__runs__run_id__cancel_post
    intent: Cancel a running agent run
    question: How do I stop an agent run that is still in progress?
  - id: attach_to_run_v1_threads__thread_id__runs__run_id__attach_get
    intent: Attach to a run's output stream
    question: Can I attach to a running agent run's output stream?
  - id: get_run_endpoint_v1_threads__thread_id__runs__run_id__get
    intent: Get a run in a thread
    question: What is the status of a particular run in a thread?
  - id: list_agent_latest_runs_endpoint_v1_internal_runs_latest_post
    intent: Get each agent's latest run
    question: Which run is the most recent for each agent?
  phrasing_ops: 8
  slug: seekr-runs-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Score API from Seekr — 1 operation(s) for score.
  name: Seekr Score API
  phrasing_intents:
  - id: route_score_score_post
    intent: Route a score to a recipient
    question: How do I send a score to a recipient?
  phrasing_ops: 1
  slug: seekr-score-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Sleep API from Seekr — 1 operation(s) for sleep.
  name: Seekr Sleep API
  phrasing_intents:
  - id: route_sleep_sleep_post
    intent: Route a sleep session
    question: How do I route a sleep session to SeekrFlow?
  phrasing_ops: 1
  slug: seekr-sleep-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Threads API from Seekr — 4 operation(s) for threads.
  name: Seekr Threads API
  phrasing_intents:
  - id: list_messages_endpoint_v1_threads__thread_id__messages_get
    intent: List messages in a thread
    question: What messages have been exchanged in a particular thread?
  - id: create_message_endpoint_v1_threads__thread_id__messages_post
    intent: Send a message to a thread
    question: How do I post a message to an existing conversation thread?
  - id: create_thread_endpoint_v1_threads_post
    intent: Start a new conversation thread
    question: How do I start a new conversation thread?
  - id: list_threads_endpoint_v1_threads_get
    intent: List conversation threads
    question: Which conversation threads exist in my workspace?
  - id: delete_thread_endpoint_v1_threads__thread_id__delete
    intent: Delete a conversation thread
    question: How do I delete a conversation thread?
  - id: get_thread_endpoint_v1_threads__thread_id__get
    intent: Get a conversation thread
    question: What is in a specific conversation thread?
  - id: update_message_endpoint_v1_threads__thread_id__messages__message_id__patch
    intent: Edit a message in a thread
    question: How do I edit the content of a message in a thread?
  - id: get_message_endpoint_v1_threads__thread_id__messages__message_id__get
    intent: Get a message in a thread
    question: What did a specific message in a thread say?
  phrasing_ops: 9
  slug: seekr-threads-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Tools API from Seekr — 7 operation(s) for tools.
  name: Seekr Tools API
  phrasing_intents:
  - id: create_tool_v1_flow_tools_post
    intent: Create a tool
    question: How do I add a new tool to my flow?
  - id: list_tools_v1_flow_tools_get
    intent: List tools
    question: Which tools are available in my flow?
  - id: get_tool_v1_flow_tools__tool_id__get
    intent: Get a tool
    question: What type and config does a specific tool have?
  - id: patch_tool_v1_flow_tools__tool_id__patch
    intent: Partially update a tool
    question: Can I rename a tool without resending its config?
  - id: update_tool_v1_flow_tools__tool_id__put
    intent: Replace a tool
    question: How do I fully replace an existing tool's definition?
  - id: delete_tool_v1_flow_tools__tool_id__delete
    intent: Delete a tool
    question: Can I delete a tool that agents still reference?
  - id: get_agents_for_tool_v1_flow_tools__tool_id__agents_get
    intent: List agents using a tool
    question: Which agents are using a particular tool?
  - id: diff_tool_changes_v1_flow_tools__tool_id__diff_patch
    intent: Preview changes to a tool
    question: What would a tool update change before I apply it?
  phrasing_ops: 11
  slug: seekr-tools-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Vector database API from Seekr — 11 operation(s) for vector database.
  name: Seekr Vector database API
  phrasing_intents:
  - id: create_vector_database_route_v1_flow_vectordb_post
    intent: Create a vector database
    question: How do I create a vector database for my documents?
  - id: list_vector_databases_v1_flow_vectordb_get
    intent: List vector databases
    question: Which vector databases do I have?
  - id: delete_vector_database_route_v1_flow_vectordb__database_id__delete
    intent: Delete a vector database
    question: How do I delete a vector database?
  - id: get_vector_database_route_v1_flow_vectordb__database_id__get
    intent: Get a vector database
    question: What model and type does a particular vector database use?
  - id: update_vector_database_route_v1_flow_vectordb__database_id__patch
    intent: Rename or retag a vector database
    question: Can I rename a vector database or change its description?
  - id: get_tools_for_vector_database_v1_flow_vectordb__database_id__tools_get
    intent: List tools using a vector database
    question: Which FILE_SEARCH tools reference a given vector database?
  - id: get_data_jobs_for_vector_database_v1_flow_vectordb__database_id__data_jobs_get
    intent: List data jobs using a vector database
    question: Which data jobs reference a particular vector database?
  - id: create_vector_database_ingestion_job_v1_flow_vectordb__database_id__ingestion_post
    intent: Ingest files into a vector database
    question: How do I load documents into a vector database?
  phrasing_ops: 17
  slug: seekr-vector-database-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Version API from Seekr — 1 operation(s) for version.
  name: Seekr Version API
  phrasing_intents:
  - id: show_version_version_get
    intent: Get the SeekrFlow version
    question: Which version of SeekrFlow is running?
  phrasing_ops: 1
  slug: seekr-version-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Versions API from Seekr — 1 operation(s) for versions.
  name: Seekr Versions API
  phrasing_intents:
  - id: get_versions_v1_flow_versions_get
    intent: List flow versions
    question: Which versions of a flow are available?
  phrasing_ops: 1
  slug: seekr-versions-api
- baseURL: https://flow.seekr.com/v1
  baseurl_source: declared
  description: The Wake Up API from Seekr — 1 operation(s) for wake up.
  name: Seekr Wake Up API
  phrasing_intents:
  - id: route_wake_up_wake_up_post
    intent: Wake up the route wake-up service
    question: How do I wake up the route wake-up service?
  phrasing_ops: 1
  slug: seekr-wake-up-api
artifact_total: 83
collections:
- collection_type: open
  name: Seekr Agents API
  slug: open-seekr-agents-api
- collection_type: open
  name: SeekrFlow Agents v1 - legacy API
  slug: open-seekr-agents-v1-legacy-api
- collection_type: open
  name: SeekrFlow Alignment API
  slug: open-seekr-alignment-api
- collection_type: open
  name: SeekrFlow Batches API
  slug: open-seekr-batches-api
- collection_type: open
  name: SeekrFlow Data jobs API
  slug: open-seekr-data-jobs-api
- collection_type: open
  name: SeekrFlow Deployments API
  slug: open-seekr-deployments-api
- collection_type: open
  name: SeekrFlow Engines API
  slug: open-seekr-engines-api
- collection_type: open
  name: SeekrFlow Evals API
  slug: open-seekr-evals-api
- collection_type: open
  name: SeekrFlow Explainability API
  slug: open-seekr-explainability-api
- collection_type: open
  name: SeekrFlow Feedback API
  slug: open-seekr-feedback-api
- collection_type: open
  name: Seekr Files API
  slug: open-seekr-files-api
- collection_type: open
  name: SeekrFlow Fine Tuning API
  slug: open-seekr-fine-tuning-api
- collection_type: open
  name: SeekrFlow Functions API
  slug: open-seekr-functions-api
- collection_type: open
  name: Seekr Health API
  slug: open-seekr-health-api
- collection_type: open
  name: SeekrFlow Images API
  slug: open-seekr-images-api
- collection_type: open
  name: SeekrFlow Inference API
  slug: open-seekr-inference-api
- collection_type: open
  name: SeekrFlow Ingestion API
  slug: open-seekr-ingestion-api
- collection_type: open
  name: SeekrFlow Insights API
  slug: open-seekr-insights-api
- collection_type: open
  name: Seekr Internal API
  slug: open-seekr-internal-api
- collection_type: open
  name: SeekrFlow Is Sleeping API
  slug: open-seekr-is-sleeping-api
- collection_type: open
  name: SeekrFlow Metrics API
  slug: open-seekr-metrics-api
- collection_type: open
  name: Seekr Models API
  slug: open-seekr-models-api
- collection_type: open
  name: SeekrFlow Observability API
  slug: open-seekr-observability-api
- collection_type: open
  name: SeekrFlow Pricing API
  slug: open-seekr-pricing-api
- collection_type: open
  name: SeekrFlow Rerank API
  slug: open-seekr-rerank-api
- collection_type: open
  name: SeekrFlow Runs API
  slug: open-seekr-runs-api
- collection_type: open
  name: SeekrFlow Score API
  slug: open-seekr-score-api
- collection_type: open
  name: SeekrFlow Sleep API
  slug: open-seekr-sleep-api
- collection_type: open
  name: SeekrFlow Threads API
  slug: open-seekr-threads-api
- collection_type: open
  name: SeekrFlow Tools API
  slug: open-seekr-tools-api
- collection_type: open
  name: SeekrFlow Vector database API
  slug: open-seekr-vector-database-api
- collection_type: open
  name: SeekrFlow Version API
  slug: open-seekr-version-api
- collection_type: open
  name: SeekrFlow Versions API
  slug: open-seekr-versions-api
- collection_type: open
  name: SeekrFlow Wake Up API
  slug: open-seekr-wake-up-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.seekr.com/feed/
- group: commercial
  href: https://artifacts.apis.io/seekr/plans/seekr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seekr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/seekr/capabilities/seekr-capability-edges.yml
  title: Seekr Business Capability Map
  type: CapabilityMap
  url: capabilities/seekr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/seekr/agentic-access/seekr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seekr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seekr/security/seekr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seekr-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.seekr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.seekr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seekr.com/flow
- group: docs
  title: ''
  type: APIReference
  url: https://docs.seekr.com/flow/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.seekr.com/flow/sdk/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.seekr.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.seekr.com/resource-center/?type=blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seekr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://apps.seekr.com/signup
- group: start
  title: ''
  type: Login
  url: https://apps.seekr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seekr.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seekr.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seekr.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.seekr.com/flow/changelog/seekr-managed/2026
- group: operate
  href: https://artifacts.apis.io/seekr/changelog/seekr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seekr-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.seekr.com/flow/reference/getting-started-with-your-api#versioning
- group: design
  href: https://artifacts.apis.io/seekr/lifecycle/seekr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seekr-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.seekr.com/security-compliance/
- group: design
  href: https://artifacts.apis.io/seekr/conformance/seekr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seekr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seekr/authentication/seekr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seekr-authentication.yml
- group: design
  href: https://artifacts.apis.io/seekr/conventions/seekr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seekr-conventions.yml
- group: design
  href: https://artifacts.apis.io/seekr/errors/seekr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seekr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seekr/data-model/seekr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seekr-data-model.yml
- group: build
  href: https://artifacts.apis.io/seekr/packages/seekr-packages.yml
  title: ''
  type: Packages
  url: packages/seekr-packages.yml
- group: build
  href: https://artifacts.apis.io/seekr/packages/seekr-packages.yml
  title: ''
  type: SDKs
  url: packages/seekr-packages.yml
- group: agent
  href: https://artifacts.apis.io/seekr/mcp/seekr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seekr-mcp.yml
- group: build
  href: https://artifacts.apis.io/seekr/mcp/seekr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/seekr-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/seekr/a2a/seekr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seekr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seekr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/seekr/llms/seekr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seekr-llms.txt
- group: agent
  href: https://artifacts.apis.io/seekr/well-known/seekr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seekr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seekr/security/seekr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seekr-domain-security.yml
- group: other
  href: https://artifacts.apis.io/seekr/overlays/seekr-llm-training-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seekr-llm-training-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seekr/overlays/seekr-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seekr-agents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seekr/overlays/seekr-explainability-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seekr-explainability-overlay.yaml
- group: other
  href: https://artifacts.apis.io/seekr/overlays/seekr-serving-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seekr-serving-overlay.yaml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seekrtechnologies/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@seekrtechnologies
- group: company
  title: ''
  type: Twitter
  url: https://x.com/seekrtechnology
- group: operate
  href: https://artifacts.apis.io/seekr/deprecation/seekr-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/seekr-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/seekr/terms/seekr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seekr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seekr/privacy/seekr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seekr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seekr/compliance/seekr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seekr-compliance.yml
- group: other
  href: https://artifacts.apis.io/seekr/eligibility/seekr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seekr-eligibility.yml
created: '2026-08-05'
description: Seekr Technologies builds explainable, auditable, sovereign AI for regulated industries and high-stakes government missions. Its platform, SeekrFlow, is an end-to-end AI operating system that covers document ingestion and AI-ready data preparation, vector databases and retrieval, instruction / LoRA / DPO / GRPO / vision-language fine-tuning, model deployment, OpenAI-compatible inference, and agent orchestration with tools — all wrapped in an explainability layer that traces every response back to the retrieved chunks, tool calls, spans and training examples that produced it. Companion products are SeekrGuard (third-party and open-weight model evaluation and certification), SeekrGeo (multimodal geospatial intelligence) and SeekrIntel (investigative entity mapping). SeekrFlow is reachable through a no-code web app, the seekrai Python SDK, and a REST API at flow.seekr.com, and deploys to Seekr's cloud, a customer cloud, on-premises, the edge or fully air-gapped environments.
finops:
- has_sources: true
  method: derived
  name: Seekr Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: seekr-finops
  template: false
image: https://s48368.pcdn.co/wp-content/uploads/2025/10/Seekr-Thumbnail-OG-Image-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.seekr.com over HTTP; 3 tools listed.
  name: Seekr
  slug: seekr
modified: '2026-10-06'
name: Seekr
nav: Providers
network: true
overview: 'Seekr publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Agents API, Agents v1 - legacy API, Alignment API, and 32 more. Tagged areas include Artificial Intelligence, Generative AI, Agents, LLM, and Fine-Tuning.


  The Seekr catalog on APIs.io includes 1 Spectral governance ruleset.


  Seekr''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Seekr Plans Pricing
  plan_count: 19
  slug: seekr-plans-pricing
- name: Seekr Price Estimates
  plan_count: 0
  slug: seekr-price-estimates
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Seekr API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 14
  slug: seekr-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.52
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 54.9
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/seekr/seekr-2026-08-17T081750.png
security:
- kind: authentication
  name: Seekr Authentication
  slug: seekr-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Seekr Domain Security
  slug: seekr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Seekr Trust Center
  slug: seekr-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001:2022, CMMC Certified
skill_count: 5
skills:
- name: Explain a SeekrFlow response — trace it to sources, spans and training data
  slug: seekr-explain-a-response
  url: https://artifacts.apis.io/seekr/skills/seekr-explain-a-response.md
- name: Turn documents into a fine-tuned, deployed SeekrFlow model
  slug: seekr-fine-tune-and-deploy
  url: https://artifacts.apis.io/seekr/skills/seekr-fine-tune-and-deploy.md
- name: Run inference on SeekrFlow (chat, embeddings, rerank, transcription)
  slug: seekr-inference
  url: https://artifacts.apis.io/seekr/skills/seekr-inference.md
- name: Build and run a retrieval-grounded SeekrFlow agent
  slug: seekr-rag-agent
  url: https://artifacts.apis.io/seekr/skills/seekr-rag-agent.md
- name: Seekr
  slug: seekr-seekrflow
  url: https://artifacts.apis.io/seekr/skills/seekr-seekrflow.md
slug: seekr
tags:
- Artificial Intelligence
- Generative AI
- Agents
- LLM
- Fine-Tuning
- Inference
- RAG
- Explainability
- AI Governance
- Model Evaluation
- Observability
- Geospatial Intelligence
- Defense
- Government
- Regulated Industries
- MCP
- Agent-Native
- A2A
website: https://www.seekr.com/
---
