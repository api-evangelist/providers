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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 0
  name: LlamaParse Agentic Access
  operation_count: 244
  slug: llamaparse-agentic-access
  summary_line: 244 operations · 115 acting
api_count: 1
apis:
- description: Managed vector index API for ingesting parsed documents into searchable LlamaCloud indexes. Supports standard (1 credit/page), spreadsheet (2 credits/page), and multi-modal (2 credits/page) indexing m
  name: LlamaCloud Index API
  slug: llamaparse-index-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Agent Data API from LlamaParse — 5 operation(s) for agent data.
  name: LlamaParse Agent Data API
  phrasing_intents:
  - id: get_agent_data_api_v1_beta_agent_data__item_id__get
    intent: Get agent data by ID
    question: How do I read one agent data item by its ID?
  - id: update_agent_data_api_v1_beta_agent_data__item_id__put
    intent: Update an agent data item
    question: How do I overwrite an agent data item's content?
  - id: delete_agent_data_api_v1_beta_agent_data__item_id__delete
    intent: Delete an agent data item
    question: How do I delete one agent data item?
  - id: create_agent_data_api_v1_beta_agent_data_post
    intent: Create agent data
    question: How do I add new agent data for a deployment?
  - id: search_agent_data_api_v1_beta_agent_data__search_post
    intent: Search agent data
    question: How do I find agent data matching a filter?
  - id: aggregate_agent_data_api_v1_beta_agent_data__aggregate_post
    intent: Aggregate agent data
    question: How do I count agent data grouped by a field?
  - id: delete_agent_data_by_query_api_v1_beta_agent_data__delete_post
    intent: Bulk delete agent data by query
    question: How do I bulk delete agent data matching a filter?
  phrasing_ops: 7
  slug: llamaparse-agent-data-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Batch Processing API from LlamaParse — 5 operation(s) for batch processing.
  name: LlamaParse Batch Processing API
  phrasing_intents:
  - id: create_batch_job_api_v1_beta_batch_processing_post
    intent: Start a batch parsing or classification job
    question: How do I parse all documents in a directory in one batch?
  - id: list_batch_jobs_api_v1_beta_batch_processing_get
    intent: List batch processing jobs
    question: Which parsing or classification jobs are running in my organization?
  - id: get_batch_job_status_api_v1_beta_batch_processing__job_id__get
    intent: Get a batch job's progress
    question: What percentage of my batch job has finished?
  - id: list_batch_job_items_api_v1_beta_batch_processing__job_id__items_get
    intent: List items in a batch job
    question: Which files failed in my batch job?
  - id: cancel_batch_job_api_v1_beta_batch_processing__job_id__cancel_post
    intent: Cancel a running batch job
    question: How do I stop a batch job that's taking too long?
  - id: get_item_processing_results_api_v1_beta_batch_processing_items__item_id__processing_results_get
    intent: Get processing results for one item
    question: What did the batch processor do to a specific item?
  phrasing_ops: 6
  slug: llamaparse-batch-processing-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Batches API from LlamaParse — 2 operation(s) for batches.
  name: LlamaParse Batches API
  phrasing_intents:
  - id: create_batch_api_v2_batches_post
    intent: Start a batch parse of a directory
    question: How do I kick off parsing of a whole directory asynchronously?
  - id: list_batches_api_v2_batches_get
    intent: List processing batches
    question: Which file parsing batches have I run in my project?
  - id: get_batch_api_v2_batches__batch_id__get
    intent: Get a batch and its results
    question: What is the status of one of my batches?
  phrasing_ops: 3
  slug: llamaparse-batches-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Beta API from LlamaParse — 32 operation(s) for beta.
  name: LlamaParse Beta API
  phrasing_intents:
  - id: create_classify_job_api_v1_classifier_jobs_post
    intent: Classify files with rules
    question: How do I classify a batch of files with my own rules?
  - id: list_classify_jobs_api_v1_classifier_jobs_get
    intent: List text classification jobs
    question: Which training and inference classification jobs have I submitted?
  - id: get_classify_job_api_v1_classifier_jobs__classify_job_id__get
    intent: Get a classification job
    question: What's the status of one classify job?
  - id: get_classification_job_results_api_v1_classifier_jobs__classify_job_id__results_get
    intent: Get classification job results
    question: Where do I read the results of a classify job?
  - id: list_usage_metrics_api_v1_beta_usage_metrics_get
    intent: List usage metrics
    question: How much has my organization used LlamaParse this month?
  - id: get_agent_data_api_v1_beta_agent_data__item_id__get
    intent: Get agent data by ID
    question: How do I fetch one piece of agent data?
  - id: update_agent_data_api_v1_beta_agent_data__item_id__put
    intent: Update agent data by ID
    question: How do I overwrite an existing agent data record?
  - id: delete_agent_data_api_v1_beta_agent_data__item_id__delete
    intent: Delete agent data by ID
    question: How do I remove one agent data item?
  phrasing_ops: 50
  slug: llamaparse-beta-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Chat API from LlamaParse — 4 operation(s) for chat.
  name: LlamaParse Chat API
  phrasing_intents:
  - id: create_session_api_v1_chat_post
    intent: Start a chat session
    question: How do I start a new chat session?
  - id: list_sessions_api_v1_chat_get
    intent: List chat sessions
    question: Which chat sessions exist in my Llama project?
  - id: get_full_session_api_v1_chat__session_id__get
    intent: Get a chat session's full history
    question: Can I see every message in a chat session?
  - id: delete_session_api_v1_chat__session_id__delete
    intent: Delete a chat session
    question: How do I delete a chat session?
  - id: get_session_summary_api_v1_chat__session_id__summary_get
    intent: Get a chat session summary
    question: Can I get a summary of a chat session?
  - id: stream_messages_api_v1_chat__session_id__messages_stream_post
    intent: Stream a chat turn
    question: How do I send a message to a chat session and stream the agent's response?
  phrasing_ops: 6
  slug: llamaparse-chat-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Classifier API from LlamaParse — 3 operation(s) for classifier.
  name: LlamaParse Classifier API
  phrasing_intents:
  - id: create_classify_job_api_v1_classifier_jobs_post
    intent: Classify files with rules
    question: How do I classify a batch of files with my own rules?
  - id: list_classify_jobs_api_v1_classifier_jobs_get
    intent: List classification jobs
    question: Which classification jobs have I run?
  - id: get_classify_job_api_v1_classifier_jobs__classify_job_id__get
    intent: Get a classification job
    question: Has my classify job finished?
  - id: get_classification_job_results_api_v1_classifier_jobs__classify_job_id__results_get
    intent: Get classification job results
    question: Where do I read the results of a classify job?
  phrasing_ops: 4
  slug: llamaparse-classifier-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Document classification API that categorizes uploaded files by type or content. Available in fast (1 credit/page) and multimodal (2 credits/page) modes; useful for pre-filtering before invoking higher
  name: LlamaParse Classify API
  phrasing_intents:
  - id: create_classify_job_api_v2_classify_post
    intent: Classify a document against rules
    question: How do I classify a document against a set of rules?
  - id: list_classify_jobs_api_v2_classify_get
    intent: List classification jobs
    question: Which classification jobs have I run?
  - id: get_classify_job_api_v2_classify__job_id__get
    intent: Get a classification job
    question: What is the result of a classify job I already submitted?
  - id: cancel_classify_job_api_v2_classify__job_id__cancel_post
    intent: Cancel a classification job
    question: How do I stop a classify job that is still running?
  phrasing_ops: 4
  slug: llamaparse-classify-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Configurations API from LlamaParse — 2 operation(s) for configurations.
  name: LlamaParse Configurations API
  phrasing_intents:
  - id: create_configuration_api_v1_beta_configurations_post
    intent: Create or update a product configuration
    question: How do I set up parameters for a product in a project?
  - id: list_configurations_api_v1_beta_configurations_get
    intent: List product configurations
    question: Which product configurations exist in my project?
  - id: get_configuration_api_v1_beta_configurations__config_id__get
    intent: Get a product configuration
    question: What parameters does a specific configuration have?
  - id: update_configuration_api_v1_beta_configurations__config_id__put
    intent: Update a product configuration
    question: How do I change the parameters of an existing configuration?
  - id: delete_configuration_api_v1_beta_configurations__config_id__delete
    intent: Delete a product configuration
    question: How do I remove a configuration I no longer use?
  phrasing_ops: 5
  slug: llamaparse-configurations-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Data Sinks API from LlamaParse — 2 operation(s) for data sinks.
  name: LlamaParse Data Sinks API
  phrasing_intents:
  - id: list_data_sinks_api_v1_data_sinks_get
    intent: List data sinks
    question: Which data sinks exist in my project?
  - id: create_data_sink_api_v1_data_sinks_post
    intent: Create a data sink
    question: How do I create a new data sink for my project?
  - id: get_data_sink_api_v1_data_sinks__data_sink_id__get
    intent: Get a data sink
    question: What type and component does a specific data sink have?
  - id: update_data_sink_api_v1_data_sinks__data_sink_id__put
    intent: Update a data sink
    question: Can I change the type of an existing data sink?
  - id: delete_data_sink_api_v1_data_sinks__data_sink_id__delete
    intent: Delete a data sink
    question: How do I remove a data sink I no longer use?
  phrasing_ops: 5
  slug: llamaparse-data-sinks-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Data Sources API from LlamaParse — 2 operation(s) for data sources.
  name: LlamaParse Data Sources API
  phrasing_intents:
  - id: list_data_sources_api_v1_data_sources_get
    intent: List data sources in a project
    question: Which data sources are connected to my LlamaParse project?
  - id: create_data_source_api_v1_data_sources_post
    intent: Create a data source
    question: How do I add a new data source to a project?
  - id: get_data_source_api_v1_data_sources__data_source_id__get
    intent: Get a data source
    question: What type and component does a specific data source use?
  - id: update_data_source_api_v1_data_sources__data_source_id__put
    intent: Update a data source
    question: Can I change the component behind an existing data source?
  - id: delete_data_source_api_v1_data_sources__data_source_id__delete
    intent: Delete a data source
    question: How do I remove a data source I no longer need?
  phrasing_ops: 5
  slug: llamaparse-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Directories API from LlamaParse — 2 operation(s) for directories.
  name: LlamaParse Directories API
  phrasing_intents:
  - id: create_directory_api_v1_beta_directories_post
    intent: Create a directory
    question: How do I create a directory to hold files for a batch process?
  - id: list_directories_api_v1_beta_directories_get
    intent: List directories in a project
    question: Which directories exist in my LlamaParse project?
  - id: get_directory_api_v1_beta_directories__directory_id__get
    intent: Get a directory
    question: What are the details of one directory?
  - id: update_directory_api_v1_beta_directories__directory_id__patch
    intent: Update a directory's metadata
    question: Can I rename or redescribe an existing directory?
  - id: delete_directory_api_v1_beta_directories__directory_id__delete
    intent: Delete a directory
    question: How do I permanently delete a directory?
  phrasing_ops: 5
  slug: llamaparse-directories-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Directory Files API from LlamaParse — 4 operation(s) for directory files.
  name: LlamaParse Directory Files API
  phrasing_intents:
  - id: add_directory_file_api_v1_beta_directories__directory_id__files_post
    intent: Add an existing file to a directory
    question: How do I add a file that already exists in storage to a directory?
  - id: list_directory_files_api_v1_beta_directories__directory_id__files_get
    intent: List files in a directory
    question: Which files are in a directory?
  - id: upload_file_to_directory_api_v1_beta_directories__directory_id__files_upload_post
    intent: Upload a file into a directory
    question: How do I upload a file and create its directory entry in one step?
  - id: get_directory_file_api_v1_beta_directories__directory_id__files__directory_file_id__get
    intent: Get a directory file
    question: What metadata is stored on a file in a directory?
  - id: update_directory_file_api_v1_beta_directories__directory_id__files__directory_file_id__patch
    intent: Update a directory file's metadata
    question: How do I rename a file in a directory?
  - id: delete_directory_file_api_v1_beta_directories__directory_id__files__directory_file_id__delete
    intent: Delete a directory file
    question: How do I remove a file from a directory?
  - id: bulk_delete_directory_files_api_v1_beta_directories__directory_id__files_bulk_delete_post
    intent: Delete many files from a directory
    question: How do I delete up to 100 files from a directory at once?
  phrasing_ops: 7
  slug: llamaparse-directory-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Embedding Model Configs API from LlamaParse — 2 operation(s) for embedding model configs.
  name: LlamaParse Embedding Model Configs API
  phrasing_intents:
  - id: list_embedding_model_configs_api_v1_embedding_model_configs_get
    intent: List embedding model configurations
    question: Which embedding model configs are available in my project?
  - id: create_embedding_model_config_api_v1_embedding_model_configs_post
    intent: Create an embedding model configuration
    question: How do I add a new embedding model config to a project?
  - id: update_embedding_model_config_api_v1_embedding_model_configs__embedding_model_config_id__put
    intent: Update an embedding model config
    question: Can I change the embedding settings of an existing config?
  - id: delete_embedding_model_config_api_v1_embedding_model_configs__embedding_model_config_id__delete
    intent: Delete an embedding model config
    question: How do I remove an embedding model configuration?
  phrasing_ops: 4
  slug: llamaparse-embedding-model-configs-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Structured data extraction API that pulls typed JSON output from unstructured documents using developer-defined schemas. Supports cost-effective and agentic tiers; composable with Parse to reduce per-
  name: LlamaParse Extract API
  phrasing_intents:
  - id: validate_extraction_schema_api_v2_extract_schema_validation_post
    intent: Validate a JSON schema for extraction
    question: How do I check that a JSON schema is valid before using it in an extract job?
  - id: generate_extraction_schema_api_v2_extract_schema_generate_post
    intent: Generate an extraction schema from a prompt
    question: Can I get a JSON schema generated from a natural language prompt describing the data I want to extract?
  - id: create_extract_job_api_v2_extract_post
    intent: Extract structured data from a document
    question: How do I extract structured data from a PDF using a saved extraction configuration?
  - id: list_extract_jobs_api_v2_extract_get
    intent: List extraction jobs
    question: Which extraction jobs have run on a particular file?
  - id: get_extract_job_api_v2_extract__job_id__get
    intent: Get an extraction job
    question: What results did a specific extraction job return?
  - id: delete_extract_job_api_v2_extract__job_id__delete
    intent: Delete an extraction job
    question: How do I permanently remove an extraction job and its results?
  - id: cancel_extract_job_api_v2_extract__job_id__cancel_post
    intent: Cancel a running extraction job
    question: How do I stop an extraction job that is still processing?
  phrasing_ops: 7
  slug: llamaparse-extract-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Files API from LlamaParse — 4 operation(s) for files.
  name: LlamaParse Files API
  phrasing_intents:
  - id: list_files_api_v1_beta_files_get
    intent: List uploaded files
    question: Which files have I uploaded to a project?
  - id: upload_file_api_v1_beta_files_post
    intent: Upload a file for parsing
    question: How do I upload a document so it can be parsed or extracted from?
  - id: query_files_api_v1_beta_files_query_post
    intent: Query files with a filter (deprecated)
    question: Is the deprecated file query still supported?
  - id: get_file_api_v1_beta_files__file_id__get
    intent: Get a file's metadata
    question: What metadata is stored for a file I uploaded?
  - id: delete_file_api_v1_beta_files__file_id__delete
    intent: Delete a file
    question: How do I remove a file from my project?
  - id: read_file_content_api_v1_beta_files__file_id__content_get
    intent: Download a file's content
    question: How do I download the content of an uploaded file?
  phrasing_ops: 6
  slug: llamaparse-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Indexes API from LlamaParse — 3 operation(s) for indexes.
  name: LlamaParse Indexes API
  phrasing_intents:
  - id: create_index_api_v1_indexes_post
    intent: Create a searchable index over a directory
    question: How do I make a directory's documents searchable?
  - id: list_indexes_api_v1_indexes_get
    intent: List searchable indexes
    question: Which searchable indexes exist in my project?
  - id: get_index_api_v1_indexes__index_id__get
    intent: Get a searchable index
    question: What is configured on a particular index?
  - id: delete_index_api_v1_indexes__index_id__delete
    intent: Delete a searchable index
    question: How do I delete an index I no longer need?
  - id: sync_index_api_v1_indexes__index_id__sync_post
    intent: Re-sync an existing index
    question: How do I re-parse changed files in an index?
  phrasing_ops: 5
  slug: llamaparse-indexes-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Job Dashboard API from LlamaParse — 1 operation(s) for job dashboard.
  name: LlamaParse Job Dashboard API
  phrasing_intents:
  - id: list_project_job_data_points_api_v1_job_data_points_get
    intent: List job data points for a project
    question: What job data points has my project generated?
  phrasing_ops: 1
  slug: llamaparse-job-dashboard-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The LlamaExtract API from LlamaParse — 16 operation(s) for llamaextract.
  name: LlamaParse LlamaExtract API
  phrasing_intents:
  - id: list_jobs_api_v1_extraction_jobs_get
    intent: List extraction jobs for an agent
    question: Which extraction jobs have run for a given agent?
  - id: run_job_api_v1_extraction_jobs_post
    intent: Run an extraction job on a file
    question: How do I extract data from a file with an extraction agent?
  - id: get_job_api_v1_extraction_jobs__job_id__get
    intent: Get an extraction job
    question: What is the status of a specific extraction job?
  - id: run_job_on_file_api_v1_extraction_jobs_file_post
    intent: Extract from a file in the request body
    question: Can I send a file directly in the request body instead of uploading it first?
  - id: run_batch_jobs_api_v1_extraction_jobs_batch_post
    intent: Run several extraction jobs at once
    question: How do I extract data from many files in one request?
  - id: get_job_result_api_v1_extraction_jobs__job_id__result_get
    intent: Get the result of an extraction job
    question: What data did an extraction job actually return?
  - id: list_extract_runs_api_v1_extraction_runs_get
    intent: List extraction runs for an agent
    question: Which extraction runs have been completed for an agent?
  - id: get_latest_run_from_ui_api_v1_extraction_runs_latest_from_ui_get
    intent: Get the most recent extraction run
    question: What was the latest extraction run for an agent?
  phrasing_ops: 21
  slug: llamaparse-llamaextract-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Organizations API from LlamaParse — 4 operation(s) for organizations.
  name: LlamaParse Organizations API
  phrasing_intents:
  - id: list_organizations_api_v1_organizations_get
    intent: List organizations (v1)
    question: Which organizations does the current user belong to, using the v1 API?
  - id: get_organization_api_v1_organizations__organization_id__get
    intent: Get an organization (v1)
    question: How do I look up one organization by ID with the v1 API?
  - id: list_organizations_api_v2_organizations_get
    intent: List organizations (v2)
    question: Which organizations can the current user access, using the v2 API?
  - id: get_organization_api_v2_organizations__organization_id__get
    intent: Get an organization (v2)
    question: How do I fetch one organization by ID with the v2 API?
  phrasing_ops: 4
  slug: llamaparse-organizations-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Page Figures API from LlamaParse — 4 operation(s) for page figures.
  name: LlamaParse Page Figures API
  phrasing_intents:
  - id: list_file_pages_figures_api_v1_files__id__page_figures_get
    intent: List all figures across a file's pages
    question: How do I get metadata for every figure in a document?
  - id: list_file_page_figures_api_v1_files__id__page_figures__page_index__get
    intent: List figures on one page of a file
    question: Which figures are on a specific page of a document?
  - id: get_file_page_figure_api_v1_files__id__page_figures__page_index___figure_name__get
    intent: Get one figure from a file page
    question: How do I fetch a single figure from a page of a document?
  - id: generate_file_page_figure_presigned_url_api_v1_files__id__page_figures__page_index___figure_name__presigned_url_post
    intent: Generate a presigned URL to read a figure
    question: How do I get a short-lived link to download a figure from a file page?
  phrasing_ops: 4
  slug: llamaparse-page-figures-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Page Screenshots API from LlamaParse — 3 operation(s) for page screenshots.
  name: LlamaParse Page Screenshots API
  phrasing_intents:
  - id: list_file_page_screenshots_api_v1_files__id__page_screenshots_get
    intent: List page screenshots of a file
    question: What screenshots exist for each page of a document?
  - id: get_file_page_screenshot_api_v1_files__id__page_screenshots__page_index__get
    intent: Get one page screenshot of a file
    question: How do I download a single page screenshot from a document?
  - id: generate_file_page_screenshot_presigned_url_api_v1_files__id__page_screenshots__page_index__presigned_url_post
    intent: Get a presigned URL for a page screenshot
    question: How do I get a short-lived link to download a page screenshot?
  phrasing_ops: 3
  slug: llamaparse-page-screenshots-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Parse API from LlamaParse — 5 operation(s) for parse.
  name: LlamaParse Parse API
  phrasing_intents:
  - id: upload_file_multipart_api_v2_parse_upload_post
    intent: Parse a document by uploading it
    question: How do I parse a Word document into structured data?
  - id: parse_file_api_v2_parse_post
    intent: Parse a file by ID or URL
    question: How do I parse a PDF I already uploaded?
  - id: list_parse_jobs_api_v2_parse_get
    intent: List parsing jobs
    question: Which parsing jobs have I run recently?
  - id: list_parse_versions_api_v2_parse_versions_get
    intent: List the parse versions available per tier
    question: Which parse versions can each pricing tier use?
  - id: get_parse_job_api_v2_parse__job_id__get
    intent: Get a parsing job's results
    question: What did my parsing job return?
  - id: cancel_parse_job_api_v2_parse__job_id__cancel_post
    intent: Cancel a parsing job
    question: How do I stop a parsing job that is still running?
  phrasing_ops: 6
  slug: llamaparse-parse-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Parsing API from LlamaParse — 14 operation(s) for parsing.
  name: LlamaParse Parsing API
  phrasing_intents:
  - id: get_job_image_result_api_v1_parsing_job__job_id__result_image__name__get
    intent: Get an image result from a parsing job
    question: How do I fetch a specific image result from a parsing job?
  - id: get_supported_file_extensions_api_v1_parsing_supported_file_extensions_get
    intent: List file extensions a parsing job supports
    question: Which file types can I upload to a parsing job?
  - id: screenshot_api_v1_parsing_screenshot_post
    intent: Take a screenshot of a web page
    question: How do I capture a screenshot of a web page?
  - id: upload_file_api_v1_parsing_upload_post
    intent: Upload a file for parsing
    question: How do I upload a document to be parsed?
  - id: get_job_api_v1_parsing_job__job_id__get
    intent: Get a parsing job
    question: What is the status of a parsing job?
  - id: get_job_parameters_api_v1_parsing_job__job_id__parameters_get
    intent: Get the parameters of a parsing job
    question: What settings were used to run a parsing job?
  - id: get_parsing_job_details_api_v1_parsing_job__job_id__details_get
    intent: Get status, parameters and logs of a parsing job
    question: How do I see a parsing job's status, parameters and telemetry?
  - id: get_job_text_result_api_v1_parsing_job__job_id__result_text_get
    intent: Get the plain text result of a parsing job
    question: How do I get the plain text output of a parsing job?
  phrasing_ops: 14
  slug: llamaparse-parsing-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipeline Data Sources API from LlamaParse — 4 operation(s) for pipeline data sources.
  name: LlamaParse Pipeline Data Sources API
  phrasing_intents:
  - id: list_pipeline_data_sources_api_v1_pipelines__pipeline_id__data_sources_get
    intent: List a pipeline's data sources
    question: Which data sources feed into a pipeline?
  - id: add_data_sources_to_pipeline_api_v1_pipelines__pipeline_id__data_sources_put
    intent: Add data sources to a pipeline
    question: How do I add new sources to a pipeline?
  - id: update_pipeline_data_source_api_v1_pipelines__pipeline_id__data_sources__data_source_id__put
    intent: Update a pipeline data source
    question: How do I change how often a data source syncs?
  - id: sync_pipeline_data_source_api_v1_pipelines__pipeline_id__data_sources__data_source_id__sync_post
    intent: Sync a pipeline data source
    question: How do I pull upstream changes into a pipeline's data sink?
  - id: get_pipeline_data_source_status_api_v1_pipelines__pipeline_id__data_sources__data_source_id__status_get
    intent: Get a pipeline data source's status
    question: Is a pipeline data source currently syncing?
  phrasing_ops: 5
  slug: llamaparse-pipeline-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipeline Files API from LlamaParse — 7 operation(s) for pipeline files.
  name: LlamaParse Pipeline Files API
  phrasing_intents:
  - id: list_pipeline_files2_api_v1_pipelines__pipeline_id__files2_get
    intent: List files in a pipeline (v2)
    question: Which files are in a pipeline with the v2 files endpoint?
  - id: get_pipeline_file_status_counts_api_v1_pipelines__pipeline_id__files_status_counts_get
    intent: Count files by status for a pipeline
    question: How many files in a pipeline are ready, failed or pending?
  - id: get_pipeline_file_status_api_v1_pipelines__pipeline_id__files__file_id__status_get
    intent: Get a file's status in a pipeline
    question: What is the status of one file in a pipeline?
  - id: add_files_to_pipeline_api_api_v1_pipelines__pipeline_id__files_put
    intent: Add files to a pipeline
    question: How do I add files to a pipeline?
  - id: update_pipeline_file_api_v1_pipelines__pipeline_id__files__file_id__put
    intent: Update a file in a pipeline
    question: Can I change the metadata of a file in a pipeline?
  - id: delete_pipeline_file_api_v1_pipelines__pipeline_id__files__file_id__delete
    intent: Delete a file from a pipeline
    question: How do I remove a file from a pipeline?
  - id: import_pipeline_metadata_api_v1_pipelines__pipeline_id__metadata_put
    intent: Import metadata for a pipeline
    question: How do I import metadata for all files in a pipeline?
  - id: delete_pipeline_files_metadata_api_v1_pipelines__pipeline_id__metadata_delete
    intent: Delete metadata for all files in a pipeline
    question: How do I clear metadata for every file in a pipeline?
  phrasing_ops: 9
  slug: llamaparse-pipeline-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipelines API from LlamaParse — 16 operation(s) for pipelines.
  name: LlamaParse Pipelines API
  phrasing_intents:
  - id: search_pipelines_api_v1_pipelines_get
    intent: Search pipelines
    question: Which ingestion pipelines exist in my LlamaCloud organization?
  - id: create_pipeline_api_v1_pipelines_post
    intent: Create a managed ingestion pipeline
    question: How do I set up a new managed ingestion pipeline to connect data sources to a vector store?
  - id: upsert_pipeline_api_v1_pipelines_put
    intent: Upsert a pipeline
    question: How do I create a new ingestion pipeline or update an existing one?
  - id: get_pipeline_api_v1_pipelines__pipeline_id__get
    intent: Get a pipeline
    question: What configuration does a specific pipeline have?
  - id: update_existing_pipeline_api_v1_pipelines__pipeline_id__put
    intent: Update an existing pipeline
    question: How do I change the configuration of a pipeline I already have?
  - id: delete_pipeline_api_v1_pipelines__pipeline_id__delete
    intent: Delete a pipeline and its data
    question: How do I delete a pipeline along with all its files and vector store data?
  - id: get_pipeline_status_api_v1_pipelines__pipeline_id__status_get
    intent: Get a managed pipeline's ingestion status
    question: How many documents has my managed pipeline ingested so far?
  - id: sync_pipeline_api_v1_pipelines__pipeline_id__sync_post
    intent: Trigger an incremental sync
    question: How do I process new and updated documents in a managed pipeline?
  phrasing_ops: 23
  slug: llamaparse-pipelines-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Projects API from LlamaParse — 4 operation(s) for projects.
  name: LlamaParse Projects API
  phrasing_intents:
  - id: list_projects_api_v1_projects_get
    intent: List projects (v1)
    question: How do I list my projects with the v1 API?
  - id: get_project_api_v1_projects__project_id__get
    intent: Get a project (v1)
    question: How do I fetch one project by ID with the v1 API?
  - id: list_projects_api_v2_projects_get
    intent: List projects (v2)
    question: How do I list projects with the v2 API?
  - id: get_project_api_v2_projects__project_id__get
    intent: Get a project (v2)
    question: How do I fetch one project by ID with the v2 API?
  phrasing_ops: 4
  slug: llamaparse-projects-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Retrieval API from LlamaParse — 4 operation(s) for retrieval.
  name: LlamaParse Retrieval API
  phrasing_intents:
  - id: retrieve_api_v1_retrieval_retrieve_post
    intent: Search an index for relevant chunks
    question: How do I find the most relevant chunks of text in an index for a natural-language question?
  - id: find_files_api_v1_retrieval_files_find_post
    intent: Find files by name in an index
    question: How do I find files by name in a document index?
  - id: grep_file_api_v1_retrieval_files_grep_post
    intent: Grep a file's content with a regex
    question: How do I find every line of a parsed file that matches a regex pattern?
  - id: read_file_api_v1_retrieval_files_read_post
    intent: Read a file's parsed content
    question: How do I read the parsed text of a specific file?
  phrasing_ops: 4
  slug: llamaparse-retrieval-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Retrievers API from LlamaParse — 4 operation(s) for retrievers.
  name: LlamaParse Retrievers API
  phrasing_intents:
  - id: create_retriever_api_v1_retrievers_post
    intent: Create a retrieval tool
    question: How do I create a new retrieval tool for a project?
  - id: upsert_retriever_api_v1_retrievers_put
    intent: Upsert a retrieval tool
    question: How do I create or replace a retrieval tool with a name and pipelines?
  - id: list_retrievers_api_v1_retrievers_get
    intent: List retrieval tools
    question: Which retrieval tools are set up in my project?
  - id: get_retriever_api_v1_retrievers__retriever_id__get
    intent: Get a retrieval tool
    question: How do I look up one retrieval tool by ID?
  - id: update_retriever_api_v1_retrievers__retriever_id__put
    intent: Update a retrieval tool
    question: How do I change the pipelines on an existing retrieval tool?
  - id: delete_retriever_api_v1_retrievers__retriever_id__delete
    intent: Delete a retrieval tool
    question: How do I delete a retrieval tool I no longer use?
  - id: retrieve_api_v1_retrievers__retriever_id__retrieve_post
    intent: Retrieve with a retriever
    question: How do I run a query against a named retrieval tool?
  - id: direct_retrieve_api_v1_retrievers_retrieve_post
    intent: Retrieve directly without a retriever
    question: Can I run a query against pipelines without saving a retriever?
  phrasing_ops: 8
  slug: llamaparse-retrievers-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Sheets API from LlamaParse — 3 operation(s) for sheets.
  name: LlamaParse Sheets API
  phrasing_intents:
  - id: create_spreadsheet_job_api_v1_beta_sheets_jobs_post
    intent: Parse a spreadsheet
    question: How do I extract data from a spreadsheet file?
  - id: list_spreadsheet_jobs_api_v1_beta_sheets_jobs_get
    intent: List spreadsheet parsing jobs
    question: Which spreadsheet parsing jobs have run in my organization?
  - id: get_spreadsheet_job_api_v1_beta_sheets_jobs__spreadsheet_job_id__get
    intent: Get a spreadsheet parsing job
    question: What is the status of a spreadsheet parsing job?
  - id: delete_spreadsheet_job_api_v1_beta_sheets_jobs__spreadsheet_job_id__delete
    intent: Delete a spreadsheet parsing job
    question: Can I delete a spreadsheet parsing job and its data?
  - id: get_result_region_api_v1_beta_sheets_jobs__spreadsheet_job_id__regions__region_id__result__region_type__get
    intent: Download an extracted spreadsheet region
    question: How do I download the extracted data from one region of a spreadsheet?
  phrasing_ops: 5
  slug: llamaparse-sheets-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Split API from LlamaParse — 2 operation(s) for split.
  name: LlamaParse Split API
  phrasing_intents:
  - id: create_split_job_api_v1_beta_split_jobs_post
    intent: Split a document into chunks
    question: How do I split a long document into chunks for embedding?
  - id: list_split_jobs_api_v1_beta_split_jobs_get
    intent: List document split jobs
    question: Which document splitting jobs are still pending or processing?
  - id: get_split_job_api_v1_beta_split_jobs__split_job_id__get
    intent: Get a document split job
    question: What is the status of a specific document split job?
  phrasing_ops: 3
  slug: llamaparse-split-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Usage Metrics API from LlamaParse — 1 operation(s) for usage metrics.
  name: LlamaParse Usage Metrics API
  phrasing_intents:
  - id: list_usage_metrics_api_v1_beta_usage_metrics_get
    intent: List usage metrics for an organization
    question: How much has my organization used Llama Platform this month?
  phrasing_ops: 1
  slug: llamaparse-usage-metrics-api
