---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: Legacy v1 datasets surface. Create a dataset, append rows, set field types, parse fields, list and delete. Authenticated with an api_key query parameter on GET and an api_key JSON body field on POST/D
  name: Akkio Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List my datasets
    question: Which datasets exist in my Akkio account?
  - id: postDataset
    intent: Create, append to or parse a dataset
    question: How do I create a new dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 3
  slug: akkio-datasets-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: Legacy v1 models surface. List trained models and POST rows to a model to receive predictions with per-class probabilities. Akkio's own docs describe the newer /api/v1 Training routes as a better-desi
  name: Akkio Models API
  phrasing_intents:
  - id: getModels
    intent: List trained models
    question: Which predictive models have I trained?
  - id: postModel
    intent: Train a model or run a prediction
    question: How do I train a new predictive model in Akkio from one of my datasets?
  - id: deleteModel
    intent: Delete a trained model
    question: How do I delete a model I no longer need?
  phrasing_ops: 3
  slug: akkio-models-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Ad Analytics API from Akkio — 32 operation(s) for ad analytics.
  name: Akkio Ad Analytics API
  phrasing_intents:
  - id: _controller_chat_explore_ad_analytics_cpg_suite_chat_explore_post
    intent: Chat-explore ad analytics
    question: Can I ask a chat-style question about ad performance in the CPG suite?
  - id: _controller_get_existing_basket_analysis_ad_analytics_cpg_suite_basket_analysis_get_existing_post
    intent: Get an existing basket analysis
    question: Can I fetch the results of a basket analysis I already ran?
  - id: _controller_basket_analysis_ad_analytics_cpg_suite_basket_analysis__post
    intent: Analyze products bought together
    question: Which products are frequently purchased together with a given product?
  - id: _controller_get_existing_cpg_analysis_ad_analytics_cpg_suite_cpg_analysis_get_existing_post
    intent: Get an existing CPG analysis
    question: Can I fetch the results of a CPG analysis I already ran?
  - id: _controller_cpg_analysis_ad_analytics_cpg_suite_cpg_analysis__post
    intent: Analyze top CPG brands and categories
    question: Which brands and categories are performing best in my purchase data?
  - id: _controller_get_existing_purchase_behaviour_ad_analytics_cpg_suite_purchase_behaviour_get_existing_post
    intent: Get an existing purchase behaviour analysis
    question: Can I fetch the results of a purchase behaviour analysis I already ran?
  - id: _controller_purchase_categories_and_subcategories_ad_analytics_cpg_suite_purchase_behaviour__post
    intent: Analyze purchase behaviour by category or brand
    question: Which categories and subcategories drive the most purchases?
  - id: get_existing_trends_analysis_ad_analytics_cpg_suite_trends_analysis_get_existing_post
    intent: Get an existing trends analysis
    question: Can I fetch the results of a trends analysis I already ran?
  phrasing_ops: 32
  slug: akkio-ad-analytics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The admin API from Akkio — 2 operation(s) for admin.
  name: Akkio Admin API
  phrasing_intents:
  - id: llm_default_model_admin_llm_default_model_get
    intent: Get the default LLM model
    question: Which LLM model is set as the default?
  - id: models_admin_llm_models_get
    intent: List all LLM models
    question: What LLM models are available?
  phrasing_ops: 2
  slug: akkio-admin-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The API Specification API from Akkio — 2 operation(s) for api specification.
  name: Akkio API Specification API
  phrasing_intents:
  - id: _get_openapi_yaml_representation_api_v1_api_yaml_get
    intent: Get the OpenAPI YAML spec
    question: Where is the OpenAPI YAML file for Akkio's public endpoints?
  - id: _openapi_ui_api_v1_docs_get
    intent: Open the API Swagger UI
    question: How do I browse Akkio's API endpoints interactively?
  phrasing_ops: 2
  slug: akkio-api-specification-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Async Job API from Akkio — 2 operation(s) for async job.
  name: Akkio Async Job API
  phrasing_intents:
  - id: _get_status_for_job_id_async_job__async_job_id__status_get
    intent: Check the status of an async job
    question: Has my long-running async job finished yet?
  - id: _get_stream_for_job_id_async_job__async_job_id__stream_get
    intent: Stream the output of an async job
    question: Can I stream the output of an async job as it runs?
  phrasing_ops: 2
  slug: akkio-async-job-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The audience API from Akkio — 27 operation(s) for audience.
  name: Akkio Audience API
  phrasing_intents:
  - id: _controller_handle_train_lookalike_audience_audience_lookalike_train_post
    intent: Train a lookalike model for an audience
    question: How do I train a lookalike model on a seed audience?
  - id: _controller_handle_generate_lookalike_audience_audience_lookalike_generate_post
    intent: Generate a lookalike audience
    question: Can I generate a lookalike audience at a given confidence level?
  - id: _controller_handle_generate_lookalike_overview_audience_lookalike_stats_post
    intent: Get lookalike audience statistics
    question: What are the statistics for a lookalike audience at a given confidence?
  - id: _controller_handle_predict_execution_duration_audience_lookalike_duration__audience_id__get
    intent: Predict lookalike model execution time
    question: How long will training a lookalike model on an audience take?
  - id: _controller_handle_rerun_lookalike_audience_lookalike_rerun_post
    intent: Delete and retrain a lookalike model
    question: Can I delete existing lookalike data and retrain the model?
  - id: _controller_handle_train_segmentation_audience_audience_segmentation_build_post
    intent: Build a segmentation model for an audience
    question: How do I build a segmentation model for a customer audience?
  - id: _controller_handle_generate_segmentation_audience_audience_segmentation_audience_generate_post
    intent: Generate a segmentation audience
    question: Can I generate a new audience from specific clusters of a segmentation model?
  - id: _controller_handle_rerun_segmentation_audience_segmentation_rerun_post
    intent: Delete and retrain a segmentation model
    question: Can I delete existing segmentation data and retrain the model?
  phrasing_ops: 27
  slug: akkio-audience-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Audiences API from Akkio — 3 operation(s) for audiences.
  name: Akkio Audiences API
  phrasing_intents:
  - id: _get_status_audience_from_parsed_json__task_id__status_get
    intent: Check an audience creation task
    question: Has my audience creation task finished?
  - id: _get_result_audience_from_parsed_json__task_id__result_get
    intent: Get an audience created from parsed JSON
    question: Can I fetch the audience created from my parsed JSON?
  - id: _submit_audience_from_parsed_json_new_post
    intent: Create an audience from parsed JSON
    question: How do I create an audience from a parsed JSON object?
  phrasing_ops: 3
  slug: akkio-audiences-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Auth Integration API from Akkio — 1 operation(s) for auth integration.
  name: Akkio Auth Integration API
  phrasing_intents:
  - id: _controller_auth_integration_auth_integration_post
    intent: Integrate a controller with the auth system
    question: How do I connect a controller to the authentication system?
  phrasing_ops: 1
  slug: akkio-auth-integration-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The chart API from Akkio — 4 operation(s) for chart.
  name: Akkio Chart API
  phrasing_intents:
  - id: _controller_handle_edit_chart_edit_chart_chat__chat_history_id__post
    intent: Edit a chart inline in a chat
    question: How do I change a chart that was edited inside a chat history?
  - id: _controller_handle_edit_chart2_edit_chart_saved__chart_id__post
    intent: Edit a chart copied out of a chat
    question: Can I edit a chart I copied out of a chat conversation?
  - id: _controller_chart_refresh_chart_refresh_post
    intent: Refresh a chart's data
    question: How do I reload a chart's data from its source?
  - id: _controller_enrich_chart_chart_jobs_enrich_post
    intent: Enrich a chart's data
    question: Can I add more data to a chart that's already built?
  phrasing_ops: 4
  slug: akkio-chart-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore API from Akkio — 28 operation(s) for chat explore.
  name: Akkio Chat Explore API
  phrasing_intents:
  - id: _get_chat_explore_status_api_v1_chat_explore_status__task_id__get
    intent: Check a Chat Explore task
    question: Has my Chat Explore task finished?
  - id: _get_chat_api_v1_chat_explore_chats__id__get
    intent: Get a Chat Explore chat
    question: Can I fetch a chat from Chat Explore by its ID?
  - id: _submit_chat_explore_query_api_v1_chat_explore_new_post
    intent: Ask a Chat Explore question
    question: How do I ask a question of my data through Chat Explore?
  - id: chat_explore_route_chat_explore_post
    intent: Route a chat message to Chat Explore
    question: Can I send a chat message directly to Chat Explore through the /chat-explore route?
  - id: _controller_chat_explore_multi_table_chat_explore_post
    intent: Route a multi-table chat message to Chat Explore
    question: Can I send a chat message to the multi-table chat-explore route?
  - id: chat_explore_suggestions_route_async_multi_table_chat_explore_suggestions_post
    intent: Generate multi-table chat suggestions
    question: Can I get suggestions for a multi-table chat without waiting?
  - id: _controller_chat_explore_multi_table_chat_explore_chat_explore_post
    intent: Route a chat to multi-table chat-explore
    question: Can I send a chat message to the multi_table_chat_explore route?
  - id: chat_explore_suggestions_route_async_multi_table_chat_explore_chat_explore_suggestions_post
    intent: Generate async multi_table_chat_explore suggestions
    question: Can I get suggestions for multi_table_chat_explore asynchronously?
  phrasing_ops: 28
  slug: akkio-chat-explore-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Chart Update API from Akkio — 1 operation(s) for chat explore chart update.
  name: Akkio Chat Explore Chart Update API
  phrasing_intents:
  - id: chat_explore_chart_update_route_chat_explore_chart_update_post
    intent: Refresh a chat explore chart's data
    question: How do I refresh the data behind a chat explore chart?
  phrasing_ops: 1
  slug: akkio-chat-explore-chart-update-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Ratings API from Akkio — 1 operation(s) for chat explore ratings.
  name: Akkio Chat Explore Ratings API
  phrasing_intents:
  - id: chat_explore_ratings_route_chat_explore_ratings_post
    intent: Rate a chat message in a dataset
    question: How do I rate a specific message in a chat dataset?
  phrasing_ops: 1
  slug: akkio-chat-explore-ratings-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Chat Explore Suggestions API from Akkio — 1 operation(s) for chat explore suggestions.
  name: Akkio Chat Explore Suggestions API
  phrasing_intents:
  - id: chat_explore_suggestions_route_chat_explore_suggestions_post
    intent: Suggest chat explore prompts for a dataset
    question: Can I get prompt suggestions for a dataset in the chat explore view?
  phrasing_ops: 1
  slug: akkio-chat-explore-suggestions-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Clone Lifecycle API from Akkio — 1 operation(s) for clone lifecycle.
  name: Akkio Clone Lifecycle API
  phrasing_intents:
  - id: _controller_clone_lifecycle_clone_lifecycle_post
    intent: Clone a lifecycle
    question: How do I clone a lifecycle?
  phrasing_ops: 1
  slug: akkio-clone-lifecycle-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Cluster Suggestions API from Akkio — 1 operation(s) for cluster suggestions.
  name: Akkio Cluster Suggestions API
  phrasing_intents:
  - id: _handle_cluster_suggestions_cluster_suggestions_post
    intent: Get clustering suggestions for a dataset
    question: How do I get suggested clusters for a dataset?
  phrasing_ops: 1
  slug: akkio-cluster-suggestions-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Create Integration Output API from Akkio — 1 operation(s) for create integration output.
  name: Akkio Create Integration Output API
  phrasing_intents:
  - id: _controller_create_integration_output_create_integration_output_post
    intent: Create an integration output
    question: How do I generate an output record for an integration?
  phrasing_ops: 1
  slug: akkio-create-integration-output-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dashboard Name API from Akkio — 1 operation(s) for dashboard name.
  name: Akkio Dashboard Name API
  phrasing_intents:
  - id: _controller_dashboard_name_dashboard_name_post
    intent: Suggest dashboard names from chart names
    question: Can I get dashboard names suggested from a list of chart names?
  phrasing_ops: 1
  slug: akkio-dashboard-name-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Data Sources API from Akkio — 5 operation(s) for data sources.
  name: Akkio Data Sources API
  phrasing_intents:
  - id: _get_datasource_by_org_datasources_get
    intent: List my organization's data sources
    question: Which data sources are connected to my organization?
  - id: _create_new_datasource_datasources_post
    intent: Create a data source
    question: How do I connect a new database as a data source?
  - id: _get_datasource_datasources__datasource_id__get
    intent: Get a data source
    question: What type and credentials does a particular data source have?
  - id: _update_datasource_datasources__datasource_id__put
    intent: Update a data source
    question: How do I change the credentials on an existing data source?
  - id: _delete_datasource_datasources__datasource_id__delete
    intent: Delete a data source
    question: How do I remove a data source I no longer use?
  - id: _refresh_datasource_datasources_gen_supplemental_info__datasource_id__get
    intent: Refresh a data source's supplemental info
    question: How do I regenerate the supplemental info for a data source?
  - id: _refresh_datasource_for_team_datasources_refresh_datasource_for_team__team_id__post
    intent: Refresh a data source for a team
    question: How do I refresh a data source so a team's watches pick up new data?
  - id: _get_datasource_partition_date_datasources_recency__datasource_id__get
    intent: Get a data source's latest partition date
    question: When was the most recent data partition for a data source?
  phrasing_ops: 8
  slug: akkio-data-sources-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dataset Snapshot API from Akkio — 1 operation(s) for dataset snapshot.
  name: Akkio Dataset Snapshot API
  phrasing_intents:
  - id: _controller_dataset_snapshot_dataset_snapshot_post
    intent: Get a preview snapshot of a dataset
    question: Can I get a preview of a dataset's data before parsing it?
  phrasing_ops: 1
  slug: akkio-dataset-snapshot-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Dataset Updates API from Akkio — 1 operation(s) for dataset updates.
  name: Akkio Dataset Updates API
  phrasing_intents:
  - id: update_dataset_update_dataset__dataset_id__post
    intent: Update a dataset's fields
    question: How do I change the fields of an existing dataset?
  phrasing_ops: 1
  slug: akkio-dataset-updates-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The distribution API from Akkio — 3 operation(s) for distribution.
  name: Akkio Distribution API
  phrasing_intents:
  - id: _create_target_audience_distribution_platform_one_target_create_post
    intent: Create a PlatformOne syndication group
    question: How do I create a new PlatformOne target for syndicating audiences?
  - id: _delete_target_audience_distribution_platform_one_target_delete__target_id__post
    intent: Delete a PlatformOne syndication group
    question: How do I delete a PlatformOne target I no longer syndicate to?
  - id: _distribute_audience_distribution_distribute_post
    intent: Distribute an audience to targets
    question: How do I push an audience distribution group to its targets?
  phrasing_ops: 3
  slug: akkio-distribution-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Entertainment Suite API from Akkio — 5 operation(s) for entertainment suite.
  name: Akkio Entertainment Suite API
  phrasing_intents:
  - id: _controller_build_trends_entertainment_suite_trends_build_post
    intent: Build entertainment trends for a timeframe
    question: How do I generate entertainment trends for a DMA or demographic audience over a timeframe?
  - id: _controller_build_reflections_entertainment_suite_trends_build_reflections_post
    intent: Build reflections for a trend
    question: How do I get reflections for a trend I already built?
  - id: _controller_build_plot_entertainment_suite_analytics_build_plot_post
    intent: Build a plot for key analytics
    question: Can I generate a trend line or bar chart for a set of titles over a timeframe?
  - id: _controller_build_plot_summaries_entertainment_suite_analytics_build_analytics_summary_post
    intent: Build global summaries for a trend
    question: How do I get a global summary for a trend?
  - id: _controller_chat_explore_entertainment_suite_chat_explore_post
    intent: Chat with the entertainment suite explorer
    question: Can I chat with the entertainment suite explorer to explore trends?
  phrasing_ops: 5
  slug: akkio-entertainment-suite-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Event Handler API from Akkio — 1 operation(s) for event handler.
  name: Akkio Event Handler API
  phrasing_intents:
  - id: _handle_slack_events_slack_events_post
    intent: Handle Slack events
    question: How does Akkio respond to a user mentioning it in Slack?
  phrasing_ops: 1
  slug: akkio-event-handler-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The FastAPI API from Akkio — 3 operation(s) for fastapi.
  name: Akkio Fast API
  phrasing_intents:
  - id: _request_route_get__get
    intent: Send a request to the root path
    question: How do I send a request to the root path of the Fast API?
  - id: _request_route_post__post
    intent: Send a request to the root path
    question: How do I post a request to the root path?
  - id: external_api_route_get_v1__route__get
    intent: Call an external API route
    question: How do I call an external API route through the Fast API?
  - id: external_api_route_post_v1__route__post
    intent: Post to an external API route
    question: How do I post to an external API route?
  - id: external_api_route_delete_v1__route__delete
    intent: Delete an external API route
    question: How do I delete an external API route?
  - id: api_route_get_api_get
    intent: Call the API route
    question: How do I call the /api route?
  - id: api_route_post_api_post
    intent: Post to the API route
    question: How do I post to the /api route?
  phrasing_ops: 7
  slug: akkio-fastapi-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Forecast Preview API from Akkio — 1 operation(s) for forecast preview.
  name: Akkio Forecast Preview API
  phrasing_intents:
  - id: _controller_forecast_preview_forecast_preview_post
    intent: Preview a forecast
    question: Can I preview a forecast before saving it?
  phrasing_ops: 1
  slug: akkio-forecast-preview-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Document Upload Url API from Akkio — 1 operation(s) for generate document upload url.
  name: Akkio Generate Document Upload Url API
  phrasing_intents:
  - id: get_document_signed_upload_url_generate_document_upload_url_get
    intent: Get a signed upload URL for a document
    question: How does the frontend upload a document directly to S3?
  phrasing_ops: 1
  slug: akkio-generate-document-upload-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Download Url API from Akkio — 1 operation(s) for generate download url.
  name: Akkio Generate Download Url API
  phrasing_intents:
  - id: get_signed_download_url_generate_download_url_get
    intent: Get a signed download URL for a file
    question: How does the frontend download a file from S3 without going through the server?
  phrasing_ops: 1
  slug: akkio-generate-download-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Download Url With Dataset Id API from Akkio — 1 operation(s) for generate download url with dataset id.
  name: Akkio Generate Download Url With Dataset Id API
  phrasing_intents:
  - id: get_signed_download_url_with_dataset_id_generate_download_url_with_dataset_id_get
    intent: Generate a download URL for a dataset file
    question: How does the frontend download a file from a dataset without going through the server?
  phrasing_ops: 1
  slug: akkio-generate-download-url-with-dataset-id-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Upload Dataset Url API from Akkio — 1 operation(s) for generate upload dataset url.
  name: Akkio Generate Upload Dataset Url API
  phrasing_intents:
  - id: get_signed_upload_dataset_url_generate_upload_dataset_url_get
    intent: Get a signed upload URL for a dataset
    question: How does the frontend upload a dataset file to S3?
  phrasing_ops: 1
  slug: akkio-generate-upload-dataset-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generate Upload Url API from Akkio — 1 operation(s) for generate upload url.
  name: Akkio Generate Upload Url API
  phrasing_intents:
  - id: get_signed_upload_url_generate_upload_url_get
    intent: Get a signed upload URL for a file
    question: How does the frontend upload a file directly to S3?
  phrasing_ops: 1
  slug: akkio-generate-upload-url-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Generative Dashboard API from Akkio — 3 operation(s) for generative dashboard.
  name: Akkio Generative Dashboard API
  phrasing_intents:
  - id: gendash_status_route_gendash_status__flow_id__get
    intent: Check a generative dashboard's status
    question: Has my generative dashboard finished generating?
  - id: generate_dashboard_route_generate_dashboard__flow_id__post
    intent: Generate a generative dashboard
    question: How do I generate a dashboard from a Gendash flow?
  - id: regenerate_dashboard_route_regenerate_gd_chart__flow_id___chart_id__post
    intent: Regenerate one chart in a generative dashboard
    question: Can I regenerate just one chart in a generative dashboard?
  phrasing_ops: 3
  slug: akkio-generative-dashboard-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Get Cleaning Ops API from Akkio — 1 operation(s) for get cleaning ops.
  name: Akkio Get Cleaning Ops API
  phrasing_intents:
  - id: _controller_get_cleaning_ops_get_cleaning_ops_get
    intent: List cleaning operations
    question: Which cleaning operations are available?
  phrasing_ops: 1
  slug: akkio-get-cleaning-ops-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Group Forecast API from Akkio — 1 operation(s) for group forecast.
  name: Akkio Group Forecast API
  phrasing_intents:
  - id: _controller_group_forecast_group_forecast_post
    intent: Forecast group-level outcomes
    question: Can I forecast group-level results for a set of records?
  phrasing_ops: 1
  slug: akkio-group-forecast-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Health API from Akkio — 1 operation(s) for health.
  name: Akkio Health API
  phrasing_intents:
  - id: _health_check_slash_health_controller_health_get
    intent: Check the API health endpoint
    question: Is the Akkio Health API up right now?
  phrasing_ops: 1
  slug: akkio-health-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Health Check API from Akkio — 1 operation(s) for health check.
  name: Akkio Health Check API
  phrasing_intents:
  - id: _health_check_get_health_check_get
    intent: Check the service health
    question: Is the service up and responding?
  - id: _health_check_head_health_check_head
    intent: Ping the service health with a HEAD request
    question: Can I send a lightweight HEAD request to confirm the service is up?
  phrasing_ops: 2
  slug: akkio-health-check-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Hubspot Contacts API from Akkio — 1 operation(s) for hubspot contacts.
  name: Akkio Hubspot Contacts API
  phrasing_intents:
  - id: _controller_hubspot_contacts_hubspot_contacts_get
    intent: List HubSpot contacts
    question: How do I pull my HubSpot contacts into Akkio?
  phrasing_ops: 1
  slug: akkio-hubspot-contacts-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Images API from Akkio — 4 operation(s) for images.
  name: Akkio Images API
  phrasing_intents:
  - id: _get_image_url_for_generic_prompt_images_generic_get
    intent: Get a generated image URL from a prompt
    question: Can I generate an image from a text prompt and get its URL?
  - id: _get_image_url_for_tv_show_controller_images_tv_get
    intent: Get a TV show image URL
    question: Can I get a logo image for a TV show?
  - id: _get_image_url_for_company_controller_images_company_get
    intent: Get a network or device image URL
    question: Can I get a logo image for a broadcast network or service?
  - id: _get_image_url_for_genre_controller_images_genre_get
    intent: Get a genre image URL
    question: Can I get a genre image for a TV genre like comedy or drama?
  phrasing_ops: 4
  slug: akkio-images-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Inference API from Akkio — 1 operation(s) for inference.
  name: Akkio Inference API
  phrasing_intents:
  - id: _controller_inference_get_inference_get
    intent: Get the inference controller
    question: What does the inference controller return?
  - id: _controller_inference_inference_post
    intent: Run inference on the controller
    question: How do I send data to the inference controller?
  phrasing_ops: 2
  slug: akkio-inference-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Inference Status API from Akkio — 1 operation(s) for inference status.
  name: Akkio Inference Status API
  phrasing_intents:
  - id: _controller_inference_status_inference_status_get
    intent: Check the inference controller status
    question: Is the inference controller up and running?
  phrasing_ops: 1
  slug: akkio-inference-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The insight API from Akkio — 1 operation(s) for insight.
  name: Akkio Insight API
  phrasing_intents:
  - id: _controller_chat_explore_insight_chat_explore_post
    intent: Explore data with a chat prompt
    question: Can I ask a chat-style question over my Akkio data?
  phrasing_ops: 1
  slug: akkio-insight-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Integrations API from Akkio — 35 operation(s) for integrations.
  name: Akkio Integrations API
  phrasing_intents:
  - id: get_google_analytics_accounts_route_integrations_introspect_google_analytics_4__connection_id__accounts_get
    intent: List Google Analytics 4 accounts
    question: Which Google Analytics 4 accounts can I report on?
  - id: get_google_analytics_properties_route_integrations_introspect_google_analytics_4__connection_id___account_id__properties_get
    intent: List GA4 properties in an account
    question: What GA4 properties belong to an account?
  - id: get_google_analytics_dimensions_route_integrations_introspect_google_analytics_4__connection_id___account_id___property_id__dimensions_get
    intent: List GA4 dimensions for a property
    question: Which dimensions can I use in GA4 reports?
  - id: get_google_analytics_metrics_route_integrations_introspect_google_analytics_4__connection_id___account_id___property_id__metrics_get
    intent: List GA4 metrics for a property
    question: Which metrics can I report on in GA4?
  - id: post_google_analytics_validate_report_route_integrations_introspect_google_analytics_4__connection_id___account_id___property_id__validate_report_post
    intent: Validate a GA4 report
    question: Can I check a GA4 report's metrics and dimensions before running it?
  - id: get_google_analytics_account_children_route_integrations_introspect_google_ads__connection_id__accounts__login_customer_id___customer_id__children_get
    intent: List Google Ads account children
    question: Which Google Ads accounts are children of a given account?
  - id: get_google_analytics_top_level_account_route_integrations_introspect_google_ads__connection_id__accounts_top_get
    intent: List top-level Google Ads accounts
    question: Which top-level Google Ads accounts can I report on?
  - id: get_google_analytics_accounts_route_integrations_introspect_google_ads__connection_id__accounts_get
    intent: List Google Ads accounts
    question: Which Google Ads accounts are linked to a connection?
  phrasing_ops: 35
  slug: akkio-integrations-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The knowledge API from Akkio — 3 operation(s) for knowledge.
  name: Akkio Knowledge API
  phrasing_intents:
  - id: parse_knowledge_parse__document_id__post
    intent: Parse an uploaded document
    question: How do I get the text extracted from a document I uploaded?
  - id: chat_explore_suggestions_route_async_knowledge_chat_explore_suggestions_post
    intent: Generate chat explore suggestions
    question: Can I get chat suggestions for several documents at once?
  - id: _controller_chat_explore_knowledge_chat_explore_post
    intent: Chat with my knowledge base
    question: How do I ask a question against my knowledge base?
  phrasing_ops: 3
  slug: akkio-knowledge-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Categorical Field Values API from Akkio — 1 operation(s) for list categorical field values.
  name: Akkio List Categorical Field Values API
  phrasing_intents:
  - id: _controller_list_categorical_field_values_list_categorical_field_values_get
    intent: List categorical field values
    question: What values can a categorical field take?
  phrasing_ops: 1
  slug: akkio-list-categorical-field-values-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Flow Fields API from Akkio — 1 operation(s) for list flow fields.
  name: Akkio List Flow Fields API
  phrasing_intents:
  - id: _controller_list_flow_fields_list_flow_fields_get
    intent: List fields available in a flow
    question: Which fields can I use in a flow?
  phrasing_ops: 1
  slug: akkio-list-flow-fields-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The List Zapier Flows API from Akkio — 1 operation(s) for list zapier flows.
  name: Akkio List Zapier Flows API
  phrasing_intents:
  - id: _controller_list_zapier_flows_list_zapier_flows_get
    intent: List Zapier flows
    question: Which Zapier flows are connected to my Akkio account?
  phrasing_ops: 1
  slug: akkio-list-zapier-flows-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The llm_meltano_helper API from Akkio — 1 operation(s) for llm_meltano_helper.
  name: Akkio Llm Meltano Helper API
  phrasing_intents:
  - id: _controller_parse_error_llm_meltano_helper_parse_error_post
    intent: Ask the LLM to explain a Meltano error
    question: How do I get an LLM to explain a Meltano error message?
  phrasing_ops: 1
  slug: akkio-llm-meltano-helper-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Llm Summarizer API from Akkio — 1 operation(s) for llm summarizer.
  name: Akkio Llm Summarizer API
  phrasing_intents:
  - id: _controller_generate_summary_llm_summarizer_generate_post
    intent: Summarize a snippet with an LLM
    question: How do I get a short summary of a long text snippet?
  phrasing_ops: 1
  slug: akkio-llm-summarizer-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Location Intelligence API from Akkio — 5 operation(s) for location intelligence.
  name: Akkio Location Intelligence API
  phrasing_intents:
  - id: _controller_model_param_chat_location_intelligence_chat_params_post
    intent: Define location intelligence parameters
    question: How do I set the parameters for location intelligence?
  - id: _controller_generate_location_intelligence_generate_post
    intent: Generate location intelligence data
    question: How do I generate location intelligence for a zip code and audience?
  - id: _controller_get_categories_with_places_location_intelligence_categories_with_places_post
    intent: Find categories and places matching a search
    question: Which categories and places match a search string?
  - id: _controller_get_categories_all_places_location_intelligence_categories_all_places_post
    intent: List places in categories
    question: What places are in a given set of categories?
  - id: _controller_chat_explore_location_intelligence_chat_explore_post
    intent: Explore location intelligence with chat
    question: How do I explore location intelligence interactively?
  phrasing_ops: 5
  slug: akkio-location-intelligence-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The measurement API from Akkio — 10 operation(s) for measurement.
  name: Akkio Measurement API
  phrasing_intents:
  - id: build_chart_measurement_build_chart_post
    intent: Build a chart from measurement filters
    question: How do I build a chart from measurement filters?
  - id: chart_summary_measurement_chart_summary_post
    intent: Summarize a chart's data
    question: How do I get a summary of a chart's data?
  - id: dashboard_summary_measurement_dashboard_summary_post
    intent: Summarize several charts into a dashboard
    question: How do I combine several measurement charts into one dashboard summary?
  - id: _get_banner_image_measurement_dashboard_banner_image_post
    intent: Get a dashboard banner image
    question: How do I get a banner image for a dashboard?
  - id: _controller_chat_explore_measurement_chat_explore_post
    intent: Explore measurement data with chat
    question: Can I ask questions about measurement data and get answers?
  - id: _controller_chart_refresh_measurement_chart_refresh_post
    intent: Refresh a chart's data
    question: How do I refresh a chart with a new measurement filter?
  - id: build_chart_ad_analytics_measurement_build_chart_post
    intent: Build an ad analytics chart
    question: How do I build a chart from ad analytics filters?
  - id: chart_summary_ad_analytics_measurement_chart_summary_post
    intent: Plot chart summary data
    question: How do I show ad performance data on a chart?
  phrasing_ops: 10
  slug: akkio-measurement-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Merge API from Akkio — 1 operation(s) for merge.
  name: Akkio Merge API
  phrasing_intents:
  - id: _controller_merge_merge_post
    intent: Merge two datasets together
    question: How do I combine two datasets into one?
  phrasing_ops: 1
  slug: akkio-merge-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Merge Status API from Akkio — 1 operation(s) for merge status.
  name: Akkio Merge Status API
  phrasing_intents:
  - id: _controller_merge_status_merge_status_post
    intent: Check the status of a merge
    question: Is my data merge finished?
  phrasing_ops: 1
  slug: akkio-merge-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The metrics API from Akkio — 1 operation(s) for metrics.
  name: Akkio Metrics API
  phrasing_intents:
  - id: get_online_worker_count_metrics_online_worker_count_get
    intent: Get the number of online Celery workers
    question: How many Celery workers are online right now?
  phrasing_ops: 1
  slug: akkio-metrics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The modeling API from Akkio — 12 operation(s) for modeling.
  name: Akkio Modeling API
  phrasing_intents:
  - id: _get_churnable_tables_controller_modeling_propensity_churnable_tables_get
    intent: List tables a propensity model can be built on
    question: Which tables can I build a propensity model on?
  - id: _get_provider_fields_controller_modeling_propensity_provider_fields_post
    intent: Get provider fields for a column
    question: What fields does a given column in a table have for modeling?
  - id: _generate_preview_controller_modeling_propensity_generate_preview_post
    intent: Preview a propensity model's lapse or churn
    question: Can I preview a lapse or churn model before training?
  - id: _generate_fi_controller_modeling_propensity_generate_fi_post
    intent: Generate feature importance for a model
    question: Which columns are most important for a model's predictions?
  - id: _train_model_controller_modeling_propensity_train_model_post
    intent: Train a propensity model
    question: How do I train a model to predict churn?
  - id: _predict_controller_modeling_propensity_predict_post
    intent: Predict churn probability for a time window
    question: What is the churn probability for my customers over the next 30 days?
  - id: _create_audience_from_predictions_controller_modeling_propensity_create_audience_post
    intent: Create an audience from predictions
    question: How do I turn a churn prediction into a new audience?
  - id: _create_audience_from_backtest_controller_modeling_propensity_create_audience_from_backtest_post
    intent: Create an audience from a backtest
    question: Can I create a loyal audience from a backtest?
  phrasing_ops: 12
  slug: akkio-modeling-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Nonce API from Akkio — 1 operation(s) for nonce.
  name: Akkio Nonce API
  phrasing_intents:
  - id: _handle_nonce_nonce_get
    intent: Get a fresh nonce
    question: How do I get a new random nonce for a request?
  phrasing_ops: 1
  slug: akkio-nonce-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Parse API from Akkio — 1 operation(s) for parse.
  name: Akkio Parse API
  phrasing_intents:
  - id: _parse_route_parse_post
    intent: Parse a file into a dataset
    question: How do I turn a CSV or Excel file into a dataset?
  phrasing_ops: 1
  slug: akkio-parse-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The platform-one API from Akkio — 2 operation(s) for platform-one.
  name: Akkio Platform One API
  phrasing_intents:
  - id: _create_target_audience_distribution_platform_one_target_create_post
    intent: Create a PlatformOne syndication group
    question: How do I create a new syndication group for PlatformOne?
  - id: _delete_target_audience_distribution_platform_one_target_delete__target_id__post
    intent: Delete a PlatformOne syndication group
    question: How do I remove a PlatformOne syndication group?
  phrasing_ops: 2
  slug: akkio-platform-one-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Projects API from Akkio — 2 operation(s) for projects.
  name: Akkio Projects API
  phrasing_intents:
  - id: _get_project_api_v1_projects__project_id__get
    intent: Get a project's custom instructions
    question: What custom instructions are attached to a project?
  - id: _update_project_api_v1_projects__project_id__put
    intent: Update a project's custom instructions
    question: How do I change the chat instructions of a project?
  - id: _delete_project_api_v1_projects__project_id__delete
    intent: Delete a project
    question: How do I delete a project?
  - id: _create_new_project_api_v1_projects_post
    intent: Create a new project
    question: How do I create a new project?
  phrasing_ops: 4
  slug: akkio-projects-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Proof of Concept API from Akkio — 15 operation(s) for proof of concept.
  name: Akkio Proof of Concept API
  phrasing_intents:
  - id: _controller_health_proof_of_concept_example_health_get
    intent: Check the example service health
    question: Is the example service up and responding?
  - id: _controller_chat_explore_proof_of_concept_example_chat_explore_post
    intent: Explore a chat in the example service
    question: Can I send a chat message to the example service?
  - id: _controller_chat_explore_suggestions_proof_of_concept_example_chat_explore_suggestions_get
    intent: Get chat explore suggestions for the example service
    question: What suggestions does the example chat explore generate?
  - id: _create_forecast_proof_of_concept_forecasting_create_post
    intent: Create a forecast for a scenario
    question: How do I forecast a scenario with a given datapoints ratio?
  - id: _create_suggestions_proof_of_concept_forecasting_suggestions_post
    intent: Generate forecasting suggestions
    question: Can I get forecasting suggestions for a chart?
  - id: chat_explore_suggestions_route_async_proof_of_concept_rco_chat_explore_suggestions_post
    intent: Generate chat explore suggestions asynchronously
    question: Can I generate chat explore suggestions in the background?
  - id: _controller_chat_explore_proof_of_concept_rco_chat_explore_post
    intent: Explore a chat in the RCO service
    question: Can I send a chat message to the RCO service?
  - id: _get_available_reach_curve_units_proof_of_concept_rco_available_reach_curve_units_post
    intent: Get available reach curve units for a target
    question: How many reach curve units are available for a target audience?
  phrasing_ops: 15
  slug: akkio-proof-of-concept-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Refresh API from Akkio — 1 operation(s) for refresh.
  name: Akkio Refresh API
  phrasing_intents:
  - id: _refresh_route_refresh_post
    intent: Refresh a dataset route
    question: How do I refresh a dataset route so it picks up new data?
  phrasing_ops: 1
  slug: akkio-refresh-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Refresh Live Flow Dataset API from Akkio — 4 operation(s) for refresh live flow dataset.
  name: Akkio Refresh Live Flow Dataset API
  phrasing_intents:
  - id: _controller_refresh_live_flow_dataset_refresh_live_flow_dataset_async_job_post
    intent: Refresh a live flow dataset ad-hoc
    question: How do I kick off an immediate refresh of a live flow dataset?
  - id: _controller_refresh_live_flow_dataset_async_new_refresh_live_flow_dataset_new_post
    intent: Refresh a live flow dataset and get a task ID
    question: Can I refresh a live flow dataset and get a task ID to poll later?
  - id: _controller_refresh_live_flow_dataset_async_status_refresh_live_flow_dataset_status__task_id__get
    intent: Check a live flow dataset refresh task
    question: Is my live flow dataset refresh done yet?
  - id: _controller_refresh_live_flow_dataset_async_result_refresh_live_flow_dataset_results__task_id__get
    intent: Get a live flow dataset refresh result
    question: Where do I fetch the transformed data from a live flow refresh?
  phrasing_ops: 4
  slug: akkio-refresh-live-flow-dataset-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Rfm API from Akkio — 6 operation(s) for rfm.
  name: Akkio Rfm API
  phrasing_intents:
  - id: _controller_build_rfm_lookup_rfm_build_lookup_post
    intent: Build an RFM lookup table
    question: How do I build the lookup table for an RFM model?
  - id: _controller_build_rfm_configuration_rfm_build_configuration_post
    intent: Configure an RFM model
    question: How do I configure an RFM model with a given number of segments?
  - id: _controller_build_growth_framework_rfm_build_growth_framework_post
    intent: Build a growth framework for an RFM model
    question: How do I build a growth framework for an RFM model?
  - id: _controller_build_audience_for_growth_framework_rfm_build_audience_for_growth_framework_post
    intent: Build an audience from a growth framework
    question: How do I build an audience from a growth framework?
  - id: _controller_build_audience_for_rfm_rfm_build_audience_for_rfm_post
    intent: Build an audience from RFM segments
    question: How do I build an audience from RFM segments?
  - id: _controller_chat_explore_rfm_chat_explore_post
    intent: Chat with RFM data
    question: Can I chat with RFM data to explore it?
  phrasing_ops: 6
  slug: akkio-rfm-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The RFM UPC Processing API from Akkio — 4 operation(s) for rfm upc processing.
  name: Akkio RFM UPC Processing API
  phrasing_intents:
  - id: generate_upload_url_rfm_upc_upload_post
    intent: Get a signed URL to upload a UPC file
    question: How do I upload a UPC file for RFM processing?
  - id: process_upc_file_rfm_upc_post
    intent: Process a UPC file from S3
    question: How do I match UPCs in a file I uploaded to S3?
  - id: generate_upload_url_ad_analytics_rfm_upc_upload_post
    intent: Get a signed URL to upload an ad analytics UPC file
    question: How do I upload a UPC file for ad analytics?
  - id: process_upc_file_ad_analytics_rfm_upc_post
    intent: Process an ad analytics UPC file from S3
    question: How do I match UPCs in an ad analytics file I uploaded to S3?
  phrasing_ops: 4
  slug: akkio-rfm-upc-processing-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The segment API from Akkio — 3 operation(s) for segment.
  name: Akkio Segment API
  phrasing_intents:
  - id: _get_segment_segment__segment_id__get
    intent: Get a segment
    question: How do I look up a segment by its ID?
  - id: _get_questions_segment_questions_post
    intent: Get survey questions for a topic
    question: Can I get the survey questions for a given topic?
  - id: _controller_chat_explore_segment_chat_explore_post
    intent: Chat with the segment explorer
    question: Can I chat with the segment explorer to explore segments?
  phrasing_ops: 3
  slug: akkio-segment-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Shopify API from Akkio — 3 operation(s) for shopify.
  name: Akkio Shopify API
  phrasing_intents:
  - id: _handle_initiate_from_app_store_shopify_oauth_redirect_external_get
    intent: Start a Shopify app install from the App Store
    question: What happens when a merchant installs my app from the Shopify App Store?
  - id: _handle_redirect_from_akkio_shopify_oauth_redirect_get
    intent: Start a Shopify install from our website
    question: How do I connect a Shopify store to my app from our website?
  - id: _handle_callback_shopify_oauth_callback_get
    intent: Complete a Shopify install with the OAuth callback
    question: How do I turn the temporary token into a permanent Shopify token?
  phrasing_ops: 3
  slug: akkio-shopify-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Slack App API from Akkio — 5 operation(s) for slack app.
  name: Akkio Slack App API
  phrasing_intents:
  - id: handle_callback_slack_oauth_callback_get
    intent: Complete the Slack OAuth flow
    question: How do I finish the OAuth flow after a user grants scopes?
  - id: _handle_slack_events_slack_events_post
    intent: Handle Slack events
    question: How does the app respond to mentions or commands in Slack?
  - id: _create_channel_for_dataset_slack_channels_datasets_post
    intent: Create a Slack channel for a dataset
    question: How do I create a Slack channel for a dataset?
  - id: _get_by_dataset_id_slack_channels_datasets_get
    intent: Get a Slack channel dataset mapping
    question: Which Slack channel is mapped to a dataset?
  - id: _exists_credentials_by_owner_id_controller_slack_credentials_exists_get
    intent: Check if Slack credentials exist for an owner
    question: Do we already have Slack credentials for this user?
  - id: _scopes_are_current_controller_slack_credentials_scopes_are_current__owner_id__get
    intent: Check whether Slack scopes are current
    question: Are the scopes on file for this user still valid?
  phrasing_ops: 6
  slug: akkio-slack-app-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Snapshot API from Akkio — 1 operation(s) for snapshot.
  name: Akkio Snapshot API
  phrasing_intents:
  - id: snapshot_route_get_snapshot_get
    intent: Get the current snapshot
    question: What does the current snapshot contain?
  - id: snapshot_route_post_snapshot_post
    intent: Take a new snapshot
    question: How do I take a new snapshot?
  phrasing_ops: 2
  slug: akkio-snapshot-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Stats API from Akkio — 3 operation(s) for stats.
  name: Akkio Stats API
  phrasing_intents:
  - id: _controller_adhoc_insights_stats_insights_adhoc_post
    intent: Generate an ad hoc insight
    question: Can I generate an ad hoc insight for an audience with a custom context?
  - id: _controller_handle_audience_insights_stats_insights_generate__audience_id__post
    intent: Generate insights for an audience
    question: How do I get insights for a specific audience?
  - id: _controller_handle_audience_insights_for_timeframe_stats_insights_timeframe_generate_post
    intent: Generate insights for an audience over a timeframe
    question: Can I generate content, media and purchase insights for an audience over a specific timeframe?
  phrasing_ops: 3
  slug: akkio-stats-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Status API from Akkio — 1 operation(s) for status.
  name: Akkio Status API
  phrasing_intents:
  - id: status_route_get_status_get
    intent: Check the service status
    question: Is the Akkio service up right now?
  - id: status_route_post_status_post
    intent: Send a status check request
    question: How do I send a status check request to the server?
  phrasing_ops: 2
  slug: akkio-status-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Synthetics API from Akkio — 6 operation(s) for synthetics.
  name: Akkio Synthetics API
  phrasing_intents:
  - id: _synthetics_sanity_synthetics_sanity_get
    intent: Check synthetics connectivity
    question: Is the synthetics service up and reachable?
  - id: _synthetics_datasources_summary_synthetics_datasources_summary_get
    intent: Count resolved synthetics datasources
    question: How many synthetics datasources does my resolved organization have?
  - id: _synthetics_instance_datasources_synthetics_instance_datasources_get
    intent: Count instance synthetics datasources
    question: How many synthetics datasources exist across the whole instance?
  - id: _synthetics_instance_organizations_synthetics_instance_organizations_get
    intent: Count instance organizations
    question: How many organizations exist in my synthetics instance?
  - id: _synthetics_instance_stale_datasource_tables_synthetics_instance_datasources_supplemental_info_stale_get
    intent: List stale synthetics datasource tables
    question: Which synthetics datasource tables are stale?
  - id: _synthetics_instance_datasources_supplemental_info_status_synthetics_instance_datasources_supplemental_info_status_get
    intent: Check synthetics datasource supplemental info status
    question: Are supplemental tables for synthetics datasources up to date?
  phrasing_ops: 6
  slug: akkio-synthetics-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Train API from Akkio — 1 operation(s) for train.
  name: Akkio Train API
  phrasing_intents:
  - id: train_route_get_train_get
    intent: Get the current train route
    question: What route is the train on right now?
  - id: train_route_post_train_post
    intent: Set a new train route
    question: How do I change the train's route?
  phrasing_ops: 2
  slug: akkio-train-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Training API from Akkio — 3 operation(s) for training.
  name: Akkio Training API
  phrasing_intents:
  - id: _get_status_controller_api_v1_models_train__task_id__status_get
    intent: Check a model training task
    question: Has my model training finished?
  - id: _get_result_controller_api_v1_models_train__task_id__result_get
    intent: Get a trained model's result
    question: Where do I get the trained model after training finishes?
  - id: _submit_controller_api_v1_models_train_new_post
    intent: Train a model on a dataset
    question: How do I train a model on my dataset?
  phrasing_ops: 3
  slug: akkio-training-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Transforms API from Akkio — 4 operation(s) for transforms.
  name: Akkio Transforms API
  phrasing_intents:
  - id: _handle_new_transform_transforms_new_post
    intent: Start a new data transform
    question: How do I kick off a new data transform and get its task ID?
  - id: _handle_get_most_recent_task_id_by_flow_id_transforms_get_most_recent_task_id_by_dataset_id_get
    intent: Get the latest transform task for a dataset
    question: What was the most recent task ID for a transform run on a dataset?
  - id: _handle_transform_status_transforms_status__task_id__get
    intent: Check a transform's status
    question: Has my transform finished yet?
  - id: _handle_transform_result_transforms_results__task_id__get
    intent: Get a transform's result
    question: How do I download the output of a completed transform?
  phrasing_ops: 4
  slug: akkio-transforms-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Transforms (SQL) API from Akkio — 2 operation(s) for transforms (sql).
  name: Akkio Transforms (SQL) API
  phrasing_intents:
  - id: _handle_sql_transform_preview_sql_transforms_preview_post
    intent: Preview a SQL transform
    question: Can I see what my SQL transform would return before committing it?
  - id: _handle_sql_transform_commit_sql_transforms_commit_post
    intent: Commit a SQL transform
    question: How do I save a SQL transform so it runs on my data?
  phrasing_ops: 2
  slug: akkio-transforms-sql-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Version API from Akkio — 1 operation(s) for version.
  name: Akkio Version API
  phrasing_intents:
  - id: _controller_version_version_get
    intent: Get the current controller version
    question: Which version of the controller is running?
  phrasing_ops: 1
  slug: akkio-version-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Webhook API from Akkio — 3 operation(s) for webhook.
  name: Akkio Webhook API
  phrasing_intents:
  - id: _handle_customer_data_webhook_shopify_customer_data_request_post
    intent: Handle a Shopify customer data request
    question: How does Akkio process a customer data request from Shopify?
  - id: _handle_customer_deletion_webhook_shopify_customer_deletion_request_post
    intent: Handle a Shopify customer deletion request
    question: How do I process a request to delete a customer?
  - id: _handle_shop_deletion_webhook_shopify_shop_deletion_request_post
    intent: Handle a Shopify shop deletion request
    question: How do I process a request to delete a shop?
  phrasing_ops: 3
  slug: akkio-webhook-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The Zapier Api API from Akkio — 1 operation(s) for zapier api.
  name: Akkio Zapier API
  phrasing_intents:
  - id: _controller_zapier_api_zapier_api_post
    intent: Send a Zapier API request
    question: How do I call the Zapier API from Akkio?
  phrasing_ops: 1
  slug: akkio-zapier-api-api
