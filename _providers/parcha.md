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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Admin API from Parcha — 14 operation(s) for admin.
  name: Parcha Admin API
  phrasing_intents:
  - id: list_tenants_admin_tenants_get
    intent: List tenants
    question: Which tenants exist in Parcha?
  - id: add_tenant_admin_tenant_post
    intent: Create a tenant
    question: How do I create a new tenant?
  - id: update_tenant_agents_admin_tenant_agents_put
    intent: Update a tenant's agent settings
    question: How do I change the agent roles a tenant can use?
  - id: get_agents_admin_agents_get
    intent: List agents
    question: Which agents are available?
  - id: get_tenant_users_admin_tenant_users_get
    intent: List a tenant's users
    question: Who are the users of a specific tenant?
  - id: add_user_to_tenant_admin_tenant_user_post
    intent: Add a user to a tenant
    question: How do I add a user to a tenant with a role?
  - id: update_tenant_user_role_admin_tenant_user_role_put
    intent: Change a tenant user's role
    question: How do I promote a user to admin in a tenant?
  - id: remove_user_from_tenant_admin_tenant_user_remove_post
    intent: Remove a user from a tenant
    question: How do I remove a user from a tenant?
  phrasing_ops: 14
  slug: parcha-admin-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The admin-billing API from Parcha — 8 operation(s) for admin-billing.
  name: Parcha Admin Billing API
  phrasing_intents:
  - id: create_subscription_admin_billing_create_subscription_post
    intent: Create a tenant subscription
    question: How do I give a new tenant a subscription and initial credits?
  - id: get_tenant_balance_admin_billing_tenant__tenant_id__balance_get
    intent: Get a tenant's credit balance
    question: How many credits does a tenant have left?
  - id: adjust_tenant_credits_admin_billing_tenant__tenant_id__adjust_credits_post
    intent: Add or subtract a tenant's credits
    question: How do I top up a tenant's credits?
  - id: get_tenant_transactions_admin_billing_tenant__tenant_id__transactions_get
    intent: List a tenant's credit transactions
    question: What credit transactions has a tenant had?
  - id: get_audit_log_admin_billing_audit_log_get
    intent: View the admin billing audit log
    question: Who created or adjusted subscriptions in the billing system?
  - id: list_all_tenants_admin_billing_tenants_get
    intent: List all tenants with balances
    question: Which tenants have the most credits?
  - id: scan_subscriptions_admin_billing_scan_subscriptions_get
    intent: Scan all tenant subscriptions for validity
    question: Are any tenant subscriptions using invalid Stripe IDs?
  - id: repair_subscription_admin_billing_repair_subscription_post
    intent: Repair an invalid tenant subscription
    question: How do I fix a tenant subscription that points to a sandbox Stripe ID?
  phrasing_ops: 8
  slug: parcha-admin-billing-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Admin CSV Batch Management API from Parcha — 8 operation(s) for admin csv batch management.
  name: Parcha Admin CSV Batch Management API
  phrasing_intents:
  - id: list_batches_admin_csv_batch_batches_get
    intent: List CSV processing batches
    question: Which CSV batches have failed or are still processing?
  - id: get_batch_details_admin_csv_batch_batches__batch_id__get
    intent: Get a CSV batch's details
    question: How many rows were processed in a CSV batch?
  - id: get_chunk_details_admin_csv_batch_batches__batch_id__chunks_get
    intent: Get chunk-level details of a CSV batch
    question: Which rows in a CSV batch failed to process?
  - id: get_batch_jobs_admin_csv_batch_batches__batch_id__jobs_get
    intent: List jobs created from a CSV batch
    question: What jobs were created from a CSV batch?
  - id: retry_failed_chunks_admin_csv_batch_batches__batch_id__retry_post
    intent: Retry failed chunks in a CSV batch
    question: Can I retry only the chunks I list in a CSV batch?
  - id: get_dlq_entries_admin_csv_batch_batches__batch_id__dlq_get
    intent: List DLQ entries of a CSV batch
    question: Which chunks are in the dead-letter queue of a CSV batch?
  - id: retry_dlq_entries_admin_csv_batch_batches__batch_id__dlq_retry_post
    intent: Retry DLQ entries in a CSV batch
    question: Can I reprocess chunks that ended up in the dead-letter queue?
  - id: export_batch_data_admin_csv_batch_batches__batch_id__export_get
    intent: Export a CSV batch's data
    question: Can I export only the failed rows of a CSV batch?
  phrasing_ops: 8
  slug: parcha-admin-csv-batch-management-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Admin - Profiler Testing API from Parcha — 1 operation(s) for admin - profiler testing.
  name: Parcha Admin - Profiler Testing API
  slug: parcha-admin-profiler-testing-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Admin - Scraper Testing API from Parcha — 3 operation(s) for admin - scraper testing.
  name: Parcha Admin - Scraper Testing API
  slug: parcha-admin-scraper-testing-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Agent API from Parcha — 2 operation(s) for agent.
  name: Parcha Agent API
  phrasing_intents:
  - id: getAgentConfig
    intent: Get an agent's configuration
    question: How do I read the full configuration of an agent by its key?
  - id: get_agent_config_route_api_v1_agent_config_get
    intent: Get agent config via the v1 route
    question: Can I fetch an agent's config through the v1 API path?
  phrasing_ops: 2
  slug: parcha-agent-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Agent Schemas API from Parcha — 1 operation(s) for agent schemas.
  name: Parcha Agent Schemas API
  phrasing_intents:
  - id: getAgentSchemasByAgentKey
    intent: Get the schema of an agent's checks
    question: What does each check in an agent expect as input?
  phrasing_ops: 1
  slug: parcha-agent-schemas-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Billing API from Parcha — 1 operation(s) for billing.
  name: Parcha Billing API
  phrasing_intents:
  - id: reconcile_billing_events_billing_reconcile_post
    intent: Reconcile Stripe billing events with local data
    question: Are Stripe billing events out of sync with my local database?
  phrasing_ops: 1
  slug: parcha-billing-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Checks API from Parcha — 2 operation(s) for checks.
  name: Parcha Checks API
  phrasing_intents:
  - id: getChecks
    intent: List available checks
    question: What KYC and KYB checks are available to add to agents?
  - id: get_checks_api_v1_checks_get
    intent: List checks via the v1 checks endpoint
    question: Which checks does the v1 checks catalog return?
  phrasing_ops: 2
  slug: parcha-checks-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Cost Analytics API from Parcha — 5 operation(s) for cost analytics.
  name: Parcha Cost Analytics API
  phrasing_intents:
  - id: get_cost_summary_admin_cost_analytics_summary_get
    intent: Get an overall cost summary
    question: What is the total cost of my Parcha agents across all resource types?
  - id: get_costs_by_resource_admin_cost_analytics_by_resource_get
    intent: Break down costs by resource type and provider
    question: Which resource types and providers are driving my Parcha costs?
  - id: get_cost_timeline_admin_cost_analytics_timeline_get
    intent: Get a cost timeline chart
    question: How have my Parcha costs trended over time?
  - id: get_cost_by_agent_admin_cost_analytics_by_agent_get
    intent: Break down costs by agent
    question: How much is each agent costing me?
  - id: get_cost_by_tool_admin_cost_analytics_by_tool_get
    intent: Show cost by tool
    question: How much does each tool cost over the last 30 days?
  phrasing_ops: 5
  slug: parcha-cost-analytics-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Dashboard API from Parcha — 8 operation(s) for dashboard.
  name: Parcha Dashboard API
  phrasing_intents:
  - id: get_automation_metrics_auth_dashboard_automation_metrics_get
    intent: Get automation metrics for the dashboard
    question: How effective are my agents at automating tasks over a period?
  - id: get_productivity_metrics_auth_dashboard_productivity_metrics_get
    intent: Get agent productivity metrics
    question: How productive are my agents?
  - id: get_risk_detection_metrics_auth_dashboard_risk_detection_metrics_get
    intent: Get risk detection effectiveness metrics
    question: How effective are the risk detection rules over a selected period?
  - id: get_verification_metrics_auth_dashboard_verification_metrics_get
    intent: Get verification success metrics
    question: What is my verification success rate?
  - id: get_time_metrics_auth_dashboard_time_metrics_get
    intent: Get average verification time
    question: How long does verification take on average?
  - id: get_time_savings_metrics_auth_dashboard_time_savings_metrics_get
    intent: Get time savings from token consumption
    question: How much time have I saved by using agents?
  - id: get_risk_distribution_auth_dashboard_risk_distribution_get
    intent: Get customer risk distribution
    question: How are my customers distributed by risk level?
  - id: get_operational_trends_auth_dashboard_operational_trends_get
    intent: Get operational trend data for charts
    question: What are the operational trends over time?
  phrasing_ops: 8
  slug: parcha-dashboard-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Document Management API from Parcha — 2 operation(s) for document management.
  name: Parcha Document Management API
  phrasing_intents:
  - id: upload_b64_document_uploadB64Document_post
    intent: Upload a base64-encoded document
    question: How do I upload a PDF as base64 so I can get a presigned URL for it?
  - id: upload_b64_document_api_v1_uploadB64Document_post
    intent: Upload base64 document to the v1 endpoint
    question: Is there a v1 endpoint for uploading base64 documents?
  phrasing_ops: 2
  slug: parcha-document-management-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The document-requests API from Parcha — 6 operation(s) for document-requests.
  name: Parcha Document Requests API
  phrasing_intents:
  - id: create_document_request_api_v1_document_requests_create_post
    intent: Request documents for a check
    question: How do I ask an agent to request documents for a check?
  - id: update_document_request_api_v1_document_requests_update_request_put
    intent: Update a document request
    question: Can I change the details of a document request after it's created?
  - id: update_document_request_case_api_v1_document_requests_update_case_put
    intent: Update a document request case
    question: Can I update the case details of a document request?
  - id: get_document_request_api_v1_document_requests_get_request_get
    intent: Get a document request
    question: What are the details of a specific document request?
  - id: list_document_requests_api_v1_document_requests_list_requests_get
    intent: List document requests
    question: Which document requests exist for an applicant?
  - id: get_examples_api_v1_document_requests_examples_get
    intent: Get example document requests
    question: Can I see example document requests for a document type?
  phrasing_ops: 6
  slug: parcha-document-requests-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Dojo API from Parcha — 3 operation(s) for dojo.
  name: Parcha Dojo API
  phrasing_intents:
  - id: get_dojo_training_data_api_v1_dojo_training_data_get
    intent: Get training data for DOJO
    question: What jobs are in the training data for a DOJO agent?
  - id: get_dojo_job_history_api_v1_dojo_job_history_get
    intent: Get DOJO job history
    question: What has DOJO been doing in training recently?
  - id: get_dojo_agent_config_api_v1_dojo_agent_config__agent_key__get
    intent: Get a DOJO agent's config
    question: What steps and tool args does DOJO use to create research templates?
  phrasing_ops: 3
  slug: parcha-dojo-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The DownloadReport API from Parcha — 2 operation(s) for downloadreport.
  name: Parcha DownloadReport API
  phrasing_intents:
  - id: postDownloadReport
    intent: Download a report for a case
    question: How do I get a PDF report for a case and agent?
  - id: download_report_api_v1_downloadReport_post
    intent: Download a report via the v1 endpoint
    question: Can I download a case report through the older v1 endpoint?
  phrasing_ops: 2
  slug: parcha-downloadreport-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The EnqueueFromCSV API from Parcha — 2 operation(s) for enqueuefromcsv.
  name: Parcha EnqueueFromCSV API
  phrasing_intents:
  - id: postEnqueueFromCSV
    intent: Upload a CSV to enqueue jobs
    question: How do I enqueue jobs from a CSV file?
  - id: enqueue_from_csv_api_v1_enqueueFromCSV_post
    intent: Process a CSV and enqueue jobs
    question: Can I process a CSV and enqueue jobs by agent type?
  phrasing_ops: 2
  slug: parcha-enqueuefromcsv-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The EnqueueFromSource API from Parcha — 2 operation(s) for enqueuefromsource.
  name: Parcha EnqueueFromSource API
  phrasing_intents:
  - id: postEnqueueFromSource
    intent: Extract companies from a source and enqueue KYB jobs
    question: How do I extract companies from a URL and enqueue them as KYB jobs?
  - id: enqueue_from_source_api_v1_enqueueFromSource_post
    intent: Extract companies from a source and enqueue KYB jobs (v1)
    question: How do I enqueue KYB jobs from a base64 PDF using the v1 endpoint?
  phrasing_ops: 2
  slug: parcha-enqueuefromsource-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The EnqueueKybSchemas API from Parcha — 2 operation(s) for enqueuekybschemas.
  name: Parcha EnqueueKybSchemas API
  phrasing_intents:
  - id: postEnqueueKybSchemas
    intent: Enqueue KYB schemas as jobs
    question: How do I queue pre-extracted KYB schemas for processing?
  - id: enqueue_kyb_schemas_api_v1_enqueueKybSchemas_post
    intent: Enqueue KYB schemas via v1
    question: Can I enqueue KYB schemas through the v1 API?
  phrasing_ops: 2
  slug: parcha-enqueuekybschemas-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The EnrichCompany API from Parcha — 2 operation(s) for enrichcompany.
  name: Parcha EnrichCompany API
  phrasing_intents:
  - id: postEnrichCompany
    intent: Enrich company data (legacy endpoint)
    question: Can I enrich a company's data through the legacy /enrichCompany endpoint?
  - id: enrich_company_api_v1_enrichCompany_post
    intent: Enrich company data with People Data Labs
    question: How do I enrich a company's industry and size with the People Data Labs API?
  phrasing_ops: 2
  slug: parcha-enrichcompany-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The EnrichPerson API from Parcha — 2 operation(s) for enrichperson.
  name: Parcha EnrichPerson API
  phrasing_intents:
  - id: postEnrichPerson
    intent: Enrich a person's profile data
    question: Can I enrich a person's profile with just their email?
  - id: enrich_person_api_v1_enrichPerson_post
    intent: Enrich a person with the v1 API
    question: Can I get a person's employment history and education through the v1 enrich endpoint?
  phrasing_ops: 2
  slug: parcha-enrichperson-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The ExportCSVBatch API from Parcha — 2 operation(s) for exportcsvbatch.
  name: Parcha ExportCSVBatch API
  phrasing_intents:
  - id: getExportCSVBatch
    intent: Get a CSV export batch
    question: How do I look up a CSV export batch by its ID?
  - id: generate_batch_csv_export_api_v1_exportCSVBatch_get
    intent: Generate a CSV export for a batch
    question: How do I generate a CSV file for all cases in a batch?
  phrasing_ops: 2
  slug: parcha-exportcsvbatch-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Form API from Parcha — 2 operation(s) for form.
  name: Parcha Form API
  phrasing_intents:
  - id: get_public_form_form__link_token__get
    intent: Get a form template by shareable link
    question: How do I fetch the form template a customer sees when they open a shareable link?
  - id: submit_public_form_form__link_token__submit_post
    intent: Submit a form via a shareable link
    question: How do I submit form data through a shareable link?
  phrasing_ops: 2
  slug: parcha-form-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GenerateBulkCaseReports API from Parcha — 2 operation(s) for generatebulkcasereports.
  name: Parcha GenerateBulkCaseReports API
  phrasing_intents:
  - id: postGenerateBulkCaseReports
    intent: Generate bulk case reports
    question: How do I generate a bulk report of all cases for an agent?
  - id: generate_bulk_case_reports_api_v1_generateBulkCaseReports_post
    intent: Email bulk case reports for an agent
    question: How do I get reports for every case under one of my Parcha agents emailed to me?
  phrasing_ops: 2
  slug: parcha-generatebulkcasereports-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GenerateReportToGDrive API from Parcha — 2 operation(s) for generatereporttogdrive.
  name: Parcha GenerateReportToGDrive API
  phrasing_intents:
  - id: postGenerateReportToGDrive
    intent: Generate a report and save it to Google Drive
    question: How do I generate a report and save it to Google Drive?
  - id: generate_report_to_gdrive_api_v1_generateReportToGDrive_post
    intent: Export a job's case report to Google Drive
    question: What happens to a Parcha report once its job finishes, and can it land in Google Drive?
  phrasing_ops: 2
  slug: parcha-generatereporttogdrive-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAgentConfigCostEstimate API from Parcha — 2 operation(s) for getagentconfigcostestimate.
  name: Parcha GetAgentConfigCostEstimate API
  phrasing_intents:
  - id: postGetAgentConfigCostEstimate
    intent: Estimate cost of an unsaved agent config
    question: How much will it cost to run an agent config I haven't saved yet?
  - id: get_agent_config_cost_estimate_api_v1_getAgentConfigCostEstimate_post
    intent: Estimate cost of an agent config (v1)
    question: What will it cost to run an agent configuration in the v1 API?
  phrasing_ops: 2
  slug: parcha-getagentconfigcostestimate-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAgentConfigSchemas API from Parcha — 1 operation(s) for getagentconfigschemas.
  name: Parcha GetAgentConfigSchemas API
  phrasing_intents:
  - id: get_agent_config_schemas_api_v1_getAgentConfigSchemas_post
    intent: Get check schemas for an agent config's steps
    question: What input schema does each step of my agent config need?
  phrasing_ops: 1
  slug: parcha-getagentconfigschemas-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAgentCostEstimate API from Parcha — 2 operation(s) for getagentcostestimate.
  name: Parcha GetAgentCostEstimate API
  phrasing_intents:
  - id: getGetAgentCostEstimate
    intent: Estimate the cost of an agent's checks
    question: How many credits would running all checks on an agent cost?
  - id: get_agent_cost_estimate_api_v1_getAgentCostEstimate_get
    intent: Estimate an agent's cost via the v1 API
    question: What does the v1 API return when I estimate an agent's cost?
  phrasing_ops: 2
  slug: parcha-getagentcostestimate-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAgentJobByCaseId API from Parcha — 1 operation(s) for getagentjobbycaseid.
  name: Parcha GetAgentJobByCaseId API
  phrasing_intents:
  - id: get_agent_job_by_case_id_route2_api_v1_getAgentJobByCaseId_get
    intent: Get an agent job for a case
    question: How do I check whether an AI agent has finished processing a case?
  phrasing_ops: 1
  slug: parcha-getagentjobbycaseid-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAllSources API from Parcha — 2 operation(s) for getallsources.
  name: Parcha GetAllSources API
  phrasing_intents:
  - id: getGetAllSources
    intent: List sources for an agent instance
    question: Which websites has my agent instance scanned?
  - id: get_all_sources_api_v1_getAllSources_get
    intent: List sources via the v1 API
    question: Is there a v1 endpoint that returns all sources for an agent?
  phrasing_ops: 2
  slug: parcha-getallsources-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetAvailableChecks API from Parcha — 2 operation(s) for getavailablechecks.
  name: Parcha GetAvailableChecks API
  phrasing_intents:
  - id: getGetAvailableChecks
    intent: List checks available for a user
    question: Which checks are available to me right now?
  - id: get_available_checks_api_v1_getAvailableChecks_get
    intent: List available checks via the v1 API
    question: What checks are available through the v1 API?
  phrasing_ops: 2
  slug: parcha-getavailablechecks-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetBatchJobs API from Parcha — 2 operation(s) for getbatchjobs.
  name: Parcha GetBatchJobs API
  phrasing_intents:
  - id: getGetBatchJobs
    intent: Get a batch of batch jobs
    question: How do I fetch the individual jobs in a batch?
  - id: get_batch_jobs_api_v1_getBatchJobs_get
    intent: List jobs in a batch with pagination
    question: Which jobs in a batch are still in progress?
  phrasing_ops: 2
  slug: parcha-getbatchjobs-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetCaseDataForJob API from Parcha — 1 operation(s) for getcasedataforjob.
  name: Parcha GetCaseDataForJob API
  phrasing_intents:
  - id: get_case_data_for_job_api_v1_getCaseDataForJob_get
    intent: Get case data for a job
    question: How do I get the case data for one job to embed on my site?
  phrasing_ops: 1
  slug: parcha-getcasedataforjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetCheckInfo API from Parcha — 2 operation(s) for getcheckinfo.
  name: Parcha GetCheckInfo API
  phrasing_intents:
  - id: getGetCheckInfo
    intent: Get details of a check
    question: What is the amount and status of a check?
  - id: get_check_info_api_v1_getCheckInfo_get
    intent: Get check info via v1 API
    question: How do I fetch check details using the v1 API?
  phrasing_ops: 2
  slug: parcha-getcheckinfo-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetCheckResultFromJob API from Parcha — 2 operation(s) for getcheckresultfromjob.
  name: Parcha GetCheckResultFromJob API
  phrasing_intents:
  - id: getGetCheckResultFromJob
    intent: Get one check result from a job
    question: How do I get the result of a specific check from a job?
  - id: get_business_profile_api_v1_getCheckResultFromJob_get
    intent: Get a business profile check result
    question: How do I fetch a business profile check result from a job?
  phrasing_ops: 2
  slug: parcha-getcheckresultfromjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetCheckResults API from Parcha — 2 operation(s) for getcheckresults.
  name: Parcha GetCheckResults API
  phrasing_intents:
  - id: getGetCheckResults
    intent: Get all check results for a job
    question: How do I get every check result for a job?
  - id: get_check_results_api_v1_getCheckResults_get
    intent: Get check results for a job (v1)
    question: Can I get the check results for a job using the v1 endpoint?
  phrasing_ops: 2
  slug: parcha-getcheckresults-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetChecksOverviewData API from Parcha — 2 operation(s) for getchecksoverviewdata.
  name: Parcha GetChecksOverviewData API
  phrasing_intents:
  - id: getGetChecksOverviewData
    intent: Get an overview of checks
    question: What is the current status of checks for my agent?
  - id: get_checks_overview_data_api_v1_getChecksOverviewData_get
    intent: Get checks overview via the v1 API
    question: Can I fetch checks overview data through the v1 API?
  phrasing_ops: 2
  slug: parcha-getchecksoverviewdata-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetDocument API from Parcha — 1 operation(s) for getdocument.
  name: Parcha GetDocument API
  phrasing_intents:
  - id: get_document_getDocument_get
    intent: Get a document from an expired link
    question: How do I fetch a document using an expired URL?
  phrasing_ops: 1
  slug: parcha-getdocument-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetFeedbackInputsByKey API from Parcha — 2 operation(s) for getfeedbackinputsbykey.
  name: Parcha GetFeedbackInputsByKey API
  phrasing_intents:
  - id: getGetFeedbackInputsByKey
    intent: Get feedback inputs for a job key
    question: How do I fetch the feedback inputs stored under a key for a job?
  - id: get_feedback_inputs_by_key_api_v1_getFeedbackInputsByKey_get
    intent: Get feedback inputs by key (v1)
    question: Can I fetch feedback inputs by key through the v1 API?
  phrasing_ops: 2
  slug: parcha-getfeedbackinputsbykey-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobBatches API from Parcha — 2 operation(s) for getjobbatches.
  name: Parcha GetJobBatches API
  phrasing_intents:
  - id: getGetJobBatches
    intent: List job batches for an agent
    question: Which job batches has an agent run?
  - id: get_job_batches_api_v1_getJobBatches_get
    intent: List job batches via the v1 API
    question: How do I fetch an agent's job batches with the v1 API?
  phrasing_ops: 2
  slug: parcha-getjobbatches-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobById API from Parcha — 2 operation(s) for getjobbyid.
  name: Parcha GetJobById API
  phrasing_intents:
  - id: getGetJobById
    intent: Get a job by its ID
    question: How do I look up a Parcha job by its job ID?
  - id: get_job_by_id_api_v1_getJobById_get
    intent: Get a job by ID via the v1 API
    question: How do I fetch a job using the v1 API endpoint?
  phrasing_ops: 2
  slug: parcha-getjobbyid-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobMetadata API from Parcha — 2 operation(s) for getjobmetadata.
  name: Parcha GetJobMetadata API
  phrasing_intents:
  - id: getGetJobMetadata
    intent: Get metadata for a job (legacy)
    question: How do I fetch the metadata for a job using the legacy endpoint?
  - id: get_job_metadata_api_v1_getJobMetadata_get
    intent: Get metadata for a job (v1)
    question: Can I retrieve a job's metadata through the v1 API?
  phrasing_ops: 2
  slug: parcha-getjobmetadata-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobMetadataByCaseId API from Parcha — 2 operation(s) for getjobmetadatabycaseid.
  name: Parcha GetJobMetadataByCaseId API
  phrasing_intents:
  - id: getGetJobMetadataByCaseId
    intent: Get metadata for a case's latest job
    question: What does the latest job for a case ID contain?
  - id: get_job_metadata_by_case_id_api_v1_getJobMetadataByCaseId_get
    intent: Get a case's job metadata (v1)
    question: Can I get a case's job metadata through the v1 API?
  phrasing_ops: 2
  slug: parcha-getjobmetadatabycaseid-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobMetadataByJobId API from Parcha — 2 operation(s) for getjobmetadatabyjobid.
  name: Parcha GetJobMetadataByJobId API
  phrasing_intents:
  - id: getGetJobMetadataByJobId
    intent: Get job metadata by job ID
    question: How do I get the metadata for a job by its ID?
  - id: get_job_metadata_by_job_id_api_v1_getJobMetadataByJobId_get
    intent: Get job metadata via the v1 API
    question: Can I fetch job metadata using the v1 API path?
  phrasing_ops: 2
  slug: parcha-getjobmetadatabyjobid-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobsByCaseId API from Parcha — 2 operation(s) for getjobsbycaseid.
  name: Parcha GetJobsByCaseId API
  phrasing_intents:
  - id: getGetJobsByCaseId
    intent: List agent jobs for a case
    question: How do I see all the jobs an agent has run on a case?
  - id: get_agent_job_by_case_id_route1_api_v1_getJobsByCaseId_get
    intent: List agent jobs for a case (v1)
    question: What does the v1 path return for jobs on a case?
  phrasing_ops: 2
  slug: parcha-getjobsbycaseid-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetJobStatusSummary API from Parcha — 2 operation(s) for getjobstatussummary.
  name: Parcha GetJobStatusSummary API
  phrasing_intents:
  - id: getGetJobStatusSummary
    intent: Summarize a job's status
    question: How far along is a particular job and what does its progress summary say?
  - id: get_job_status_summary_api_v1_getJobStatusSummary_get
    intent: Summarize a job's status (v1)
    question: Can the v1 job status summary endpoint tell me how a job is doing?
  phrasing_ops: 2
  slug: parcha-getjobstatussummary-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetKybSchemasFromSource API from Parcha — 2 operation(s) for getkybschemasfromsource.
  name: Parcha GetKybSchemasFromSource API
  phrasing_intents:
  - id: postGetKybSchemasFromSource
    intent: Extract KYB schemas from a source
    question: How do I extract company KYB schemas from a PDF or text without queuing a job?
  - id: get_kyb_schemas_from_source_endpoint_api_v1_getKybSchemasFromSource_post
    intent: Extract KYB schemas from a source (v1)
    question: Can I extract KYB schemas from a URL or CSV text in the v1 endpoint?
  phrasing_ops: 2
  slug: parcha-getkybschemasfromsource-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetLatestApplicationState API from Parcha — 2 operation(s) for getlatestapplicationstate.
  name: Parcha GetLatestApplicationState API
  phrasing_intents:
  - id: getGetLatestApplicationState
    intent: Get the latest state of an application
    question: What is the latest state of an application?
  - id: get_latest_application_state_api_v1_getLatestApplicationState_get
    intent: Get the latest state of an application (v1)
    question: Can I get an application's latest state through the v1 API?
  phrasing_ops: 2
  slug: parcha-getlatestapplicationstate-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetSourceContents API from Parcha — 2 operation(s) for getsourcecontents.
  name: Parcha GetSourceContents API
  phrasing_intents:
  - id: getGetSourceContents
    intent: Get content for source IDs
    question: How do I fetch the content of several sources by their IDs?
  - id: fetch_source_contents_api_v1_getSourceContents_get
    intent: Fetch source content via the v1 API
    question: Is there a v1 endpoint for fetching source content by ID?
  phrasing_ops: 2
  slug: parcha-getsourcecontents-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The GetThinking API from Parcha — 2 operation(s) for getthinking.
  name: Parcha GetThinking API
  phrasing_intents:
  - id: getGetThinking
    intent: Get reasoning for a command instance
    question: What reasoning did the agent produce for a command instance?
  - id: get_thinking_api_v1_getThinking_get
    intent: Get reasoning for a command instance (v1)
    question: Can I get the thinking for a command instance through the v1 API?
  phrasing_ops: 2
  slug: parcha-getthinking-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Image Proxy API from Parcha — 1 operation(s) for image proxy.
  name: Parcha Image Proxy API
  phrasing_intents:
  - id: get_image_image_proxy_get
    intent: Load an image from a URL
    question: How do I load an image from a remote URL through the image proxy?
  phrasing_ops: 1
  slug: parcha-image-proxy-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The MapCsvColumns API from Parcha — 2 operation(s) for mapcsvcolumns.
  name: Parcha MapCsvColumns API
  phrasing_intents:
  - id: postMapCsvColumns
    intent: Map CSV columns to KYC/KYB fields
    question: How can AI map my CSV column names to KYC or KYB schema fields?
  - id: map_csv_columns_api_v1_mapCsvColumns_post
    intent: Map CSV columns (v1)
    question: Which v1 endpoint maps CSV column names to supported schema fields?
  phrasing_ops: 2
  slug: parcha-mapcsvcolumns-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The RunCheck API from Parcha — 2 operation(s) for runcheck.
  name: Parcha RunCheck API
  phrasing_intents:
  - id: postRunCheck
    intent: Run a check on a case
    question: How do I kick off a check against a specific case?
  - id: run_check_api_v1_runCheck_post
    intent: Run a check via the v1 API
    question: Can I still run a check through the v1 API path?
  phrasing_ops: 2
  slug: parcha-runcheck-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The RunFlashCheck API from Parcha — 2 operation(s) for runflashcheck.
  name: Parcha RunFlashCheck API
  phrasing_intents:
  - id: postRunFlashCheck
    intent: Run a flash check
    question: How do I trigger a flash check for a case?
  - id: run_flash_check_api_v1_runFlashCheck_post
    intent: Run a flash check without queuing
    question: Can I run a flash check immediately without queuing it?
  phrasing_ops: 2
  slug: parcha-runflashcheck-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The schemas API from Parcha — 1 operation(s) for schemas.
  name: Parcha Schemas API
  phrasing_intents:
  - id: get_agent_schemas_api_v1_agent_schemas__agent_key__get
    intent: Get an agent's check schemas
    question: What input and output schemas does each check in an agent have?
  phrasing_ops: 1
  slug: parcha-schemas-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The SpecializedScraper API from Parcha — 2 operation(s) for specializedscraper.
  name: Parcha SpecializedScraper API
  phrasing_intents:
  - id: postSpecializedScraper
    intent: Scrape a social media page with specialized scrapers
    question: Can I scrape a LinkedIn profile with a specialized scraper?
  - id: specialized_scraper_api_v1_specializedScraper_post
    intent: Scrape a social media page via the v1 endpoint
    question: How do I scrape a TikTok page with the v1 specialized scraper?
  phrasing_ops: 2
  slug: parcha-specializedscraper-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The StartKYBAgentJob API from Parcha — 2 operation(s) for startkybagentjob.
  name: Parcha StartKYBAgentJob API
  phrasing_intents:
  - id: postStartKYBAgentJob
    intent: Start a KYB agent job
    question: How do I kick off a KYB agent job for an agent key?
  - id: start_kyb_agent_job_api_v1_startKYBAgentJob_post
    intent: Start a KYB agent job (v1)
    question: Can I start a KYB agent job through the v1 API?
  phrasing_ops: 2
  slug: parcha-startkybagentjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The StartKYCAgentJob API from Parcha — 2 operation(s) for startkycagentjob.
  name: Parcha StartKYCAgentJob API
  phrasing_intents:
  - id: postStartKYCAgentJob
    intent: Start a KYC agent job
    question: How do I kick off a KYC agent job with a specific agent key?
  - id: start_kyc_agent_job_api_v1_startKYCAgentJob_post
    intent: Start a KYC agent job (v1)
    question: Can I start a KYC agent job through the v1 API with a payload?
  phrasing_ops: 2
  slug: parcha-startkycagentjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The StartPersonaKYBJob API from Parcha — 2 operation(s) for startpersonakybjob.
  name: Parcha StartPersonaKYBJob API
  phrasing_intents:
  - id: postStartPersonaKYBJob
    intent: Start a KYB job for a persona
    question: How do I kick off a Know Your Business job for a persona?
  - id: enqueue_persona_job_api_v1_startPersonaKYBJob_post
    intent: Queue a persona KYB job via v1
    question: Can I enqueue a persona KYB job through the v1 API?
  phrasing_ops: 2
  slug: parcha-startpersonakybjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The StartPersonaKYCJob API from Parcha — 2 operation(s) for startpersonakycjob.
  name: Parcha StartPersonaKYCJob API
  phrasing_intents:
  - id: postStartPersonaKYCJob
    intent: Start a Persona KYC job
    question: How do I kick off a Persona KYC check for a user?
  - id: enqueue_persona_job_api_v1_startPersonaKYCJob_post
    intent: Enqueue a Persona KYC job
    question: Can I queue a Persona KYC job through the v1 API?
  phrasing_ops: 2
  slug: parcha-startpersonakycjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The StartPublicJob API from Parcha — 1 operation(s) for startpublicjob.
  name: Parcha StartPublicJob API
  phrasing_intents:
  - id: start_public_bdd_job_api_v1_startPublicJob_post
    intent: Start a KYB public data job
    question: How do I kick off a Public BDD job for a company's public data?
  phrasing_ops: 1
  slug: parcha-startpublicjob-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The TestWebhook API from Parcha — 2 operation(s) for testwebhook.
  name: Parcha TestWebhook API
  phrasing_intents:
  - id: postTestWebhook
    intent: Send a test webhook to a URL
    question: How do I fire a test webhook to a URL?
  - id: test_webhook_api_v1_testWebhook_post
    intent: Send a test webhook to a URL (v1)
    question: Can I send a test webhook to a URL through the v1 API?
  phrasing_ops: 2
  slug: parcha-testwebhook-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The TestWebhookReceiver API from Parcha — 2 operation(s) for testwebhookreceiver.
  name: Parcha TestWebhookReceiver API
  phrasing_intents:
  - id: postTestWebhookReceiver
    intent: Receive a test webhook
    question: How do I send a test webhook to Parcha for debugging?
  - id: webhook_receiver_api_v1_testWebhookReceiver_post
    intent: Receive a test webhook
    question: How do I test an incoming webhook without a real webhook?
  phrasing_ops: 2
  slug: parcha-testwebhookreceiver-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The TriggerWebhook API from Parcha — 1 operation(s) for triggerwebhook.
  name: Parcha TriggerWebhook API
  phrasing_intents:
  - id: trigger_webhook_api_v1_triggerWebhook_post
    intent: Manually trigger a job's webhook
    question: How do I fire a job's webhook on demand?
  phrasing_ops: 1
  slug: parcha-triggerwebhook-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The UpdateApplicationStatus API from Parcha — 2 operation(s) for updateapplicationstatus.
  name: Parcha UpdateApplicationStatus API
  phrasing_intents:
  - id: postUpdateApplicationStatus
    intent: Update an application's status
    question: How do I approve an application by changing its status?
  - id: update_application_status_api_v1_updateApplicationStatus_post
    intent: Update an application's status (v1)
    question: Can I change an application's status through the v1 API?
  phrasing_ops: 2
  slug: parcha-updateapplicationstatus-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The UploadB64Document API from Parcha — 1 operation(s) for uploadb64document.
  name: Parcha UploadB64Document API
  phrasing_intents:
  - id: postUploadB64Document
    intent: Upload a base64-encoded document
    question: How do I upload a scanned document as base64?
  phrasing_ops: 1
  slug: parcha-uploadb64document-api