artifact_total: 123
collections:
- collection_type: postman
  name: Llama Platform Agent Data API
  slug: postman-llamaparse-agent-data-api
- collection_type: postman
  name: Llama Platform Agent Data Batch Processing API
  slug: postman-llamaparse-batch-processing-api
- collection_type: postman
  name: Llama Platform Agent Data Batches API
  slug: postman-llamaparse-batches-api
- collection_type: postman
  name: Llama Platform Agent Data Beta API
  slug: postman-llamaparse-beta-api
- collection_type: postman
  name: Llama Platform Agent Data Chat API
  slug: postman-llamaparse-chat-api
- collection_type: postman
  name: Llama Platform Agent Data Classifier API
  slug: postman-llamaparse-classifier-api
- collection_type: postman
  name: Llama Platform Agent Data Classify API
  slug: postman-llamaparse-classify-api
- collection_type: postman
  name: Llama Platform Agent Data Configurations API
  slug: postman-llamaparse-configurations-api
- collection_type: postman
  name: Llama Platform Agent Data Data Sinks API
  slug: postman-llamaparse-data-sinks-api
- collection_type: postman
  name: Llama Platform Agent Data Data Sources API
  slug: postman-llamaparse-data-sources-api
- collection_type: postman
  name: Llama Platform Agent Data Directories API
  slug: postman-llamaparse-directories-api
