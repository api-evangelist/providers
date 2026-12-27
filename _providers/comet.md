---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 1
  name: Comet Agentic Access
  operation_count: 309
  slug: comet-agentic-access
  summary_line: 309 operations · 170 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Agent configuration management
  name: Comet Agent Configs API
  phrasing_intents:
  - id: createAgentConfig
    intent: Create an agent config with a blueprint
    question: How do I set up an agent config for a project that has none yet?
  - id: updateAgentConfig
    intent: Add a blueprint to an existing config
    question: How do I add another blueprint to a project that already has a config?
  - id: createBlueprintFromMask
    intent: Create a blueprint from a mask
    question: How do I generate a new blueprint by applying a mask's changes?
  - id: createOrUpdateEnvs
    intent: Create or update environment-to-blueprint mappings
    question: How do I map environments to blueprints for a project?
  - id: getBlueprintByEnv
    intent: Get the blueprint for an environment
    question: Which blueprint is an environment currently pointing to?
  - id: setEnvByBlueprintName
    intent: Point an environment at a blueprint by name
    question: How do I make an environment use a blueprint identified by name?
  - id: deleteEnv
    intent: Soft-delete an environment
    question: How do I stop using an environment without deleting it?
  - id: getBlueprintById
    intent: Get a blueprint by ID
    question: How do I fetch a specific blueprint by its ID?
  phrasing_ops: 13
  slug: comet-agent-configs-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Agent Insights report results
  name: Comet Agent Insights API
  phrasing_intents:
  - id: findAgentInsightsIssues
    intent: List agent insights issues
    question: Which agent insights issues were detected in my project over a time window?
  - id: reportAgentInsightsIssues
    intent: Report agent insights results for a day
    question: How do I upload the agent insights results for a single day?
  - id: getAgentInsightsIssueById
    intent: Get an agent insights issue
    question: What details are in one agent insights issue?
  - id: updateAgentInsightsIssue
    intent: Resolve or close an agent insights issue
    question: How do I mark an agent insights issue as resolved?
  phrasing_ops: 4
  slug: comet-agent-insights-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Per-(workspace, project) Agent Insights report configuration
  name: Comet Agent Insights Jobs API
  phrasing_intents:
  - id: getAgentInsightsJob
    intent: Get the Agent Insights job
    question: What is the status of the Agent Insights job for my project?
  - id: createAgentInsightsJob
    intent: Create the Agent Insights job
    question: How do I set up Agent Insights for a new project?
  - id: updateAgentInsightsJob
    intent: Update the Agent Insights job
    question: Can I change the status of an existing Agent Insights job?
  - id: triggerAgentInsightsJob
    intent: Run an Agent Insights report now
    question: Can I trigger an Agent Insights report for the last 24 hours right away?
  phrasing_ops: 4
  slug: comet-agent-insights-jobs-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Alert resources
  name: Comet Alerts API
  phrasing_intents:
  - id: findAlerts
    intent: List alerts
    question: Which alerts are firing across my projects?
  - id: createAlert
    intent: Create an alert
    question: How do I get a webhook sent when a model drifts?
  - id: deleteAlertBatch
    intent: Delete several alerts
    question: How do I stop a batch of alerts at once?
  - id: getAlertById
    intent: Get an alert
    question: What triggers and webhook does one alert use?
  - id: updateAlert
    intent: Update an alert
    question: How do I change the webhook on an existing alert?
  - id: getWebhookExamples
    intent: Get alert webhook examples
    question: What does a drift alert webhook payload look like?
  - id: testWebhook
    intent: Test an alert webhook
    question: How do I check that my webhook receives alert events?
  phrasing_ops: 7
  slug: comet-alerts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Private annotation queue operations
  name: Comet Annotation Queues API
  phrasing_intents:
  - id: addItemsToAnnotationQueue
    intent: Add traces or threads to an annotation queue
    question: How do I add a batch of traces to an annotation queue?
  - id: findAnnotationQueues
    intent: Find annotation queues
    question: Which annotation queues exist for human annotation workflows?
  - id: createAnnotationQueue
    intent: Create an annotation queue
    question: How do I create an annotation queue for human annotation?
  - id: createAnnotationQueueBatch
    intent: Create several annotation queues at once
    question: Can I create multiple annotation queues in one request?
  - id: deleteAnnotationQueueBatch
    intent: Delete several annotation queues
    question: How do I delete multiple annotation queues by their IDs?
  - id: getAnnotationQueueById
    intent: Get an annotation queue
    question: What are the instructions and scope of a specific annotation queue?
  - id: updateAnnotationQueue
    intent: Update an annotation queue
    question: How do I change the instructions on an existing annotation queue?
  - id: getAnnotationQueueLocks
    intent: List active locks on an annotation queue
    question: Which items in an annotation queue are currently locked?
  phrasing_ops: 10
  slug: comet-annotation-queues-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Assertion result related resources
  name: Comet Assertion Results API
  phrasing_intents:
  - id: storeAssertionsBatch
    intent: Ingest a batch of assertion results
    question: How do I send many assertion results for a trace or span at once?
  phrasing_ops: 1
  slug: comet-assertion-results-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Attachments related resources
  name: Comet Attachments API
  phrasing_intents:
  - id: attachmentList
    intent: List attachments for an entity
    question: Which attachments are attached to a run or experiment?
  - id: completeMultiPartUpload
    intent: Complete a multipart attachment upload
    question: How do I finish a multipart upload of an attachment?
  - id: deleteAttachments
    intent: Delete an attachment
    question: How do I delete an attachment from a run?
  - id: downloadAttachment
    intent: Download an attachment from MinIO
    question: How do I download an attachment stored in MinIO?
  - id: startMultiPartUpload
    intent: Start a multipart attachment upload
    question: How do I begin a multipart upload of a large file?
  - id: uploadAttachment
    intent: Upload an attachment to MinIO
    question: How do I upload a file to MinIO for a run?
  phrasing_ops: 6
  slug: comet-attachments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Automation rule evaluators resource
  name: Comet Automation rule evaluators API
  phrasing_intents:
  - id: findEvaluators
    intent: List automation rule evaluators
    question: Which automation rule evaluators exist in my project?
  - id: createAutomationRuleEvaluator
    intent: Create an automation rule evaluator
    question: How do I create a new evaluator that runs a rule action on a sampling of requests?
  - id: deleteAutomationRuleEvaluatorBatch
    intent: Delete automation rule evaluators
    question: How do I delete several automation rule evaluators at once?
  - id: getEvaluatorById
    intent: Get an automation rule evaluator
    question: What sampling rate and action does a specific evaluator use?
  - id: updateAutomationRuleEvaluator
    intent: Update an automation rule evaluator
    question: How do I change the action an evaluator runs?
  - id: getEvaluatorLogsById
    intent: Get logs for an automation rule evaluator
    question: What did an evaluator do in its last evaluation?
  phrasing_ops: 6
  slug: comet-automation-rule-evaluators-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Chat Completions related resources
  name: Comet Chat Completions API
  phrasing_intents:
  - id: createChatCompletions
    intent: Generate a chat completion
    question: How do I get a model to reply to a chat conversation?
  phrasing_ops: 1
  slug: comet-chat-completions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Access check resources
  name: Comet Check API
  phrasing_intents:
  - id: checkAccess
    intent: Check my access to a workspace
    question: How do I confirm I can access a workspace before sending data?
  - id: getWorkspaceName
    intent: Get my default workspace name
    question: What is my default workspace name?
  phrasing_ops: 2
  slug: comet-check-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace Dashboard resources
  name: Comet Dashboards API
  phrasing_intents:
  - id: findDashboards
    intent: Find dashboards in a workspace
    question: Which dashboards exist in my workspace?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard with a config?
  - id: getDashboardById
    intent: Get a dashboard
    question: How do I fetch one dashboard's config?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: updateDashboard
    intent: Update a dashboard
    question: Can I rename a dashboard or change its config?
  - id: deleteDashboardsBatch
    intent: Delete several dashboards at once
    question: How do I delete multiple dashboards in one request?
  phrasing_ops: 6
  slug: comet-dashboards-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Dataset resources
  name: Comet Datasets API
  phrasing_intents:
  - id: applyDatasetItemChanges
    intent: Apply changes to a dataset version
    question: How do I add, edit or delete dataset items with conflict detection?
  - id: batchUpdateDatasetItems
    intent: Update many dataset items at once
    question: Can I update a batch of dataset items by their IDs?
  - id: findDatasets
    intent: Find datasets
    question: Which datasets exist in my project?
  - id: createDataset
    intent: Create a dataset
    question: How do I create a new dataset?
  - id: createOrUpdateDatasetItems
    intent: Upsert dataset items
    question: How do I create new dataset items and update existing ones in one call?
  - id: createDatasetItemsFromCsv
    intent: Create dataset items from a CSV
    question: How do I load dataset items from a CSV file?
  - id: createDatasetItemsFromJson
    intent: Create dataset items from JSON
    question: How do I load dataset items from a JSON or JSONL file?
  - id: createDatasetItemsFromSpans
    intent: Create dataset items from spans
    question: How do I turn a set of spans into dataset items?
  phrasing_ops: 36
  slug: comet-datasets-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Environment related resources
  name: Comet Environments API
  phrasing_intents:
  - id: findEnvironments
    intent: List environments in the workspace
    question: What environments are set up in my Opik workspace?
  - id: createEnvironment
    intent: Create an environment
    question: How do I add a new environment to my workspace?
  - id: deleteEnvironmentsBatch
    intent: Delete several environments at once
    question: Can I remove multiple environments in one request?
  - id: getEnvironmentById
    intent: Get an environment
    question: What are the details of one environment?
  - id: updateEnvironment
    intent: Update an environment
    question: How do I rename or recolor an existing environment?
  phrasing_ops: 5
  slug: comet-environments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Experiment resources
  name: Comet Experiments API
  phrasing_intents:
  - id: batchUpdateExperiments
    intent: Update many experiments at once
    question: How do I change the status of several experiments in one call?
  - id: findExperiments
    intent: Find experiments
    question: Which experiments belong to a given project?
  - id: createExperiment
    intent: Create an experiment
    question: How do I create a new experiment from a dataset?
  - id: createExperimentItems
    intent: Create items for an experiment run
    question: How do I record predictions and ground truth for a single test item in an experiment?
  - id: deleteExperimentItems
    intent: Delete experiment items
    question: How do I remove specific experiment items?
  - id: deleteExperimentsById
    intent: Delete experiments
    question: How do I delete experiments by ID?
  - id: executeExperiment
    intent: Create and run an experiment
    question: How do I create experiments for each prompt variant and run them?
  - id: experimentItemsBulk
    intent: Record experiment items in bulk
    question: How do I record many experiment items with traces and spans in one request?
  phrasing_ops: 17
  slug: comet-experiments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Feedback definitions related resources
  name: Comet Feedback-definitions API
  phrasing_intents:
  - id: findFeedbackDefinitions
    intent: List feedback definitions
    question: Which feedback definitions are set up for my projects?
  - id: createFeedbackDefinition
    intent: Create a feedback definition
    question: How do I add a new feedback definition to Opik?
  - id: getFeedbackDefinitionById
    intent: Get a feedback definition
    question: What type and description does a given feedback definition have?
  - id: updateFeedbackDefinition
    intent: Update a feedback definition
    question: How do I rename an existing feedback definition?
  - id: deleteFeedbackDefinitionById
    intent: Delete a feedback definition
    question: How do I delete one feedback definition?
  - id: deleteFeedbackDefinitionsBatch
    intent: Delete several feedback definitions
    question: Can I delete multiple feedback definitions at once?
  phrasing_ops: 6
  slug: comet-feedback-definitions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Guardrails related resources
  name: Comet Guardrails API
  phrasing_intents:
  - id: createGuardrails
    intent: Batch guardrails for traces
    question: Can I apply guardrails to many traces at once?
  phrasing_ops: 1
  slug: comet-guardrails-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Insights View resources
  name: Comet Insights Views API
  phrasing_intents:
  - id: findInsightsViews
    intent: List insights views
    question: Which saved insights views exist in my workspace?
  - id: createInsightsView
    intent: Create an insights view
    question: How do I save a custom view of my insights?
  - id: getInsightsViewById
    intent: Get an insights view
    question: What config does a saved insights view have?
  - id: deleteInsightsView
    intent: Delete an insights view
    question: How do I delete a saved insights view?
  - id: updateInsightsView
    intent: Update an insights view
    question: Can I rename or change the config of an existing insights view?
  - id: deleteInsightsViewsBatch
    intent: Delete several insights views at once
    question: Can I delete multiple insights views in one request?
  phrasing_ops: 6
  slug: comet-insights-views-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Is Alive API from Comet — 2 operation(s) for is alive.
  name: Comet Is Alive API
  phrasing_intents:
  - id: isAlive
    intent: Check that the Opik service is up
    question: Is the Opik service up and responding right now?
  - id: version
    intent: Get the Opik service version
    question: Which version of the Opik service am I connected to?
  phrasing_ops: 2
  slug: comet-is-alive-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM model registry resources
  name: Comet LLM Models API
  phrasing_intents:
  - id: getLlmModels
    intent: List supported LLM models
    question: Which large language models does Opik support?
  phrasing_ops: 1
  slug: comet-llm-models-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM Provider Key
  name: Comet LlmProviderKey API
  phrasing_intents:
  - id: deleteLlmProviderApiKeysBatch
    intent: Delete several LLM provider API keys
    question: How do I revoke a batch of LLM provider API keys at once?
  - id: findLlmProviderKeys
    intent: List LLM provider API keys
    question: Which LLM provider API keys have I stored?
  - id: storeLlmProviderApiKey
    intent: Store an LLM provider API key
    question: How do I add an API key for a custom LLM provider?
  - id: getLlmProviderApiKeyById
    intent: Get one LLM provider API key
    question: What provider and base URL does a specific LLM provider key use?
  - id: updateLlmProviderApiKey
    intent: Update an LLM provider API key
    question: How do I rotate the API key on an existing LLM provider key?
  phrasing_ops: 5
  slug: comet-llmproviderkey-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Manual evaluation resources for traces, threads, and spans
  name: Comet Manual Evaluation API
  phrasing_intents:
  - id: evaluateSpans
    intent: Evaluate selected spans manually
    question: Can I trigger evaluation rules on specific spans without sampling?
  - id: evaluateThreads
    intent: Evaluate selected threads manually
    question: Can I manually evaluate a batch of threads?
  - id: evaluateTraces
    intent: Evaluate selected traces manually
    question: Can I manually trigger evaluation on traces?
  phrasing_ops: 3
  slug: comet-manual-evaluation-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: MCP OAuth 2.1 Authorization Server resources
  name: Comet MCP OAuth API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth authorization flow
    question: How do I begin the OAuth login for my MCP client?
  - id: consent
    intent: Submit the user's consent and get an authorization code
    question: How do I exchange the user's consent for an authorization code?
  - id: getAuthorizeContext
    intent: Get the consent screen for OAuth authorization
    question: What client details and CSRF token do I need to render the consent screen?
  - id: getOAuthAuthorizationServerMetadata
    intent: Get the OAuth authorization server metadata
    question: Where are the OAuth authorization server metadata published?
  - id: registerOAuthClient
    intent: Register a public OAuth client
    question: How do I register a public client for the MCP OAuth flow?
  - id: revoke
    intent: Revoke an OAuth access or refresh token
    question: How do I revoke a user's access token?
  - id: token
    intent: Exchange an authorization code or refresh token for tokens
    question: How do I exchange an authorization code with PKCE for access and refresh tokens?
  - id: validateOAuthToken
    intent: Introspect an OAuth access token
    question: How do I check whether a bearer access token is valid?
  phrasing_ops: 8
  slug: comet-mcp-oauth-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollama provider configuration endpoints with OpenAI-compatible API support.
  name: Comet Ollama API
  phrasing_intents:
  - id: listModels
    intent: List Ollama models available to Opik
    question: Which Ollama models can I use through Opik?
  - id: testConnection
    intent: Test the connection to an Ollama instance
    question: Is my Ollama instance reachable from Opik?
  phrasing_ops: 2
  slug: comet-ollama-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie pod state persistence
  name: Comet Ollie State API
  phrasing_intents:
  - id: downloadOllieState
    intent: Download the Ollie state file
    question: How do I download the stored Ollie state file?
  - id: replaceOllieState
    intent: Replace the Ollie state file
    question: How do I upload a new gzip-compressed Ollie state database?
  - id: deleteOllieState
    intent: Clear the Ollie state
    question: How do I clear the stored Ollie state?
  phrasing_ops: 3
  slug: comet-ollie-state-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Resource to ingest Traces and Spans via OpenTelemetry
  name: Comet OpenTelemetry Ingestion API
  phrasing_intents:
  - id: receiveProtobufTraces
    intent: Send OpenTelemetry traces over gRPC
    question: How do I send OpenTelemetry spans and traces to Opik over gRPC?
  phrasing_ops: 1
  slug: comet-opentelemetry-ingestion-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Optimization resources
  name: Comet Optimizations API
  phrasing_intents:
  - id: findOptimizations
    intent: Find Studio optimizations
    question: Which Studio optimizations exist for a dataset?
  - id: upsertOptimization
    intent: Create or update a Studio optimization
    question: How do I create a Studio optimization for a dataset and objective?
  - id: createOptimization
    intent: Create a Studio optimization
    question: How do I start a new Studio optimization for a dataset?
  - id: deleteOptimizationsById
    intent: Delete Studio optimizations
    question: How do I delete Studio optimizations by id?
  - id: getOptimizationById
    intent: Get a Studio optimization
    question: What status is a Studio optimization in?
  - id: updateOptimizationsById
    intent: Update a Studio optimization
    question: How do I change the status of a Studio optimization?
  - id: getStudioOptimizationLogs
    intent: Get logs for a Studio optimization
    question: Where do I download the logs from a Studio optimization?
  - id: cancelStudioOptimizations
    intent: Cancel Studio optimizations
    question: How do I stop a Studio optimization that is still running?
  phrasing_ops: 8
  slug: comet-optimizations-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Pairing sessions for the `opik connect` and `opik endpoint` CLI commands
  name: Comet Pairing API
  phrasing_intents:
  - id: activatePairingSession
    intent: Activate a pairing session
    question: How do I connect a runner to a pairing session?
  - id: createPairingSession
    intent: Create a pairing session
    question: How do I register a short-lived session for a local daemon?
  phrasing_ops: 2
  slug: comet-pairing-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Project related resources
  name: Comet Projects API
  phrasing_intents:
  - id: findAlertsByProject
    intent: List a project's alerts
    question: Which alerts have been raised in my project?
  - id: findDashboardsByProject
    intent: List a project's dashboards
    question: What dashboards are available in my project?
  - id: findDatasetsByProject
    intent: List a project's datasets
    question: Which datasets belong to my project?
  - id: findExperimentsByProject
    intent: List a project's experiments
    question: What experiments have been run in my project?
  - id: findOptimizationsByProject
    intent: List a project's optimizations
    question: Which optimizations have been run in my project?
  - id: getPromptsByProject
    intent: List a project's prompts
    question: Which prompts are saved in my project?
  - id: findProjects
    intent: List my projects
    question: What projects do I have access to?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  phrasing_ops: 19
  slug: comet-projects-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Prompt resources
  name: Comet Prompts API
  phrasing_intents:
  - id: getPrompts
    intent: List prompt templates
    question: Which prompt templates have I saved?
  - id: createPrompt
    intent: Create a prompt template
    question: How do I save a reusable prompt template?
  - id: createPromptVersion
    intent: Create a prompt version
    question: How do I add a new version of a prompt?
  - id: updatePromptVersions
    intent: Update prompt versions
    question: Can I change the tags on several prompt versions at once?
  - id: getPromptById
    intent: Get a prompt template
    question: What is in a saved prompt template?
  - id: updatePrompt
    intent: Update a prompt template
    question: How do I rename a prompt template?
  - id: deletePrompt
    intent: Delete a prompt template
    question: How do I delete a prompt template?
  - id: deletePromptsBatch
    intent: Delete prompt templates in bulk
    question: Can I delete several prompt templates at once?
  phrasing_ops: 17
  slug: comet-prompts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Redirects for SDK generated links
  name: Comet Redirect API
  phrasing_intents:
  - id: datasetsRedirect
    intent: Get a redirect URL for a dataset
    question: How do I get a link to a dataset in the Opik web app?
  - id: experimentsRedirect
    intent: Create a redirect URL for an experiment
    question: How do I get a redirect URL to an experiment's evaluation session?
  - id: optimizationsRedirect
    intent: Create a redirect URL for an optimization
    question: Where do I get a redirect link for an optimization session?
  - id: projectsRedirect
    intent: Get a redirect URL for a trace
    question: Can I get a link to a trace's project page?
  phrasing_ops: 4
  slug: comet-redirect-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Generic failure log for reports/jobs
  name: Comet Report Failures API
  phrasing_intents:
  - id: findReportFailures
    intent: List report failures for a project
    question: Which report failures have been recorded for a project?
  - id: createReportFailure
    intent: Record a report job failure
    question: How do I log a failed report or job run?
  phrasing_ops: 2
  slug: comet-report-failures-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie daily report management
  name: Comet Reports API
  phrasing_intents:
  - id: completeReport
    intent: Mark a report as generated
    question: How does Ollie send a generated report back to Opik?
  - id: generateReport
    intent: Trigger a report generation
    question: How do I kick off a new report for my project?
  - id: getReportPreference
    intent: Get a project's report preferences
    question: Are daily reports enabled for my project?
  - id: updateReportPreference
    intent: Enable or change a project's report preferences
    question: How do I turn on daily report emails for a project?
  - id: getReports
    intent: List a project's reports
    question: What reports have been generated for my project?
  phrasing_ops: 5
  slug: comet-reports-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Data retention rule management
  name: Comet Retention Rules API
  phrasing_intents:
  - id: findRetentionRules
    intent: List retention rules
    question: Which retention rules are active in my workspace?
  - id: createRetentionRule
    intent: Create a retention rule
    question: How do I set a retention period for my project?
  - id: getRetentionRuleById
    intent: Get a retention rule
    question: What retention period does a specific rule apply?
  - id: deactivateRetentionRule
    intent: Deactivate a retention rule
    question: Can I turn off a retention rule without deleting it?
  phrasing_ops: 4
  slug: comet-retention-rules-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Local runner management endpoints
  name: Comet Runners API
  phrasing_intents:
  - id: getJobLogs
    intent: Read logs of a local runner job
    question: How do I read the log entries a local runner job produced?
  - id: appendJobLogs
    intent: Append logs to a running local runner job
    question: How do I send log lines to a local runner job that is still running?
  - id: cancelJob
    intent: Cancel a pending or running local runner job
    question: How do I stop a local runner job that is still pending or running?
  - id: createBridgeCommand
    intent: Submit a command for the local runner daemon to execute
    question: How do I send a command to the local runner daemon for execution?
  - id: createJob
    intent: Create and enqueue a local runner job
    question: How do I queue a local runner job for an agent in a project?
  - id: getRunner
    intent: Get a local runner and its agents
    question: What agents are registered on a given local runner?
  - id: disconnectRunner
    intent: Disconnect a local runner
    question: How do I disconnect a local runner so its pending jobs fail?
  - id: getBridgeCommand
    intent: Get a bridge command's status
    question: Has my bridge command for the local runner finished?
  phrasing_ops: 18
  slug: comet-runners-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Service Toggles resources
  name: Comet Service Toggles API
  phrasing_intents:
  - id: getServiceToggles
    intent: Get the service's feature toggles
    question: Which feature toggles are currently enabled for my service?
  phrasing_ops: 1
  slug: comet-service-toggles-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Span related resources
  name: Comet Spans API
  phrasing_intents:
  - id: addSpanComment
    intent: Comment on a span
    question: How do I annotate a single span with a comment?
  - id: addSpanFeedbackScore
    intent: Score a span
    question: How do I give a span a numerical score?
  - id: createSpans
    intent: Create spans in bulk
    question: How do I create many spans in one request?
  - id: batchUpdateSpans
    intent: Update many spans at once
    question: How do I update several spans in a single request?
  - id: getSpansByProject
    intent: List spans in a project
    question: Which spans belong to a particular project?
  - id: createSpan
    intent: Create a span
    question: How do I record a single span with input and output?
  - id: getSpanById
    intent: Get a span
    question: How do I fetch one span by its ID?
  - id: deleteSpanById
    intent: Delete a span
    question: How do I delete a span I no longer need?
  phrasing_ops: 18
  slug: comet-spans-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Internal endpoint to run Agent Insights free-form SQL
  name: Comet System analytics queries API
  phrasing_intents:
  - id: executeAnalyticsQuery
    intent: Run an Agent Insights SQL query
    question: How do I run a free-form SQL query against my project's data?
  phrasing_ops: 1
  slug: comet-system-analytics-queries-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: System usage related resource
  name: Comet System usage API
  phrasing_intents:
  - id: getDatasetBiInfo
    intent: Get BI dataset usage per workspace
    question: How many dataset events have been sent per user and workspace?
  - id: getExperimentBiInfo
    intent: Get BI experiment usage per workspace
    question: How many experiment events have been sent per user and workspace?
  - id: getSpansBiInfo
    intent: Get BI span usage per workspace
    question: How many span events have been sent per user and workspace?
  - id: getSpansCountBreakdownForWorkspaces
    intent: Break down span counts by workspace, project and user
    question: How were the spans from yesterday distributed across workspaces, projects and users?
  - id: getSpansCountForWorkspaces
    intent: Get total span count per workspace
    question: What is the total number of spans sent yesterday across all workspaces?
  - id: getTracesBiInfo
    intent: Get BI trace usage per workspace
    question: How many trace events have been sent per user and workspace?
  - id: getTracesCountForWorkspaces
    intent: Get total trace count per workspace
    question: What is the total number of traces sent yesterday across all workspaces?
  phrasing_ops: 7
  slug: comet-system-usage-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Trace related resources
  name: Comet Traces API
  phrasing_intents:
  - id: addThreadComment
    intent: Comment on a trace thread
    question: How do I add a comment to a trace thread?
  - id: addTraceComment
    intent: Comment on a trace
    question: How do I annotate a single trace with a comment?
  - id: addTraceFeedbackScore
    intent: Score a trace
    question: How do I give a trace a score from a particular source?
  - id: createTraces
    intent: Create traces in one batch
    question: Can I create multiple traces in a single request?
  - id: batchUpdateTraces
    intent: Update many traces
    question: How do I update several traces in one request?
  - id: batchUpdateThreads
    intent: Update many trace threads
    question: How do I update several trace threads at once?
  - id: closeTraceThread
    intent: Close trace threads
    question: How do I close a trace thread?
  - id: getTracesByProject
    intent: List traces in a project
    question: What traces exist in my project?
  phrasing_ops: 35
  slug: comet-traces-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Welcome wizard tracking resources
  name: Comet Welcome Wizard API
  phrasing_intents:
  - id: getWelcomeWizardStatus
    intent: Check the welcome wizard progress
    question: Have I completed the welcome wizard?
  - id: submitWelcomeWizard
    intent: Submit the welcome wizard
    question: How do I finish the welcome wizard and choose integrations?
  phrasing_ops: 2
  slug: comet-welcome-wizard-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace permissions related resources
  name: Comet Workspace permissions API
  phrasing_intents:
  - id: getWorkspaceUserPermissions
    intent: Get my permissions in the current workspace
    question: What permissions do I have in the workspace I'm signed in to?
  phrasing_ops: 1
  slug: comet-workspace-permissions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace related resources
  name: Comet Workspaces API
  phrasing_intents:
  - id: costsSummary
    intent: Summarize workspace costs over a period
    question: How much did my workspace cost last month?
  - id: getWorkspaceConfiguration
    intent: Get the workspace configuration
    question: What timeout and truncation settings does my workspace use?
  - id: upsertWorkspaceConfiguration
    intent: Set the workspace configuration
    question: How do I change the timeout for marking inactive threads?
  - id: deleteWorkspaceConfiguration
    intent: Reset the workspace configuration
    question: How do I clear my workspace's custom configuration?
  - id: getCost
    intent: Get daily cost data for a workspace
    question: How much did my workspace cost each day last month?
  - id: getMetric
    intent: Get daily metric data for a workspace
    question: How do I pull daily metric values for my workspace?
  - id: getWorkspaceSpanMetric
    intent: Get a span metric across the workspace
    question: How do I see a span metric time series for all projects in my workspace?
  - id: metricsSummary
    intent: Summarize workspace metrics over a period
    question: How do I get a summary of my workspace's metrics for a period?
  phrasing_ops: 9
  slug: comet-workspaces-api
