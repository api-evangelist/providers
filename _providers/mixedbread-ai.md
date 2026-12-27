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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Mixedbread Agentic Access
  operation_count: 93
  slug: mixedbread-ai-agentic-access
  summary_line: 93 operations · 52 acting · 1 human-in-the-loop
api_count: 13
apis:
- description: The primary Mixedbread REST API providing embeddings, rerankers, stores, and more.
  name: Mixedbread Main API
  slug: mixedbread-ai-main-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The admin API from Mixedbread — 1 operation(s) for admin.
  name: Mixedbread Admin API
  phrasing_intents:
  - id: reingest_all_stores
    intent: Reingest all files in a store
    question: How do I force a full reindex of every file in a store?
  phrasing_ops: 1
  slug: mixedbread-ai-admin-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The api_keys API from Mixedbread — 4 operation(s) for api_keys.
  name: Mixedbread API Keys API
  phrasing_intents:
  - id: list_api_keys
    intent: List my API keys
    question: Which API keys have I created?
  - id: create_api_key
    intent: Create an API key
    question: How do I generate a new API key?
  - id: retrieve_api_key
    intent: Get an API key's details
    question: What scope and expiry does a particular API key have?
  - id: delete_api_key
    intent: Delete an API key
    question: How do I permanently delete an API key?
  - id: update_api_key
    intent: Rename or expire an API key
    question: Can I rename an existing API key?
  - id: revoke_api_key
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working?
  - id: reroll_api_key
    intent: Rotate an API key's secret
    question: How do I rotate an API key so the old secret stops working?
  phrasing_ops: 7
  slug: mixedbread-ai-api-keys-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The data_sources API from Mixedbread — 6 operation(s) for data_sources.
  name: Mixedbread Data Sources API
  phrasing_intents:
  - id: list_data_sources
    intent: List data sources
    question: Which data sources are connected to my account?
  - id: create_data_source
    intent: Create a data source
    question: How do I add a new data source?
  - id: get_data_source
    intent: Get a data source
    question: What type and auth settings does a data source have?
  - id: update_data_source
    intent: Update a data source
    question: Can I rename an existing data source?
  - id: delete_data_source
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: authorize_data_source
    intent: Start OAuth2 for a data source
    question: How do I connect a data source with OAuth2?
  - id: oauth2_callback
    intent: Complete OAuth2 authorization
    question: Where does the OAuth2 callback send the authorization code?
  - id: list_connectors
    intent: List connectors for a data source
    question: Which connectors are attached to a data source?
  phrasing_ops: 12
  slug: mixedbread-ai-data-sources-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Embeddings API from Mixedbread — 1 operation(s) for embeddings.
  name: Mixedbread Embeddings API
  phrasing_intents:
  - id: create_embeddings
    intent: Create text and image embeddings
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: mixedbread-ai-embeddings-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The extractions API from Mixedbread — 6 operation(s) for extractions.
  name: Mixedbread Extractions API
  phrasing_intents:
  - id: create_extraction_job
    intent: Start an extraction job on a file
    question: How do I extract structured data from a file with a JSON schema?
  - id: retrieve_extraction_job
    intent: Get the result of an extraction job
    question: Did my extraction job finish, and what did it return?
  - id: create_schema
    intent: Create a JSON schema for extraction
    question: How do I define the structure of data I want to extract?
  - id: enhance_schema
    intent: Improve a schema's descriptions for extraction
    question: Can I make an existing schema easier to extract from by enriching its descriptions?
  - id: validate_schema
    intent: Validate a JSON schema
    question: Is my JSON schema valid before I use it for extraction?
  - id: extract_content
    intent: Extract content from a text string
    question: Can I extract structured data from plain text without a file?
  phrasing_ops: 6
  slug: mixedbread-ai-extractions-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The files API from Mixedbread — 7 operation(s) for files.
  name: Mixedbread Files API
  phrasing_intents:
  - id: list_files
    intent: List my uploaded files
    question: Which files have I uploaded to Mixedbread?
  - id: create_file
    intent: Upload a file
    question: How do I upload a document for embedding?
  - id: list_multipart_uploads
    intent: List in-progress multipart uploads
    question: Which large file uploads are still in progress?
  - id: create_multipart_upload
    intent: Start a multipart upload
    question: How do I upload a large file in parts?
  - id: complete_multipart_upload
    intent: Finish a multipart upload
    question: How do I turn uploaded parts into a file?
  - id: abort_multipart_upload
    intent: Abort a multipart upload
    question: How do I cancel a large file upload?
  - id: get_multipart_upload
    intent: Get a multipart upload's details
    question: What parts are still missing from my multipart upload?
  - id: retrieve_file
    intent: Get a file's details
    question: What are the details of a specific file?
  phrasing_ops: 11
  slug: mixedbread-ai-files-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The parsing API from Mixedbread — 2 operation(s) for parsing.
  name: Mixedbread Parsing API
  phrasing_intents:
  - id: list_parsing_jobs
    intent: List parsing jobs
    question: Which parsing jobs have I started?
  - id: create_parsing_job
    intent: Start parsing a file
    question: How do I parse a document I uploaded?
  - id: retrieve_parsing_job
    intent: Get the result of a parsing job
    question: What did my parsing job extract?
  - id: delete_parsing_job
    intent: Delete a parsing job
    question: Can I permanently delete a parsing job?
  - id: cancel_parsing_job
    intent: Cancel a parsing job
    question: How do I stop a parsing job that is still running?
  phrasing_ops: 5
  slug: mixedbread-ai-parsing-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Reranking API from Mixedbread — 1 operation(s) for reranking.
  name: Mixedbread Reranking API
  phrasing_intents:
  - id: rerank
    intent: Rerank documents for a query
    question: How do I rerank a batch of documents against a search query?
  phrasing_ops: 1
  slug: mixedbread-ai-reranking-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  conformant_ops: 0
  description: The schemas API from Mixedbread — 1 operation(s) for schemas.
  name: Mixedbread Schemas API
  phrasing_intents:
  - id: get_mxbai_json_schema
    intent: Get the mxbai JSON schema
    question: Where can I get the mxbai JSON schema?
  phrasing_ops: 1
  slug: mixedbread-ai-schemas-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The buckets API from Mixedbread, for buckets.
  name: Mixedbread Buckets API
  phrasing_intents:
  - id: list_buckets
    intent: List connected storage buckets
    question: Which storage buckets are connected to my organization?
  - id: create_bucket
    intent: Attach a customer-owned storage bucket
    question: How do I connect my own S3 or Azure Blob bucket to Mixedbread?
  - id: rotate_bucket_credentials
    intent: Rotate access credentials for a bucket
    question: How do I rotate the access key on a bucket I attached?
  - id: validate_bucket
    intent: Re-run the access check on a bucket
    question: My bucket was marked error — how do I re-run the access check?
  phrasing_ops: 4
  slug: mixedbread-ai-buckets-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The events API from Mixedbread, for events.
  name: Mixedbread Events API
  phrasing_intents:
  - id: list_events
    intent: List events across stores
    question: How do I see every search and ingestion event across all stores?
  - id: get_event_metrics
    intent: Aggregate events into time buckets
    question: How many files and chunks were ingested per hour?
  phrasing_ops: 2
  slug: mixedbread-ai-events-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The integrations API from Mixedbread, for integrations.
  name: Mixedbread Integrations API
  phrasing_intents:
  - id: list_integration_providers
    intent: List supported integration providers
    question: Which connectors like Gmail, Google Drive, Slack and Granola can I connect?
  - id: list_integration_installations
    intent: List connected accounts
    question: Which Gmail, Google Drive, Slack and Granola accounts are connected?
  - id: list_data_source_installations
    intent: List connected data sources
    question: Which data sources are connected across all my providers?
  - id: get_integration_installation
    intent: Describe a connected account
    question: Which provider and store does a connected account feed?
  - id: disconnect_integration_installation
    intent: Disconnect a connected account
    question: How do I stop a connected account's syncs?
  - id: list_integration_installation_resources
    intent: List what a connected account can sync
    question: Which labels, folders, files, conversations or notes can a connected account sync?
  - id: update_integration_installation_resources
    intent: Set which resources sync into the store
    question: How do I choose which emails, files or notes sync into my store?
  - id: list_integration_installation_failed_resources
    intent: List resources whose sync failed
    question: Which resources failed to sync in a connected account?
  phrasing_ops: 83
  slug: mixedbread-ai-integrations-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Mxbai Omni API from Mixedbread, for mxbai omni.
  name: Mixedbread Mxbai Omni API
  phrasing_intents:
  - id: info
    intent: Get service information
    question: What name and version does the service report?
  phrasing_ops: 1
  slug: mixedbread-ai-mxbai-omni-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The responses API from Mixedbread, for responses.
  name: Mixedbread Responses API
  phrasing_intents:
  - id: retrieve_response
    intent: Get a generated response
    question: How do I fetch a response I generated earlier?
  - id: delete_response
    intent: Delete a generated response
    question: How do I delete a response I generated?
  - id: list_response_input_items
    intent: List the input items behind a response
    question: Which inputs did my response use?
  - id: create_response
    intent: Generate a response from input
    question: How do I generate a response from a prompt?
  phrasing_ops: 4
  slug: mixedbread-ai-responses-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The trace_destinations API from Mixedbread, for trace_destinations.
  name: Mixedbread Trace Destinations API
  phrasing_intents:
  - id: list_trace_destinations
    intent: List trace destinations
    question: Which OpenTelemetry backends are my agent traces being sent to?
  - id: create_trace_destination
    intent: Send agent traces to an OpenTelemetry backend
    question: How do I send my agent's traces to a Langfuse project?
  - id: retrieve_trace_destination
    intent: Get a trace destination
    question: Why did my last trace export to a destination fail?
  - id: delete_trace_destination
    intent: Stop exporting to a trace destination
    question: How do I stop sending traces to a destination?
  - id: update_trace_destination
    intent: Change a trace destination
    question: Can I rotate the credentials of a trace destination?
  phrasing_ops: 5
  slug: mixedbread-ai-trace-destinations-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Billing API from Mixedbread, for billing.
  name: Mixedbread Billing API
  phrasing_intents:
  - id: get_billing_summary
    intent: Get a billing summary
    question: What does my overall billing summary look like?
  - id: list_store_cost_info
    intent: List store cost information
    question: Which of my stores have the highest costs?
  - id: get_store_cost_histogram
    intent: Get a store's cost histogram
    question: How have my costs for one store changed over time?
  - id: get_parsing_cost_histogram
    intent: Get a parsing cost histogram
    question: What does my parsing cost histogram look like?
  - id: get_cost_breakdown
    intent: Break down costs by store
    question: Which stores cost the most in a given month?
  phrasing_ops: 5
  slug: mixedbread-ai-billing-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Chat Completions API from Mixedbread, for chat completions.
  name: Mixedbread Chat Completions API
  phrasing_intents:
  - id: list_chat_completions
    intent: List my chat completions
    question: Which of my chat completions are stored?
  - id: create_chat_completion
    intent: Chat with a model
    question: How do I send a chat message to a model and get a reply?
  - id: retrieve_chat_completion
    intent: Get a chat completion
    question: What did the model say in a particular chat completion?
  - id: delete_chat_completion
    intent: Delete a chat completion and its conversation
    question: How do I delete a chat completion and every turn in its conversation?
  - id: list_chat_completion_turns
    intent: List the turns of a conversation
    question: What turns make up a stored chat completion?
  - id: list_chat_completion_messages
    intent: List the messages of a stored chat completion
    question: Which messages were sent in a stored chat completion?
  - id: close_chat_completion_transcript
    intent: Close a stored completion transcript
    question: How do I close a stored completion transcript with an answer?
  phrasing_ops: 7
  slug: mixedbread-ai-chat-completions-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The deprecated_vector_stores API from Mixedbread, for deprecated_vector_stores.
  name: Mixedbread Deprecated Vector Stores API
  phrasing_intents:
  - id: create_vector_store_file
    intent: Upload a file to a deprecated vector store
    question: How do I add a file to a vector store using the deprecated endpoint?
  - id: list_vector_store_files
    intent: List files in a deprecated vector store
    question: Which files are in my old vector store?
  - id: list_vector_store_files_with_metadata_filter
    intent: List files in a deprecated vector store
    question: Which documents are in a vector store that match certain metadata?
  - id: retrieve_vector_store_file
    intent: Get a file from a deprecated vector store
    question: How do I fetch one file from a deprecated vector store?
  - id: delete_vector_store_file
    intent: Delete a file from a deprecated vector store
    question: How do I remove a file from a deprecated vector store?
  - id: deprecated_create_search_rule
    intent: Create a search rule on a deprecated vector store
    question: How do I create a search rule on a deprecated vector store?
  - id: deprecated_retrieve_search_rule
    intent: Get a search rule from a deprecated vector store
    question: How do I read one search rule from a deprecated vector store?
  - id: deprecated_update_search_rule
    intent: Update a search rule on a deprecated vector store
    question: How do I change an existing search rule on a deprecated vector store?
  phrasing_ops: 17
  slug: mixedbread-ai-deprecated-vector-stores-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Stores API from Mixedbread, for stores.
  name: Mixedbread Stores API
  phrasing_intents:
  - id: list_store_events
    intent: List events for a store
    question: What events have happened in my store recently?
  - id: get_store_event_histogram
    intent: Chart a store's events over time
    question: How many events did my store have each day last month?
  - id: create_store_file
    intent: Upload a file to a store
    question: How do I upload a PDF into a vector store?
  - id: list_store_files
    intent: List files in a store (deprecated)
    question: Is there a deprecated way to list files in a store by status?
  - id: upload_store_file
    intent: Upload a file into a store
    question: How do I upload a file into a store for indexing?
  - id: list_store_files_with_metadata_filter
    intent: List files in a store with metadata filtering
    question: Which files in a store match a metadata filter?
  - id: retrieve_store_file
    intent: Get a file from a store
    question: How do I fetch one file from a vector store?
  - id: update_store_file
    intent: Update a file's metadata in a store
    question: How do I change the metadata on a file in a store?
  phrasing_ops: 28
  slug: mixedbread-ai-stores-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Completions API from Mixedbread, for completions.
  name: Mixedbread Completions API
  phrasing_intents:
  - id: create_chat_completion
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: mixedbread-ai-completions-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Mixedbread Embeddings API API from Mixedbread, for mixedbread embeddings api.
  name: Mixedbread Mixedbread Embeddings API
  phrasing_intents:
  - id: info
    intent: Get service information
    question: What name and version does the Mixedbread service report?
  phrasing_ops: 1
  slug: mixedbread-ai-mixedbread-embeddings-api-api