- collection_type: postman
  name: Llama Platform Agent Data Directory Files API
  slug: postman-llamaparse-directory-files-api
- collection_type: postman
  name: Llama Platform Agent Data Embedding Model Configs API
  slug: postman-llamaparse-embedding-model-configs-api
- collection_type: postman
  name: Llama Platform Agent Data Extract API
  slug: postman-llamaparse-extract-api
- collection_type: postman
  name: Llama Platform Agent Data Files API
  slug: postman-llamaparse-files-api
- collection_type: postman
  name: Llama Platform Agent Data Indexes API
  slug: postman-llamaparse-indexes-api
- collection_type: postman
  name: Llama Platform Agent Data Job Dashboard API
  slug: postman-llamaparse-job-dashboard-api
- collection_type: postman
  name: Llama Platform Agent Data LlamaExtract API
  slug: postman-llamaparse-llamaextract-api
- collection_type: postman
  name: Llama Platform Agent Data Organizations API
  slug: postman-llamaparse-organizations-api
- collection_type: postman
  name: Llama Platform Agent Data Page Figures API
  slug: postman-llamaparse-page-figures-api
- collection_type: postman
  name: Llama Platform Agent Data Page Screenshots API
  slug: postman-llamaparse-page-screenshots-api
- collection_type: postman
  name: Llama Platform Agent Data Parse API
  slug: postman-llamaparse-parse-api