- description: 'The Comet REST API exposes read endpoints (workspace, project, experiment data), write endpoints (data submission), and Model Production Monitoring (MPM) endpoints. Authentication uses an API key via '
  name: Comet REST API
  slug: comet-rest-api
- description: Opik is Comet's open-source GenAI observability product. It provides spans-based tracing, evaluations, prompt management, and dataset features over an HTTP API and Python SDK. Self-hostable.
  name: Opik (GenAI Observability)
  slug: opik
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal auto-first-run rollout enrollment
  name: Comet Agent Insights enrollment API
  slug: comet-agent-insights-enrollment-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Free-form analytics SQL for Custom Charts
  name: Comet Analytics queries API
  slug: comet-analytics-queries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal endpoints for the queries Ollie chart widgets run
  name: Comet Dashboard saved queries API
  slug: comet-dashboard-saved-queries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Guardrail models a workspace trains on its own labelled data
  name: Comet Guardrail models API
  slug: comet-guardrail-models-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Workspace guardrail policy resources
  name: Comet Guardrail policies API
  slug: comet-guardrail-policies-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Custom model prices of the workspace's organization
  name: Comet Model Prices API
  slug: comet-model-prices-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal topics operations
  name: Comet Topics API
  slug: comet-topics-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Generated view resources
  name: Comet Views API
  slug: comet-views-api