- baseURL: https://api.parcha.ai/api/v1
  baseurl_source: declared
  description: The Send Feedback API from Parcha — 2 operation(s) for send feedback.
  name: Parcha Send Feedback API
  phrasing_intents:
  - id: postSendFeedback
    intent: Send feedback for a job
    question: How do I send feedback on a job's output?
  - id: send_feedback_api_v1_sendFeedback_post
    intent: Send feedback for an agent or command instance
    question: How do I send feedback for an agent instance?
  phrasing_ops: 2
  slug: parcha-send-feedback-api
artifact_total: 143
asyncapis:
- description: ''
  name: Parcha Webhooks
  slug: parcha-webhooks
collections:
- collection_type: open
  name: Parcha Admin API
  slug: open-parcha-admin-api
- collection_type: open
  name: Parcha Admin admin-billing API
  slug: open-parcha-admin-billing-api
- collection_type: open
  name: Parcha Admin Admin CSV Batch Management API
  slug: open-parcha-admin-csv-batch-management-api
- collection_type: open
  name: Parcha Admin Admin - Profiler Testing API
  slug: open-parcha-admin-profiler-testing-api
- collection_type: open
  name: Parcha Admin Admin - Scraper Testing API
  slug: open-parcha-admin-scraper-testing-api
- collection_type: open
  name: Parcha Admin Agent API
  slug: open-parcha-agent-api