- baseURL: https://api.akkio.com/v1
  baseurl_source: declared
  description: The OAuth API from Akkio — 3 operation(s) for oauth.
  name: Akkio O Auth API
  phrasing_intents:
  - id: login_oauth_oauth_login_get
    intent: Start the OAuth login flow
    question: How do I kick off the OAuth login for a user?
  - id: auth_oauth_auth_get
    intent: Handle the OAuth callback
    question: What happens after a user approves or denies the app in OAuth?
  - id: handle_callback_slack_oauth_callback_get
    intent: Exchange the Slack OAuth code for credentials
    question: How do I turn the temporary code from Slack into permanent credentials?
  phrasing_ops: 3
  slug: akkio-oauth-api
artifact_total: 92
collections:
- collection_type: open
  name: Akkio Datasets API
  slug: open-akkio-datasets-api
- collection_type: open
  name: Akkio Datasets Models API
  slug: open-akkio-models-api
common:
- group: other
  href: https://artifacts.apis.io/akkio/capabilities/akkio-capability-edges.yml
  title: Akkio Business Capability Map
  type: CapabilityMap
  url: capabilities/akkio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akkio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akkio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.akkio.com/akkio-docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akkio.com/akkio-docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.akkio.com/akkio-docs/endpoints-and-schemas/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akkio.com/akkio-docs/rest-api/api-introduction/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.akkio.com/akkio-help-center