artifact_total: 270
collections:
- collection_type: open
  name: Opik REST Agent Configs API
  slug: open-comet-agent-configs-api
- collection_type: open
  name: Opik REST Agent Insights API
  slug: open-comet-agent-insights-api
- collection_type: open
  name: Opik REST Agent Insights Jobs API
  slug: open-comet-agent-insights-jobs-api
- collection_type: open
  name: Opik REST Alerts API
  slug: open-comet-alerts-api
- collection_type: open
  name: Opik REST Annotation Queues API
  slug: open-comet-annotation-queues-api
- collection_type: open
  name: Opik REST Assertion Results API
  slug: open-comet-assertion-results-api
- collection_type: open
  name: Opik REST Attachments API
  slug: open-comet-attachments-api
- collection_type: open
  name: Opik REST Automation rule evaluators API
  slug: open-comet-automation-rule-evaluators-api
- collection_type: open
  name: Opik REST Chat Completions API
  slug: open-comet-chat-completions-api
- collection_type: open
  name: Opik REST Check API
  slug: open-comet-check-api
- collection_type: open
  name: Opik REST Dashboards API
  slug: open-comet-dashboards-api
- collection_type: open
  name: Opik REST Datasets API
  slug: open-comet-datasets-api
- collection_type: open
  name: Opik REST Environments API
  slug: open-comet-environments-api