- collection_type: open
  name: Parcha Admin Agent Schemas API
  slug: open-parcha-agent-schemas-api
- collection_type: open
  name: Parcha Admin Billing API
  slug: open-parcha-billing-api
- collection_type: open
  name: Parcha Admin Checks API
  slug: open-parcha-checks-api
- collection_type: open
  name: Parcha Admin Cost Analytics API
  slug: open-parcha-cost-analytics-api
- collection_type: open
  name: Parcha Admin Dashboard API
  slug: open-parcha-dashboard-api
- collection_type: open
  name: Parcha Admin Document Management API
  slug: open-parcha-document-management-api
- collection_type: open
  name: Parcha Admin document-requests API
  slug: open-parcha-document-requests-api
- collection_type: open
  name: Parcha Admin Dojo API
  slug: open-parcha-dojo-api
- collection_type: open
  name: Parcha Admin DownloadReport API
  slug: open-parcha-downloadreport-api
- collection_type: open
  name: Parcha Admin EnqueueFromCSV API
  slug: open-parcha-enqueuefromcsv-api
- collection_type: open
  name: Parcha Admin EnqueueFromSource API
  slug: open-parcha-enqueuefromsource-api
- collection_type: open
  name: Parcha Admin EnqueueKybSchemas API
  slug: open-parcha-enqueuekybschemas-api