- group: company
  title: ''
  type: Blog
  url: https://www.akkio.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akkio-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akkio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.akkio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akkio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akkio.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.akkio.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.akkio.com/security
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akkio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akkio/security/akkio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/akkio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/akkio/authentication/akkio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akkio-authentication.yml
- group: design
  href: https://artifacts.apis.io/akkio/conventions/akkio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akkio-conventions.yml
- group: design
  href: https://artifacts.apis.io/akkio/conformance/akkio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akkio-conformance.yml
- group: design
  href: https://artifacts.apis.io/akkio/data-model/akkio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akkio-data-model.yml
- group: design
  href: https://artifacts.apis.io/akkio/lifecycle/akkio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akkio-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/akkio/packages/akkio-packages.yml
  title: ''
  type: Packages
  url: packages/akkio-packages.yml
- group: build
  href: https://artifacts.apis.io/akkio/packages/akkio-packages.yml
  title: ''
  type: SDKs
  url: packages/akkio-packages.yml
- group: agent
  href: https://artifacts.apis.io/akkio/llms/akkio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akkio-llms.txt
- group: agent
  href: https://artifacts.apis.io/akkio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/akkio/openapi/_original/akkio-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/akkio-api-openapi.yml
- group: operate
  href: https://artifacts.apis.io/akkio/rate-limits/akkio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akkio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akkio/plans/akkio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akkio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/akkio/errors/akkio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akkio-problem-types.yml