artifact_total: 112
collections:
- collection_type: postman
  name: Mixedbread admin API
  slug: postman-mixedbread-ai-admin-api
- collection_type: postman
  name: Mixedbread admin api_keys API
  slug: postman-mixedbread-ai-api-keys-api
- collection_type: postman
  name: Mixedbread admin billing API
  slug: postman-mixedbread-ai-billing-api
- collection_type: postman
  name: Mixedbread admin completions API
  slug: postman-mixedbread-ai-completions-api
- collection_type: postman
  name: Mixedbread admin data_sources API
  slug: postman-mixedbread-ai-data-sources-api
- collection_type: postman
  name: Mixedbread admin deprecated_vector_stores API
  slug: postman-mixedbread-ai-deprecated-vector-stores-api
- collection_type: postman
  name: Mixedbread admin Embeddings API
  slug: postman-mixedbread-ai-embeddings-api
- collection_type: postman
  name: Mixedbread admin extractions API
  slug: postman-mixedbread-ai-extractions-api
- collection_type: postman
  name: Mixedbread admin files API
  slug: postman-mixedbread-ai-files-api
- collection_type: postman
  name: Mixedbread admin Mixedbread Embeddings API API
  slug: postman-mixedbread-ai-mixedbread-embeddings-api-api
- collection_type: postman
  name: Mixedbread admin parsing API
  slug: postman-mixedbread-ai-parsing-api