- collection_type: open
  name: Parcha Admin EnrichCompany API
  slug: open-parcha-enrichcompany-api
- collection_type: open
  name: Parcha Admin EnrichPerson API
  slug: open-parcha-enrichperson-api
- collection_type: open
  name: Parcha Admin ExportCSVBatch API
  slug: open-parcha-exportcsvbatch-api
- collection_type: open
  name: Parcha Admin Form API
  slug: open-parcha-form-api
- collection_type: open
  name: Parcha Admin GenerateBulkCaseReports API
  slug: open-parcha-generatebulkcasereports-api
- collection_type: open
  name: Parcha Admin GenerateReportToGDrive API
  slug: open-parcha-generatereporttogdrive-api
- collection_type: open
  name: Parcha Admin GetAgentConfigCostEstimate API
  slug: open-parcha-getagentconfigcostestimate-api
- collection_type: open
  name: Parcha Admin GetAgentConfigSchemas API
  slug: open-parcha-getagentconfigschemas-api
- collection_type: open
  name: Parcha Admin GetAgentCostEstimate API
  slug: open-parcha-getagentcostestimate-api
- collection_type: open
  name: Parcha Admin GetAgentJobByCaseId API
  slug: open-parcha-getagentjobbycaseid-api
- collection_type: open
  name: Parcha Admin GetAllSources API
  slug: open-parcha-getallsources-api