- collection_type: postman
  name: Llama Platform Agent Data Parsing API
  slug: postman-llamaparse-parsing-api
- collection_type: postman
  name: Llama Platform Agent Data Pipeline Data Sources API
  slug: postman-llamaparse-pipeline-data-sources-api
- collection_type: postman
  name: Llama Platform Agent Data Pipeline Files API
  slug: postman-llamaparse-pipeline-files-api
- collection_type: postman
  name: Llama Platform Agent Data Pipelines API
  slug: postman-llamaparse-pipelines-api
- collection_type: postman
  name: Llama Platform Agent Data Projects API
  slug: postman-llamaparse-projects-api
- collection_type: postman
  name: Llama Platform Agent Data Retrieval API
  slug: postman-llamaparse-retrieval-api
- collection_type: postman
  name: Llama Platform Agent Data Retrievers API
  slug: postman-llamaparse-retrievers-api
- collection_type: postman
  name: Llama Platform Agent Data Sheets API
  slug: postman-llamaparse-sheets-api
- collection_type: postman
  name: Llama Platform Agent Data Split API
  slug: postman-llamaparse-split-api
- collection_type: postman
  name: Llama Platform Agent Data Usage Metrics API
  slug: postman-llamaparse-usage-metrics-api
- collection_type: postman
  name: Llama Platform Agent Data V2 API
  slug: postman-llamaparse-v2-api