- collection_type: postman
  name: Mixedbread admin Reranking API
  slug: postman-mixedbread-ai-reranking-api
- collection_type: postman
  name: Mixedbread admin schemas API
  slug: postman-mixedbread-ai-schemas-api
- collection_type: postman
  name: Mixedbread admin stores API
  slug: postman-mixedbread-ai-stores-api
- collection_type: open
  name: Mixedbread Admin API
  slug: open-mixedbread-admin-api
- collection_type: open
  name: Mixedbread admin API
  slug: open-mixedbread-ai-admin-api
- collection_type: open
  name: Mixedbread admin api_keys API
  slug: open-mixedbread-ai-api-keys-api
- collection_type: open
  name: Mixedbread admin billing API
  slug: open-mixedbread-ai-billing-api
- collection_type: open
  name: Mixedbread admin completions API
  slug: open-mixedbread-ai-completions-api
- collection_type: open
  name: Mixedbread admin data_sources API
  slug: open-mixedbread-ai-data-sources-api
- collection_type: open
  name: Mixedbread admin deprecated_vector_stores API
  slug: open-mixedbread-ai-deprecated-vector-stores-api
- collection_type: open
  name: Mixedbread admin Embeddings API
  slug: open-mixedbread-ai-embeddings-api
- collection_type: open
  name: Mixedbread admin extractions API
  slug: open-mixedbread-ai-extractions-api