- collection_type: open
  name: Parcha Admin GetAvailableChecks API
  slug: open-parcha-getavailablechecks-api
- collection_type: open
  name: Parcha Admin GetBatchJobs API
  slug: open-parcha-getbatchjobs-api
- collection_type: open
  name: Parcha Admin GetCaseDataForJob API
  slug: open-parcha-getcasedataforjob-api
- collection_type: open
  name: Parcha Admin GetCheckInfo API
  slug: open-parcha-getcheckinfo-api
- collection_type: open
  name: Parcha Admin GetCheckResultFromJob API
  slug: open-parcha-getcheckresultfromjob-api
- collection_type: open
  name: Parcha Admin GetCheckResults API
  slug: open-parcha-getcheckresults-api
- collection_type: open
  name: Parcha Admin GetChecksOverviewData API
  slug: open-parcha-getchecksoverviewdata-api
- collection_type: open
  name: Parcha Admin GetDocument API
  slug: open-parcha-getdocument-api
- collection_type: open
  name: Parcha Admin GetFeedbackInputsByKey API
  slug: open-parcha-getfeedbackinputsbykey-api
- collection_type: open
  name: Parcha Admin GetJobBatches API
  slug: open-parcha-getjobbatches-api
- collection_type: open
  name: Parcha Admin GetJobById API
  slug: open-parcha-getjobbyid-api