- collection_type: open
  name: Llama Platform Agent Data API
  slug: open-llamaparse-agent-data-api
- collection_type: open
  name: Llama Platform Agent Data Batch Processing API
  slug: open-llamaparse-batch-processing-api
- collection_type: open
  name: Llama Platform Agent Data Batches API
  slug: open-llamaparse-batches-api
- collection_type: open
  name: Llama Platform Agent Data Beta API
  slug: open-llamaparse-beta-api
- collection_type: open
  name: Llama Platform Agent Data Chat API
  slug: open-llamaparse-chat-api
- collection_type: open
  name: Llama Platform Agent Data Classifier API
  slug: open-llamaparse-classifier-api
- collection_type: open
  name: Llama Platform Agent Data Classify API
  slug: open-llamaparse-classify-api
- collection_type: open
  name: Llama Platform Agent Data Configurations API
  slug: open-llamaparse-configurations-api
- collection_type: open
  name: Llama Platform Agent Data Data Sinks API
  slug: open-llamaparse-data-sinks-api
- collection_type: open
  name: Llama Platform Agent Data Data Sources API
  slug: open-llamaparse-data-sources-api
- collection_type: open
  name: Llama Platform Agent Data Directories API
  slug: open-llamaparse-directories-api
- collection_type: open
  name: Llama Platform Agent Data Directory Files API
  slug: open-llamaparse-directory-files-api