- collection_type: open
  name: Opik REST Experiments API
  slug: open-comet-experiments-api
- collection_type: open
  name: Opik REST Feedback-definitions API
  slug: open-comet-feedback-definitions-api
- collection_type: open
  name: Opik REST Guardrails API
  slug: open-comet-guardrails-api
- collection_type: open
  name: Opik REST Insights Views API
  slug: open-comet-insights-views-api
- collection_type: open
  name: Opik REST Is Alive API
  slug: open-comet-is-alive-api
- collection_type: open
  name: Opik REST LLM Models API
  slug: open-comet-llm-models-api
- collection_type: open
  name: Opik REST LlmProviderKey API
  slug: open-comet-llmproviderkey-api
- collection_type: open
  name: Opik REST Manual Evaluation API
  slug: open-comet-manual-evaluation-api
- collection_type: open
  name: Opik REST MCP OAuth API
  slug: open-comet-mcp-oauth-api
- collection_type: open
  name: Opik REST Ollama API
  slug: open-comet-ollama-api
- collection_type: open
  name: Opik REST Ollie State API
  slug: open-comet-ollie-state-api
- collection_type: open
  name: Opik REST OpenTelemetry Ingestion API
  slug: open-comet-opentelemetry-ingestion-api
- collection_type: open
  name: Opik REST Optimizations API
  slug: open-comet-optimizations-api