- collection_type: open
  name: Parcha Admin GetJobMetadata API
  slug: open-parcha-getjobmetadata-api
- collection_type: open
  name: Parcha Admin GetJobMetadataByCaseId API
  slug: open-parcha-getjobmetadatabycaseid-api
- collection_type: open
  name: Parcha Admin GetJobMetadataByJobId API
  slug: open-parcha-getjobmetadatabyjobid-api
- collection_type: open
  name: Parcha Admin GetJobsByCaseId API
  slug: open-parcha-getjobsbycaseid-api
- collection_type: open
  name: Parcha Admin GetJobStatusSummary API
  slug: open-parcha-getjobstatussummary-api
- collection_type: open
  name: Parcha Admin GetKybSchemasFromSource API
  slug: open-parcha-getkybschemasfromsource-api
- collection_type: open
  name: Parcha Admin GetLatestApplicationState API
  slug: open-parcha-getlatestapplicationstate-api
- collection_type: open
  name: Parcha Admin GetSourceContents API
  slug: open-parcha-getsourcecontents-api
- collection_type: open
  name: Parcha Admin GetThinking API
  slug: open-parcha-getthinking-api
- collection_type: open
  name: Parcha Admin Image Proxy API
  slug: open-parcha-image-proxy-api
- collection_type: open
  name: Parcha Admin MapCsvColumns API
  slug: open-parcha-mapcsvcolumns-api