- collection_type: open
  name: Llama Platform Agent Data Embedding Model Configs API
  slug: open-llamaparse-embedding-model-configs-api
- collection_type: open
  name: Llama Platform Agent Data Extract API
  slug: open-llamaparse-extract-api
- collection_type: open
  name: Llama Platform Agent Data Files API
  slug: open-llamaparse-files-api
- collection_type: open
  name: Llama Platform Agent Data Indexes API
  slug: open-llamaparse-indexes-api
- collection_type: open
  name: Llama Platform Agent Data Job Dashboard API
  slug: open-llamaparse-job-dashboard-api
- collection_type: open
  name: Llama Platform Agent Data LlamaExtract API
  slug: open-llamaparse-llamaextract-api
- collection_type: open
  name: Llama Platform Agent Data Organizations API
  slug: open-llamaparse-organizations-api
- collection_type: open
  name: Llama Platform Agent Data Page Figures API
  slug: open-llamaparse-page-figures-api
- collection_type: open
  name: Llama Platform Agent Data Page Screenshots API
  slug: open-llamaparse-page-screenshots-api
- collection_type: open
  name: Llama Platform Agent Data Parse API
  slug: open-llamaparse-parse-api
- collection_type: open
  name: Llama Platform Agent Data Parsing API
  slug: open-llamaparse-parsing-api