- collection_type: open
  name: Mixedbread admin files API
  slug: open-mixedbread-ai-files-api
- collection_type: open
  name: Mixedbread admin Mixedbread Embeddings API API
  slug: open-mixedbread-ai-mixedbread-embeddings-api-api
- collection_type: open
  name: Mixedbread admin parsing API
  slug: open-mixedbread-ai-parsing-api
- collection_type: open
  name: Mixedbread admin Reranking API
  slug: open-mixedbread-ai-reranking-api
- collection_type: open
  name: Mixedbread admin schemas API
  slug: open-mixedbread-ai-schemas-api
- collection_type: open
  name: Mixedbread admin stores API
  slug: open-mixedbread-ai-stores-api
- collection_type: open
  name: Mixedbread API Keys API
  slug: open-mixedbread-api-keys-api
- collection_type: open
  name: Mixedbread Billing API
  slug: open-mixedbread-billing-api
- collection_type: open
  name: Mixedbread Chat Completions API
  slug: open-mixedbread-completions-api
- collection_type: open
  name: Mixedbread Data Sources API
  slug: open-mixedbread-data-sources-api
- collection_type: open
  name: Mixedbread Embeddings API
  slug: open-mixedbread-embeddings-api
- collection_type: open
  name: Mixedbread Extractions API
  slug: open-mixedbread-extractions-api