- collection_type: open
  name: Parcha Admin RunCheck API
  slug: open-parcha-runcheck-api
- collection_type: open
  name: Parcha Admin RunFlashCheck API
  slug: open-parcha-runflashcheck-api
- collection_type: open
  name: Parcha Admin schemas API
  slug: open-parcha-schemas-api
- collection_type: open
  name: Parcha Admin SendFeedback API
  slug: open-parcha-sendfeedback-api
- collection_type: open
  name: Parcha Admin SpecializedScraper API
  slug: open-parcha-specializedscraper-api
- collection_type: open
  name: Parcha Admin StartKYBAgentJob API
  slug: open-parcha-startkybagentjob-api
- collection_type: open
  name: Parcha Admin StartKYCAgentJob API
  slug: open-parcha-startkycagentjob-api
- collection_type: open
  name: Parcha Admin StartPersonaKYBJob API
  slug: open-parcha-startpersonakybjob-api
- collection_type: open
  name: Parcha Admin StartPersonaKYCJob API
  slug: open-parcha-startpersonakycjob-api
- collection_type: open
  name: Parcha Admin StartPublicJob API
  slug: open-parcha-startpublicjob-api
- collection_type: open
  name: Parcha Admin TestWebhook API
  slug: open-parcha-testwebhook-api