- collection_type: open
  name: Opik REST Pairing API
  slug: open-comet-pairing-api
- collection_type: open
  name: Opik REST Projects API
  slug: open-comet-projects-api
- collection_type: open
  name: Opik REST Prompts API
  slug: open-comet-prompts-api
- collection_type: open
  name: Opik REST Redirect API
  slug: open-comet-redirect-api
- collection_type: open
  name: Opik REST Report Failures API
  slug: open-comet-report-failures-api
- collection_type: open
  name: Opik REST Reports API
  slug: open-comet-reports-api
- collection_type: open
  name: Opik REST Retention Rules API
  slug: open-comet-retention-rules-api
- collection_type: open
  name: Opik REST Runners API
  slug: open-comet-runners-api
- collection_type: open
  name: Opik REST Service Toggles API
  slug: open-comet-service-toggles-api
- collection_type: open
  name: Opik REST Spans API
  slug: open-comet-spans-api
- collection_type: open
  name: Opik REST System analytics queries API
  slug: open-comet-system-analytics-queries-api
- collection_type: open
  name: Opik REST System usage API
  slug: open-comet-system-usage-api
- collection_type: open
  name: Opik REST Traces API
  slug: open-comet-traces-api
- collection_type: open
  name: Opik REST Welcome Wizard API
  slug: open-comet-welcome-wizard-api
- collection_type: open
  name: Opik REST Workspace permissions API
  slug: open-comet-workspace-permissions-api
- collection_type: open
  name: Opik REST Workspaces API
  slug: open-comet-workspaces-api