- collection_type: open
  name: Llama Platform Agent Data Pipeline Data Sources API
  slug: open-llamaparse-pipeline-data-sources-api
- collection_type: open
  name: Llama Platform Agent Data Pipeline Files API
  slug: open-llamaparse-pipeline-files-api
- collection_type: open
  name: Llama Platform Agent Data Pipelines API
  slug: open-llamaparse-pipelines-api
- collection_type: open
  name: Llama Platform Agent Data Projects API
  slug: open-llamaparse-projects-api
- collection_type: open
  name: Llama Platform Agent Data Retrieval API
  slug: open-llamaparse-retrieval-api
- collection_type: open
  name: Llama Platform Agent Data Retrievers API
  slug: open-llamaparse-retrievers-api
- collection_type: open
  name: Llama Platform Agent Data Sheets API
  slug: open-llamaparse-sheets-api
- collection_type: open
  name: Llama Platform Agent Data Split API
  slug: open-llamaparse-split-api
- collection_type: open
  name: Llama Platform Agent Data Usage Metrics API
  slug: open-llamaparse-usage-metrics-api
- collection_type: open
  name: Llama Platform Agent Data V2 API
  slug: open-llamaparse-v2-api
common:
- group: other
  href: https://artifacts.apis.io/llamaparse/capabilities/llamaparse-capability-edges.yml
  title: LlamaParse Business Capability Map
  type: CapabilityMap
  url: capabilities/llamaparse-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/run-llama/llama-parse-py/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/run-llama/llama-parse-py/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/run-llama/llama-parse-py/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/run-llama/llama-parse-py/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/run-llama/llama-parse-py/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/llamaparse/overview