- collection_type: open
  name: Mixedbread Files API
  slug: open-mixedbread-files-api
- collection_type: open
  name: Mixedbread Parsing API
  slug: open-mixedbread-parsing-api
- collection_type: open
  name: Mixedbread Reranking API
  slug: open-mixedbread-reranking-api
- collection_type: open
  name: Mixedbread Schemas API
  slug: open-mixedbread-schemas-api
- collection_type: open
  name: Mixedbread Stores API
  slug: open-mixedbread-stores-api
common:
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/rules/mixedbread-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mixedbread-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/rules/mixedbread-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mixedbread-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/vocabulary/mixedbread-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mixedbread-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/data-model/mixedbread-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mixedbread-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mixedbread-ai/changelog/mixedbread-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mixedbread-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/errors/mixedbread-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mixedbread-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mixedbread-ai/conformance/mixedbread-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mixedbread-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mixedbread-ai/overlays/mixedbread-ai-mixedbread-embeddings-api-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mixedbread-ai-mixedbread-embeddings-api-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/llms/mixedbread-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mixedbread-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/mcp/mixedbread-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mixedbread-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/well-known/mixedbread-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mixedbread-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mixedbread-ai/hosts/mixedbread-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mixedbread-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mixedbread-ai/integrations/mixedbread-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mixedbread-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mixedbread-ai/vendors/mixedbread-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mixedbread-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mixedbread-ai/packages/mixedbread-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mixedbread-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mixedbread.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mixedbread.com/pages/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mixedbread.com/press
- group: start
  title: ''
  type: Login
  url: https://www.platform.mixedbread.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mixedbread.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mixedbread.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.mixedbread.com/api-reference/endpoints/stores/events/list-store-events