common:
- group: build
  href: https://artifacts.apis.io/comet/packages/comet-packages.yml
  title: ''
  type: Packages
  url: packages/comet-packages.yml
- group: build
  href: https://artifacts.apis.io/comet/packages/comet-packages.yml
  title: ''
  type: SDKs
  url: packages/comet-packages.yml
- group: agent
  href: https://artifacts.apis.io/comet/agentic-access/comet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comet-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/comet/finops/comet-finops.yml
  title: ''
  type: FinOps
  url: finops/comet-finops.yml
- group: design
  href: https://artifacts.apis.io/comet/rules/comet-rules.yml
  title: ''
  type: Spectral
  url: rules/comet-rules.yml
- group: design
  href: https://artifacts.apis.io/comet/json-ld/comet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comet-context.jsonld
- group: design
  href: https://artifacts.apis.io/comet/vocabulary/comet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/comet/errors/comet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comet-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/comet/well-known/comet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comet-well-known.yml
- group: other
  href: https://artifacts.apis.io/comet/hosts/comet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comet-hosts.yml
- group: build
  href: https://artifacts.apis.io/comet/integrations/comet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comet-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.comet.com/site/about-us/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.comet.com/site/about-us/leadership/
- group: operate
  href: https://artifacts.apis.io/comet/rate-limits/comet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comet/plans/comet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comet-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.comet.com/
- group: other
  href: https://artifacts.apis.io/comet/capabilities/comet-capability-edges.yml
  title: Comet Business Capability Map
  type: CapabilityMap
  url: capabilities/comet-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/comet/overlays/comet-opik-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comet-opik-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/comet/security/comet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comet-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.comet.com/
- group: auth
  href: https://artifacts.apis.io/comet/security/comet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comet-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.comet.com/docs/opik/
- group: docs
  title: ''
  type: Documentation
  url: https://www.comet.com/docs/opik/
- group: docs
  title: ''
  type: APIReference
  url: https://www.comet.com/docs/opik/reference/rest-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.comet.com/docs/opik/quickstart
- group: operate
  title: ''
  type: Support
  url: https://github.com/comet-ml/opik/issues
- group: company
  title: ''
  type: Blog
  url: https://www.comet.com/site/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comet-ml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.comet.com/site/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.comet.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comet.com/site/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comet.com/site/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.comet.com/
- group: agent
  href: https://artifacts.apis.io/comet/llms/comet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comet-llms.txt
- group: build
  href: https://artifacts.apis.io/comet/cli/comet-cli.yml
  title: ''
  type: CLI
  url: cli/comet-cli.yml
- group: agent
  href: https://artifacts.apis.io/comet/mcp/comet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/comet/changelog/comet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comet-changelog.yml
- group: start
  title: ''
  type: Portal
  url: https://www.comet.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.comet.com/site/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/comet/terms/comet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comet/privacy/comet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comet/eligibility/comet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comet/ai-preferences/comet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comet/data-license/comet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comet-data-license.yml
created: '2026-07-17'
description: 'Comet is an enterprise AI/ML developer platform used by over 150,000 developers and organizations including Netflix, Uber, and Autodesk. Its flagship open-source product, Opik, is an LLM observability, evaluation, and optimization suite for building, testing, and monitoring generative AI applications, RAG systems, and agentic workflows — with tracing, automated LLM-as-a-judge and heuristic evaluations, prompt management and optimization, and production dashboards. Comet also provides classic MLOps tooling for experiment management, model registry, artifacts, and production monitoring. Opik exposes a full REST API, Python and TypeScript SDKs, a CLI, and an official Model Context Protocol (MCP) server, and runs on Comet Cloud, self-hosted (Docker/Kubernetes), or enterprise deployments. Sector: ai-enterprise-software.'
finops:
- has_sources: true
  method: derived
  name: Comet Finops
  primary_unit: user
  service_category: ''
  slug: comet-finops
  template: false
image: https://cdn.comet.com/img/facebook-1200x630.png
json_schemas:
- name: ActivateRequest
  property_count: 2
  slug: comet-activate-request
- name: AgentBlueprint_Public
  property_count: 10
  slug: comet-agent-blueprint-public
- name: AgentConfigCreate_Write
  property_count: 4
  slug: comet-agent-config-create-write
- name: AgentConfigEnvSetByName
  property_count: 1
  slug: comet-agent-config-env-set-by-name
- name: AgentConfigEnvUpdate
  property_count: 2
  slug: comet-agent-config-env-update
- name: AgentConfigRemoveValues
  property_count: 3
  slug: comet-agent-config-remove-values
- name: AgentInsightsIssuePage
  property_count: 4
  slug: comet-agent-insights-issue-page
- name: AgentInsightsIssueUpdate
  property_count: 2
  slug: comet-agent-insights-issue-update
- name: AgentInsightsIssueWithDetails
  property_count: 13
  slug: comet-agent-insights-issue-with-details
- name: AgentInsightsJob
  property_count: 11
  slug: comet-agent-insights-job
- name: AgentInsightsJobUpdate
  property_count: 1
  slug: comet-agent-insights-job-update
- name: AgentInsightsReport
  property_count: 3
  slug: comet-agent-insights-report
- name: AlertPage_Public
  property_count: 5
  slug: comet-alert-page-public
- name: Alert_Public
  property_count: 12
  slug: comet-alert-public
- name: Alert_Write
  property_count: 8
  slug: comet-alert-write
- name: AnalyticsQueryRequest
  property_count: 1
  slug: comet-analytics-query-request
- name: AnalyticsQueryResponse
  property_count: 1
  slug: comet-analytics-query-response
- name: AnnotationQueueBatch_Write
  property_count: 1
  slug: comet-annotation-queue-batch-write
- name: AnnotationQueuePage_Public
  property_count: 5
  slug: comet-annotation-queue-page-public
- name: AnnotationQueue_Public
  property_count: 18
  slug: comet-annotation-queue-public
- name: AnnotationQueueUpdate
  property_count: 7
  slug: comet-annotation-queue-update
- name: AnnotationQueue_Write
  property_count: 10
  slug: comet-annotation-queue-write
- name: AssertionResultBatch
  property_count: 2
  slug: comet-assertion-result-batch
- name: AttachmentPage
  property_count: 5
  slug: comet-attachment-page
- name: AuthDetailsHolder
  property_count: 0
  slug: comet-auth-details-holder
- name: AuthorizationServerMetadata
  property_count: 9
  slug: comet-authorization-server-metadata
- name: AuthorizeContext
  property_count: 4
  slug: comet-authorize-context
- name: AutomationRuleEvaluatorPage_Public
  property_count: 5
  slug: comet-automation-rule-evaluator-page-public
- name: AutomationRuleEvaluator_Public
  property_count: 13
  slug: comet-automation-rule-evaluator-public
- name: AutomationRuleEvaluatorUpdate
  property_count: 7
  slug: comet-automation-rule-evaluator-update
- name: AutomationRuleEvaluator_Write
  property_count: 7
  slug: comet-automation-rule-evaluator-write