- group: other
  href: https://artifacts.apis.io/akkio/overlays/akkio-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akkio-public-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/akkio/openapi/_original/akkio-public-api-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/akkio-public-api-openapi.yaml
- group: commercial
  href: https://artifacts.apis.io/akkio/terms/akkio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akkio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akkio/privacy/akkio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akkio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akkio/compliance/akkio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akkio-compliance.yml
- group: other
  href: https://artifacts.apis.io/akkio/eligibility/akkio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akkio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/akkio/data-license/akkio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akkio-data-license.yml
created: '2026-07-17'
description: 'Akkio is a no-code predictive AI and AI-workflow-automation platform built for media agencies and data providers. Teams use it to activate data across the campaign lifecycle: audience segmentation, propensity modeling, RFM analysis, media-mix modeling, performance measurement, and campaign-strategy development, all from unified intelligence. Beyond the app, Akkio ships a developer REST API on https://api.akkio.com in two generations: the legacy /v1 datasets and models routes (api_key in query or body), and the current "Akkio Public API (Beta)" at /api/v1, which covers projects, asynchronous model training and Chat Explore natural-language querying behind an X-API-Key header. Akkio publishes its own OpenAPI 3.1.0 document at /api/v1/api.yaml with a Swagger UI at /api/v1/docs and documents generating clients from it; the two first-party SDKs (PyPI and npm `akkio`) cover only the legacy surface and have not been released since 2021. The company is SOC 2 Type 2 and HIPAA compliant
  (verified via Drata).'