- group: other
  href: https://artifacts.apis.io/mixedbread-ai/capabilities/mixedbread-ai-capability-edges.yml
  title: Mixedbread Business Capability Map
  type: CapabilityMap
  url: capabilities/mixedbread-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixedbread.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mixedbread/overview
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/agentic-access/mixedbread-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mixedbread-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mixedbread-ai/security/mixedbread-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixedbread-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mixedbread-ai/authentication/mixedbread-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mixedbread-ai-authentication.yml
- group: start
  title: Mixedbread Home
  type: Portal
  url: https://www.mixedbread.com/
- group: docs
  title: Mixedbread Docs
  type: Documentation
  url: https://www.mixedbread.com/docs
- group: docs
  title: API Reference
  type: Documentation
  url: https://www.mixedbread.com/api-reference
- group: start
  title: Mixedbread Platform
  type: Signup
  url: https://platform.mixedbread.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.mixedbread.com/pricing
- group: company
  title: Blog
  type: Blog
  url: https://www.mixedbread.com/blog
- group: build
  title: Mixedbread GitHub
  type: GitHub
  url: https://github.com/mixedbread-ai
- group: other
  title: Mixedbread on Hugging Face
  type: HuggingFace
  url: https://huggingface.co/mixedbread-ai
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/mixedbread-ai/mixedbread-python
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/mixedbread-ai/mixedbread-ts
- group: build
  title: Python SDK (legacy)
  type: SDKs
  url: https://github.com/mixedbread-ai/python-sdk
- group: build
  title: TypeScript SDK (legacy)
  type: SDKs
  url: https://github.com/mixedbread-ai/typescript-sdk
- group: build
  title: Mixedbread CLI
  type: CLI
  url: https://www.mixedbread.com/docs/cli
- group: build
  title: Agent Skills (npx skills add mixedbread-ai/skills)
  type: Tools
  url: https://github.com/mixedbread-ai/skills
- group: build
  title: mxbai-rerank (open-weight reranking models)
  type: Tools
  url: https://github.com/mixedbread-ai/mxbai-rerank
- group: build
  title: Baguetter (search engine library)
  type: Tools
  url: https://github.com/mixedbread-ai/baguetter
- group: build
  title: Batched (dynamic batching for inference)
  type: Tools
  url: https://github.com/mixedbread-ai/batched
- group: build
  title: maxsim-cpu (CPU late-interaction kernels)
  type: Tools
  url: https://github.com/mixedbread-ai/maxsim-cpu
- group: build
  title: mgrep (semantic CLI grep)
  type: Tools
  url: https://github.com/mixedbread-ai/mgrep
- group: build
  title: LangChain Integration
  type: Integrations
  url: https://github.com/mixedbread-ai/mixedbread-ai-langchain
- group: build
  title: Haystack Integration
  type: Integrations
  url: https://github.com/mixedbread-ai/mixedbread-ai-haystack
- group: build
  title: Vercel Marketplace Integration
  type: Integrations
  url: https://github.com/mixedbread-ai/vercel-marketplace-mixedbread
- group: build
  title: Model Context Protocol (MCP)
  type: Integrations
  url: https://www.mixedbread.com/docs/mcp