- collection_type: open
  name: Parcha Admin TestWebhookReceiver API
  slug: open-parcha-testwebhookreceiver-api
- collection_type: open
  name: Parcha Admin TriggerWebhook API
  slug: open-parcha-triggerwebhook-api
- collection_type: open
  name: Parcha Admin UpdateApplicationStatus API
  slug: open-parcha-updateapplicationstatus-api
- collection_type: open
  name: Parcha Admin UploadB64Document API
  slug: open-parcha-uploadb64document-api
common:
- group: commercial
  href: https://artifacts.apis.io/parcha/plans/parcha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcha-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.parcha.ai/rss/
- group: other
  href: https://artifacts.apis.io/parcha/capabilities/parcha-capability-edges.yml
  title: Parcha Business Capability Map
  type: CapabilityMap
  url: capabilities/parcha-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/parcha/overlays/parcha-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parcha-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/parcha/security/parcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcha-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parcha/authentication/parcha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcha-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.parcha.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parcha.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parcha.ai
- group: docs
  title: ''
  type: APIReference
  url: https://parcha.apidocumentation.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parcha.ai/introduction
- group: agent
  href: https://artifacts.apis.io/parcha/llms/parcha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcha-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.parcha.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.parcha.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parcha-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parcha.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.parcha.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.parcha.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parcha.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parcha.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parcha.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.parcha.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.parcha.com/
- group: design
  href: https://artifacts.apis.io/parcha/lifecycle/parcha-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parcha-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parcha/conventions/parcha-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parcha-conventions.yml
- group: design
  href: https://artifacts.apis.io/parcha/errors/parcha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parcha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parcha/conformance/parcha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcha-conformance.yml
- group: design
  href: https://artifacts.apis.io/parcha/data-model/parcha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parcha-data-model.yml
- group: start
  href: https://artifacts.apis.io/parcha/sandbox/parcha-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parcha-sandbox.yml
- group: design
  href: https://artifacts.apis.io/parcha/asyncapi/parcha-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parcha-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/parcha/mcp/parcha-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parcha-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parcha/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/parcha/security/parcha-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parcha-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/parcha/terms/parcha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parcha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parcha/privacy/parcha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parcha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parcha/eligibility/parcha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parcha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parcha/ai-preferences/parcha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parcha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parcha/data-license/parcha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parcha-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/parcha-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/grepai-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/agentrun
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/agentrun-templates
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/ati
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/parcha-ai/sandbox-workspace-template
created: '2026-07-17'
description: Parcha is an AI compliance platform that automates customer due diligence, KYB (Know Your Business) and KYC (Know Your Customer) reviews, document verification, and risk screening for banks and fintechs. Its AI agents run configurable checks — sanctions and PEP screening (OFAC/UN/EU/HMT), adverse media, business registration, beneficial ownership, and verification of documents like incorporation papers, EIN certificates, and proof of address — across 90+ watchlists, 140+ jurisdictions, and 200+ languages. Parcha exposes a REST API (bearer-token auth, agent-based jobs, HMAC-signed webhooks, a sandbox server) so onboarding workflows can start KYB/KYC reviews or run individual compliance checks programmatically. Customers include Pipe, Bancoli, Flutterwave, and Bridge. Backed by Initialized Capital and Kindred Ventures.
finops:
- has_sources: true
  method: derived
  name: Parcha Finops
  primary_unit: credits
  service_category: ''
  slug: parcha-finops
  template: false
image: https://cdn.prod.website-files.com/67d06659dce0778533c88620/686ea152ac77eb6b5dfb45f9_metadata.jpg
layout: provider
modified: '2026-10-06'
name: Parcha
nav: Providers
network: true
overview: 'Parcha publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Admin API, Admin Billing API, Admin CSV Batch Management API, and 63 more. Tagged areas include Company, Enterprise Saas, Compliance, KYB, and KYC.


  The Parcha catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Parcha''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Parcha Plans Pricing
  plan_count: 5
  slug: parcha-plans-pricing
- name: Parcha Price Estimates
  plan_count: 0
  slug: parcha-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Parcha API Rules
  rule_count: 50
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 10
  slug: parcha-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 57.5
  provenance:
    conformance: derived
    contracts:
      callable: 70.8
      derived: 0
      marker_coverage: 0.0
      total: 66
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parcha/parcha-2026-08-07T191435.png
security:
- kind: authentication
  name: Parcha Authentication
  slug: parcha-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parcha Domain Security
  slug: parcha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parcha Trust Center
  slug: parcha-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Run a KYB (business) compliance review
  slug: parcha-run-kyb-review
  url: https://artifacts.apis.io/parcha/skills/parcha-run-kyb-review.md
- name: Run a KYC (individual) compliance review
  slug: parcha-run-kyc-review
  url: https://artifacts.apis.io/parcha/skills/parcha-run-kyc-review.md
- name: Run a single compliance check
  slug: parcha-run-single-check
  url: https://artifacts.apis.io/parcha/skills/parcha-run-single-check.md
slug: parcha
tags:
- Company
- Enterprise Saas
- Compliance
- KYB
- KYC
- Due Diligence
- AML
- Sanctions Screening
- Identity Verification
- Financial Services
- Artificial Intelligence
website: https://www.parcha.ai/
---