- group: agent
  href: https://artifacts.apis.io/llamaparse/agentic-access/llamaparse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llamaparse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/llamaparse/security/llamaparse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llamaparse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/llamaparse/authentication/llamaparse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llamaparse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.llamaindex.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.llamaindex.ai/llamaparse/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.llamaindex.ai/llamaparse/parse/guides/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-llama
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/run-llama/llama-parse-py
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/run-llama/llama-cloud-ts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/llamaindex
- group: other
  title: ''
  type: X
  url: https://twitter.com/llama_index
- group: company
  title: ''
  type: Blog
  url: https://www.llamaindex.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.llamaindex.ai/python/framework/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.llamaindex.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://llamaindex.statuspage.io/
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/llama-cloud/
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://www.npmjs.com/package/@llamaindex/llama-cloud
- group: commercial
  href: https://artifacts.apis.io/llamaparse/plans/llamaparse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llamaparse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llamaparse/rate-limits/llamaparse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llamaparse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llamaparse/finops/llamaparse-finops.yml
  title: ''
  type: FinOps
  url: finops/llamaparse-finops.yml
- group: docs
  href: https://artifacts.apis.io/llamaparse/openapi/_original/llamaparse-llamacloud-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/llamaparse-llamacloud-openapi.yml
- group: design
  href: https://artifacts.apis.io/llamaparse/vocabulary/llamaparse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llamaparse-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llamaparse/json-ld/llamaparse-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/llamaparse-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/llamaparse/terms/llamaparse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llamaparse-terms-of-service.yml
created: '2026-06-12'
description: 'LlamaParse is an enterprise document parsing and AI pipeline platform from LlamaIndex that converts complex PDFs, Office files, and 130+ document formats into LLM-ready structured outputs. The platform offers six composable products under a single API key: Parse (agentic OCR), Extract (structured data extraction), Classify, Split, Sheets, and Index. Parse supports tier-based processing from fast and cost-effective modes to advanced agentic and agentic-plus tiers that preserve tables, figures, and layout for high-fidelity RAG and document AI workflows. Developers access the platform through Python and TypeScript SDKs or directly via the LlamaCloud REST API, with EU-region hosting available.'
examples:
- key_count: 4
  name: LlamaParse Classify Job Response
  slug: llamaparse-classify-job-response
- key_count: 4
  name: LlamaParse Extract Job Request
  slug: llamaparse-extract-job-request
- key_count: 5
  name: LlamaParse Parse Upload Request
  slug: llamaparse-parse-upload-request
finops:
- has_sources: true
  method: derived
  name: LlamaParse Finops
  primary_unit: subscription
  service_category: ''
  slug: llamaparse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llamaparse.png
json_schemas:
- name: BatchJobCreateRequest
  property_count: 5
  slug: llamaparse-batchjobcreaterequest
- name: BatchJobResponse
  property_count: 17
  slug: llamaparse-batchjobresponse
- name: Body_upload_file_api_v1_parsing_upload_post
  property_count: 113
  slug: llamaparse-body-upload-file-api-v1-parsing-upload-post
- name: ClassifyJob
  property_count: 12
  slug: llamaparse-classifyjob
- name: ClassifyJobCreate
  property_count: 5
  slug: llamaparse-classifyjobcreate
- name: ClassifyJobResults
  property_count: 3
  slug: llamaparse-classifyjobresults
- name: ExtractJob
  property_count: 6
  slug: llamaparse-extractjob
- name: ExtractJobCreate
  property_count: 6
  slug: llamaparse-extractjobcreate
- name: ExtractResultset
  property_count: 4
  slug: llamaparse-extractresultset
- name: SplitCreateRequest
  property_count: 3
  slug: llamaparse-splitcreaterequest
- name: SplitJobResponse
  property_count: 11
  slug: llamaparse-splitjobresponse
- name: SplitResultResponse
  property_count: 1
  slug: llamaparse-splitresultresponse
jsonld:
- class_count: 47
  name: Llamaparse Context
  property_count: 21
  slug: llamaparse-context
layout: provider
modified: '2026-06-12'
name: LlamaParse
nav: Providers
network: true
overview: 'LlamaParse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Agent Data API, Batch Processing API, Batches API, and 30 more. Tagged areas include Document Parsing, OCR, PDF, LLM, and RAG.


  The LlamaParse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LlamaParse''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, and 25 more developer resources.'
plans:
- name: LlamaParse Plans Pricing
  plan_count: 4
  slug: llamaparse-plans-pricing
- name: LlamaParse Price Estimates
  plan_count: 0
  slug: llamaparse-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: LlamaParse Rate Limits
  slug: llamaparse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LlamaParse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: llamaparse-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: base
      contribution: 3.58
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.6
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 23.5
    contract_quality: 59.9
    developer_ergonomics: 43.0
    discoverability: 73.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 85.0
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/llamaparse/llamaparse-2026-06-20T184622.png
security:
- kind: authentication
  name: LlamaParse Authentication
  slug: llamaparse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LlamaParse Domain Security
  slug: llamaparse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llamaparse
tags:
- Document Parsing
- OCR
- PDF
- LLM
- RAG
- Artificial Intelligence
- Document Intelligence
- Structured Data Extraction
website: https://www.llamaindex.ai/
---