- name: BatchDelete
  property_count: 1
  slug: comet-batch-delete
- name: BiInformationResponse
  property_count: 1
  slug: comet-bi-information-response
- name: BlueprintPage_History
  property_count: 4
  slug: comet-blueprint-page-history
- name: BridgeCommandResultRequest
  property_count: 4
  slug: comet-bridge-command-result-request
- name: BridgeCommand
  property_count: 12
  slug: comet-bridge-command
- name: ChatCompletionRequest
  property_count: 27
  slug: comet-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: comet-chat-completion-response
- name: ClientRegistrationRequest
  property_count: 3
  slug: comet-client-registration-request
- name: ClientRegistrationResponse
  property_count: 8
  slug: comet-client-registration-response
- name: CompleteMultipartUploadRequest
  property_count: 9
  slug: comet-complete-multipart-upload-request
- name: ConsentRequest
  property_count: 9
  slug: comet-consent-request
- name: CreateLocalRunnerJobRequest
  property_count: 7
  slug: comet-create-local-runner-job-request
- name: CreatePromptVersion_Detail
  property_count: 5
  slug: comet-create-prompt-version-detail
- name: CreateSessionRequest
  property_count: 4
  slug: comet-create-session-request
- name: CreateSessionResponse
  property_count: 2
  slug: comet-create-session-response
- name: CustomModelPriceCatalog
  property_count: 2
  slug: comet-custom-model-price-catalog
- name: CustomModelPriceHistoryPage
  property_count: 4
  slug: comet-custom-model-price-history-page
- name: CustomModelPriceReplaceResult
  property_count: 7
  slug: comet-custom-model-price-replace-result
- name: CustomModelPriceReplace
  property_count: 2
  slug: comet-custom-model-price-replace
- name: CustomModelPriceResolution
  property_count: 7
  slug: comet-custom-model-price-resolution
- name: CustomModelPriceResolveRequest
  property_count: 3
  slug: comet-custom-model-price-resolve-request
- name: DashboardPage_Public
  property_count: 5
  slug: comet-dashboard-page-public
- name: Dashboard_Public
  property_count: 13
  slug: comet-dashboard-public
- name: DashboardSavedQuery
  property_count: 5
  slug: comet-dashboard-saved-query
- name: DashboardUpdate_Public
  property_count: 4
  slug: comet-dashboard-update-public
- name: Dashboard_Write
  property_count: 6
  slug: comet-dashboard-write
- name: DatasetItemBatch_Write
  property_count: 8
  slug: comet-dataset-item-batch-write
- name: DatasetItem_Public
  property_count: 17
  slug: comet-dataset-item-public
- name: DatasetItem
  property_count: 17
  slug: comet-dataset-item
- name: DatasetItemsDelete
  property_count: 4
  slug: comet-dataset-items-delete
- name: Dataset_Public
  property_count: 20
  slug: comet-dataset-public
- name: DatasetVersion_Public
  property_count: 18
  slug: comet-dataset-version-public
- name: DeleteIdsHolder
  property_count: 1
  slug: comet-delete-ids-holder
- name: EnvironmentPage_Public
  property_count: 5
  slug: comet-environment-page-public
- name: Environment_Public
  property_count: 9
  slug: comet-environment-public
- name: EnvironmentUpdate
  property_count: 4
  slug: comet-environment-update
- name: Environment_Write
  property_count: 5
  slug: comet-environment-write
- name: ErrorMessage
  property_count: 3
  slug: comet-error-message
- name: ExperimentItemBulkUpload_ExperimentItemBulkWriteView
  property_count: 5
  slug: comet-experiment-item-bulk-upload-experiment-item-bulk-write-view
- name: ExperimentItem_Public
  property_count: 10
  slug: comet-experiment-item-public
- name: ExperimentItem
  property_count: 23
  slug: comet-experiment-item
- name: Experiment_Public
  property_count: 33
  slug: comet-experiment-public
- name: ExperimentUpdate
  property_count: 8
  slug: comet-experiment-update
- name: Experiment_Write
  property_count: 15
  slug: comet-experiment-write
- name: Feedback_Public
  property_count: 8
  slug: comet-feedback-public
- name: GenerateReportResponse
  property_count: 1
  slug: comet-generate-report-response
- name: GuardrailBatch_Write
  property_count: 1
  slug: comet-guardrail-batch-write
- name: GuardrailModelConfig
  property_count: 2
  slug: comet-guardrail-model-config
- name: GuardrailModelPage
  property_count: 5
  slug: comet-guardrail-model-page
- name: GuardrailModel
  property_count: 10
  slug: comet-guardrail-model
- name: GuardrailModelUpdate
  property_count: 2
  slug: comet-guardrail-model-update
- name: GuardrailPolicyPage_Public
  property_count: 5
  slug: comet-guardrail-policy-page-public
- name: GuardrailPolicy_Public
  property_count: 9
  slug: comet-guardrail-policy-public
- name: GuardrailPolicy_Write
  property_count: 5
  slug: comet-guardrail-policy-write
- name: GuardrailTrainingRunPage
  property_count: 4
  slug: comet-guardrail-training-run-page
- name: GuardrailTrainingRun
  property_count: 11
  slug: comet-guardrail-training-run
- name: JsonNode
  property_count: 0
  slug: comet-json-node
- name: LocalRunnerJobResultRequest
  property_count: 4
  slug: comet-local-runner-job-result-request
- name: LocalRunnerJob
  property_count: 17
  slug: comet-local-runner-job
- name: LocalRunner
  property_count: 9
  slug: comet-local-runner
- name: LockResponse
  property_count: 4
  slug: comet-lock-response
- name: LogPage
  property_count: 4
  slug: comet-log-page
- name: ManualEvaluationRequest
  property_count: 4
  slug: comet-manual-evaluation-request
- name: ManualEvaluationResponse
  property_count: 2
  slug: comet-manual-evaluation-response
- name: ModelParams
  property_count: 14
  slug: comet-model-params
- name: OllamaConnectionTestResponse
  property_count: 3
  slug: comet-ollama-connection-test-response
- name: OllamaInstanceBaseUrlRequest
  property_count: 2
  slug: comet-ollama-instance-base-url-request
- name: OllamaModel
  property_count: 4
  slug: comet-ollama-model
- name: OllieReportPage
  property_count: 4
  slug: comet-ollie-report-page
- name: OptimizationPage_Public
  property_count: 5
  slug: comet-optimization-page-public
- name: Optimization_Public
  property_count: 23
  slug: comet-optimization-public
- name: OptimizationStudioLog
  property_count: 3
  slug: comet-optimization-studio-log
- name: OptimizationUpdate
  property_count: 2
  slug: comet-optimization-update
- name: Optimization_Write
  property_count: 10
  slug: comet-optimization-write
- name: Project_Detailed
  property_count: 18
  slug: comet-project-detailed
- name: ProjectMetricRequest_Public
  property_count: 8
  slug: comet-project-metric-request-public
- name: ProjectMetricResponse_Public
  property_count: 4
  slug: comet-project-metric-response-public
