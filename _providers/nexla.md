---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing access control to resources
  name: Nexla Access Control API
  phrasing_intents:
  - id: get_data_source_accessors
    intent: List access rules on a data source
    question: Who has access to a particular data source?
  - id: replace_data_source_accessors
    intent: Replace access rules on a data source
    question: How do I overwrite the access rules on a data source?
  - id: add_data_source_accessors
    intent: Add access rules to a data source
    question: How do I grant new users access to a data source?
  - id: delete_data_source_accessors
    intent: Remove access rules from a data source
    question: How do I revoke access to a data source?
  - id: get_nexset_accessors
    intent: List access rules on a Nexset
    question: Who has access to a particular Nexset?
  - id: replace_nexset_accessors
    intent: Replace access rules on a Nexset
    question: How do I overwrite the access rules on a Nexset?
  - id: add_nexset_accessors
    intent: Add access rules to a Nexset
    question: How do I grant new users access to a Nexset?
  - id: delete_nexset_accessors
    intent: Remove access rules from a Nexset
    question: How do I revoke access to a Nexset?
  phrasing_ops: 48
  slug: nexla-access-control-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing all requests made by users without permissions.
  name: Nexla Approval Requests API
  phrasing_intents:
  - id: get_pending_approval_requests
    intent: List approval requests awaiting assignment
    question: Which approval requests are still unassigned and waiting for someone to take them?
  - id: get_requested_approval_requests
    intent: List approval requests I requested
    question: Which approval requests have I requested myself?
  - id: approve_approval_request
    intent: Approve an assigned approval request
    question: How do I approve an approval request assigned to me?
  - id: reject_approval_request
    intent: Reject an assigned approval request
    question: How do I reject an approval request assigned to me?
  phrasing_ops: 4
  slug: nexla-approval-requests-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing asynchronous tasks.
  name: Nexla Async Tasks API
  phrasing_intents:
  - id: get_async_tasks
    intent: List my async operations
    question: Which long-running async operations have I started?
  - id: create_async_task
    intent: Start an async operation
    question: How do I kick off a long-running async operation?
  - id: get_async_tasks_of_type
    intent: List async operations of one type
    question: What operations of a specific type have I run?
  - id: get_async_tasks_by_status
    intent: List async operations by status
    question: Which of my async tasks are still running?
  - id: get_async_task_types
    intent: List async operation types
    question: What kinds of async operations can I create?
  - id: get_async_tasks_explain_arguments
    intent: Explain the arguments for an async type
    question: What arguments does a given async operation type expect?
  - id: get_async_task
    intent: Get an async operation
    question: How do I check the status of one async task?
  - id: delete_async_task
    intent: Delete an asynchronous task
    question: How do I delete a long-running async task I no longer need?
  phrasing_ops: 12
  slug: nexla-async-tasks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for reviewing the change history of resources.
  name: Nexla Audit Logs API
  phrasing_intents:
  - id: get_data_source_audit_log
    intent: Get the audit log for a data source
    question: Who changed a data source's properties and when?
  - id: get_data_sink_audit_log
    intent: Get the audit log for a data sink
    question: What changed on a data sink over time?
  - id: get_nexset_audit_log
    intent: Get the audit log for a Nexset
    question: Who edited a Nexset and what did they change?
  - id: get_data_credential_audit_log
    intent: Get the audit log for a data credential
    question: What happened to a data credential's properties?
  - id: get_data_map_audit_log
    intent: Get the audit log for a data map
    question: Who changed a data map and when?
  - id: get_data_schema_audit_log
    intent: Get the audit log for a data schema
    question: What changes were made to a data schema?
  - id: get_code_container_audit_log
    intent: Get the audit log for a code container
    question: Who changed a transform code container and what did they change?
  - id: get_project_audit_log
    intent: Get the audit log for a project
    question: Who changed a project's properties and when?
  phrasing_ops: 12
  slug: nexla-audit-logs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Bulk Evaluation API from Nexla — 1 operation(s) for bulk evaluation.
  name: Nexla Bulk Evaluation API
  phrasing_intents:
  - id: bulk_evaluation_bulk_evaluation_post
    intent: Evaluate a CSV of questions against an LLM
    question: How do I score a batch of questions against a model in Nexla?
  phrasing_ops: 1
  slug: nexla-bulk-evaluation-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Bulk Query API from Nexla — 1 operation(s) for bulk query.
  name: Nexla Bulk Query API
  phrasing_intents:
  - id: bulk_query_bulk_query_post
    intent: Query a CSV with an AI model in bulk
    question: How do I send a CSV of questions to an LLM for batch answers?
  phrasing_ops: 1
  slug: nexla-bulk-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Clear Dataset Cache API from Nexla — 1 operation(s) for clear dataset cache.
  name: Nexla Clear Dataset Cache API
  phrasing_intents:
  - id: clear_dataset_cache_clear_dataset_cache_post
    intent: Clear a dataset's cache
    question: How do I clear the cached data for a Nexset?
  phrasing_ops: 1
  slug: nexla-clear-dataset-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Clear Token Cache API from Nexla — 1 operation(s) for clear token cache.
  name: Nexla Clear Token Cache API
  phrasing_intents:
  - id: clear_token_cache_clear_token_cache__api_key__post
    intent: Clear a cached token for an API key
    question: How do I remove a specific token from the cache for one API key?
  phrasing_ops: 1
  slug: nexla-clear-token-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Code API from Nexla — 2 operation(s) for code.
  name: Nexla Code API
  phrasing_intents:
  - id: code_safety_check_code_safety_check_post
    intent: Check a code snippet for safety
    question: Is this code snippet safe to run in a production environment?
  - id: rag_flow_code_execution_code_python_post
    intent: Run a code snippet in a RAG flow
    question: How do I run a Python code snippet in a RAG flow?
  phrasing_ops: 2
  slug: nexla-code-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Code containers are a general-purpose resource in the platform for storing user-defined functions that can be referenced by different modules for different purposes. These containers can either hold t
  name: Nexla Code Containers API
  phrasing_intents:
  - id: get_code_containers
    intent: List my code containers
    question: Which reusable code containers have I saved in Nexla?
  - id: create_code_container
    intent: Create a reusable code container
    question: How do I save reusable code so it can be referenced by many resources?
  - id: get_code_container
    intent: Get a code container
    question: What code and output type does a specific code container have?
  - id: update_code_container
    intent: Update a code container
    question: How do I change the code inside an existing reusable container?
  - id: delete_code_container
    intent: Delete a code container
    question: How do I remove a reusable code container I no longer need?
  - id: copy_code_container
    intent: Copy a code container
    question: How do I duplicate a reusable code container?
  - id: get_public_code_containers
    intent: List public code containers
    question: What reusable code containers does the Nexla team share publicly?
  phrasing_ops: 7
  slug: nexla-code-containers-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The credential-mappings API from Nexla — 2 operation(s) for credential-mappings.
  name: Nexla Credential Mappings API
  phrasing_intents:
  - id: put_credential_mapping_v1_toolsets__tool_set_id__tools__tool_id__credential_mapping_put
    intent: Pin a credential to a tool
    question: How do I force a tool to use a specific credential instead of auto-resolving?
  - id: delete_credential_mapping_v1_toolsets__tool_set_id__tools__tool_id__credential_mapping_delete
    intent: Unpin a credential from a tool
    question: How do I stop a tool from using a pinned credential?
  - id: list_credential_mappings_v1_toolsets__tool_set_id__credential_mappings_get
    intent: List credential pins across a toolset
    question: Which credentials have I pinned across a toolset?
  phrasing_ops: 3
  slug: nexla-credential-mappings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data credentials.
  name: Nexla Credentials API
  phrasing_intents:
  - id: get_data_credentials
    intent: List data credentials
    question: Which data credentials have I saved in Nexla?
  - id: create_data_credential
    intent: Create a data credential
    question: How do I add a new S3 or Snowflake credential to Nexla?
  - id: get_data_credential
    intent: Get a data credential
    question: What type and name does a saved credential have?
  - id: update_data_credential
    intent: Update a data credential
    question: Can I change the name or description of an existing credential?
  - id: delete_data_credential
    intent: Delete a data credential
    question: How do I remove a credential I no longer use?
  - id: get_data_credential_expanded
    intent: Get a credential with expanded references
    question: Can I see what references a credential is linked to?
  - id: data_credential_probe
    intent: Test a credential's validity
    question: Is my saved credential actually valid?
  - id: preview_storage_structure
    intent: Preview a storage system's structure
    question: What folders and files does a file storage credential grant access to?
  phrasing_ops: 9
  slug: nexla-credentials-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing custom runtimes.
  name: Nexla Custom Runtimes API
  phrasing_intents:
  - id: get_runtimes
    intent: List custom runtimes
    question: Which custom runtimes are defined in my organization?
  - id: create_runtime
    intent: Create a custom runtime
    question: How do I define a new runtime that runs my own Docker image?
  - id: get_runtime
    intent: Get a custom runtime
    question: What configuration does a specific custom runtime have?
  - id: update_runtime
    intent: Update a custom runtime
    question: How do I change the Docker image or config of an existing runtime?
  - id: delete_runtime
    intent: Delete a custom runtime
    question: How do I remove a custom runtime I no longer use?
  - id: activate_runtime
    intent: Activate a custom runtime
    question: How do I turn on a custom runtime so it can run models?
  - id: pause_runtime
    intent: Pause a custom runtime
    question: How do I temporarily stop a custom runtime without deleting it?
  phrasing_ops: 7
  slug: nexla-custom-runtimes-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Data Maps API from Nexla — 4 operation(s) for data maps.
  name: Nexla Data Maps API
  phrasing_intents:
  - id: get_data_maps
    intent: List data maps
    question: Which data maps (lookups) can I access?
  - id: create_static_data_map
    intent: Create a static data map
    question: How do I create a static lookup table?
  - id: get_data_map
    intent: Get a data map
    question: What is the primary key and default values of a data map?
  - id: update_data_map_metadata
    intent: Update a data map's metadata
    question: How do I rename a data map or change its description?
  - id: delete_data_map
    intent: Delete a data map
    question: How do I delete a lookup table?
  - id: upsert_data_map_entries
    intent: Add or update entries in a data map
    question: How do I add new rows to a static data map?
  - id: check_data_map_entries
    intent: Look up rows in a data map
    question: What value does a data map return for a given key?
  - id: delete_data_map_entries
    intent: Delete rows from a data map
    question: How do I remove specific rows from a lookup table?
  phrasing_ops: 8
  slug: nexla-data-maps-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data sinks. Note that Destinations on the Nexla UI are aliased as `data_sinks` in the Nexla API reference model, so all endpoints and responses use the term `data_sinks` instea
  name: Nexla Destinations (Data Sinks) API
  phrasing_intents:
  - id: get_data_sinks
    intent: List data sinks
    question: Which data sinks have I set up for my data sets?
  - id: create_data_sink
    intent: Create a data sink
    question: How do I send my data set's output to a destination like Snowflake?
  - id: get_data_sink
    intent: Get a data sink
    question: What type and credentials does a particular sink use?
  - id: update_data_sink
    intent: Update a data sink
    question: Can I change the credentials or data set a sink writes to?
  - id: delete_data_sink
    intent: Delete a data sink
    question: How do I remove a sink I no longer need?
  - id: get_data_sink_expanded
    intent: Get a data sink with expanded references
    question: Which data sets and credentials are linked to a sink?
  - id: activate_data_sink
    intent: Activate a paused data sink
    question: How do I restart a sink that was paused?
  - id: pause_data_sink
    intent: Pause an active data sink
    question: Can I temporarily stop a running data sink?
  phrasing_ops: 9
  slug: nexla-destinations-data-sinks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Docs API from Nexla — 1 operation(s) for docs.
  name: Nexla Docs API
  phrasing_intents:
  - id: generate_recommendation_docs_recommendations_post
    intent: Generate a recommendation for a document
    question: Can I get a recommendation for a document based on its data?
  phrasing_ops: 1
  slug: nexla-docs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Flow API from Nexla — 2 operation(s) for flow.
  name: Nexla Flow API
  phrasing_intents:
  - id: rag_flow_flow_rag__flow_id__post
    intent: Ask a question over a RAG flow
    question: How do I ask a question over a RAG flow?
  - id: update_flow_cache_flow_update_cache__flow_id__post
    intent: Update a RAG flow's cache
    question: How do I refresh the cache of a RAG flow after an update?
  phrasing_ops: 2
  slug: nexla-flow-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing flows.
  name: Nexla Flows API
  phrasing_intents:
  - id: get_flows
    intent: List data flows
    question: Which data flows do I have access to?
  - id: get_flow_by_id
    intent: Get a data flow by ID
    question: How do I look up one data flow by its ID?
  - id: delete_flow
    intent: Delete a data flow
    question: How do I delete a data flow I no longer need?
  - id: flow_activate_with_flow_id
    intent: Activate a data flow by ID
    question: How do I activate a data flow using its flow ID?
  - id: flow_pause_with_flow_id
    intent: Pause a data flow by ID
    question: How do I pause a data flow using its flow ID?
  - id: flow_copy_with_flow_id
    intent: Copy a data flow
    question: How do I make a copy of an existing data flow?
  - id: flow_docs_recommendation
    intent: Get AI documentation suggestions for a flow
    question: Can AI suggest documentation for my data flow?
  - id: get_flow_by_resource_id
    intent: Get a flow by a linked resource
    question: How do I find the flow that starts from a given data source?
  phrasing_ops: 11
  slug: nexla-flows-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The gateway API from Nexla — 11 operation(s) for gateway.
  name: Nexla Gateway API
  phrasing_intents:
  - id: create_ext_mcp_server_v1_toolsets__tool_set_id__gateway_mcp_servers_post
    intent: Connect an external MCP server to a toolset
    question: How do I connect an external MCP server so my agents can use its tools?
  - id: list_ext_mcp_servers_v1_toolsets__tool_set_id__gateway_mcp_servers_get
    intent: List external MCP servers in a toolset
    question: Which external MCP servers are connected to my toolset?
  - id: get_ext_mcp_server_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__get
    intent: Get an external MCP server
    question: What URL and status does one external MCP server have?
  - id: update_ext_mcp_server_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__put
    intent: Update an external MCP server
    question: Can I change the URL or status of an existing MCP server?
  - id: delete_ext_mcp_server_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__delete
    intent: Delete an external MCP server
    question: How do I disconnect an MCP server from my toolset?
  - id: sync_ext_mcp_server_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__sync_post
    intent: Sync an external MCP server
    question: How do I force a resync of an external MCP server's tools?
  - id: list_available_ext_mcp_tools_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__available_tools_get
    intent: Preview tools on an external MCP server
    question: Which tools does an external MCP server expose, and which are selected?
  - id: update_ext_mcp_server_tool_filter_v1_toolsets__tool_set_id__gateway_mcp_servers__server_id__tool_filter_put
    intent: Set or clear an MCP server's tool filter
    question: How do I sync only certain tools from an MCP server?
  phrasing_ops: 14
  slug: nexla-gateway-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for requesting AI recommendations for documentation.
  name: Nexla Gen AI Recommendations API
  phrasing_intents:
  - id: flow_docs_recommendation
    intent: Get an AI suggestion for a flow's documentation
    question: Can GenAI suggest documentation for a flow?
  - id: data_set_docs_recommendation
    intent: Get an AI suggestion for a dataset's documentation
    question: Can GenAI suggest documentation for a Nexset?
  phrasing_ops: 2
  slug: nexla-gen-ai-recommendations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Codegen API from Nexla — 1 operation(s) for genai codegen.
  name: Nexla Genai Codegen API
  phrasing_intents:
  - id: genai_codegen_genai_codegen_post
    intent: Generate code from a natural language query
    question: Can I get a code snippet generated from a plain-language question?
  phrasing_ops: 1
  slug: nexla-genai-codegen-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The GenAI Configs API from Nexla — 1 operation(s) for genai configs.
  name: Nexla GenAI Configs API
  phrasing_intents:
  - id: update_gen_ai_integration_config
    intent: Update a GenAI integration config
    question: Can I change the status of a GenAI integration config?
  - id: delete_gen_ai_integration_config
    intent: Delete a GenAI integration config
    question: How do I remove a GenAI integration config?
  phrasing_ops: 2
  slug: nexla-genai-configs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The GenAI Configuration API from Nexla — 1 operation(s) for genai configuration.
  name: Nexla GenAI Configuration API
  phrasing_intents:
  - id: get_gen_ai_org_setting
    intent: Get an organization's GenAI binding
    question: Which GenAI configuration binding is attached to my organization?
  phrasing_ops: 1
  slug: nexla-genai-configuration-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing GenAI configurations.
  name: Nexla GenAI Configurations API
  phrasing_intents:
  - id: get_gen_ai_configs
    intent: List GenAI configurations in the org
    question: Which GenAI configurations are available to me in my organization?
  - id: create_gen_ai_config
    intent: Create a GenAI configuration
    question: How do I create a new GenAI configuration for my data credentials?
  - id: get_gen_ai_integration_config
    intent: Get one GenAI configuration
    question: What are the details of a specific GenAI configuration?
  - id: get_gen_ai_org_settings
    intent: Get the org's GenAI configurations
    question: What GenAI configurations are activated for my organization?
  - id: create_gen_ai_org_setting
    intent: Activate a GenAI config for a usage
    question: How do I activate a GenAI configuration for a specific usage?
  - id: delete_gen_ai_org_setting
    intent: Deactivate a GenAI config for the org
    question: How do I deactivate a GenAI configuration for my organization?
  - id: gen_ai_org_settings_show_active
    intent: Show the active GenAI config for a usage
    question: Which GenAI configuration is currently active for a given usage?
  phrasing_ops: 7
  slug: nexla-genai-configurations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Dsl Transform API from Nexla — 1 operation(s) for genai dsl transform.
  name: Nexla Genai Dsl Transform API
  phrasing_intents:
  - id: genai_dsl_transform_genai_dsl_transform_post
    intent: Transform a query into a DSL expression
    question: How do I turn a natural language query into a DSL expression for a Nexset?
  phrasing_ops: 1
  slug: nexla-genai-dsl-transform-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Genai Transform API from Nexla — 1 operation(s) for genai transform.
  name: Nexla Genai Transform API
  phrasing_intents:
  - id: genai_transform_genai_transform_post
    intent: Transform a query into code
    question: How do I turn a natural-language query into code with a Nexset?
  phrasing_ops: 1
  slug: nexla-genai-transform-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Generate Document API from Nexla — 2 operation(s) for generate document.
  name: Nexla Generate Document API
  phrasing_intents:
  - id: generate_sop_generate_document_post
    intent: Generate a document from a file
    question: How do I generate a document from a file?
  - id: download_document_generate_document_download__session_id__get
    intent: Download a generated document
    question: How do I download a generated document?
  phrasing_ops: 2
  slug: nexla-generate-document-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The health API from Nexla — 5 operation(s) for health.
  name: Nexla Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check liveness of the service
    question: Is the Nexla service up and running?
  - id: readiness_check_health_ready_get
    intent: Check readiness with dependency checks
    question: Are all required dependencies reachable before traffic hits the service?
  - id: metrics_v1_metrics_get
    intent: Get Prometheus metrics
    question: Where do I scrape Prometheus metrics from?
  - id: deep_health_check_health_deep_get
    intent: Run a deep health check
    question: Can I run a thorough health check that checks every dependency?
  - id: system_status_v1_status_get
    intent: Get the system status dashboard
    question: What is the current status of the system?
  phrasing_ops: 5
  slug: nexla-health-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Health Check API from Nexla — 2 operation(s) for health check.
  name: Nexla Health Check API
  phrasing_intents:
  - id: health_check_health_check__get
    intent: Check the health of the health-check endpoint
    question: Is the health-check endpoint up and responding?
  - id: health_check_health_check_get
    intent: Check the API is healthy
    question: Is the Nexla health-check endpoint responding?
  phrasing_ops: 2
  slug: nexla-health-check-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Initialize API from Nexla — 1 operation(s) for initialize.
  name: Nexla Initialize API
  phrasing_intents:
  - id: initialize_initialize_post
    intent: Initialize the Nexla GenAI service
    question: How do I start the Nexla GenAI service for RAG and MCPaaS?
  phrasing_ops: 1
  slug: nexla-initialize-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Rate limit endpoints
  name: Nexla Limits API
  phrasing_intents:
  - id: limits
    intent: Check current API rate limit and usage
    question: How close am I to my Nexla API rate limit?
  phrasing_ops: 1
  slug: nexla-limits-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The List Dataset Cache API from Nexla — 1 operation(s) for list dataset cache.
  name: Nexla List Dataset Cache API
  phrasing_intents:
  - id: list_dataset_cache_list_dataset_cache_get
    intent: List cached dataset chunks
    question: Which chunks of a dataset are cached for RAG?
  phrasing_ops: 1
  slug: nexla-list-dataset-cache-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The List Models API from Nexla — 1 operation(s) for list models.
  name: Nexla List Models API
  phrasing_intents:
  - id: list_models_list_models_get
    intent: List available models
    question: Which models can I call for RAG and MCPaaS?
  phrasing_ops: 1
  slug: nexla-list-models-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Lookup Enrich API from Nexla — 1 operation(s) for lookup enrich.
  name: Nexla Lookup Enrich API
  phrasing_intents:
  - id: lookup_enrich_lookup_enrich_post
    intent: Lookup and enrich data in a BigQuery table
    question: How do I load lookup data into a BigQuery table from a file?
  phrasing_ops: 1
  slug: nexla-lookup-enrich-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Marketing Chat API from Nexla — 1 operation(s) for marketing chat.
  name: Nexla Marketing Chat API
  phrasing_intents:
  - id: marketing_chat_marketing_chat_post
    intent: Answer a marketing question over RAG
    question: How do I answer a marketing question using my data?
  phrasing_ops: 1
  slug: nexla-marketing-chat-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing the marketplace domains and items.
  name: Nexla Marketplace API
  phrasing_intents:
  - id: get_domains
    intent: List marketplace domains
    question: What domains exist in the marketplace?
  - id: create_domains
    intent: Create a marketplace domain
    question: How do I add a new domain to the marketplace?
  - id: get_domains_for_org
    intent: List a marketplace organization's domains
    question: Which marketplace domains belong to my organization?
  - id: get_domain
    intent: Get a marketplace domain
    question: What are the details of one marketplace domain?
  - id: update_domain
    intent: Update a marketplace domain
    question: How do I rename a marketplace domain?
  - id: create_domain
    intent: Create a marketplace domain
    question: How do I create a new marketplace domain?
  - id: delete_domain
    intent: Delete a marketplace domain
    question: How do I remove a marketplace domain?
  - id: get_domain_items
    intent: List items in a marketplace domain
    question: What items are in a marketplace domain?
  phrasing_ops: 13
  slug: nexla-marketplace-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Mcp API from Nexla — 2 operation(s) for mcp.
  name: Nexla MCP API
  phrasing_intents:
  - id: google_upstream_callback_bridge_mcp_auth_google_callback_get
    intent: Complete Google sign-in for MCP
    question: How does a user finish signing in with Google for MCP?
  - id: azure_upstream_callback_bridge_mcp_auth_azure_callback_get
    intent: Complete Azure sign-in for MCP
    question: How does a user finish signing in with Azure for MCP?
  phrasing_ops: 2
  slug: nexla-mcp-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The mcp-config API from Nexla — 3 operation(s) for mcp-config.
  name: Nexla MCP Config API
  phrasing_intents:
  - id: get_mcp_config_by_toolset_v1_toolsets__tool_set_id__mcp_config_get
    intent: Get the MCP server config for a tool set
    question: What MCP server key does a tool set use?
  - id: get_mcp_config_by_server_key_v1_mcp__server_key__config_get
    intent: Get the MCP server config by server key
    question: What server key does an MCP server use?
  - id: get_mcp_config_by_export_id_v1_toolsets__tool_set_id__exports__export_id__mcp_config_get
    intent: Get the MCP config for an export
    question: What MCP config does an export use?
  phrasing_ops: 3
  slug: nexla-mcp-config-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Mcp Query API from Nexla — 1 operation(s) for mcp query.
  name: Nexla Mcp Query API
  phrasing_intents:
  - id: mcp_query_mcp_query_post
    intent: Ask a question over MCP data
    question: How do I ask a question over my MCP data?
  phrasing_ops: 1
  slug: nexla-mcp-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The MCP Tools API from Nexla — 6 operation(s) for mcp tools.
  name: Nexla MCP Tools API
  phrasing_intents:
  - id: get-valid-nexsets-for-user
    intent: List nexsets a user can query
    question: Which nexsets can I query against?
  - id: list-registered-nexsets-for-user
    intent: List nexsets registered for querying
    question: Which nexsets have I registered for querying?
  - id: clear-registered-nexsets-for-user
    intent: Clear all registered nexsets
    question: How do I clear every nexset I registered?
  - id: delete-registered-nexset
    intent: Delete one registered nexset
    question: How do I remove a single nexset from my registered list?
  - id: register-nexset
    intent: Register a nexset for querying
    question: How do I register a nexset so I can query it?
  - id: Nexla-Query-Service
    intent: Query Oaktree Capital finance data
    question: Can I ask Oaktree Capital financial questions through Nexla?
  phrasing_ops: 6
  slug: nexla-mcp-tools-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for retrieving metrics.
  name: Nexla Metrics API
  phrasing_intents:
  - id: org_account_metrics_total
    intent: Get total account utilization for an org
    question: How many records has my organization processed in total?
  - id: user_account_metrics_total
    intent: Get total account utilization for a user
    question: What is the total account utilization for one user?
  - id: user_24_hour_flow_stats
    intent: Get flow processing status for the last 24 hours
    question: Which of my flows processed data in the last 24 hours?
  - id: user_metrics_daily
    intent: Get daily processing metrics for a user
    question: How many records did all of a user's sources or sinks process each day?
  - id: get_resource_metrics_daily
    intent: Get daily processing metrics for a resource
    question: How many records has a data source processed each day?
  - id: get_resource_metrics_by_run
    intent: Get per-run metrics for a resource
    question: How many records were processed in each run of a data source?
  - id: get_flow_metrics
    intent: Get flow metrics by a node's resource ID
    question: How many records did each node of a flow process?
  - id: get_flow_logs_for_run_id
    intent: Get flow execution logs for a run
    question: What happened in a specific ingestion run of my flow?
  phrasing_ops: 8
  slug: nexla-metrics-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Nexla Admin Api API from Nexla — 1 operation(s) for nexla admin api.
  name: Nexla Admin API
  phrasing_intents:
  - id: proxy_to_admin_api_nexla_admin_api__path__post
    intent: Create an admin API resource
    question: How do I create an admin API resource through the proxy?
  - id: headNexlaAdminApiByPath
    intent: Check an admin API resource exists
    question: How do I check an admin API resource exists through the proxy?
  - id: deleteNexlaAdminApiByPath
    intent: Delete an admin API resource
    question: How do I delete an admin API resource through the proxy?
  - id: patchNexlaAdminApiByPath
    intent: Update an admin API resource
    question: How do I update an admin API resource through the proxy?
  - id: putNexlaAdminApiByPath
    intent: Replace an admin API resource
    question: How do I replace an admin API resource through the proxy?
  - id: optionsNexlaAdminApiByPath
    intent: Proxy requests to the Nexla admin API
    question: How do I forward a REST call to the Nexla admin service?
  - id: getNexlaAdminApiByPath
    intent: Proxy a request to the admin API
    question: How do I read an admin API resource through the proxy?
  phrasing_ops: 7
  slug: nexla-nexla-admin-api-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing Nexsets. Note that Nexsets on the Nexla UI are aliased as `data_sets` in the Nexla API reference model, so all endpoints and responses use the term `data_sets` instead of `nexs
  name: Nexla Nexsets (Data Sets) API
  phrasing_intents:
  - id: get_nexsets
    intent: List my Nexsets
    question: Which Nexsets do I have access to?
  - id: create_nexset
    intent: Create a Nexset from a parent
    question: How do I create a new Nexset by applying transforms to an existing one?
  - id: get_nexset
    intent: Get a Nexset
    question: What are the details of one Nexset?
  - id: update_nexset
    intent: Update a Nexset
    question: How do I rename a Nexset or change its description?
  - id: delete_nexset
    intent: Delete a Nexset
    question: How do I delete a Nexset I no longer need?
  - id: activate_nexset
    intent: Activate a paused Nexset
    question: How do I restart a Nexset that was paused?
  - id: pause_nexset
    intent: Pause an active Nexset
    question: How do I temporarily stop a Nexset from running?
  - id: copy_nexset
    intent: Copy a Nexset
    question: How do I clone an existing Nexset?
  phrasing_ops: 10
  slug: nexla-nexsets-data-sets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing notifications.
  name: Nexla Notifications API
  phrasing_intents:
  - id: get_notifications
    intent: List notifications
    question: How do I see all the notifications in my Nexla account?
  - id: get_notification
    intent: Get a notification
    question: Can I fetch one notification by its ID?
  - id: delete_notifications
    intent: Delete a notification
    question: How do I delete one notification?
  - id: delete_all_notifications
    intent: Delete all notifications
    question: How do I clear every notification from my account at once?
  - id: get_notification_count
    intent: Count notifications
    question: How many notifications do I have?
  - id: notifications_mark_read
    intent: Mark notifications read
    question: How do I mark a notification as read?
  - id: notifications_mark_unread
    intent: Mark notifications unread
    question: How do I mark a notification as unread?
  - id: get_notification_types
    intent: List notification types
    question: Which notification types does Nexla support?
  phrasing_ops: 21
  slug: nexla-notifications-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing organization authentication configurations.
  name: Nexla Org authentication configs API
  phrasing_intents:
  - id: get_api_auth_configs
    intent: List my API authentication configs
    question: Which API authentication configs do I own?
  - id: create_api_auth_config
    intent: Create an API authentication config
    question: How do I set up SSO for my API keys?
  - id: get_all_api_auth_configs
    intent: List all API authentication configs
    question: Can I list every API authentication config in the org?
  - id: getApiAuthConfigsByAuthConfigId
    intent: Get an API authentication config
    question: What SSO settings does one API auth config have?
  - id: update_api_auth_config
    intent: Update an API authentication config
    question: How do I change the SSO settings of an existing API auth config?
  - id: delete_api_auth_config
    intent: Delete an API authentication config
    question: How do I remove an API authentication config?
  - id: get_api_auth_settings
    intent: Get an org's API auth settings
    question: Which API authentication configs are enabled for my org?
  - id: putOrgsByOrgIdAuthSettingsByAuthSettingId
    intent: Enable or disable an API auth config for an org
    question: How do I turn an API authentication config on or off for my org?
  phrasing_ops: 8
  slug: nexla-org-authentication-configs-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing the user's organization.
  name: Nexla Organizations API
  phrasing_intents:
  - id: get_orgs
    intent: List organizations I can access
    question: Which organizations can I see as the logged-in user?
  - id: get_org
    intent: Get one organization
    question: How do I look up a single organization by ID?
  - id: update_org
    intent: Update an organization
    question: How do I change an organization's name or owner?
  - id: get_org_members
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: update_org_members
    intent: Add or update members in an organization
    question: How do I add new users to an organization?
  - id: delete_org_members
    intent: Remove members from an organization
    question: How do I take users out of an organization?
  - id: get_org_custodians
    intent: List an organization's custodians
    question: Who are the custodians of an organization?
  - id: update_org_custodians
    intent: Update an organization's custodians
    question: How do I update which users are custodians of an organization?
  phrasing_ops: 10
  slug: nexla-organizations-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Private Query API from Nexla — 1 operation(s) for private query.
  name: Nexla Private Query API
  phrasing_intents:
  - id: private_query_private_query_post
    intent: Ask a private question over Nexsets
    question: How do I ask a private question over my Nexsets?
  phrasing_ops: 1
  slug: nexla-private-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing projects.
  name: Nexla Projects API
  phrasing_intents:
  - id: get_projects
    intent: List my projects
    question: Which projects do I have access to?
  - id: create_project
    intent: Create a project
    question: How do I create a new project?
  - id: get_project
    intent: Get a project by ID
    question: What are the settings of a specific project?
  - id: delete_project
    intent: Delete a project
    question: How do I delete a project?
  - id: update_project
    intent: Rename or edit a project
    question: How do I rename a project?
  - id: get_project_flows
    intent: List a project's flows (new endpoint)
    question: Which data flows are attached to a project?
  - id: replace_project_flows
    intent: Replace a project's flows
    question: How do I replace all flows in a project?
  - id: add_project_flows
    intent: Add flows to a project
    question: How do I attach existing data flows to a project?
  phrasing_ops: 13
  slug: nexla-projects-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing quarantine settings.
  name: Nexla Quarantine Settings API
  phrasing_intents:
  - id: get_user_quarantine_data_export_settings
    intent: Get a user's quarantine export settings
    question: Which file storage location is set for exporting quarantined records for a user?
  - id: create_quarantine_data_export_settings
    intent: Set a user's quarantine export settings
    question: How do I start exporting quarantined records for a user?
  - id: update_user_quarantine_data_export_settings
    intent: Update a user's quarantine export settings
    question: How do I change the storage location for quarantined records for a user?
  - id: delete_user_quarantine_data_export_settings
    intent: Delete a user's quarantine export settings
    question: How do I stop quarantined records from being exported for a user?
  phrasing_ops: 4
  slug: nexla-quarantine-settings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Query API from Nexla — 1 operation(s) for query.
  name: Nexla Query API
  phrasing_intents:
  - id: query_query_post
    intent: Query data with an LLM over datasets
    question: How do I ask a question over my data using a large language model?
  phrasing_ops: 1
  slug: nexla-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The receipts API from Nexla — 2 operation(s) for receipts.
  name: Nexla Receipts API
  phrasing_intents:
  - id: get_receipt_v1_receipts__receipt_id__get
    intent: Get one receipt
    question: Can I fetch a single receipt by its ID?
  - id: query_receipts_v1_receipts_get
    intent: Search receipts
    question: Which receipts were processed by a given tool?
  phrasing_ops: 2
  slug: nexla-receipts-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Search Nexsets API from Nexla — 1 operation(s) for search nexsets.
  name: Nexla Search Nexsets API
  phrasing_intents:
  - id: search_nexsets_search_nexsets_get
    intent: Search Nexsets
    question: How do I find a Nexset by its name?
  phrasing_ops: 1
  slug: nexla-search-nexsets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for approving self-signup requests.
  name: Nexla Self Sign-Up Admin API
  phrasing_intents:
  - id: get_self_signup_requests
    intent: List self sign-up requests
    question: Which users have requested self sign-up?
  - id: approve_self_sign_up_request
    intent: Approve a self sign-up request
    question: How do I let a self sign-up user set a password and log in?
  - id: get_self_signup_blocked_domains
    intent: List domains blocked for self sign-up
    question: Which email domains are blocked from self sign-up?
  - id: add_self_signup_blocked_domain
    intent: Block a domain from self sign-up
    question: How do I stop people from a particular domain from signing up?
  - id: update_self_signup_blocked_domain
    intent: Update a self-sign-up blocked domain
    question: Can I change a domain already on the self-sign-up block list?
  - id: delete_self_signup_blocked_domain
    intent: Remove a domain from self sign-up block list
    question: How do I allow a domain back into self sign-up?
  phrasing_ops: 6
  slug: nexla-self-sign-up-admin-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for self-signup and verification.
  name: Nexla Self Sign-Up API
  phrasing_intents:
  - id: self_sign_up
    intent: Sign up a new user
    question: How do I sign up a new user through the Nexla self sign-up API?
  - id: verify_email
    intent: Verify a user's email
    question: How do I verify a user's email address after they sign up?
  phrasing_ops: 2
  slug: nexla-self-sign-up-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: 'Operations for managing your Nexla session programmatically. > Note: Unless unavoidable, we recommend starting your session from the Nexla UI and using the `Nexla Session Token` from the Nexla UI as t'
  name: Nexla Session Management API
  phrasing_intents:
  - id: get_current_user
    intent: Get the current user's info
    question: Which organization am I currently signed in to?
  - id: login_with_basic_auth
    intent: Log in with email and password
    question: How do I get an access token using my email and password?
  - id: logout
    intent: End the current session
    question: How do I sign out of Nexla?
  phrasing_ops: 3
  slug: nexla-session-management-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The sessions API from Nexla — 5 operation(s) for sessions.
  name: Nexla Sessions API
  phrasing_intents:
  - id: list_sessions_v1_sessions_get
    intent: List MCP sessions
    question: Which MCP sessions exist in my organization?
  - id: get_session_v1_sessions__session_id__get
    intent: Get an MCP session
    question: What is the status of one MCP session?
  - id: terminate_session_v1_sessions__session_id__terminate_post
    intent: Terminate an MCP session
    question: How do I stop an MCP session from making more tool calls?
  - id: cleanup_sessions_v1_sessions_cleanup_post
    intent: Clean up stale MCP sessions
    question: How do I clean up MCP sessions that have been inactive for a while?
  - id: list_toolset_sessions_v1_toolsets__tool_set_id__sessions_get
    intent: List sessions for a toolset
    question: Which sessions used a particular toolset?
  phrasing_ops: 5
  slug: nexla-sessions-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing data sources.
  name: Nexla Sources API
  phrasing_intents:
  - id: get_data_sources
    intent: List data sources
    question: Which data sources can I access?
  - id: create_data_source
    intent: Create a data source
    question: How do I create a new source to pull data into Nexla?
  - id: get_data_source
    intent: Get a data source
    question: What type and credentials does a given source use?
  - id: update_data_source
    intent: Update a data source
    question: Can I change the credentials on an existing source?
  - id: delete_data_source
    intent: Delete a data source
    question: How do I remove a data source?
  - id: get_data_source_expanded
    intent: Get a source with expanded references
    question: What references are attached to a data source?
  - id: activate_source
    intent: Activate a paused source
    question: How do I restart a paused data source?
  - id: pause_source
    intent: Pause an active source
    question: Can I temporarily stop a running data source?
  phrasing_ops: 9
  slug: nexla-sources-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Struct Extraction API from Nexla — 1 operation(s) for struct extraction.
  name: Nexla Struct Extraction API
  phrasing_intents:
  - id: structured_extraction_struct_extraction_post
    intent: Extract structured data from text or an image
    question: How do I pull structured fields out of a scanned document or image?
  phrasing_ops: 1
  slug: nexla-struct-extraction-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing teams.
  name: Nexla Teams API
  phrasing_intents:
  - id: get_teams
    intent: List teams I can access
    question: Which teams can I see in Nexla?
  - id: create_team
    intent: Create a team
    question: How do I create a new team with members?
  - id: get_team
    intent: Get a team by ID
    question: What is the name and description of a team?
  - id: update_team
    intent: Rename or redescribe a team
    question: How do I rename an existing team?
  - id: delete_team
    intent: Delete a team
    question: How do I delete a team?
  - id: get_team_members
    intent: List a team's members
    question: Who are the members of a team?
  - id: replace_team_members
    intent: Replace a team's entire member list
    question: How do I overwrite the whole membership of a team with a new set of people?
  - id: add_team_members
    intent: Add members to a team
    question: How do I add new people to a team?
  phrasing_ops: 9
  slug: nexla-teams-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The tools API from Nexla — 10 operation(s) for tools.
  name: Nexla Tools API
  phrasing_intents:
  - id: create_tool_from_nexset_v1_tools_from_nexset_post
    intent: Create a tool from a Nexset
    question: How do I turn a Nexset into a reusable tool?
  - id: list_tools_v1_tools_get
    intent: List tools
    question: Which tools have I created?
  - id: get_tool_v1_tools__tool_id__get
    intent: Get a tool's metadata
    question: What is the name and description of a tool?
  - id: update_tool_v1_tools__tool_id__patch
    intent: Update a tool's metadata
    question: How do I rename or retag an existing tool?
  - id: delete_tool_v1_tools__tool_id__delete
    intent: Soft delete a tool
    question: How do I remove a tool I no longer use?
  - id: activate_tool_v1_tools__tool_id__activate_post
    intent: Activate a tool
    question: How do I turn a paused tool back on?
  - id: pause_tool_v1_tools__tool_id__pause_post
    intent: Pause a tool
    question: How do I stop a tool from running without deleting it?
  - id: get_tool_usage_v1_tools__tool_id__usage_get
    intent: See which toolsets use a tool
    question: Which toolsets are using a particular tool?
  phrasing_ops: 12
  slug: nexla-tools-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing reusable attribute and record transforms.
  name: Nexla Transforms API
  phrasing_intents:
  - id: get_reusable_record_transforms
    intent: List reusable record transforms
    question: Which reusable record transforms can I use to modify input records of a Nexset?
  - id: create_reusable_record_transform
    intent: Create a reusable record transform
    question: How do I create a reusable transform that changes how a Nexset record is output?
  - id: get_reusable_record_transform
    intent: Get a reusable record transform
    question: What does a specific reusable record transform contain?
  - id: update_reusable_record_transform
    intent: Update a reusable record transform
    question: Can I change the code in a reusable record transform?
  - id: delete_reusable_record_transform
    intent: Delete a reusable record transform
    question: How do I delete a reusable record transform I no longer need?
  - id: copy_transform
    intent: Copy a reusable record transform
    question: Can I make a copy of a reusable record transform?
  - id: get_public_reusable_record_transforms
    intent: List public reusable record transforms
    question: What reusable record transforms does Nexla provide publicly?
  - id: get_attribute_transforms
    intent: List reusable attribute transforms
    question: Which reusable attribute transforms define output attribute values?
  phrasing_ops: 13
  slug: nexla-transforms-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The usage API from Nexla — 4 operation(s) for usage.
  name: Nexla Usage API
  phrasing_intents:
  - id: refresh_tool_metrics_v1_mcpaas_admin_metrics_refresh_post
    intent: Refresh MCP tool metrics
    question: How do I trigger the MCP tool metrics rollup for a lookback window?
  - id: get_server_activity_v1_mcpaas_servers__server_key__activity_get
    intent: List MCP server activity
    question: Which agents hit a given MCP server and what did each call do?
  - id: get_client_activity_v1_mcpaas_clients__client_id__activity_get
    intent: List MCP client activity
    question: What has a particular MCP client done across its sessions?
  - id: get_subject_activity_v1_mcpaas_subjects__subject_id__activity_get
    intent: List MCP subject activity
    question: What has a given user or agent done across MCP servers?
  phrasing_ops: 4
  slug: nexla-usage-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The User Settings API from Nexla — 1 operation(s) for user settings.
  name: Nexla User Settings API
  phrasing_intents:
  - id: get_user_settings
    intent: Get my user settings
    question: What settings are saved for my user account?
  phrasing_ops: 1
  slug: nexla-user-settings-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for managing user settings.
  name: Nexla Users API
  phrasing_intents:
  - id: create_user
    intent: Create a user
    question: How do I add a new user to my Nexla organization?
  - id: get_users
    intent: List all users
    question: Which users exist in my Nexla environment?
  - id: get_users_expand
    intent: List users with expanded references
    question: Can I get all users with their organization references expanded?
  - id: update_user
    intent: Modify a user
    question: How do I change a user's email or status?
  - id: get_user
    intent: Get a user by ID
    question: How do I look up one user by their ID?
  - id: get_user_expand
    intent: Get a user with expanded references
    question: Can I fetch one user with their organization references expanded?
  - id: get_current_user
    intent: Get the current user
    question: What organization memberships does the logged-in user have?
  phrasing_ops: 7
  slug: nexla-users-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-filters API from Nexla — 3 operation(s) for v2-filters.
  name: Nexla V2 Filters API
  phrasing_intents:
  - id: register_filters_v2_nexsets__nexset_id__filters_post
    intent: Set a nexset's filter schema
    question: How do I define which fields a nexset can be filtered on?
  - id: get_filters_v2_nexsets__nexset_id__filters_get
    intent: Get a nexset's filter schema
    question: What filters are defined on a nexset?
  - id: update_filter_key_v2_nexsets__nexset_id__filters__key__patch
    intent: Update a filter key on a nexset
    question: Can I change the operator of an existing nexset filter?
  - id: delete_filter_key_v2_nexsets__nexset_id__filters__key__delete
    intent: Remove a filter key from a nexset
    question: How do I remove a filter key from a nexset?
  - id: refresh_filter_cache_v2_nexsets__nexset_id__filters_refresh_post
    intent: Refresh a nexset's filter cache
    question: How do I force the nexset filter schema cache to repopulate?
  phrasing_ops: 5
  slug: nexla-v2-filters-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-nexset-info API from Nexla — 2 operation(s) for v2-nexset-info.
  name: Nexla V2 Nexset Info API
  phrasing_intents:
  - id: update_nexset_info_v2_nexsets__nexset_id__info_patch
    intent: Update a nexset's title, description or docs
    question: How do I rename a nexset or change its description?
  - id: refresh_nexset_info_cache_v2_nexsets__nexset_id__info_refresh_post
    intent: Refresh a nexset's info cache
    question: How do I force nexset info to repopulate from the Admin API?
  phrasing_ops: 2
  slug: nexla-v2-nexset-info-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-query API from Nexla — 3 operation(s) for v2-query.
  name: Nexla V2 Query API
  phrasing_intents:
  - id: clear_agentic_rag_cache_v2_agentic_rag_cache_clear_post
    intent: Clear the agentic RAG cache
    question: How do I clear the agentic RAG cache for a Nexset?
  - id: invalidate_agentic_rag_cache_v2_agentic_rag_cache_invalidate_post
    intent: Invalidate agentic RAG cache buckets
    question: How do I invalidate cached agentic RAG results for a Nexset?
  - id: v2_agentic_rag_v2_agentic_rag_post
    intent: Ask a question over agentic RAG Nexsets
    question: How do I ask a question over several Nexsets with agentic RAG?
  phrasing_ops: 3
  slug: nexla-v2-query-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The v2-skills API from Nexla — 3 operation(s) for v2-skills.
  name: Nexla V2 Skills API
  phrasing_intents:
  - id: upsert_skill_v2_orgs__org_id__skills__skill_id__put
    intent: Create or replace an org skill
    question: How do I create a new skill for my organization?
  - id: patch_skill_v2_orgs__org_id__skills__skill_id__patch
    intent: Partially update an org skill
    question: Can I disable a skill without resending its whole markdown?
  - id: delete_skill_v2_orgs__org_id__skills__skill_id__delete
    intent: Delete an org skill
    question: How do I delete a skill from my organization?
  - id: list_skills_v2_orgs__org_id__skills_get
    intent: List an organization's skills
    question: Which skills are available in my organization?
  - id: refresh_skills_cache_v2_orgs__org_id__skills_refresh_post
    intent: Refresh an organization's skills cache
    question: How do I force the skills cache to repopulate from Supabase?
  phrasing_ops: 5
  slug: nexla-v2-skills-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: Operations for sending events to the Nexla `webhook` connector.
  name: Nexla Webhooks API
  slug: nexla-webhooks-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The .well Known API from Nexla — 2 operation(s) for .well known.
  name: Nexla .well Known API
  phrasing_intents:
  - id: oauth_protected_resource_metadata__well_known_oauth_protected_resource__resource_path__get
    intent: Get OAuth protected resource metadata for a path
    question: What OAuth scopes and metadata does a protected resource path require?
  - id: oauth_protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: List OAuth protected resource metadata
    question: Which protected resource paths exist for OAuth?
  phrasing_ops: 2
  slug: nexla-well-known-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Datasets API from Nexla — 1 operation(s) for datasets.
  name: Nexla Datasets API
  phrasing_intents:
  - id: get_semantic_schema_data_sets__nexset_id__semantic_schema_post
    intent: Get a dataset's semantic schema
    question: What column types and relationships does a Nexla dataset have?
  phrasing_ops: 1
  slug: nexla-datasets-api
- baseURL: https://dataops.nexla.io/nexla-api
  baseurl_source: declared
  description: The Tool Sets API from Nexla — 19 operation(s) for tool sets.
  name: Nexla Tool Sets API
  phrasing_intents:
  - id: create_toolset_from_nexsets_v1_toolsets_from_nexsets_post
    intent: Create a toolset from Nexsets
    question: How do I generate a toolset from my Nexsets?
  - id: create_toolset_v1_toolsets_post
    intent: Create a toolset with tools
    question: How do I create a toolset with my own tools?
  - id: list_toolsets_v1_toolsets_get
    intent: List toolsets
    question: Which toolsets have been created?
  - id: get_toolset_v1_toolsets__tool_set_id__get
    intent: Get a toolset
    question: What tools and exports are in a toolset?
  - id: update_toolset_v1_toolsets__tool_set_id__patch
    intent: Update a toolset's metadata
    question: How do I rename a toolset?
  - id: delete_toolset_v1_toolsets__tool_set_id__delete
    intent: Delete a toolset
    question: How do I delete a toolset?
  - id: add_tools_to_toolset_v1_toolsets__tool_set_id__tools_post
    intent: Add tools to a toolset
    question: How do I add tools to an existing toolset?
  - id: remove_tools_from_toolset_v1_toolsets__tool_set_id__tools_delete
    intent: Remove tools from a toolset
    question: How do I remove tools from a toolset?
  phrasing_ops: 26
  slug: nexla-tool-sets-api
artifact_total: 85
asyncapis:
- description: ''
  name: Nexla Webhooks
  slug: nexla-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nexla/capabilities/nexla-capability-edges.yml
  title: Nexla Business Capability Map
  type: CapabilityMap
  url: capabilities/nexla-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nexla/overlays/nexla-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexla-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nexla/overlays/nexla-genai-mcpaas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexla-genai-mcpaas-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nexla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexla/security/nexla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexla.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nexla.com/dev-guides/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexla.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexla.com/reference/nexla-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexla.com/user-guides/get-started/quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://nexla.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://nexla.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexla-opensource
- group: commercial
  title: ''
  type: Pricing
  url: https://nexla.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dataops.nexla.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexla.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexla.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://nexla.com/data-security/
- group: agent
  href: https://artifacts.apis.io/nexla/llms/nexla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexla-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexla/mcp/nexla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexla-mcp.yml
- group: build
  href: https://artifacts.apis.io/nexla/packages/nexla-packages.yml
  title: ''
  type: Packages
  url: packages/nexla-packages.yml
- group: build
  href: https://artifacts.apis.io/nexla/packages/nexla-packages.yml
  title: ''
  type: SDKs
  url: packages/nexla-packages.yml
- group: build
  href: https://artifacts.apis.io/nexla/cli/nexla-cli.yml
  title: ''
  type: CLI
  url: cli/nexla-cli.yml
- group: design
  href: https://artifacts.apis.io/nexla/components/nexla-components.yml
  title: ''
  type: Components
  url: components/nexla-components.yml
- group: auth
  href: https://artifacts.apis.io/nexla/authentication/nexla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexla-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexla/conventions/nexla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexla-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexla/errors/nexla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexla/data-model/nexla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexla-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexla/lifecycle/nexla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexla/conformance/nexla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexla-conformance.yml
- group: operate
  href: https://artifacts.apis.io/nexla/changelog/nexla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexla-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nexla/rate-limits/nexla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/plans/nexla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexla-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nexla/well-known/nexla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexla-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nexla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexla/asyncapi/nexla-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexla-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/terms/nexla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexla/privacy/nexla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexla/compliance/nexla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nexla-compliance.yml
- group: other
  href: https://artifacts.apis.io/nexla/eligibility/nexla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexla-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nexla/data-license/nexla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexla-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nexla-opensource/nexla-agent-cli
created: '2026-08-26'
description: 'Nexla is an enterprise data integration and AI-data platform, founded in 2016 and headquartered in San Mateo, California. Its core abstraction is the Nexset — a logical, schema-aware, bi-directionally usable data product that Nexla generates automatically from any connected system. The platform spans ETL/ELT, streaming and CDC, API ingestion and delivery, RAG pipelines and, since 2026, an MCP Tools layer (MCP Studio, MCP Gateway, Agentic Probe) that turns governed Nexsets into task-scoped MCP servers for AI agents. Nexla exposes two public machine-readable contracts: a 274-operation OpenAPI 3.1 REST API covering flows, sources, Nexsets, sinks, credentials, transforms, projects, teams, organizations, access control, notifications, audit logs and metrics; and a 131-operation OpenAPI 3.1 GenAI (RAG + MCPaaS) API covering agentic RAG, nexset filters, skills, tools, toolsets, MCP gateway and audit receipts. First-party clients ship as a Python SDK, a TypeScript/JS SDK, a React embedding
  SDK and a Python CLI. Nexla is SOC 2 Type II, HIPAA, GDPR and CCPA compliant.'
finops:
- has_sources: true
  method: derived
  name: Nexla Finops
  primary_unit: ''
  service_category: ''
  slug: nexla-finops
  template: true
image: https://cdn.nexla.io/ui/assets/brand/v2/nexla-logo-color-portrait.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api-genai.nexla.io over streamable HTTP requiring an API key.
  name: Nexla MCP Server (MCP Tools / MCPaaS)
  slug: nexla-mcp-server-mcp-tools-mcpaas
modified: '2026-09-16'
name: Nexla
nav: Providers
network: true
overview: 'Nexla publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Access Control API, Approval Requests API, Async Tasks API, and 69 more. Tagged areas include Company, Data Integration, Data Engineering, ETL, and ELT.


  The Nexla catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nexla''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Nexla Plans Pricing
  plan_count: 3
  slug: nexla-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Nexla Rate Limits
  slug: nexla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nexla API Rules
  rule_count: 60
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 15
  slug: nexla-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.93
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 66.9
  provenance:
    conformance: first-party
    contracts:
      callable: 44.4
      derived: 0
      marker_coverage: 0.0
      total: 72
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/nexla/nexla-2026-09-02T150748.png
security:
- kind: authentication
  name: Nexla Authentication
  slug: nexla-authentication
  summary_line: http/apiKey · 6 schemes
- kind: domain-security
  name: Nexla Domain Security
  slug: nexla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexla Vulnerability Disclosure
  slug: nexla-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nexla Trust Center
  slug: nexla-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: nexla-build-a-data-flow
  slug: nexla-build-a-data-flow
  url: https://artifacts.apis.io/nexla/skills/nexla-build-a-data-flow.md
- name: nexla-monitor-and-triage-a-flow
  slug: nexla-monitor-and-triage-a-flow
  url: https://artifacts.apis.io/nexla/skills/nexla-monitor-and-triage-a-flow.md
- name: nexla-publish-a-governed-mcp-server
  slug: nexla-publish-a-governed-mcp-server
  url: https://artifacts.apis.io/nexla/skills/nexla-publish-a-governed-mcp-server.md
slug: nexla
tags:
- Company
- Data Integration
- Data Engineering
- ETL
- ELT
- Data Products
- Streaming
- Change Data Capture
- Data Governance
- Artificial Intelligence
- RAG
- MCP
- Agent Tools
- Data Pipeline
- Connectors
website: https://nexla.com/
---