- group: auth
  title: API Key (Bearer)
  type: Authentication
  url: https://www.mixedbread.com/api-reference
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/mixedbread-ai/
- group: company
  title: X (Twitter)
  type: Twitter
  url: https://x.com/mixedbreadai
- group: operate
  title: Discord
  type: Discord
  url: https://discord.gg/mixedbread
- group: commercial
  href: https://artifacts.apis.io/mixedbread-ai/plans/mixedbread-ai-plans-pricing.yml
  title: Plans (API Commons)
  type: Plans
  url: plans/mixedbread-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mixedbread-ai/rate-limits/mixedbread-ai-rate-limits.yml
  title: Rate Limits (API Commons)
  type: RateLimits
  url: rate-limits/mixedbread-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mixedbread-ai/finops/mixedbread-ai-finops.yml
  title: FinOps (FOCUS-aligned)
  type: FinOps
  url: finops/mixedbread-ai-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.mixedbread.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mixedbread.com/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Mixedbread is a Berlin-based AI search and retrieval platform. It provides embeddings (mxbai-embed, Wholembed v3), rerankers (mxbai-rerank v1/v2/v3-listwise), multimodal stores, document parsing, structured extraction, and connector-based ingestion. Models are published as open weights on Hugging Face and consumed via a hosted REST API at api.mixedbread.com. The platform powers RAG and agent retrieval over text, PDFs, images, audio, and video across 100+ languages.
examples:
- key_count: 2
  name: Mixedbread Embeddings Example
  slug: mixedbread-embeddings-example
- key_count: 2
  name: Mixedbread Reranking Example
  slug: mixedbread-reranking-example
- key_count: 2
  name: Mixedbread Stores Search Example
  slug: mixedbread-stores-search-example
finops:
- has_sources: true
  method: derived
  name: Mixedbread Finops
  primary_unit: 1k queries
  service_category: ''
  slug: mixedbread-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixedbread-ai.png
json_schemas:
- name: BucketCreateParams
  property_count: 8
  slug: mixedbread-ai-bucket-create-params
- name: BucketListResponse
  property_count: 3
  slug: mixedbread-ai-bucket-list-response
- name: BucketRotateCredentialsParams
  property_count: 1
  slug: mixedbread-ai-bucket-rotate-credentials-params
- name: Bucket
  property_count: 18
  slug: mixedbread-ai-bucket
- name: ChatCompletionDeleted
  property_count: 3
  slug: mixedbread-ai-chat-completion-deleted
- name: ChatCompletionList
  property_count: 5
  slug: mixedbread-ai-chat-completion-list
- name: ChatCompletion
  property_count: 12
  slug: mixedbread-ai-chat-completion
- name: CompletionCreateParams
  property_count: 19
  slug: mixedbread-ai-completion-create-params
- name: CompletionMessageList
  property_count: 3
  slug: mixedbread-ai-completion-message-list
- name: CompletionTranscriptCloseParams
  property_count: 3
  slug: mixedbread-ai-completion-transcript-close-params
- name: EventHistogramParams
  property_count: 3
  slug: mixedbread-ai-event-histogram-params
- name: EventListResponse
  property_count: 3
  slug: mixedbread-ai-event-list-response
- name: EventMetricsResponse
  property_count: 5
  slug: mixedbread-ai-event-metrics-response
- name: GranolaFolderSelectionUpdateParams
  property_count: 5
  slug: mixedbread-ai-granola-folder-selection-update-params
- name: GranolaManualConnectBody
  property_count: 7
  slug: mixedbread-ai-granola-manual-connect-body
- name: InfoResponse
  property_count: 2
  slug: mixedbread-ai-info-response
- name: NotionManualConnectBody
  property_count: 4
  slug: mixedbread-ai-notion-manual-connect-body
- name: OAuthClientBody
  property_count: 5
  slug: mixedbread-ai-oauth-client-body
- name: ResponseCreateParams
  property_count: 26
  slug: mixedbread-ai-response-create-params