finops:
- has_sources: true
  method: derived
  name: Akkio Finops
  primary_unit: ''
  service_category: ''
  slug: akkio-finops
  template: true
image: https://cdn.prod.website-files.com/5c97e8c9de94e8a3480419a5/6959836988084dcbb9ac3605_Screenshot%202026-01-03%20at%2012.58.19%E2%80%AFPM.png
layout: provider
modified: '2026-08-13'
name: Akkio
nav: Providers
network: true
overview: 'Akkio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Datasets API, Models API, Ad Analytics API, and 75 more. Tagged areas include Company, Ai Apps, Machine Learning, Predictive Analytics, and No-Code.


  The Akkio catalog on APIs.io includes 1 Spectral governance ruleset.


  Akkio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Akkio Plans Pricing
  plan_count: 1
  slug: akkio-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Akkio Rate Limits
  slug: akkio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Akkio API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 12
  slug: akkio-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.01
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 44.8
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 55.0
  provenance:
    conformance: first-party
    contracts:
      callable: 2.6
      derived: 0
      marker_coverage: 97.4
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akkio/akkio-2026-07-25T195516.png
security:
- kind: authentication
  name: Akkio Authentication
  slug: akkio-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Akkio Domain Security
  slug: akkio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Akkio Vulnerability Disclosure
  slug: akkio-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Akkio Trust Center
  slug: akkio-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 4
skills:
- name: Ask questions of Akkio data with Chat Explore
  slug: akkio-chat-explore
  url: https://artifacts.apis.io/akkio/skills/akkio-chat-explore.md
- name: Make predictions with an Akkio model
  slug: akkio-make-prediction
  url: https://artifacts.apis.io/akkio/skills/akkio-make-prediction.md
- name: Train an Akkio model with the async Training API
  slug: akkio-train-model-async
  url: https://artifacts.apis.io/akkio/skills/akkio-train-model-async.md
- name: Train an Akkio predictive model
  slug: akkio-train-model
  url: https://artifacts.apis.io/akkio/skills/akkio-train-model.md
slug: akkio
tags:
- Company
- Ai Apps
- Machine Learning
- Predictive Analytics
- No-Code
- Data Science
- Marketing
- Media
- Audience Modeling
- Predictions
website: https://www.akkio.com/
---