- name: Project_Public
  property_count: 9
  slug: comet-project-public
- name: ProjectTopics
  property_count: 11
  slug: comet-project-topics
- name: Prompt_Detail
  property_count: 13
  slug: comet-prompt-detail
- name: PromptVersionBatchUpdate
  property_count: 3
  slug: comet-prompt-version-batch-update
- name: PromptVersion_Detail
  property_count: 16
  slug: comet-prompt-version-detail
- name: PromptVersionRetrieve_Detail
  property_count: 5
  slug: comet-prompt-version-retrieve-detail
- name: Prompt_Write
  property_count: 11
  slug: comet-prompt-write
- name: ProviderApiKeyPage_Public
  property_count: 4
  slug: comet-provider-api-key-page-public
- name: ProviderApiKey_Public
  property_count: 13
  slug: comet-provider-api-key-public
- name: ProviderApiKeyUpdate
  property_count: 6
  slug: comet-provider-api-key-update
- name: ProviderApiKey_Write
  property_count: 7
  slug: comet-provider-api-key-write
- name: ReportCompleteRequest
  property_count: 4
  slug: comet-report-complete-request
- name: ReportFailurePage
  property_count: 4
  slug: comet-report-failure-page
- name: ReportFailure
  property_count: 9
  slug: comet-report-failure
- name: ReportPreference
  property_count: 6
  slug: comet-report-preference
- name: Request
  property_count: 2
  slug: comet-request
- name: Response
  property_count: 5
  slug: comet-response
- name: Result
  property_count: 3
  slug: comet-result
- name: RetentionRulePage_Public
  property_count: 4
  slug: comet-retention-rule-page-public
- name: RetentionRule_Public
  property_count: 13
  slug: comet-retention-rule-public
- name: RetentionRule_Write
  property_count: 4
  slug: comet-retention-rule-write
- name: ScopedAnalyticsQueryRequest
  property_count: 2
  slug: comet-scoped-analytics-query-request
- name: ServiceTogglesConfig
  property_count: 32
  slug: comet-service-toggles-config
- name: Span_Public
  property_count: 29
  slug: comet-span-public
- name: SpanUpdate
  property_count: 21
  slug: comet-span-update
- name: Span_Write
  property_count: 22
  slug: comet-span-write
- name: SpansCountResponse
  property_count: 1
  slug: comet-spans-count-response
- name: StartMultipartUploadRequest
  property_count: 8
  slug: comet-start-multipart-upload-request
- name: StartMultipartUploadResponse
  property_count: 2
  slug: comet-start-multipart-upload-response
- name: TokenResponse
  property_count: 6
  slug: comet-token-response
- name: TraceCountResponse
  property_count: 1
  slug: comet-trace-count-response
- name: Trace_Public
  property_count: 31
  slug: comet-trace-public
- name: TraceSearchStreamRequest_Public
  property_count: 10
  slug: comet-trace-search-stream-request-public
- name: TraceThread
  property_count: 20
  slug: comet-trace-thread
- name: TraceThreadSearchStreamRequest
  property_count: 9
  slug: comet-trace-thread-search-stream-request
- name: TraceUpdate
  property_count: 15
  slug: comet-trace-update
- name: Trace_Write
  property_count: 15
  slug: comet-trace-write
- name: UsageByWorkspaceProjectUserResponse
  property_count: 1
  slug: comet-usage-by-workspace-project-user-response
- name: ViewCreate
  property_count: 10
  slug: comet-view-create
- name: View
  property_count: 10
  slug: comet-view
- name: ViewUpdate
  property_count: 2
  slug: comet-view-update
- name: ViewVersionCreate
  property_count: 7
  slug: comet-view-version-create
- name: ViewVersionPage
  property_count: 4
  slug: comet-view-version-page
- name: ViewVersion
  property_count: 11
  slug: comet-view-version
- name: WebhookExamples
  property_count: 1
  slug: comet-webhook-examples
- name: WebhookTestResult
  property_count: 4
  slug: comet-webhook-test-result
- name: WelcomeWizardSubmission
  property_count: 4
  slug: comet-welcome-wizard-submission
- name: WelcomeWizardTracking
  property_count: 1
  slug: comet-welcome-wizard-tracking
- name: WorkspaceConfiguration
  property_count: 3
  slug: comet-workspace-configuration
- name: WorkspaceMetricResponse
  property_count: 1
  slug: comet-workspace-metric-response
- name: WorkspaceMetricsSummaryRequest
  property_count: 4
  slug: comet-workspace-metrics-summary-request
- name: WorkspaceNameHolder
  property_count: 1
  slug: comet-workspace-name-holder
- name: WorkspaceSpanMetricRequest
  property_count: 8
  slug: comet-workspace-span-metric-request
- name: WorkspaceUserPermissions
  property_count: 3
  slug: comet-workspace-user-permissions
- name: WorkspaceVersion
  property_count: 1
  slug: comet-workspace-version
jsonld:
- class_count: 120
  name: Comet Context
  property_count: 247
  slug: comet-context
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for Opik. Connects MCP hosts (Claude Code, Cursor, VS Code Copilot) directly to an Opik workspace to read traces/spans/experiments/prompts, score outputs, save p
  name: Comet MCP Server
  slug: opik-mcp
modified: '2026-07-18'
name: Comet
nav: Providers
network: true
overview: 'Comet publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Agent Configs API, Agent Insights API, Agent Insights Jobs API, and 49 more. Tagged areas include Company, Ai Enterprise Software, LLM Observability, LLMOps, and MLOps.


  The Comet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Comet''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Comet Plans Pricing
  plan_count: 7
  slug: comet-plans-pricing
- name: Comet Price Estimates
  plan_count: 0
  slug: comet-price-estimates
random_paper: 16
rate_limits:
- limit_count: 15
  name: Comet Rate Limits
  slug: comet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Comet API Rules
  rule_count: 57
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 18
  slug: comet-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 17.9
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 67.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.88
  coverage:
    artifact_dirs: 47
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 73.8
    discoverability: 83.3
    operational_transparency: 61.9
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/comet/comet-2026-07-25T210115.png
security:
- kind: authentication
  name: Comet Authentication
  slug: comet-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Comet Domain Security
  slug: comet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Comet Trust Center
  slug: comet-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: log-and-score-llm-traces-in-opik
  slug: comet-log-and-evaluate-traces
  url: https://artifacts.apis.io/comet/skills/comet-log-and-evaluate-traces.md
- name: run-a-dataset-backed-evaluation-experiment-in-opik
  slug: comet-run-dataset-experiment
  url: https://artifacts.apis.io/comet/skills/comet-run-dataset-experiment.md
slug: comet
tags:
- Company
- Ai Enterprise Software
- LLM Observability
- LLMOps
- MLOps
- Evaluation
- Experiment Tracking
- Model Monitoring
- Prompt Management
- Agents
- Open Source
- Machine Learning
- Generative AI
website: https://www.comet.com/
---