- name: ResponseDeleted
  property_count: 3
  slug: mixedbread-ai-response-deleted
- name: ResponseItemList
  property_count: 5
  slug: mixedbread-ai-response-item-list
- name: Response
  property_count: 33
  slug: mixedbread-ai-response
- name: SalesforceManualConnectBody
  property_count: 6
  slug: mixedbread-ai-salesforce-manual-connect-body
- name: SlackManualConnectBody
  property_count: 7
  slug: mixedbread-ai-slack-manual-connect-body
- name: TraceDestinationCreateParams
  property_count: 9
  slug: mixedbread-ai-trace-destination-create-params
- name: TraceDestinationDeleted
  property_count: 3
  slug: mixedbread-ai-trace-destination-deleted
- name: TraceDestinationListResponse
  property_count: 2
  slug: mixedbread-ai-trace-destination-list-response
- name: TraceDestination
  property_count: 13
  slug: mixedbread-ai-trace-destination
- name: TraceDestinationUpdateParams
  property_count: 8
  slug: mixedbread-ai-trace-destination-update-params
- name: Mixedbread Embedding
  property_count: 0
  slug: mixedbread-embedding
- name: Mixedbread Rerank
  property_count: 0
  slug: mixedbread-rerank
- name: Mixedbread Store
  property_count: 0
  slug: mixedbread-store
jsonld:
- class_count: 0
  name: Mixedbread Ai Context
  property_count: 9
  slug: mixedbread-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.mcp.mixedbread.com over HTTP.
  name: Mixedbread MCP Server
  slug: mixedbread-ai
modified: '2026-09-16'
name: Mixedbread
nav: Providers
network: true
overview: 'Mixedbread publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Admin API, API Keys API, Data Sources API, and 19 more. Tagged areas include Artificial Intelligence, Embeddings, Reranking, Search, and Retrieval.


  The Mixedbread catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mixedbread''s developer surface includes changelog, getting-started guide, API reference, authentication, developer portal, documentation, signup flow, and 54 more developer resources.'
plans:
- name: Mixedbread Plans Pricing
  plan_count: 12
  slug: mixedbread-ai-plans-pricing
- name: Mixedbread Price Estimates
  plan_count: 0
  slug: mixedbread-ai-price-estimates
random_paper: 12
rate_limits:
- limit_count: 4
  name: Mixedbread Rate Limits
  slug: mixedbread-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Mixedbread — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: mixedbread-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Mixedbread API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: mixedbread-ai-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 45.5
    contract_quality: 66.2
    developer_ergonomics: 88.8
    discoverability: 76.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mixedbread-ai/mixedbread-ai-2026-08-17T124213.png
security:
- kind: authentication
  name: Mixedbread Authentication
  slug: mixedbread-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mixedbread Domain Security
  slug: mixedbread-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: mixedbread-ai-connect-slack-manual
  slug: mixedbread-ai-connect-slack-manual
  url: https://artifacts.apis.io/mixedbread-ai/skills/mixedbread-ai-connect-slack-manual.md
- name: mixedbread-ai-create-and-authorize-data-source
  slug: mixedbread-ai-create-and-authorize-data-source
  url: https://artifacts.apis.io/mixedbread-ai/skills/mixedbread-ai-create-and-authorize-data-source.md
- name: mixedbread-ai-create-store-and-upload-files
  slug: mixedbread-ai-create-store-and-upload-files
  url: https://artifacts.apis.io/mixedbread-ai/skills/mixedbread-ai-create-store-and-upload-files.md
- name: mixedbread-ai-upload-and-retrieve-file
  slug: mixedbread-ai-upload-and-retrieve-file
  url: https://artifacts.apis.io/mixedbread-ai/skills/mixedbread-ai-upload-and-retrieve-file.md
slug: mixedbread-ai
tags:
- Artificial Intelligence
- Embeddings
- Reranking
- Search
- Retrieval
- RAG
- Vector Search
- Multi-Modal
- Parsing
- Open Weights
website: https://www.mixedbread.com/
---
