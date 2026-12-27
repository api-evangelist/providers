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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 1
  name: Helicone Agentic Access
  operation_count: 205
  slug: helicone-agentic-access
  summary_line: 205 operations · 89 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Agent API from Helicone — 8 operation(s) for agent.
  name: Helicone Agent API
  phrasing_intents:
  - id: Generate
    intent: Generate an agent response to a prompt
    question: How do I get an agent to answer a prompt with a specific model and temperature?
  - id: UpsertThreadMessage
    intent: Add or replace messages in an agent thread
    question: How do I append a message to an existing agent thread?
  - id: DeleteThread
    intent: Delete an agent thread
    question: How do I clear out an old agent thread?
  - id: GetThread
    intent: Get an agent thread
    question: What messages are in a particular agent thread?
  - id: EscalateThread
    intent: Escalate an agent thread
    question: How do I escalate an agent thread to a human?
  - id: CreateAndEscalateThread
    intent: Create a new agent thread and escalate it
    question: Can I start a new agent thread and escalate it in one call?
  - id: ReopenThread
    intent: Reopen a closed agent thread
    question: How do I reopen an agent thread that was closed?
  - id: GetAllThreads
    intent: List all agent threads
    question: Which agent threads exist in my account?
  phrasing_ops: 9
  slug: helicone-agent-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The API Key API from Helicone — 6 operation(s) for api key.
  name: Helicone API Key API
  phrasing_intents:
  - id: DeleteProviderKey
    intent: Delete a provider key
    question: How do I delete a provider key?
  - id: GetProviderKey
    intent: Get a provider key
    question: Can I read the metadata of a provider key?
  - id: UpdateProviderKey
    intent: Update a provider key
    question: Can I rotate the secret of a provider key?
  - id: CreateProviderKey
    intent: Create a provider key
    question: How do I add a new provider key to my organization?
  - id: GetProviderKeys
    intent: List provider API key metadata
    question: Which provider keys are registered for my account?
  - id: GetAPIKeys
    intent: List API keys
    question: What API keys does my organization have?
  - id: CreateAPIKey
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: CreateProxyKey
    intent: Create a proxy key
    question: How do I create a proxy key for a provider key?
  phrasing_ops: 10
  slug: helicone-api-key-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Comparison API from Helicone — 1 operation(s) for comparison.
  name: Helicone Comparison API
  phrasing_intents:
  - id: GetModelComparison
    intent: Compare two models side by side
    question: How do I compare two LLMs side by side?
  phrasing_ops: 1
  slug: helicone-comparison-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Credits API from Helicone — 6 operation(s) for credits.
  name: Helicone Credits API
  phrasing_intents:
  - id: GetCreditsBalance
    intent: Check my remaining credit balance
    question: How many Helicone credits do I have left?
  - id: ListTokenUsagePayments
    intent: List token usage payments
    question: Which token usage payments have been charged to my account?
  - id: GetTotalSpend
    intent: Get my total credit spend
    question: How much have I spent on credits overall?
  - id: GetSpendBreakdown
    intent: Break down credit spend by time range
    question: How is my credit spend distributed over time?
  - id: ListInvoices
    intent: List my credit invoices
    question: Which invoices have been issued for my credit usage?
  - id: GetDiscounts
    intent: Get my applied discounts
    question: What discounts are applied to my account?
  phrasing_ops: 6
  slug: helicone-credits-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Customer API from Helicone — 2 operation(s) for customer.
  name: Helicone Customer API
  phrasing_intents:
  - id: GetCustomerUsage
    intent: Query a customer's usage
    question: How much has a particular customer used?
  - id: GetCustomers
    intent: List customers
    question: Which customers exist?
  phrasing_ops: 2
  slug: helicone-customer-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Dashboard API from Helicone — 1 operation(s) for dashboard.
  name: Helicone Dashboard API
  phrasing_intents:
  - id: GetScoresOverTime
    intent: Get scores over time for a user
    question: Can I see a user's scores over time?
  phrasing_ops: 1
  slug: helicone-dashboard-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Dataset API from Helicone — 14 operation(s) for dataset.
  name: Helicone Dataset API
  phrasing_intents:
  - id: AddHeliconeDataset
    intent: Add a dataset from request IDs
    question: How do I create a dataset from a batch of request IDs?
  - id: MutateHeliconeDataset
    intent: Add and remove requests from a dataset
    question: How do I add new requests to an existing dataset?
  - id: QueryHeliconeDatasetRows
    intent: Query rows in a dataset
    question: How do I fetch a page of rows from a dataset?
  - id: CountHeliconeDatasetRows
    intent: Count rows in a dataset
    question: How many rows are in a dataset?
  - id: QueryHeliconeDataset
    intent: Query datasets by ID
    question: Can I query several datasets by their IDs at once?
  - id: UpdateHeliconeDatasetRequest
    intent: Update a request in a dataset
    question: How do I update the response on a request inside a dataset?
  - id: DeleteHeliconeDataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 7
  slug: helicone-dataset-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Evals API from Helicone — 4 operation(s) for evals.
  name: Helicone Evals API
  phrasing_intents:
  - id: QueryEvals
    intent: Query evaluation results
    question: How do I find eval results that match a filter?
  - id: GetEvalScores
    intent: Get evaluation scores
    question: What scores have been recorded for my evals?
  - id: AddEval
    intent: Record an evaluation score
    question: How do I record a score for a model's response?
  - id: QueryScoreDistributions
    intent: Query score distributions
    question: How are eval scores distributed over time?
  phrasing_ops: 4
  slug: helicone-evals-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Evaluator API from Helicone — 10 operation(s) for evaluator.
  name: Helicone Evaluator API
  phrasing_intents:
  - id: CreateEvaluator
    intent: Create a scoring evaluator
    question: How do I create a new evaluator to score prompts?
  - id: GetEvaluator
    intent: Get an evaluator
    question: What scoring type and template does a given evaluator use?
  - id: UpdateEvaluator
    intent: Update an evaluator
    question: Can I change the scoring type of an existing evaluator?
  - id: DeleteEvaluator
    intent: Delete an evaluator
    question: How do I delete an evaluator I no longer need?
  - id: QueryEvaluators
    intent: Look up evaluators
    question: How do I find the evaluator names and metadata?
  - id: GetOnlineEvaluators
    intent: List an evaluator's online evaluators
    question: Which online evaluators are attached to a given evaluator?
  - id: CreateOnlineEvaluator
    intent: Attach an online evaluator to an evaluator
    question: How do I attach an online evaluator to an existing evaluator?
  - id: DeleteOnlineEvaluator
    intent: Detach an online evaluator from an evaluator
    question: How do I detach an online evaluator from an evaluator?
  phrasing_ops: 12
  slug: helicone-evaluator-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The HeliconeSql API from Helicone — 7 operation(s) for heliconesql.
  name: Helicone HeliconeSql API
  phrasing_intents:
  - id: GetClickHouseSchema
    intent: Get the ClickHouse database schema
    question: What tables and columns does the ClickHouse database have?
  - id: ExecuteSql
    intent: Run a SQL query against ClickHouse
    question: How do I run a SQL query on my ClickHouse database?
  - id: DownloadCsv
    intent: Run a query and download results as CSV
    question: Can I export query results as a CSV file?
  - id: GetSavedQueries
    intent: List saved queries
    question: Which SQL queries have I saved?
  - id: GetSavedQuery
    intent: Get a saved query
    question: What SQL is in a particular saved query?
  - id: DeleteSavedQuery
    intent: Delete a saved query
    question: How do I delete a saved query?
  - id: UpdateSavedQuery
    intent: Update a saved query
    question: Can I rename or change the SQL of a saved query?
  - id: BulkDeleteSavedQueries
    intent: Delete several saved queries at once
    question: Can I delete multiple saved queries in one request?
  phrasing_ops: 9
  slug: helicone-heliconesql-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Integration API from Helicone — 6 operation(s) for integration.
  name: Helicone Integration API
  phrasing_intents:
  - id: CreateIntegration
    intent: Create an integration
    question: How do I add a new integration to my account?
  - id: GetIntegrations
    intent: List integrations
    question: Which integrations are configured in my account?
  - id: UpdateIntegration
    intent: Update an integration
    question: How do I change the settings of an existing integration?
  - id: GetIntegration
    intent: Get an integration
    question: How do I look up one integration by its ID?
  - id: GetIntegrationByType
    intent: Find an integration by type
    question: Which integration of a given type is configured in my account?
  - id: GetSlackSettings
    intent: Get Slack integration settings
    question: What are the current settings of my Slack integration?
  - id: GetSlackChannels
    intent: List Slack channels
    question: Which Slack channels can I send events to?
  - id: TestStripeMeterEvent
    intent: Test a Stripe meter event
    question: How do I test a metered billing event against a Stripe integration?
  phrasing_ops: 8
  slug: helicone-integration-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Metrics API from Helicone — 20 operation(s) for metrics.
  name: Helicone Metrics API
  phrasing_intents:
  - id: GetTotalRequests
    intent: Get total requests over time
    question: How many requests did my account make over a time period?
  - id: GetTotalCost
    intent: Get total cost over time
    question: What has my account spent in total over a time period?
  - id: GetAverageLatency
    intent: Get average latency over time
    question: What is the average latency of my requests over a time period?
  - id: GetAverageTimeToFirstToken
    intent: Get average time to first token over time
    question: How long does it take for the first token to come back on average?
  - id: GetAverageTokensPerRequest
    intent: Get average tokens per request over time
    question: How many tokens does each of my requests return on average?
  - id: GetTotalThreats
    intent: Get total threats over time
    question: How many threats has my account seen over a time period?
  - id: GetActiveUsers
    intent: Get active users over time
    question: How many active users does my account have over a time period?
  - id: GetRequestsOverTime
    intent: Get request count over time
    question: How has my request volume changed day by day?
  phrasing_ops: 20
  slug: helicone-metrics-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Model Registry API from Helicone — 1 operation(s) for model registry.
  name: Helicone Model Registry API
  phrasing_intents:
  - id: GetModelRegistry
    intent: List all models in the model registry
    question: Which AI models are available in the model registry?
  phrasing_ops: 1
  slug: helicone-model-registry-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Helicone — 2 operation(s) for models.
  name: Helicone Models API
  phrasing_intents:
  - id: GetModels
    intent: List all models
    question: Which models are available for my requests?
  - id: GetMultimodalModels
    intent: List multimodal models
    question: Which models support both text and images?
  phrasing_ops: 2
  slug: helicone-models-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The PI API from Helicone — 6 operation(s) for pi.
  name: Helicone PI API
  phrasing_intents:
  - id: CreateSession
    intent: Start a device-link session
    question: How do I start a session so a user can link their device?
  - id: GetApiKey
    intent: Redeem a session for a short-lived API key
    question: Can I get a short-lived write-only API key from a linked session?
  - id: AddSession
    intent: Link a device session to the organization
    question: How do I link a device session to my organization?
  - id: GetOrgName
    intent: Get the organization name
    question: What is the name of my organization?
  - id: GetTotalCosts
    intent: Get total costs for the organization
    question: What are my organization's total costs?
  - id: PiGetTotalRequests
    intent: Get total requests for the organization
    question: How many requests has my organization made?
  - id: GetCostsOverTime
    intent: Get costs over time for the organization
    question: How have our costs changed over time?
  phrasing_ops: 7
  slug: helicone-pi-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Playground API from Helicone — 2 operation(s) for playground.
  name: Helicone Playground API
  phrasing_intents:
  - id: Generate
    intent: Play with a model in the playground
    question: Can I try a model in the playground with my own messages and temperature?
  - id: RequestsThroughHelicone
    intent: Send requests through the playground
    question: Can I send a batch of requests through the playground?
  - id: GetRequestsThroughHelicone
    intent: List requests sent through the playground
    question: Which requests have gone through the playground?
  phrasing_ops: 3
  slug: helicone-playground-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Prompt API from Helicone — 17 operation(s) for prompt.
  name: Helicone Prompt API
  phrasing_intents:
  - id: HasPrompts
    intent: Check whether I have any prompts
    question: Do I have any prompts stored in Helicone?
  - id: GetPrompts
    intent: List prompts matching a filter
    question: Which of my prompts match a given filter?
  - id: GetPrompt
    intent: Get a prompt's template and metadata
    question: What template and metadata does a specific prompt have?
  - id: DeletePrompt
    intent: Delete a prompt
    question: How do I delete a prompt I no longer need?
  - id: CreatePrompt
    intent: Create a prompt with a user-defined ID
    question: How do I create a new prompt with a user-defined ID?
  - id: UpdatePromptUserDefinedId
    intent: Change a prompt's user-defined ID
    question: Can I change the user-defined ID of an existing prompt?
  - id: EditPromptVersionLabel
    intent: Rename a prompt version
    question: How do I rename a version of a prompt?
  - id: EditPromptVersionTemplate
    intent: Edit a prompt version's template
    question: Can I change the template of a prompt version?
  phrasing_ops: 17
  slug: helicone-prompt-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Prompt2025 API from Helicone — 20 operation(s) for prompt2025.
  name: Helicone Prompt2025 API
  phrasing_intents:
  - id: GetPrompt2025
    intent: Get a prompt version
    question: What does a specific prompt version contain?
  - id: RenamePrompt2025
    intent: Rename a prompt version
    question: How do I rename a prompt version?
  - id: UpdatePrompt2025Tags
    intent: Update a prompt version's tags
    question: Can I change the tags on a prompt version?
  - id: DeletePrompt2025
    intent: Delete a prompt version
    question: How do I delete a prompt version?
  - id: DeletePrompt2025Version
    intent: Delete a prompt version
    question: Can I delete one specific version of a prompt?
  - id: GetPrompt2025Inputs
    intent: Get a prompt version's inputs
    question: What inputs did a prompt version receive for a given request?
  - id: GetPrompt2025Tags
    intent: List prompt version tags
    question: Which tags are used on prompt versions?
  - id: GetPrompt2025Environments
    intent: List prompt environments
    question: Which environments are prompt versions deployed to?
  phrasing_ops: 20
  slug: helicone-prompt2025-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Prompt2025V2 API from Helicone — 3 operation(s) for prompt2025v2.
  name: Helicone Prompt2025V2 API
  phrasing_intents:
  - id: GetPrompt2025Version
    intent: Get the Prompt 2025 version
    question: Which Prompt 2025 version is my prompt using?
  - id: GetPrompt2025EnvironmentVersion
    intent: Get a prompt's Prompt 2025 version in an environment
    question: What Prompt 2025 version does a prompt use in a given environment?
  - id: GetPrompt2025ProductionVersion
    intent: Get a prompt's Prompt 2025 production version
    question: Which Prompt 2025 version is a prompt running in production?
  phrasing_ops: 3
  slug: helicone-prompt2025v2-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Property API from Helicone — 8 operation(s) for property.
  name: Helicone Property API
  phrasing_intents:
  - id: GetPropertiesOverTime
    intent: Get a property's values over time
    question: How has a property's value changed over a date range?
  - id: GetProperties
    intent: List all properties
    question: Which properties are defined in my account?
  - id: HideProperty
    intent: Hide a property
    question: How do I hide a property so it's no longer returned?
  - id: GetHiddenProperties
    intent: List hidden properties
    question: Which properties have I hidden?
  - id: RestoreProperty
    intent: Restore a hidden property
    question: How do I bring back a property I hid?
  - id: SearchProperties
    intent: Search a property's values
    question: How do I search the values of a property for a term?
  - id: GetTopCosts
    intent: Get a property's top costs
    question: What are the most expensive requests for a property?
  - id: GetTopRequests
    intent: Get a property's top requests
    question: Which requests use the most of a property?
  phrasing_ops: 8
  slug: helicone-property-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Providers API from Helicone — 1 operation(s) for providers.
  name: Helicone Providers API
  phrasing_intents:
  - id: GetProviders
    intent: List providers
    question: Which providers have I connected to Helicone?
  phrasing_ops: 1
  slug: helicone-providers-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Request API from Helicone — 10 operation(s) for request.
  name: Helicone Request API
  phrasing_intents:
  - id: GetRequestCount
    intent: Count requests matching a filter
    question: How many requests match a given filter?
  - id: GetRequests
    intent: Search requests
    question: How do I search requests by filter?
  - id: GetRequestsClickhouse
    intent: Query requests via ClickHouse
    question: Can I query requests through ClickHouse for faster results?
  - id: GetRequestById
    intent: Get a request by ID
    question: How do I fetch one request by its ID?
  - id: GetRequestInputs
    intent: Get a request's inputs
    question: How do I see the inputs a request was made with?
  - id: GetRequestsByIds
    intent: Get several requests by ID
    question: How do I fetch multiple requests at once by their IDs?
  - id: FeedbackRequest
    intent: Rate a request
    question: How do I give a rating to a request?
  - id: PutProperty
    intent: Set a custom property on a request
    question: How do I attach a custom property to a request?
  phrasing_ops: 10
  slug: helicone-request-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Security API from Helicone — 1 operation(s) for security.
  name: Helicone Security API
  phrasing_intents:
  - id: GetSecurity
    intent: Check text for security issues
    question: Can I scan a piece of text for security issues?
  phrasing_ops: 1
  slug: helicone-security-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Session API from Helicone — 6 operation(s) for session.
  name: Helicone Session API
  phrasing_intents:
  - id: GetSessions
    intent: Search API sessions
    question: Can I find the sessions of a particular user over a time range?
  - id: GetSessionsCount
    intent: Count API sessions
    question: How many sessions match a given search?
  - id: GetNames
    intent: Suggest session names
    question: Can I get session name suggestions that contain a string?
  - id: GetMetrics
    intent: Get session metrics
    question: How do I get metrics for sessions whose name contains a string?
  - id: UpdateSessionFeedback
    intent: Rate a session
    question: How do I rate a session with a star rating?
  - id: GetSessionTag
    intent: Get a session's tag
    question: What tag is set on a session?
  - id: UpdateSessionTag
    intent: Set a session's tag
    question: How do I set a tag on a session?
  phrasing_ops: 7
  slug: helicone-session-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from Helicone — 2 operation(s) for status.
  name: Helicone Status API
  phrasing_intents:
  - id: GetAllProviderStatus
    intent: Get the status of all connected providers
    question: Is every connected provider up and responding?
  - id: GetProviderStatus
    intent: Get one provider's status
    question: Is a specific provider up right now?
  phrasing_ops: 2
  slug: helicone-status-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Stripe API from Helicone — 22 operation(s) for stripe.
  name: Helicone Stripe API
  phrasing_intents:
  - id: GetFreeUsage
    intent: Get my free usage
    question: How much of my free usage have I used?
  - id: CreateCloudGatewayCheckoutSession
    intent: Buy cloud gateway access
    question: How do I buy access to the cloud gateway?
  - id: ManageSubscription
    intent: Manage my subscription
    question: How do I change my subscription plan?
  - id: UndoCancelSubscription
    intent: Undo a canceled subscription
    question: Can I undo a subscription cancellation?
  - id: PreviewInvoice
    intent: Preview the next invoice
    question: What will my next invoice look like?
  - id: CancelSubscription
    intent: Cancel my subscription
    question: How do I cancel my subscription?
  - id: SearchPaymentIntents
    intent: Search payment intents
    question: Can I search my payment intents by kind?
  - id: GetSubscription
    intent: Get my subscription
    question: What subscription plan am I on?
  phrasing_ops: 15
  slug: helicone-stripe-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Test API from Helicone — 1 operation(s) for test.
  name: Helicone Test API
  phrasing_intents:
  - id: SendTestRequest
    intent: Send a test request to the gateway
    question: Can I send a test request to the Helicone gateway to check it's working?
  phrasing_ops: 1
  slug: helicone-test-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Trace API from Helicone — 5 operation(s) for trace.
  name: Helicone Trace API
  phrasing_intents:
  - id: LogCustomTraceLegacy
    intent: Log a custom trace (legacy)
    question: How do I log a custom trace with the older v1/trace/custom/v1 endpoint?
  - id: LogCustomTrace
    intent: Log a custom trace
    question: How do I send a custom trace to Helicone?
  - id: LogCustomTraceTyped
    intent: Log a custom trace with typed request and response
    question: How do I log a custom trace with the request and response typed as specific types?
  - id: LogTrace
    intent: Log a trace with resource spans
    question: How do I log a trace using resource spans?
  - id: LogPythonTrace
    intent: Log a Python trace
    question: How do I log a trace from a Python application?
  phrasing_ops: 5
  slug: helicone-trace-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The User API from Helicone — 3 operation(s) for user.
  name: Helicone User API
  phrasing_intents:
  - id: GetUserMetricsOverview
    intent: Get a user's metrics overview
    question: How do I get an overview of my usage metrics?
  - id: GetUserMetrics
    intent: Get a user's usage metrics
    question: How do I pull my usage metrics for a time range?
  - id: GetUsers
    intent: Look up users by ID or time range
    question: Can I fetch several Helicone users by their IDs in one call?
  phrasing_ops: 3
  slug: helicone-user-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Vault API from Helicone — 4 operation(s) for vault.
  name: Helicone Vault API
  phrasing_intents:
  - id: AddKey
    intent: Add a provider key to the vault
    question: How do I store a provider API key in the vault?
  - id: GetKeys
    intent: List keys in the vault
    question: Which keys are stored in the vault?
  - id: GetKeyById
    intent: Get a stored key by id
    question: How do I look up a key in the vault by its id?
  - id: UpdateKey
    intent: Update a stored key
    question: Can I deactivate a key stored in the vault?
  phrasing_ops: 4
  slug: helicone-vault-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Webhooks API from Helicone — 3 operation(s) for webhooks.
  name: Helicone Webhooks API
  phrasing_intents:
  - id: NewWebhook
    intent: Create a webhook
    question: How do I send webhook events to a URL?
  - id: GetWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: TestWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook to check it works?
  phrasing_ops: 4
  slug: helicone-webhooks-api
- baseURL: https://ai-gateway.helicone.ai
  baseurl_source: declared
  description: The Wrapped API from Helicone — 2 operation(s) for wrapped.
  name: Helicone Wrapped API
  phrasing_intents:
  - id: GetWrapped2025Stats
    intent: Get the Wrapped 2025 stats
    question: What were my Wrapped 2025 stats for the year?
  - id: CheckHasWrapped2025Data
    intent: Check whether Wrapped 2025 data exists
    question: Do I have Wrapped 2025 data yet?
  phrasing_ops: 2
  slug: helicone-wrapped-api
artifact_total: 778
collections:
- collection_type: postman
  name: helicone-api Agent API
  slug: postman-helicone-agent-api
- collection_type: postman
  name: helicone-api Agent API Key API
  slug: postman-helicone-api-key-api
- collection_type: postman
  name: helicone-api Agent Comparison API
  slug: postman-helicone-comparison-api
- collection_type: postman
  name: helicone-api Agent Credits API
  slug: postman-helicone-credits-api
- collection_type: postman
  name: helicone-api Agent Customer API
  slug: postman-helicone-customer-api
- collection_type: postman
  name: helicone-api Agent Dashboard API
  slug: postman-helicone-dashboard-api
- collection_type: postman
  name: helicone-api Agent Dataset API
  slug: postman-helicone-dataset-api
- collection_type: postman
  name: helicone-api Agent Evals API
  slug: postman-helicone-evals-api
- collection_type: postman
  name: helicone-api Agent Evaluator API
  slug: postman-helicone-evaluator-api
- collection_type: postman
  name: helicone-api Agent Experiment API
  slug: postman-helicone-experiment-api
- collection_type: postman
  name: helicone-api Agent HeliconeSql API
  slug: postman-helicone-heliconesql-api
- collection_type: postman
  name: helicone-api Agent Integration API
  slug: postman-helicone-integration-api
- collection_type: postman
  name: helicone-api Agent Metrics API
  slug: postman-helicone-metrics-api
- collection_type: postman
  name: helicone-api Agent Model Registry API
  slug: postman-helicone-model-registry-api
- collection_type: postman
  name: helicone-api Agent Models API
  slug: postman-helicone-models-api
- collection_type: postman
  name: helicone-api Agent PI API
  slug: postman-helicone-pi-api
- collection_type: postman
  name: helicone-api Agent Playground API
  slug: postman-helicone-playground-api
- collection_type: postman
  name: helicone-api Agent Prompt API
  slug: postman-helicone-prompt-api
- collection_type: postman
  name: helicone-api Agent Prompt2025 API
  slug: postman-helicone-prompt2025-api
- collection_type: postman
  name: helicone-api Agent Prompt2025V2 API
  slug: postman-helicone-prompt2025v2-api
- collection_type: postman
  name: helicone-api Agent Property API
  slug: postman-helicone-property-api
- collection_type: postman
  name: helicone-api Agent Providers API
  slug: postman-helicone-providers-api
- collection_type: postman
  name: helicone-api Agent Request API
  slug: postman-helicone-request-api
- collection_type: postman
  name: helicone-api Agent Security API
  slug: postman-helicone-security-api
- collection_type: postman
  name: helicone-api Agent Session API
  slug: postman-helicone-session-api
- collection_type: postman
  name: helicone-api Agent Status API
  slug: postman-helicone-status-api
- collection_type: postman
  name: helicone-api Agent Stripe API
  slug: postman-helicone-stripe-api
- collection_type: postman
  name: helicone-api Agent Test API
  slug: postman-helicone-test-api
- collection_type: postman
  name: helicone-api Agent Trace API
  slug: postman-helicone-trace-api
- collection_type: postman
  name: helicone-api Agent User API
  slug: postman-helicone-user-api
- collection_type: postman
  name: helicone-api Agent Vault API
  slug: postman-helicone-vault-api
- collection_type: postman
  name: helicone-api Agent Webhooks API
  slug: postman-helicone-webhooks-api
- collection_type: postman
  name: helicone-api Agent Wrapped API
  slug: postman-helicone-wrapped-api
- collection_type: open
  name: helicone-api Agent API
  slug: open-helicone-agent-api
- collection_type: open
  name: helicone-api Agent API Key API
  slug: open-helicone-api-key-api
- collection_type: open
  name: helicone-api Agent Comparison API
  slug: open-helicone-comparison-api
- collection_type: open
  name: helicone-api Agent Credits API
  slug: open-helicone-credits-api
- collection_type: open
  name: helicone-api Agent Customer API
  slug: open-helicone-customer-api
- collection_type: open
  name: helicone-api Agent Dashboard API
  slug: open-helicone-dashboard-api
- collection_type: open
  name: helicone-api Agent Dataset API
  slug: open-helicone-dataset-api
- collection_type: open
  name: helicone-api Agent Evals API
  slug: open-helicone-evals-api
- collection_type: open
  name: helicone-api Agent Evaluator API
  slug: open-helicone-evaluator-api
- collection_type: open
  name: helicone-api Agent Experiment API
  slug: open-helicone-experiment-api
- collection_type: open
  name: helicone-api Agent HeliconeSql API
  slug: open-helicone-heliconesql-api
- collection_type: open
  name: helicone-api Agent Integration API
  slug: open-helicone-integration-api
- collection_type: open
  name: helicone-api Agent Metrics API
  slug: open-helicone-metrics-api
- collection_type: open
  name: helicone-api Agent Model Registry API
  slug: open-helicone-model-registry-api
- collection_type: open
  name: helicone-api Agent Models API
  slug: open-helicone-models-api
- collection_type: open
  name: helicone-api Agent PI API
  slug: open-helicone-pi-api
- collection_type: open
  name: helicone-api Agent Playground API
  slug: open-helicone-playground-api
- collection_type: open
  name: helicone-api Agent Prompt API
  slug: open-helicone-prompt-api
- collection_type: open
  name: helicone-api Agent Prompt2025 API
  slug: open-helicone-prompt2025-api
- collection_type: open
  name: helicone-api Agent Prompt2025V2 API
  slug: open-helicone-prompt2025v2-api
- collection_type: open
  name: helicone-api Agent Property API
  slug: open-helicone-property-api
- collection_type: open
  name: helicone-api Agent Providers API
  slug: open-helicone-providers-api
- collection_type: open
  name: helicone-api Agent Request API
  slug: open-helicone-request-api
- collection_type: open
  name: helicone-api Agent Security API
  slug: open-helicone-security-api
- collection_type: open
  name: helicone-api Agent Session API
  slug: open-helicone-session-api
- collection_type: open
  name: helicone-api Agent Status API
  slug: open-helicone-status-api
- collection_type: open
  name: helicone-api Agent Stripe API
  slug: open-helicone-stripe-api
- collection_type: open
  name: helicone-api Agent Test API
  slug: open-helicone-test-api
- collection_type: open
  name: helicone-api Agent Trace API
  slug: open-helicone-trace-api
- collection_type: open
  name: helicone-api Agent User API
  slug: open-helicone-user-api
- collection_type: open
  name: helicone-api Agent Vault API
  slug: open-helicone-vault-api
- collection_type: open
  name: helicone-api Agent Webhooks API
  slug: open-helicone-webhooks-api
- collection_type: open
  name: helicone-api Agent Wrapped API
  slug: open-helicone-wrapped-api
- collection_type: open
  name: helicone-api
  slug: open-helicone
common:
- group: design
  href: https://artifacts.apis.io/helicone/rules/helicone-rules.yml
  title: ''
  type: Spectral
  url: rules/helicone-rules.yml
- group: design
  href: https://artifacts.apis.io/helicone/rules/helicone-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/helicone-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/helicone/json-ld/helicone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helicone-context.jsonld
- group: design
  href: https://artifacts.apis.io/helicone/vocabulary/helicone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helicone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/helicone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/helicone/data-model/helicone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helicone-data-model.yml
- group: design
  href: https://artifacts.apis.io/helicone/conformance/helicone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helicone-conformance.yml
- group: other
  href: https://artifacts.apis.io/helicone/overlays/helicone-models-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/helicone-models-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/helicone/llms/helicone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helicone-llms.txt
- group: other
  href: https://artifacts.apis.io/helicone/a2a/helicone-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/helicone-a2a.yml
- group: agent
  href: https://artifacts.apis.io/helicone/mcp/helicone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helicone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/helicone/well-known/helicone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helicone-well-known.yml
- group: other
  href: https://artifacts.apis.io/helicone/hosts/helicone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helicone-hosts.yml
- group: build
  href: https://artifacts.apis.io/helicone/integrations/helicone-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helicone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helicone/vendors/helicone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helicone-vendors.yml
- group: build
  href: https://artifacts.apis.io/helicone/packages/helicone-packages.yml
  title: ''
  type: SDKs
  url: packages/helicone-packages.yml
- group: build
  href: https://artifacts.apis.io/helicone/packages/helicone-packages.yml
  title: ''
  type: Packages
  url: packages/helicone-packages.yml
- group: commercial
  href: https://artifacts.apis.io/helicone/finops/helicone-finops.yml
  title: ''
  type: FinOps
  url: finops/helicone-finops.yml
- group: operate
  href: https://artifacts.apis.io/helicone/rate-limits/helicone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helicone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helicone/plans/helicone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helicone-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.helicone.ai/
- group: other
  href: https://artifacts.apis.io/helicone/capabilities/helicone-capability-edges.yml
  title: Helicone Business Capability Map
  type: CapabilityMap
  url: capabilities/helicone-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/helicone/overview
- group: agent
  href: https://artifacts.apis.io/helicone/agentic-access/helicone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helicone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/helicone/security/helicone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helicone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/helicone/authentication/helicone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helicone-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.helicone.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.helicone.ai/getting-started/quick-start
- group: start
  title: ''
  type: Signup
  url: https://us.helicone.ai/signup
- group: start
  title: ''
  type: Login
  url: https://us.helicone.ai/signin
- group: start
  title: ''
  type: Portal
  url: https://us.helicone.ai/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://www.helicone.ai/pricing
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Helicone/helicone
- group: company
  title: ''
  type: Blog
  url: https://www.helicone.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.helicone.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.helicone.ai/
- group: operate
  title: ''
  type: Contact
  url: https://www.helicone.ai/contact
- group: operate
  title: ''
  type: Community
  url: https://community.helicone.ai/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/2TkeWdXNPQ
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/helicone_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helicone/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helicone.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helicone.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://docs.helicone.ai/references/data-autonomy
- group: other
  title: ''
  type: SelfHosted
  url: https://docs.helicone.ai/getting-started/self-host/overview
- group: other
  title: ''
  type: OpenSource
  url: https://docs.helicone.ai/references/open-source
- group: build
  title: ''
  type: Integrations
  url: https://docs.helicone.ai/integrations/tools/curl
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.helicone.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/helicone/terms/helicone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helicone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helicone/privacy/helicone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helicone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helicone/eligibility/helicone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helicone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/helicone/ai-preferences/helicone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/helicone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/helicone/data-license/helicone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helicone-data-license.yml
created: '2026-01-02'
description: Helicone provides a comprehensive AI gateway and observability platform that enables developers to monitor, debug, route, and experiment with large language model (LLM) applications. By offering real‑time request tracing, latency metrics, cost analysis, and customizable prompts, Helicone helps teams ensure reliability, performance, and compliance of their AI services. The platform supports both SaaS and self‑hosted deployments, integrates with major LLM providers, and includes features such as prompt versioning, user‑level metrics, and automated alerting, making it a central hub for managing production AI workloads.
examples:
- key_count: 6
  name: Helicone Getcostsovertime Example
  slug: helicone-getcostsovertime-example
- key_count: 6
  name: Helicone Getmodelregistry Example
  slug: helicone-getmodelregistry-example
- key_count: 6
  name: Helicone Getrequests Example
  slug: helicone-getrequests-example
- key_count: 6
  name: Helicone Getrequestsclickhouse Example
  slug: helicone-getrequestsclickhouse-example
- key_count: 6
  name: Helicone Getscoresovertime Example
  slug: helicone-getscoresovertime-example
finops:
- has_sources: true
  method: derived
  name: Helicone Finops
  primary_unit: subscription
  service_category: ''
  slug: helicone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helicone.png
json_schemas:
- name: AddVaultKeyParams
  property_count: 3
  slug: helicone-add-vault-key-params
- name: AddVaultKeyParams
  property_count: 3
  slug: helicone-addvaultkeyparams
- name: AuthorName
  property_count: 0
  slug: helicone-authorname
- name: AutoTopoffSettings
  property_count: 6
  slug: helicone-auto-topoff-settings
- name: AutoTopoffSettings
  property_count: 6
  slug: helicone-autotopoffsettings
- name: AverageRow
  property_count: 1
  slug: helicone-averagerow
- name: BaseLastMileConfigForm
  property_count: 3
  slug: helicone-baselastmileconfigform
- name: BodyMappingType
  property_count: 0
  slug: helicone-bodymappingtype
- name: BulkDeleteSavedQueriesRequest
  property_count: 1
  slug: helicone-bulk-delete-saved-queries-request
- name: BulkDeleteSavedQueriesRequest
  property_count: 1
  slug: helicone-bulkdeletesavedqueriesrequest
- name: ChatCompletion
  property_count: 8
  slug: helicone-chatcompletion
- name: ChatCompletionAudio
  property_count: 4
  slug: helicone-chatcompletionaudio
- name: ChatCompletion.Choice
  property_count: 4
  slug: helicone-chatcompletionchoice
- name: ChatCompletion.Choice.Logprobs
  property_count: 2
  slug: helicone-chatcompletionchoicelogprobs
- name: ChatCompletionMessage
  property_count: 7
  slug: helicone-chatcompletionmessage
- name: ChatCompletionMessage.Annotation
  property_count: 2
  slug: helicone-chatcompletionmessageannotation
- name: ChatCompletionMessage.Annotation.URLCitation
  property_count: 4
  slug: helicone-chatcompletionmessageannotationurlcitation
- name: ChatCompletionMessageCustomToolCall
  property_count: 3
  slug: helicone-chatcompletionmessagecustomtoolcall
- name: ChatCompletionMessageCustomToolCall.Custom
  property_count: 2
  slug: helicone-chatcompletionmessagecustomtoolcallcustom
- name: ChatCompletionMessage.FunctionCall
  property_count: 2
  slug: helicone-chatcompletionmessagefunctioncall
- name: ChatCompletionMessageFunctionToolCall
  property_count: 3
  slug: helicone-chatcompletionmessagefunctiontoolcall
- name: ChatCompletionMessageFunctionToolCall.Function
  property_count: 2
  slug: helicone-chatcompletionmessagefunctiontoolcallfunction
- name: ChatCompletionMessageToolCall
  property_count: 0
  slug: helicone-chatcompletionmessagetoolcall
- name: ChatCompletionTokenLogprob
  property_count: 4
  slug: helicone-chatcompletiontokenlogprob
- name: ChatCompletionTokenLogprob.TopLogprob
  property_count: 3
  slug: helicone-chatcompletiontokenlogprobtoplogprob
- name: ClickHouseTableColumn
  property_count: 7
  slug: helicone-clickhousetablecolumn
- name: ClickHouseTableSchema
  property_count: 2
  slug: helicone-clickhousetableschema
- name: CompletionUsage
  property_count: 5
  slug: helicone-completionusage
- name: CompletionUsage.CompletionTokensDetails
  property_count: 4
  slug: helicone-completionusagecompletiontokensdetails
- name: CompletionUsage.PromptTokensDetails
  property_count: 2
  slug: helicone-completionusageprompttokensdetails
- name: ConversationMessage
  property_count: 2
  slug: helicone-conversationmessage
- name: CostOverTime
  property_count: 2
  slug: helicone-costovertime
- name: CountryMetricsBody
  property_count: 4
  slug: helicone-country-metrics-body
- name: CountryData
  property_count: 2
  slug: helicone-countrydata
- name: CountryMetricsBody
  property_count: 4
  slug: helicone-countrymetricsbody
- name: CreateEvaluatorParams
  property_count: 5
  slug: helicone-create-evaluator-params
- name: CreateProviderKeyRequest
  property_count: 6
  slug: helicone-create-provider-key-request
- name: CreateSavedQueryRequest
  property_count: 2
  slug: helicone-create-saved-query-request
- name: CreateCloudGatewayCheckoutSessionRequest
  property_count: 2
  slug: helicone-createcloudgatewaycheckoutsessionrequest
- name: CreateEvaluatorParams
  property_count: 5
  slug: helicone-createevaluatorparams
- name: CreateExperimentTableParams
  property_count: 7
  slug: helicone-createexperimenttableparams
- name: CreateNewPromptVersionForExperimentParams
  property_count: 6
  slug: helicone-createnewpromptversionforexperimentparams
- name: CreateOnlineEvaluatorParams
  property_count: 1
  slug: helicone-createonlineevaluatorparams
- name: CreatePromptResponse
  property_count: 2
  slug: helicone-createpromptresponse
- name: CreateProviderKeyRequest
  property_count: 6
  slug: helicone-createproviderkeyrequest
- name: CreateSavedQueryRequest
  property_count: 2
  slug: helicone-createsavedqueryrequest
- name: CreateSetupSessionRequest
  property_count: 1
  slug: helicone-createsetupsessionrequest
- name: CreditBalanceResponse
  property_count: 2
  slug: helicone-creditbalanceresponse
- name: Customer
  property_count: 2
  slug: helicone-customer
- name: CustomerUsage
  property_count: 6
  slug: helicone-customer-usage
- name: CustomerUsage
  property_count: 6
  slug: helicone-customerusage
- name: DailyUsageDataPoint
  property_count: 3
  slug: helicone-dailyusagedatapoint
- name: DataOverTimeRequest
  property_count: 4
  slug: helicone-data-over-time-request
- name: DataEntry
  property_count: 0
  slug: helicone-dataentry
- name: DataOverTimeRequest
  property_count: 4
  slug: helicone-dataovertimerequest
- name: DatasetFilterBranch
  property_count: 3
  slug: helicone-datasetfilterbranch
- name: DatasetFilterNode
  property_count: 0
  slug: helicone-datasetfilternode
- name: DatasetMetadata
  property_count: 2
  slug: helicone-datasetmetadata
- name: DatasetResult
  property_count: 4
  slug: helicone-datasetresult
- name: DecryptedProviderKey
  property_count: 7
  slug: helicone-decryptedproviderkey
- name: Endpoint
  property_count: 13
  slug: helicone-endpoint
- name: EndpointConfig
  property_count: 19
  slug: helicone-endpointconfig
- name: ErrorOverTime
  property_count: 2
  slug: helicone-errorovertime
- name: EvalQueryParams
  property_count: 5
  slug: helicone-eval-query-params
- name: Eval
  property_count: 7
  slug: helicone-eval
- name: EvalFilterBranch
  property_count: 3
  slug: helicone-evalfilterbranch
- name: EvalFilterNode
  property_count: 0
  slug: helicone-evalfilternode
- name: EvalQueryParams
  property_count: 5
  slug: helicone-evalqueryparams
- name: EvaluatorConfig
  property_count: 3
  slug: helicone-evaluator-config
- name: EvaluatorConfig
  property_count: 3
  slug: helicone-evaluatorconfig
- name: EvaluatorExperiment
  property_count: 3
  slug: helicone-evaluatorexperiment
- name: EvaluatorResult
  property_count: 9
  slug: helicone-evaluatorresult
- name: EvaluatorScore
  property_count: 1
  slug: helicone-evaluatorscore
- name: EvaluatorScoreResult
  property_count: 0
  slug: helicone-evaluatorscoreresult
- name: EvaluatorStats
  property_count: 5
  slug: helicone-evaluatorstats
- name: ExecuteSqlRequest
  property_count: 1
  slug: helicone-executesqlrequest
- name: ExecuteSqlResponse
  property_count: 4
  slug: helicone-executesqlresponse
- name: Experiment
  property_count: 8
  slug: helicone-experiment
- name: ExperimentDatasetRow
  property_count: 5
  slug: helicone-experimentdatasetrow
- name: ExperimentFilterBranch
  property_count: 3
  slug: helicone-experimentfilterbranch
- name: ExperimentFilterNode
  property_count: 0
  slug: helicone-experimentfilternode
- name: ExperimentScores
  property_count: 2
  slug: helicone-experimentscores
- name: ExperimentTable
  property_count: 5
  slug: helicone-experimenttable
- name: ExperimentTableColumn
  property_count: 6
  slug: helicone-experimenttablecolumn
- name: ExperimentTableSimplified
  property_count: 6
  slug: helicone-experimenttablesimplified
- name: ExperimentV2
  property_count: 6
  slug: helicone-experimentv2
- name: ExperimentV2Output
  property_count: 6
  slug: helicone-experimentv2output
- name: ExperimentV2PromptVersion
  property_count: 11
  slug: helicone-experimentv2promptversion
- name: ExperimentV2Row
  property_count: 5
  slug: helicone-experimentv2row
- name: ExtendedExperimentData
  property_count: 7
  slug: helicone-extendedexperimentdata
- name: FilterBranch
  property_count: 3
  slug: helicone-filterbranch
- name: FilterLeaf
  property_count: 0
  slug: helicone-filterleaf
- name: FilterLeafSubset_experiment_
  property_count: 0
  slug: helicone-filterleafsubset-experiment
- name: FilterLeafSubset_feedback-or-request-or-response-or-properties-or-values-or-request_response_rmt-or-sessions_request_response_rmt_
  property_count: 0
  slug: helicone-filterleafsubset-feedback-or-request-or-response-or-properti
- name: FilterLeafSubset_prompt_v2_
  property_count: 0
  slug: helicone-filterleafsubset-prompt-v2
- name: FilterLeafSubset_prompts_versions_
  property_count: 0
  slug: helicone-filterleafsubset-prompts-versions
- name: FilterLeafSubset_request-or-prompts_versions_
  property_count: 0
  slug: helicone-filterleafsubset-request-or-prompts-versions
- name: FilterLeafSubset_request_response_rmt-or-sessions_request_response_rmt_
  property_count: 0
  slug: helicone-filterleafsubset-request-response-rmt-or-sessions-request-re
- name: FilterLeafSubset_request_response_rmt_
  property_count: 0
  slug: helicone-filterleafsubset-request-response-rmt
- name: FilterLeafSubset_users_view-or-request_response_rmt_
  property_count: 0
  slug: helicone-filterleafsubset-users-view-or-request-response-rmt
- name: FilterNode
  property_count: 0
  slug: helicone-filternode
- name: FunctionCall
  property_count: 3
  slug: helicone-functioncall
- name: HeliconeDataset
  property_count: 7
  slug: helicone-heliconedataset
- name: HeliconeDatasetMetadata
  property_count: 2
  slug: helicone-heliconedatasetmetadata
- name: HeliconeDatasetRow
  property_count: 5
  slug: helicone-heliconedatasetrow
- name: HeliconeEventData
  property_count: 3
  slug: helicone-heliconeeventdata
- name: HeliconeEventTool
  property_count: 3
  slug: helicone-heliconeeventtool
- name: HeliconeEventVectorDB
  property_count: 7
  slug: helicone-heliconeeventvectordb
- name: HeliconeRequest
  property_count: 48
  slug: helicone-heliconerequest
- name: HeliconeRequestAsset
  property_count: 1
  slug: helicone-heliconerequestasset
- name: HistogramRow
  property_count: 3
  slug: helicone-histogramrow
- name: HqlSavedQuery
  property_count: 6
  slug: helicone-hqlsavedquery
- name: InAppThread
  property_count: 9
  slug: helicone-inappthread
- name: IncludeExperimentKeys
  property_count: 4
  slug: helicone-includeexperimentkeys
- name: InputModality
  property_count: 0
  slug: helicone-inputmodality
- name: IntegrationCreateParams
  property_count: 3
  slug: helicone-integration-create-params
- name: Integration
  property_count: 4
  slug: helicone-integration
- name: IntegrationUpdateParams
  property_count: 3
  slug: helicone-integration-update-params
- name: IntegrationCreateParams
  property_count: 3
  slug: helicone-integrationcreateparams
- name: IntegrationUpdateParams
  property_count: 3
  slug: helicone-integrationupdateparams
- name: Json
  property_count: 0
  slug: helicone-json
- name: LastMileConfigForm
  property_count: 3
  slug: helicone-last-mile-config-form
- name: LastMileConfigForm
  property_count: 0
  slug: helicone-lastmileconfigform
- name: LatencyOverTime
  property_count: 2
  slug: helicone-latencyovertime
- name: LLMRequestBody
  property_count: 27
  slug: helicone-llmrequestbody
- name: LLMResponseBody
  property_count: 8
  slug: helicone-llmresponsebody
- name: LlmSchema
  property_count: 2
  slug: helicone-llmschema
- name: LlmType
  property_count: 0
  slug: helicone-llmtype
- name: LLMUsage
  property_count: 8
  slug: helicone-llmusage
- name: MaskedProviderKey
  property_count: 7
  slug: helicone-masked-provider-key
- name: Message
  property_count: 25
  slug: helicone-message
- name: MetricsFilterBody
  property_count: 2
  slug: helicone-metrics-filter-body
- name: MetricsOverTimeBody
  property_count: 4
  slug: helicone-metrics-over-time-body
- name: MetricsData
  property_count: 12
  slug: helicone-metricsdata
- name: MetricsFilterBody
  property_count: 2
  slug: helicone-metricsfilterbody
- name: MetricsOverTimeBody
  property_count: 4
  slug: helicone-metricsovertimebody
- name: MetricStats
  property_count: 7
  slug: helicone-metricstats
- name: ModalityPricing
  property_count: 3
  slug: helicone-modalitypricing
- name: ModelMetricsBody
  property_count: 4
  slug: helicone-model-metrics-body
- name: Model
  property_count: 10
  slug: helicone-model
- name: ModelCapability
  property_count: 0
  slug: helicone-modelcapability
- name: ModelEndpoint
  property_count: 6
  slug: helicone-modelendpoint
- name: ModelMetric
  property_count: 6
  slug: helicone-modelmetric
- name: ModelMetricsBody
  property_count: 4
  slug: helicone-modelmetricsbody
- name: ModelPricing
  property_count: 12
  slug: helicone-modelpricing
- name: ModelProviderConfig
  property_count: 19
  slug: helicone-modelproviderconfig
- name: ModelProviderName
  property_count: 0
  slug: helicone-modelprovidername
- name: ModelRegistryItem
  property_count: 12
  slug: helicone-modelregistryitem
- name: ModelRegistryResponse
  property_count: 3
  slug: helicone-modelregistryresponse
- name: ModelsToCompare
  property_count: 3
  slug: helicone-models-to-compare
- name: ModelSpend
  property_count: 11
  slug: helicone-modelspend
- name: ModelsToCompare
  property_count: 3
  slug: helicone-modelstocompare
- name: MostExpensiveRequest
  property_count: 8
  slug: helicone-mostexpensiverequest
- name: MutateParams
  property_count: 2
  slug: helicone-mutate-params
- name: MutateParams
  property_count: 2
  slug: helicone-mutateparams
- name: NewHeliconeDatasetParams
  property_count: 3
  slug: helicone-new-helicone-dataset-params
- name: NewDatasetParams
  property_count: 4
  slug: helicone-newdatasetparams
- name: NewExperimentParams
  property_count: 5
  slug: helicone-newexperimentparams
- name: NewHeliconeDatasetParams
  property_count: 3
  slug: helicone-newheliconedatasetparams
- name: OAIModel
  property_count: 4
  slug: helicone-oaimodel
- name: OAIModelsResponse
  property_count: 2
  slug: helicone-oaimodels-response
- name: OAIModelsResponse
  property_count: 2
  slug: helicone-oaimodelsresponse
- name: OnlineEvaluatorByEvaluatorId
  property_count: 2
  slug: helicone-onlineevaluatorbyevaluatorid
- name: OpenAIChatRequest
  property_count: 31
  slug: helicone-open-aichat-request
- name: OpenAIChatRequest
  property_count: 31
  slug: helicone-openaichatrequest
- name: OrgDiscount
  property_count: 3
  slug: helicone-orgdiscount
- name: OTELTrace
  property_count: 1
  slug: helicone-oteltrace
- name: OutputModality
  property_count: 0
  slug: helicone-outputmodality
- name: PaginatedPurchasedCredits
  property_count: 4
  slug: helicone-paginatedpurchasedcredits
- name: Partial_BooleanOperators_
  property_count: 1
  slug: helicone-partial-booleanoperators
- name: Partial_CacheMetricsTableToOperators_
  property_count: 17
  slug: helicone-partial-cachemetricstabletooperators
- name: Partial_ExperimentHypothesisRunToOperator_
  property_count: 1
  slug: helicone-partial-experimenthypothesisruntooperator
- name: Partial_ExperimentToOperators_
  property_count: 2
  slug: helicone-partial-experimenttooperators
- name: Partial_FeedbackTableToOperators_
  property_count: 4
  slug: helicone-partial-feedbacktabletooperators
- name: Partial_JobToOperators_
  property_count: 9
  slug: helicone-partial-jobtooperators
- name: Partial_NodesToOperators_
  property_count: 10
  slug: helicone-partial-nodestooperators
- name: Partial_NumberOperators_
  property_count: 6
  slug: helicone-partial-numberoperators
- name: Partial_OrganizationPropertiesToOperators_
  property_count: 2
  slug: helicone-partial-organizationpropertiestooperators
- name: Partial_PromptToOperators_
  property_count: 2
  slug: helicone-partial-prompttooperators
- name: Partial_PromptVersionsToOperators_
  property_count: 4
  slug: helicone-partial-promptversionstooperators
- name: Partial_PropertiesTableToOperators_
  property_count: 3
  slug: helicone-partial-propertiestabletooperators
- name: Partial_PropertiesV3ToOperators_
  property_count: 3
  slug: helicone-partial-propertiesv3tooperators
- name: Partial_PropertyWithResponseV1ToOperators_
  property_count: 5
  slug: helicone-partial-propertywithresponsev1tooperators
- name: Partial_RateLimitTableToOperators_
  property_count: 2
  slug: helicone-partial-ratelimittabletooperators
- name: Partial_RequestResponseLogToOperators_
  property_count: 11
  slug: helicone-partial-requestresponselogtooperators
- name: Partial_RequestResponseRMTToOperators_
  property_count: 37
  slug: helicone-partial-requestresponsermttooperators
- name: Partial_RequestTableToOperators_
  property_count: 12
  slug: helicone-partial-requesttabletooperators
- name: Partial_ResponseTableToOperators_
  property_count: 5
  slug: helicone-partial-responsetabletooperators
- name: Partial_ScoreValueToOperator_
  property_count: 1
  slug: helicone-partial-scorevaluetooperator
- name: Partial_SessionsRequestResponseRMTToOperators_
  property_count: 10
  slug: helicone-partial-sessionsrequestresponsermttooperators
- name: Partial_TablesAndViews_
  property_count: 24
  slug: helicone-partial-tablesandviews
- name: Partial_TextOperators_
  property_count: 6
  slug: helicone-partial-textoperators
- name: Partial_TimestampOperators_
  property_count: 5
  slug: helicone-partial-timestampoperators
- name: Partial_TimestampOperatorsTyped_
  property_count: 5
  slug: helicone-partial-timestampoperatorstyped
- name: Partial_UserApiKeysTableToOperators_
  property_count: 2
  slug: helicone-partial-userapikeystabletooperators
- name: Partial_UserMetricsToOperators_
  property_count: 9
  slug: helicone-partial-usermetricstooperators
- name: Partial_UserViewToOperators_
  property_count: 10
  slug: helicone-partial-userviewtooperators
- name: PaymentMethod
  property_count: 5
  slug: helicone-payment-method
- name: PaymentIntentRecord
  property_count: 7
  slug: helicone-paymentintentrecord
- name: PaymentMethod
  property_count: 5
  slug: helicone-paymentmethod
- name: Pick_FilterLeaf.experiment_
  property_count: 1
  slug: helicone-pick-filterleafexperiment
- name: Pick_FilterLeaf.feedback-or-request-or-response-or-properties-or-values-or-request_response_rmt-or-sessions_request_response_rmt_
  property_count: 7
  slug: helicone-pick-filterleaffeedback-or-request-or-response-or-properties
- name: Pick_FilterLeaf.prompt_v2_
  property_count: 1
  slug: helicone-pick-filterleafprompt-v2
- name: Pick_FilterLeaf.prompts_versions_
  property_count: 1
  slug: helicone-pick-filterleafprompts-versions
- name: Pick_FilterLeaf.request-or-prompts_versions_
  property_count: 2
  slug: helicone-pick-filterleafrequest-or-prompts-versions
- name: Pick_FilterLeaf.request_response_rmt-or-sessions_request_response_rmt_
  property_count: 2
  slug: helicone-pick-filterleafrequest-response-rmt-or-sessions-request-resp
- name: Pick_FilterLeaf.request_response_rmt_
  property_count: 1
  slug: helicone-pick-filterleafrequest-response-rmt
- name: Pick_FilterLeaf.users_view-or-request_response_rmt_
  property_count: 2
  slug: helicone-pick-filterleafusers-view-or-request-response-rmt
- name: PluginId
  property_count: 0
  slug: helicone-pluginid
- name: PromptCreateSubversionParams
  property_count: 5
  slug: helicone-prompt-create-subversion-params
- name: PromptEditSubversionTemplateParams
  property_count: 2
  slug: helicone-prompt-edit-subversion-template-params
- name: PromptQueryParams
  property_count: 1
  slug: helicone-prompt-query-params
- name: PromptVersionsQueryParams
  property_count: 2
  slug: helicone-prompt-versions-query-params
- name: PromptVersiosQueryParamsCompiled
  property_count: 3
  slug: helicone-prompt-versios-query-params-compiled
- name: Prompt2025
  property_count: 4
  slug: helicone-prompt2025
- name: Prompt2025Input
  property_count: 3
  slug: helicone-prompt2025input
- name: Prompt2025Version
  property_count: 10
  slug: helicone-prompt2025version
- name: Prompt2025VersionPromptBody
  property_count: 7
  slug: helicone-prompt2025versionpromptbody
- name: PromptCreateResponse
  property_count: 2
  slug: helicone-promptcreateresponse
- name: PromptCreateSubversionParams
  property_count: 5
  slug: helicone-promptcreatesubversionparams
- name: PromptEditSubversionLabelParams
  property_count: 1
  slug: helicone-prompteditsubversionlabelparams
- name: PromptEditSubversionTemplateParams
  property_count: 2
  slug: helicone-prompteditsubversiontemplateparams
- name: PromptInputRecord
  property_count: 9
  slug: helicone-promptinputrecord
- name: PromptQueryParams
  property_count: 1
  slug: helicone-promptqueryparams
- name: PromptResult
  property_count: 11
  slug: helicone-promptresult
- name: PromptsQueryParams
  property_count: 1
  slug: helicone-prompts-query-params
- name: PromptsFilterBranch
  property_count: 3
  slug: helicone-promptsfilterbranch
- name: PromptsFilterNode
  property_count: 0
  slug: helicone-promptsfilternode
- name: PromptsQueryParams
  property_count: 1
  slug: helicone-promptsqueryparams
- name: PromptsResult
  property_count: 7
  slug: helicone-promptsresult
- name: PromptVersionCounts
  property_count: 2
  slug: helicone-promptversioncounts
- name: PromptVersionResult
  property_count: 11
  slug: helicone-promptversionresult
- name: PromptVersionResultCompiled
  property_count: 6
  slug: helicone-promptversionresultcompiled
- name: PromptVersionResultFilled
  property_count: 6
  slug: helicone-promptversionresultfilled
- name: PromptVersionsFilterBranch
  property_count: 3
  slug: helicone-promptversionsfilterbranch
- name: PromptVersionsFilterNode
  property_count: 0
  slug: helicone-promptversionsfilternode
- name: PromptVersionsQueryParams
  property_count: 2
  slug: helicone-promptversionsqueryparams
- name: PromptVersiosQueryParamsCompiled
  property_count: 3
  slug: helicone-promptversiosqueryparamscompiled
- name: Property
  property_count: 1
  slug: helicone-property
- name: ProviderKeyRow
  property_count: 8
  slug: helicone-provider-key-row
- name: ProviderQueryParams
  property_count: 4
  slug: helicone-provider-query-params
- name: Provider
  property_count: 0
  slug: helicone-provider
- name: ProviderKeyRow
  property_count: 8
  slug: helicone-providerkeyrow
- name: ProviderMetric
  property_count: 2
  slug: helicone-providermetric
- name: ProviderMetrics
  property_count: 2
  slug: helicone-providermetrics
- name: ProviderName
  property_count: 0
  slug: helicone-providername
- name: ProviderQueryParams
  property_count: 4
  slug: helicone-providerqueryparams
- name: PSize
  property_count: 0
  slug: helicone-psize
- name: PTBInvoice
  property_count: 10
  slug: helicone-ptbinvoice
- name: PurchasedCredits
  property_count: 4
  slug: helicone-purchasedcredits
- name: QuantilesBody
  property_count: 5
  slug: helicone-quantiles-body
- name: Quantiles
  property_count: 5
  slug: helicone-quantiles
- name: QuantilesBody
  property_count: 5
  slug: helicone-quantilesbody
- name: RandomDatasetParams
  property_count: 4
  slug: helicone-randomdatasetparams
- name: RateLimits
  property_count: 3
  slug: helicone-ratelimits
- name: Record_string.any_
  property_count: 0
  slug: helicone-record-stringany
- name: Record_string.EndpointConfig_
  property_count: 0
  slug: helicone-record-stringendpointconfig
- name: Record_string.number-or-boolean-or-undefined_
  property_count: 0
  slug: helicone-record-stringnumber-or-boolean-or-undefined
- name: Record_string.number_
  property_count: 0
  slug: helicone-record-stringnumber
- name: Record_string.Score_
  property_count: 0
  slug: helicone-record-stringscore
- name: Record_string.ScoreV2_
  property_count: 0
  slug: helicone-record-stringscorev2
- name: Record_string.string_
  property_count: 0
  slug: helicone-record-stringstring
- name: Record_string.unknown_
  property_count: 0
  slug: helicone-record-stringunknown
- name: RequestCountBody
  property_count: 2
  slug: helicone-request-count-body
- name: RequestQueryParams
  property_count: 8
  slug: helicone-request-query-params
- name: RequestClickhouseFilterBranch
  property_count: 3
  slug: helicone-requestclickhousefilterbranch
- name: RequestClickhouseFilterNode
  property_count: 0
  slug: helicone-requestclickhousefilternode
- name: RequestCountBody
  property_count: 2
  slug: helicone-requestcountbody
- name: RequestFilterBranch
  property_count: 3
  slug: helicone-requestfilterbranch
- name: RequestFilterNode
  property_count: 0
  slug: helicone-requestfilternode
- name: RequestObj
  property_count: 2
  slug: helicone-requestobj
- name: RequestQueryParams
  property_count: 8
  slug: helicone-requestqueryparams
- name: RequestsOverTime
  property_count: 3
  slug: helicone-requestsovertime
- name: Response
  property_count: 17
  slug: helicone-response
- name: ResponseFormat
  property_count: 0
  slug: helicone-responseformat
- name: ResponseObj
  property_count: 8
  slug: helicone-responseobj
- name: Result__api_key_hash-string--api_key_name-string--created_at-string--governance-boolean--id-number--key_permissions-string--organization_id-string--soft_delete-boolean--temp_key-boolean--updated_at-string--user_id-string_-Array.string_
  property_count: 0
  slug: helicone-result-api-key-hash-string-api-key-name-string-created-at-st
- name: Result__api_key_hash-string--api_key_name-string--created_at-string--governance-boolean--id-number--key_permissions-string--organization_id-string--soft_delete-boolean--temp_key-boolean--updated_at-string--user_id-string_-Array.string_
  property_count: 0
  slug: helicone-result-api-key-hash-string-api-key-name-string-created-at-string-governance-boolean-id-number-key-permissions-string-organization-id-string-soft-delete-boolean-temp-key-boolean-updated-at-string-user-id-string-array-string
- name: Result__apiKey-string_.string_
  property_count: 0
  slug: helicone-result-api-key-string-string
- name: Result__apiKey-string_.string_
  property_count: 0
  slug: helicone-result-apikey-string-string
- name: Result_Array_HqlSavedQuery_.string_
  property_count: 0
  slug: helicone-result-array-hql-saved-query-string
- name: Result_Array_HqlSavedQuery_.string_
  property_count: 0
  slug: helicone-result-array-hqlsavedquery-string
- name: Result_Array__id-string--name-string__.string_
  property_count: 0
  slug: helicone-result-array-id-string-name-string-string
- name: Result_Array_Integration_.string_
  property_count: 0
  slug: helicone-result-array-integration-string
- name: Result___-Array.string_
  property_count: 0
  slug: helicone-result-arraystring
- name: Result_boolean.string_
  property_count: 0
  slug: helicone-result-boolean-string
- name: Result_boolean.string_
  property_count: 0
  slug: helicone-result-booleanstring
- name: Result_ChatCompletion-or-_content-string--reasoning-string--calls-any_.string_
  property_count: 0
  slug: helicone-result-chat-completion-or-content-string-reasoning-string-calls-any-string
- name: Result_ChatCompletion-or-_content-string--reasoning-string--calls-any_.string_
  property_count: 0
  slug: helicone-result-chatcompletion-or-content-string-reasoning-string-cal
- name: Result_ClickHouseTableSchema-Array.string_
  property_count: 0
  slug: helicone-result-click-house-table-schema-array-string
- name: Result_ClickHouseTableSchema-Array.string_
  property_count: 0
  slug: helicone-result-clickhousetableschema-arraystring
- name: Result__cost-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-cost-number-created-at-trunc-string-array-string
- name: Result__cost-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-cost-number-created-at-trunc-string-arraystring
- name: Result_CostOverTime-Array.string_
  property_count: 0
  slug: helicone-result-costovertime-arraystring
- name: Result__count-number--prompt_tokens-number--completion_tokens-number--user_id-string--cost-number_-Array.string_
  property_count: 0
  slug: helicone-result-count-number-prompt-tokens-number-completion-tokens-n
- name: Result__count-number--prompt_tokens-number--completion_tokens-number--user_id-string--cost-number_-Array.string_
  property_count: 0
  slug: helicone-result-count-number-prompt-tokens-number-completion-tokens-number-user-id-string-cost-number-array-string
- name: Result_CountryData-Array.string_
  property_count: 0
  slug: helicone-result-countrydata-arraystring
- name: Result_CreatePromptResponse.string_
  property_count: 0
  slug: helicone-result-createpromptresponsestring
- name: Result_CreditBalanceResponse.string_
  property_count: 0
  slug: helicone-result-credit-balance-response-string
- name: Result_CreditBalanceResponse.string_
  property_count: 0
  slug: helicone-result-creditbalanceresponsestring
- name: Result__datasetId-string_.string_
  property_count: 0
  slug: helicone-result-datasetid-string-string
- name: Result_DatasetResult-Array.string_
  property_count: 0
  slug: helicone-result-datasetresult-arraystring
- name: Result_DecryptedProviderKey-Array.string_
  property_count: 0
  slug: helicone-result-decrypted-provider-key-array-string
- name: Result_DecryptedProviderKey.string_
  property_count: 0
  slug: helicone-result-decrypted-provider-key-string
- name: Result_DecryptedProviderKey-Array.string_
  property_count: 0
  slug: helicone-result-decryptedproviderkey-arraystring
- name: Result_DecryptedProviderKey.string_
  property_count: 0
  slug: helicone-result-decryptedproviderkeystring
- name: ResultError_string_
  property_count: 2
  slug: helicone-result-error-string
- name: ResultError_unknown_
  property_count: 2
  slug: helicone-result-error-unknown
- name: Result_ErrorOverTime-Array.string_
  property_count: 0
  slug: helicone-result-errorovertime-arraystring
- name: Result_Eval-Array.string_
  property_count: 0
  slug: helicone-result-eval-array-string
- name: Result_Eval-Array.string_
  property_count: 0
  slug: helicone-result-eval-arraystring
- name: Result_EvaluatorExperiment-Array.string_
  property_count: 0
  slug: helicone-result-evaluatorexperiment-arraystring
- name: Result_EvaluatorResult-Array.string_
  property_count: 0
  slug: helicone-result-evaluatorresult-arraystring
- name: Result_EvaluatorResult.string_
  property_count: 0
  slug: helicone-result-evaluatorresultstring
- name: Result_EvaluatorScore.string_
  property_count: 0
  slug: helicone-result-evaluatorscorestring
- name: Result_EvaluatorStats.string_
  property_count: 0
  slug: helicone-result-evaluatorstatsstring
- name: Result_ExecuteSqlResponse.string_
  property_count: 0
  slug: helicone-result-executesqlresponsestring
- name: Result_Experiment-Array.string_
  property_count: 0
  slug: helicone-result-experiment-arraystring
- name: Result__experimentId-string_.string_
  property_count: 0
  slug: helicone-result-experimentid-string-string
- name: Result_ExperimentTableSimplified-Array.string_
  property_count: 0
  slug: helicone-result-experimenttablesimplified-arraystring
- name: Result_ExperimentTableSimplified.string_
  property_count: 0
  slug: helicone-result-experimenttablesimplifiedstring
- name: Result_ExperimentTable.string_
  property_count: 0
  slug: helicone-result-experimenttablestring
- name: Result_ExperimentV2-Array.string_
  property_count: 0
  slug: helicone-result-experimentv2-arraystring
- name: Result_ExperimentV2PromptVersion-Array.string_
  property_count: 0
  slug: helicone-result-experimentv2promptversion-arraystring
- name: Result_ExtendedExperimentData.string_
  property_count: 0
  slug: helicone-result-extendedexperimentdatastring
- name: Result__hasData-boolean_.string_
  property_count: 0
  slug: helicone-result-has-data-boolean-string
- name: Result__hasData-boolean_.string_
  property_count: 0
  slug: helicone-result-hasdata-boolean-string
- name: Result__hasPrompts-boolean_.string_
  property_count: 0
  slug: helicone-result-hasprompts-boolean-string
- name: Result_HeliconeDatasetRow-Array.string_
  property_count: 0
  slug: helicone-result-helicone-dataset-row-array-string
- name: Result_HeliconeRequest-Array.string_
  property_count: 0
  slug: helicone-result-helicone-request-array-string
- name: Result_HeliconeRequestAsset.string_
  property_count: 0
  slug: helicone-result-helicone-request-asset-string
- name: Result_HeliconeRequest.string_
  property_count: 0
  slug: helicone-result-helicone-request-string
- name: Result_HeliconeDataset-Array.string_
  property_count: 0
  slug: helicone-result-heliconedataset-arraystring
- name: Result_HeliconeDatasetRow-Array.string_
  property_count: 0
  slug: helicone-result-heliconedatasetrow-arraystring
- name: Result_HeliconeRequest-Array.string_
  property_count: 0
  slug: helicone-result-heliconerequest-arraystring
- name: Result_HeliconeRequestAsset.string_
  property_count: 0
  slug: helicone-result-heliconerequestassetstring
- name: Result_HeliconeRequest.string_
  property_count: 0
  slug: helicone-result-heliconerequeststring
- name: Result_HqlSavedQuery-Array.string_
  property_count: 0
  slug: helicone-result-hql-saved-query-array-string
- name: Result_HqlSavedQuery-or-null.string_
  property_count: 0
  slug: helicone-result-hql-saved-query-or-null-string
- name: Result_HqlSavedQuery-Array.string_
  property_count: 0
  slug: helicone-result-hqlsavedquery-arraystring
- name: Result_HqlSavedQuery-or-null.string_
  property_count: 0
  slug: helicone-result-hqlsavedquery-or-nullstring
- name: Result_HqlSavedQuery.string_
  property_count: 0
  slug: helicone-result-hqlsavedquerystring
- name: Result__hypothesisId-string_.string_
  property_count: 0
  slug: helicone-result-hypothesisid-string-string
- name: Result__id-string--created_at-string--destination-string--version-string--config-string--hmac_key-string_-Array.string_
  property_count: 0
  slug: helicone-result-id-string-created-at-string-destination-string-versio
- name: Result__id-string--created_at-string--destination-string--version-string--config-string--hmac_key-string_-Array.string_
  property_count: 0
  slug: helicone-result-id-string-created-at-string-destination-string-version-string-config-string-hmac-key-string-array-string
- name: Result__id-string--created_at-string--num_hypotheses-number--dataset-string--meta-Record_string.any__-Array.string_
  property_count: 0
  slug: helicone-result-id-string-created-at-string-num-hypotheses-number-dat
- name: Result__id-string--providerName-string_.string_
  property_count: 0
  slug: helicone-result-id-string-provider-name-string-string
- name: Result__id-string--providerName-string_.string_
  property_count: 0
  slug: helicone-result-id-string-providername-string-string
- name: Result__id-string_.string_
  property_count: 0
  slug: helicone-result-id-string-string
- name: Result_InAppThread.string_
  property_count: 0
  slug: helicone-result-in-app-thread-string
- name: Result_InAppThread.string_
  property_count: 0
  slug: helicone-result-inappthreadstring
- name: Result__inputs-Record_string.any_--prompt_id-string--version_id-string--environment-string-or-null_-or-null.string_
  property_count: 0
  slug: helicone-result-inputs-record-string-any-prompt-id-string-version-id-string-environment-string-or-null-or-null-string
- name: Result__inputs-Record_string.any_--prompt_id-string--version_id-string--environment-string-or-null_-or-null.string_
  property_count: 0
  slug: helicone-result-inputs-record-stringany-prompt-id-string-version-id-s
- name: Result_Integration.string_
  property_count: 0
  slug: helicone-result-integration-string
- name: Result_Integration.string_
  property_count: 0
  slug: helicone-result-integrationstring
- name: Result_LatencyOverTime-Array.string_
  property_count: 0
  slug: helicone-result-latencyovertime-arraystring
- name: Result__metadata-Record_string.any__.string_
  property_count: 0
  slug: helicone-result-metadata-record-stringany-string
- name: Result_Model-Array.string_
  property_count: 0
  slug: helicone-result-model-array-string
- name: Result_Model-Array.string_
  property_count: 0
  slug: helicone-result-model-arraystring
- name: Result_ModelRegistryResponse.string_
  property_count: 0
  slug: helicone-result-model-registry-response-string
- name: Result_ModelMetric-Array.string_
  property_count: 0
  slug: helicone-result-modelmetric-arraystring
- name: Result_ModelRegistryResponse.string_
  property_count: 0
  slug: helicone-result-modelregistryresponsestring
- name: Result_null.string_
  property_count: 0
  slug: helicone-result-null-string
- name: Result_null.string_
  property_count: 0
  slug: helicone-result-nullstring
- name: Result_number.string_
  property_count: 0
  slug: helicone-result-number-string
- name: Result_number.string_
  property_count: 0
  slug: helicone-result-numberstring
- name: Result_OnlineEvaluatorByEvaluatorId-Array.string_
  property_count: 0
  slug: helicone-result-onlineevaluatorbyevaluatorid-arraystring
- name: Result_OrgDiscount-Array.string_
  property_count: 0
  slug: helicone-result-org-discount-array-string
- name: Result_OrgDiscount-Array.string_
  property_count: 0
  slug: helicone-result-orgdiscount-arraystring
- name: Result__output-string--traces-string-Array--statusCode_63_-number_.string_
  property_count: 0
  slug: helicone-result-output-string-traces-string-array-statuscode-63-numbe
- name: Result_PaginatedPurchasedCredits.string_
  property_count: 0
  slug: helicone-result-paginated-purchased-credits-string
- name: Result_PaginatedPurchasedCredits.string_
  property_count: 0
  slug: helicone-result-paginatedpurchasedcreditsstring
- name: Result_PromptCreateResponse.string_
  property_count: 0
  slug: helicone-result-prompt-create-response-string
- name: Result_PromptVersionCounts.string_
  property_count: 0
  slug: helicone-result-prompt-version-counts-string
- name: Result_Prompt2025-Array.string_
  property_count: 0
  slug: helicone-result-prompt2025-arraystring
- name: Result_Prompt2025Version_91_prompt_body_93_.string_
  property_count: 0
  slug: helicone-result-prompt2025-version-91-prompt-body-93-string
- name: Result_Prompt2025Version-Array.string_
  property_count: 0
  slug: helicone-result-prompt2025-version-array-string
- name: Result_Prompt2025Version.string_
  property_count: 0
  slug: helicone-result-prompt2025-version-string
- name: Result_Prompt2025Input.string_
  property_count: 0
  slug: helicone-result-prompt2025inputstring
- name: Result_Prompt2025.string_
  property_count: 0
  slug: helicone-result-prompt2025string
- name: Result_Prompt2025Version_91_prompt_body_93_.string_
  property_count: 0
  slug: helicone-result-prompt2025version-91-prompt-body-93-string
- name: Result_Prompt2025Version-Array.string_
  property_count: 0
  slug: helicone-result-prompt2025version-arraystring
- name: Result_Prompt2025Version.string_
  property_count: 0
  slug: helicone-result-prompt2025versionstring
- name: Result_PromptCreateResponse.string_
  property_count: 0
  slug: helicone-result-promptcreateresponsestring
- name: Result_PromptInputRecord-Array.string_
  property_count: 0
  slug: helicone-result-promptinputrecord-arraystring
- name: Result_PromptResult.string_
  property_count: 0
  slug: helicone-result-promptresultstring
- name: Result_PromptsResult-Array.string_
  property_count: 0
  slug: helicone-result-promptsresult-arraystring
- name: Result_PromptVersionCounts.string_
  property_count: 0
  slug: helicone-result-promptversioncountsstring
- name: Result_PromptVersionResult-Array.string_
  property_count: 0
  slug: helicone-result-promptversionresult-arraystring
- name: Result_PromptVersionResultCompiled.string_
  property_count: 0
  slug: helicone-result-promptversionresultcompiledstring
- name: Result_PromptVersionResultFilled.string_
  property_count: 0
  slug: helicone-result-promptversionresultfilledstring
- name: Result_PromptVersionResult.string_
  property_count: 0
  slug: helicone-result-promptversionresultstring
- name: Result_Property-Array.string_
  property_count: 0
  slug: helicone-result-property-arraystring
- name: Result__property-string--total_cost-number--request_count-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-property-string-total-cost-number-request-count-numbe
- name: Result__property-string--total_cost-number--request_count-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-property-string-total-cost-number-request-count-number-created-at-trunc-string-array-string
- name: Result_ProviderMetric-Array.string_
  property_count: 0
  slug: helicone-result-provider-metric-array-string
- name: Result_ProviderMetrics-Array.string_
  property_count: 0
  slug: helicone-result-provider-metrics-array-string
- name: Result_ProviderMetrics.string_
  property_count: 0
  slug: helicone-result-provider-metrics-string
- name: Result_ProviderMetric-Array.string_
  property_count: 0
  slug: helicone-result-providermetric-arraystring
- name: Result_ProviderMetrics-Array.string_
  property_count: 0
  slug: helicone-result-providermetrics-arraystring
- name: Result_ProviderMetrics.string_
  property_count: 0
  slug: helicone-result-providermetricsstring
- name: Result_PTBInvoice-Array.string_
  property_count: 0
  slug: helicone-result-ptbinvoice-array-string
- name: Result_PTBInvoice-Array.string_
  property_count: 0
  slug: helicone-result-ptbinvoice-arraystring
- name: Result_Quantiles-Array.string_
  property_count: 0
  slug: helicone-result-quantiles-arraystring
- name: Result_Record_string.ScoreV2_.string_
  property_count: 0
  slug: helicone-result-record-stringscorev2-string
- name: Result__request_count-HistogramRow-Array--user_cost-HistogramRow-Array_.string_
  property_count: 0
  slug: helicone-result-request-count-histogram-row-array-user-cost-histogram-row-array-string
- name: Result__request_count-HistogramRow-Array--user_cost-HistogramRow-Array_.string_
  property_count: 0
  slug: helicone-result-request-count-histogramrow-array-user-cost-histogramr
- name: Result_RequestsOverTime-Array.string_
  property_count: 0
  slug: helicone-result-requestsovertime-arraystring
- name: Result__runsCount-number--scores-Record_string.Score__.string_
  property_count: 0
  slug: helicone-result-runscount-number-scores-record-stringscore-string
- name: Result_ScoreDistribution-Array.string_
  property_count: 0
  slug: helicone-result-score-distribution-array-string
- name: Result__score_key-string--score_sum-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-score-key-string-score-sum-number-created-at-trunc-st
- name: Result__score_key-string--score_sum-number--created_at_trunc-string_-Array.string_
  property_count: 0
  slug: helicone-result-score-key-string-score-sum-number-created-at-trunc-string-array-string
- name: Result__score-number--input-string--output-string--ground_truth_63_-string_.string_
  property_count: 0
  slug: helicone-result-score-number-input-string-output-string-ground-truth-
- name: Result__score-number--input-string--output-string--ground_truth_63_-string_.string_
  property_count: 0
  slug: helicone-result-score-number-input-string-output-string-ground-truth-63-string-string
- name: Result_ScoreDistribution-Array.string_
  property_count: 0
  slug: helicone-result-scoredistribution-arraystring
- name: Result_ScoreV2-or-null.string_
  property_count: 0
  slug: helicone-result-scorev2-or-nullstring
- name: Result_SessionNameResult-Array.string_
  property_count: 0
  slug: helicone-result-session-name-result-array-string
- name: Result_SessionResult-Array.string_
  property_count: 0
  slug: helicone-result-session-result-array-string
- name: Result__sessionUUID-string_.string_
  property_count: 0
  slug: helicone-result-session-uuid-string-string
- name: Result_SessionMetrics.string_
  property_count: 0
  slug: helicone-result-sessionmetricsstring
- name: Result_SessionNameResult-Array.string_
  property_count: 0
  slug: helicone-result-sessionnameresult-arraystring
- name: Result_SessionResult-Array.string_
  property_count: 0
  slug: helicone-result-sessionresult-arraystring
- name: Result_SessionsAggregateMetrics.string_
  property_count: 0
  slug: helicone-result-sessions-aggregate-metrics-string
- name: Result_SessionsAggregateMetrics.string_
  property_count: 0
  slug: helicone-result-sessionsaggregatemetricsstring
- name: Result_SpendBreakdownResponse.string_
  property_count: 0
  slug: helicone-result-spend-breakdown-response-string
- name: Result_SpendBreakdownResponse.string_
  property_count: 0
  slug: helicone-result-spendbreakdownresponsestring
- name: Result_string-Array.string_
  property_count: 0
  slug: helicone-result-string-array-string
- name: Result_string-Array.string_
  property_count: 0
  slug: helicone-result-string-arraystring
- name: Result_string-or-null.string_
  property_count: 0
  slug: helicone-result-string-or-nullstring
- name: Result_string.string_
  property_count: 0
  slug: helicone-result-string-string
- name: Result_string.string_
  property_count: 0
  slug: helicone-result-stringstring
- name: ResultSuccess_any_
  property_count: 2
  slug: helicone-result-success-any
- name: Result__success-boolean--message-string_.string_
  property_count: 0
  slug: helicone-result-success-boolean-message-string-string
- name: Result__success-boolean_.string_
  property_count: 0
  slug: helicone-result-success-boolean-string
- name: ResultSuccess_string_
  property_count: 2
  slug: helicone-result-success-string
- name: ResultSuccess_unknown-Array_
  property_count: 2
  slug: helicone-result-success-unknown-array
- name: ResultSuccess_unknown_
  property_count: 2
  slug: helicone-result-success-unknown
- name: Result__tableId-string--experimentId-string_.string_
  property_count: 0
  slug: helicone-result-tableid-string-experimentid-string-string
- name: Result_ThreadSummary-Array.string_
  property_count: 0
  slug: helicone-result-thread-summary-array-string
- name: Result_ThreadSummary-Array.string_
  property_count: 0
  slug: helicone-result-threadsummary-arraystring
- name: Result_ThreatsOverTime-Array.string_
  property_count: 0
  slug: helicone-result-threatsovertime-arraystring
- name: Result_TimeToFirstTokenOverTime-Array.string_
  property_count: 0
  slug: helicone-result-timetofirsttokenovertime-arraystring
- name: Result_TokensOverTime-Array.string_
  property_count: 0
  slug: helicone-result-tokensovertime-arraystring
- name: Result_TokensPerRequest.string_
  property_count: 0
  slug: helicone-result-tokensperrequeststring
- name: Result__totalSpend-number_.string_
  property_count: 0
  slug: helicone-result-total-spend-number-string
- name: Result__totalSpend-number_.string_
  property_count: 0
  slug: helicone-result-totalspend-number-string
- name: Result__unsafe-boolean_.string_
  property_count: 0
  slug: helicone-result-unsafe-boolean-string
- name: Result__users-UserMetricsResult-Array--count-number--hasUsers-boolean_.string_
  property_count: 0
  slug: helicone-result-users-user-metrics-result-array-count-number-has-users-boolean-string
- name: Result__users-UserMetricsResult-Array--count-number--hasUsers-boolean_.string_
  property_count: 0
  slug: helicone-result-users-usermetricsresult-array-count-number-hasusers-b
- name: Result_UsersOverTime-Array.string_
  property_count: 0
  slug: helicone-result-usersovertime-arraystring
- name: Result__value-string--cost-number_-Array.string_
  property_count: 0
  slug: helicone-result-value-string-cost-number-arraystring
- name: Result__value-string--count-number_-Array.string_
  property_count: 0
  slug: helicone-result-value-string-count-number-arraystring
- name: Result_void.string_
  property_count: 0
  slug: helicone-result-voidstring
- name: Result_WrappedStats.string_
  property_count: 0
  slug: helicone-result-wrapped-stats-string
- name: Result_WrappedStats.string_
  property_count: 0
  slug: helicone-result-wrappedstatsstring
- name: ResultError_string_
  property_count: 2
  slug: helicone-resulterror-string
- name: ResultError_unknown_
  property_count: 2
  slug: helicone-resulterror-unknown
- name: ResultSuccess_any_
  property_count: 2
  slug: helicone-resultsuccess-any
- name: ResultSuccess__api_key_hash-string--api_key_name-string--created_at-string--governance-boolean--id-number--key_permissions-string--organization_id-string--soft_delete-boolean--temp_key-boolean--updated_at-string--user_id-string_-Array_
  property_count: 2
  slug: helicone-resultsuccess-api-key-hash-string-api-key-name-string-create
- name: ResultSuccess__apiKey-string__
  property_count: 2
  slug: helicone-resultsuccess-apikey-string
- name: ResultSuccess_Array_HqlSavedQuery__
  property_count: 2
  slug: helicone-resultsuccess-array-hqlsavedquery
- name: ResultSuccess_Array__id-string--name-string___
  property_count: 2
  slug: helicone-resultsuccess-array-id-string-name-string
- name: ResultSuccess_Array_Integration__
  property_count: 2
  slug: helicone-resultsuccess-array-integration
- name: ResultSuccess___-Array_
  property_count: 2
  slug: helicone-resultsuccess-array
- name: ResultSuccess_boolean_
  property_count: 2
  slug: helicone-resultsuccess-boolean
- name: ResultSuccess_ChatCompletion-or-_content-string--reasoning-string--calls-any__
  property_count: 2
  slug: helicone-resultsuccess-chatcompletion-or-content-string-reasoning-str
- name: ResultSuccess_ClickHouseTableSchema-Array_
  property_count: 2
  slug: helicone-resultsuccess-clickhousetableschema-array
- name: ResultSuccess__cost-number--created_at_trunc-string_-Array_
  property_count: 2
  slug: helicone-resultsuccess-cost-number-created-at-trunc-string-array
- name: ResultSuccess_CostOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-costovertime-array
- name: ResultSuccess__count-number--prompt_tokens-number--completion_tokens-number--user_id-string--cost-number_-Array_
  property_count: 2
  slug: helicone-resultsuccess-count-number-prompt-tokens-number-completion-t
- name: ResultSuccess_CountryData-Array_
  property_count: 2
  slug: helicone-resultsuccess-countrydata-array
- name: ResultSuccess_CreatePromptResponse_
  property_count: 2
  slug: helicone-resultsuccess-createpromptresponse
- name: ResultSuccess_CreditBalanceResponse_
  property_count: 2
  slug: helicone-resultsuccess-creditbalanceresponse
- name: ResultSuccess__datasetId-string__
  property_count: 2
  slug: helicone-resultsuccess-datasetid-string
- name: ResultSuccess_DatasetResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-datasetresult-array
- name: ResultSuccess_DecryptedProviderKey-Array_
  property_count: 2
  slug: helicone-resultsuccess-decryptedproviderkey-array
- name: ResultSuccess_DecryptedProviderKey_
  property_count: 2
  slug: helicone-resultsuccess-decryptedproviderkey
- name: ResultSuccess_ErrorOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-errorovertime-array
- name: ResultSuccess_Eval-Array_
  property_count: 2
  slug: helicone-resultsuccess-eval-array
- name: ResultSuccess_EvaluatorExperiment-Array_
  property_count: 2
  slug: helicone-resultsuccess-evaluatorexperiment-array
- name: ResultSuccess_EvaluatorResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-evaluatorresult-array
- name: ResultSuccess_EvaluatorResult_
  property_count: 2
  slug: helicone-resultsuccess-evaluatorresult
- name: ResultSuccess_EvaluatorScore_
  property_count: 2
  slug: helicone-resultsuccess-evaluatorscore
- name: ResultSuccess_EvaluatorStats_
  property_count: 2
  slug: helicone-resultsuccess-evaluatorstats
- name: ResultSuccess_ExecuteSqlResponse_
  property_count: 2
  slug: helicone-resultsuccess-executesqlresponse
- name: ResultSuccess_Experiment-Array_
  property_count: 2
  slug: helicone-resultsuccess-experiment-array
- name: ResultSuccess__experimentId-string__
  property_count: 2
  slug: helicone-resultsuccess-experimentid-string
- name: ResultSuccess_ExperimentTable_
  property_count: 2
  slug: helicone-resultsuccess-experimenttable
- name: ResultSuccess_ExperimentTableSimplified-Array_
  property_count: 2
  slug: helicone-resultsuccess-experimenttablesimplified-array
- name: ResultSuccess_ExperimentTableSimplified_
  property_count: 2
  slug: helicone-resultsuccess-experimenttablesimplified
- name: ResultSuccess_ExperimentV2-Array_
  property_count: 2
  slug: helicone-resultsuccess-experimentv2-array
- name: ResultSuccess_ExperimentV2PromptVersion-Array_
  property_count: 2
  slug: helicone-resultsuccess-experimentv2promptversion-array
- name: ResultSuccess_ExtendedExperimentData_
  property_count: 2
  slug: helicone-resultsuccess-extendedexperimentdata
- name: ResultSuccess__hasData-boolean__
  property_count: 2
  slug: helicone-resultsuccess-hasdata-boolean
- name: ResultSuccess__hasPrompts-boolean__
  property_count: 2
  slug: helicone-resultsuccess-hasprompts-boolean
- name: ResultSuccess_HeliconeDataset-Array_
  property_count: 2
  slug: helicone-resultsuccess-heliconedataset-array
- name: ResultSuccess_HeliconeDatasetRow-Array_
  property_count: 2
  slug: helicone-resultsuccess-heliconedatasetrow-array
- name: ResultSuccess_HeliconeRequest-Array_
  property_count: 2
  slug: helicone-resultsuccess-heliconerequest-array
- name: ResultSuccess_HeliconeRequest_
  property_count: 2
  slug: helicone-resultsuccess-heliconerequest
- name: ResultSuccess_HeliconeRequestAsset_
  property_count: 2
  slug: helicone-resultsuccess-heliconerequestasset
- name: ResultSuccess_HqlSavedQuery-Array_
  property_count: 2
  slug: helicone-resultsuccess-hqlsavedquery-array
- name: ResultSuccess_HqlSavedQuery-or-null_
  property_count: 2
  slug: helicone-resultsuccess-hqlsavedquery-or-null
- name: ResultSuccess_HqlSavedQuery_
  property_count: 2
  slug: helicone-resultsuccess-hqlsavedquery
- name: ResultSuccess__hypothesisId-string__
  property_count: 2
  slug: helicone-resultsuccess-hypothesisid-string
- name: ResultSuccess__id-string--created_at-string--destination-string--version-string--config-string--hmac_key-string_-Array_
  property_count: 2
  slug: helicone-resultsuccess-id-string-created-at-string-destination-string
- name: ResultSuccess__id-string--created_at-string--num_hypotheses-number--dataset-string--meta-Record_string.any__-Array_
  property_count: 2
  slug: helicone-resultsuccess-id-string-created-at-string-num-hypotheses-num
- name: ResultSuccess__id-string--providerName-string__
  property_count: 2
  slug: helicone-resultsuccess-id-string-providername-string
- name: ResultSuccess__id-string__
  property_count: 2
  slug: helicone-resultsuccess-id-string
- name: ResultSuccess_InAppThread_
  property_count: 2
  slug: helicone-resultsuccess-inappthread
- name: ResultSuccess__inputs-Record_string.any_--prompt_id-string--version_id-string--environment-string-or-null_-or-null_
  property_count: 2
  slug: helicone-resultsuccess-inputs-record-stringany-prompt-id-string-versi
- name: ResultSuccess_Integration_
  property_count: 2
  slug: helicone-resultsuccess-integration
- name: ResultSuccess_LatencyOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-latencyovertime-array
- name: ResultSuccess__metadata-Record_string.any___
  property_count: 2
  slug: helicone-resultsuccess-metadata-record-stringany
- name: ResultSuccess_Model-Array_
  property_count: 2
  slug: helicone-resultsuccess-model-array
- name: ResultSuccess_ModelMetric-Array_
  property_count: 2
  slug: helicone-resultsuccess-modelmetric-array
- name: ResultSuccess_ModelRegistryResponse_
  property_count: 2
  slug: helicone-resultsuccess-modelregistryresponse
- name: ResultSuccess_null_
  property_count: 2
  slug: helicone-resultsuccess-null
- name: ResultSuccess_number_
  property_count: 2
  slug: helicone-resultsuccess-number
- name: ResultSuccess_OnlineEvaluatorByEvaluatorId-Array_
  property_count: 2
  slug: helicone-resultsuccess-onlineevaluatorbyevaluatorid-array
- name: ResultSuccess_OrgDiscount-Array_
  property_count: 2
  slug: helicone-resultsuccess-orgdiscount-array
- name: ResultSuccess__output-string--traces-string-Array--statusCode_63_-number__
  property_count: 2
  slug: helicone-resultsuccess-output-string-traces-string-array-statuscode-6
- name: ResultSuccess_PaginatedPurchasedCredits_
  property_count: 2
  slug: helicone-resultsuccess-paginatedpurchasedcredits
- name: ResultSuccess_Prompt2025-Array_
  property_count: 2
  slug: helicone-resultsuccess-prompt2025-array
- name: ResultSuccess_Prompt2025_
  property_count: 2
  slug: helicone-resultsuccess-prompt2025
- name: ResultSuccess_Prompt2025Input_
  property_count: 2
  slug: helicone-resultsuccess-prompt2025input
- name: ResultSuccess_Prompt2025Version_91_prompt_body_93__
  property_count: 2
  slug: helicone-resultsuccess-prompt2025version-91-prompt-body-93
- name: ResultSuccess_Prompt2025Version-Array_
  property_count: 2
  slug: helicone-resultsuccess-prompt2025version-array
- name: ResultSuccess_Prompt2025Version_
  property_count: 2
  slug: helicone-resultsuccess-prompt2025version
- name: ResultSuccess_PromptCreateResponse_
  property_count: 2
  slug: helicone-resultsuccess-promptcreateresponse
- name: ResultSuccess_PromptInputRecord-Array_
  property_count: 2
  slug: helicone-resultsuccess-promptinputrecord-array
- name: ResultSuccess_PromptResult_
  property_count: 2
  slug: helicone-resultsuccess-promptresult
- name: ResultSuccess_PromptsResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-promptsresult-array
- name: ResultSuccess_PromptVersionCounts_
  property_count: 2
  slug: helicone-resultsuccess-promptversioncounts
- name: ResultSuccess_PromptVersionResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-promptversionresult-array
- name: ResultSuccess_PromptVersionResult_
  property_count: 2
  slug: helicone-resultsuccess-promptversionresult
- name: ResultSuccess_PromptVersionResultCompiled_
  property_count: 2
  slug: helicone-resultsuccess-promptversionresultcompiled
- name: ResultSuccess_PromptVersionResultFilled_
  property_count: 2
  slug: helicone-resultsuccess-promptversionresultfilled
- name: ResultSuccess_Property-Array_
  property_count: 2
  slug: helicone-resultsuccess-property-array
- name: ResultSuccess__property-string--total_cost-number--request_count-number--created_at_trunc-string_-Array_
  property_count: 2
  slug: helicone-resultsuccess-property-string-total-cost-number-request-coun
- name: ResultSuccess_ProviderMetric-Array_
  property_count: 2
  slug: helicone-resultsuccess-providermetric-array
- name: ResultSuccess_ProviderMetrics-Array_
  property_count: 2
  slug: helicone-resultsuccess-providermetrics-array
- name: ResultSuccess_ProviderMetrics_
  property_count: 2
  slug: helicone-resultsuccess-providermetrics
- name: ResultSuccess_PTBInvoice-Array_
  property_count: 2
  slug: helicone-resultsuccess-ptbinvoice-array
- name: ResultSuccess_Quantiles-Array_
  property_count: 2
  slug: helicone-resultsuccess-quantiles-array
- name: ResultSuccess_Record_string.ScoreV2__
  property_count: 2
  slug: helicone-resultsuccess-record-stringscorev2
- name: ResultSuccess__request_count-HistogramRow-Array--user_cost-HistogramRow-Array__
  property_count: 2
  slug: helicone-resultsuccess-request-count-histogramrow-array-user-cost-his
- name: ResultSuccess_RequestsOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-requestsovertime-array
- name: ResultSuccess__runsCount-number--scores-Record_string.Score___
  property_count: 2
  slug: helicone-resultsuccess-runscount-number-scores-record-stringscore
- name: ResultSuccess__score_key-string--score_sum-number--created_at_trunc-string_-Array_
  property_count: 2
  slug: helicone-resultsuccess-score-key-string-score-sum-number-created-at-t
- name: ResultSuccess__score-number--input-string--output-string--ground_truth_63_-string__
  property_count: 2
  slug: helicone-resultsuccess-score-number-input-string-output-string-ground
- name: ResultSuccess_ScoreDistribution-Array_
  property_count: 2
  slug: helicone-resultsuccess-scoredistribution-array
- name: ResultSuccess_ScoreV2-or-null_
  property_count: 2
  slug: helicone-resultsuccess-scorev2-or-null
- name: ResultSuccess_SessionMetrics_
  property_count: 2
  slug: helicone-resultsuccess-sessionmetrics
- name: ResultSuccess_SessionNameResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-sessionnameresult-array
- name: ResultSuccess_SessionResult-Array_
  property_count: 2
  slug: helicone-resultsuccess-sessionresult-array
- name: ResultSuccess_SessionsAggregateMetrics_
  property_count: 2
  slug: helicone-resultsuccess-sessionsaggregatemetrics
- name: ResultSuccess_SpendBreakdownResponse_
  property_count: 2
  slug: helicone-resultsuccess-spendbreakdownresponse
- name: ResultSuccess_string-Array_
  property_count: 2
  slug: helicone-resultsuccess-string-array
- name: ResultSuccess_string-or-null_
  property_count: 2
  slug: helicone-resultsuccess-string-or-null
- name: ResultSuccess_string_
  property_count: 2
  slug: helicone-resultsuccess-string
- name: ResultSuccess__success-boolean--message-string__
  property_count: 2
  slug: helicone-resultsuccess-success-boolean-message-string
- name: ResultSuccess__success-boolean__
  property_count: 2
  slug: helicone-resultsuccess-success-boolean
- name: ResultSuccess__tableId-string--experimentId-string__
  property_count: 2
  slug: helicone-resultsuccess-tableid-string-experimentid-string
- name: ResultSuccess_ThreadSummary-Array_
  property_count: 2
  slug: helicone-resultsuccess-threadsummary-array
- name: ResultSuccess_ThreatsOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-threatsovertime-array
- name: ResultSuccess_TimeToFirstTokenOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-timetofirsttokenovertime-array
- name: ResultSuccess_TokensOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-tokensovertime-array
- name: ResultSuccess_TokensPerRequest_
  property_count: 2
  slug: helicone-resultsuccess-tokensperrequest
- name: ResultSuccess__totalSpend-number__
  property_count: 2
  slug: helicone-resultsuccess-totalspend-number
- name: ResultSuccess_unknown-Array_
  property_count: 2
  slug: helicone-resultsuccess-unknown-array
- name: ResultSuccess_unknown_
  property_count: 2
  slug: helicone-resultsuccess-unknown
- name: ResultSuccess__unsafe-boolean__
  property_count: 2
  slug: helicone-resultsuccess-unsafe-boolean
- name: ResultSuccess__users-UserMetricsResult-Array--count-number--hasUsers-boolean__
  property_count: 2
  slug: helicone-resultsuccess-users-usermetricsresult-array-count-number-has
- name: ResultSuccess_UsersOverTime-Array_
  property_count: 2
  slug: helicone-resultsuccess-usersovertime-array
- name: ResultSuccess__value-string--cost-number_-Array_
  property_count: 2
  slug: helicone-resultsuccess-value-string-cost-number-array
- name: ResultSuccess__value-string--count-number_-Array_
  property_count: 2
  slug: helicone-resultsuccess-value-string-count-number-array
- name: ResultSuccess_void_
  property_count: 2
  slug: helicone-resultsuccess-void
- name: ResultSuccess_WrappedStats_
  property_count: 2
  slug: helicone-resultsuccess-wrappedstats
- name: ScoreRequest
  property_count: 1
  slug: helicone-score-request
- name: Score
  property_count: 2
  slug: helicone-score
- name: ScoreDistribution
  property_count: 2
  slug: helicone-scoredistribution
- name: ScoreRequest
  property_count: 1
  slug: helicone-scorerequest
- name: Scores
  property_count: 0
  slug: helicone-scores
- name: ScoreV2
  property_count: 4
  slug: helicone-scorev2
- name: SendTestRequestRequest
  property_count: 1
  slug: helicone-send-test-request-request
- name: SendTestRequestResponse
  property_count: 4
  slug: helicone-send-test-request-response
- name: SendTestRequestRequest
  property_count: 1
  slug: helicone-sendtestrequestrequest
- name: SendTestRequestResponse
  property_count: 4
  slug: helicone-sendtestrequestresponse
- name: SessionMetricsQueryParams
  property_count: 6
  slug: helicone-session-metrics-query-params
- name: SessionNameQueryParams
  property_count: 6
  slug: helicone-session-name-query-params
- name: SessionQueryParams
  property_count: 7
  slug: helicone-session-query-params
- name: SessionFilterBranch
  property_count: 3
  slug: helicone-sessionfilterbranch
- name: SessionFilterNode
  property_count: 0
  slug: helicone-sessionfilternode
- name: SessionMetrics
  property_count: 4
  slug: helicone-sessionmetrics
- name: SessionMetricsQueryParams
  property_count: 6
  slug: helicone-sessionmetricsqueryparams
- name: SessionNameQueryParams
  property_count: 6
  slug: helicone-sessionnamequeryparams
- name: SessionNameResult
  property_count: 6
  slug: helicone-sessionnameresult
- name: SessionQueryParams
  property_count: 7
  slug: helicone-sessionqueryparams
- name: SessionResult
  property_count: 11
  slug: helicone-sessionresult
- name: SessionsAggregateMetrics
  property_count: 5
  slug: helicone-sessionsaggregatemetrics
- name: SimplifiedModalityPricing
  property_count: 3
  slug: helicone-simplifiedmodalitypricing
- name: SimplifiedPricing
  property_count: 11
  slug: helicone-simplifiedpricing
- name: SingleKey_TablesAndViews_
  property_count: 0
  slug: helicone-singlekey-tablesandviews
- name: SortDirection
  property_count: 0
  slug: helicone-sortdirection
- name: SortLeafRequest
  property_count: 17
  slug: helicone-sortleafrequest
- name: SortLeafUsers
  property_count: 12
  slug: helicone-sortleafusers
- name: SpendBreakdownResponse
  property_count: 3
  slug: helicone-spendbreakdownresponse
- name: StandardParameter
  property_count: 0
  slug: helicone-standardparameter
- name: StripePaymentIntentsResponse
  property_count: 4
  slug: helicone-stripe-payment-intents-response
- name: StripePaymentIntentsResponse
  property_count: 4
  slug: helicone-stripepaymentintentsresponse
- name: TestInput
  property_count: 4
  slug: helicone-test-input
- name: TestStripeMeterEventRequest
  property_count: 2
  slug: helicone-test-stripe-meter-event-request
- name: TestInput
  property_count: 4
  slug: helicone-testinput
- name: TestStripeMeterEventRequest
  property_count: 2
  slug: helicone-teststripemetereventrequest
- name: ThreadSummary
  property_count: 8
  slug: helicone-threadsummary
- name: ThreatsOverTime
  property_count: 2
  slug: helicone-threatsovertime
- name: TimeFilterRequest
  property_count: 1
  slug: helicone-time-filter-request
- name: TimeFilterMs
  property_count: 2
  slug: helicone-timefilterms
- name: TimeFilterRequest
  property_count: 1
  slug: helicone-timefilterrequest
- name: TimeFrame
  property_count: 0
  slug: helicone-timeframe
- name: TimeIncrement
  property_count: 0
  slug: helicone-timeincrement
- name: TimeSeriesDataPoint
  property_count: 5
  slug: helicone-timeseriesdatapoint
- name: TimeSeriesMetric
  property_count: 2
  slug: helicone-timeseriesmetric
- name: TimeToFirstTokenOverTime
  property_count: 2
  slug: helicone-timetofirsttokenovertime
- name: TokenMetricStats
  property_count: 1
  slug: helicone-tokenmetricstats
- name: TokensOverTime
  property_count: 3
  slug: helicone-tokensovertime
- name: TokensPerRequest
  property_count: 3
  slug: helicone-tokensperrequest
- name: Tool
  property_count: 4
  slug: helicone-tool
- name: TypedAsyncLogModel
  property_count: 4
  slug: helicone-typed-async-log-model
- name: TypedAsyncLogModel
  property_count: 4
  slug: helicone-typedasynclogmodel
- name: TypedProviderRequest
  property_count: 3
  slug: helicone-typedproviderrequest
- name: TypedProviderResponse
  property_count: 4
  slug: helicone-typedproviderresponse
- name: TypedTiming
  property_count: 3
  slug: helicone-typedtiming
- name: UpdateAutoTopoffSettingsRequest
  property_count: 4
  slug: helicone-update-auto-topoff-settings-request
- name: UpdateEvaluatorParams
  property_count: 5
  slug: helicone-update-evaluator-params
- name: UpdateProviderKeyRequest
  property_count: 4
  slug: helicone-update-provider-key-request
- name: UpdateAutoTopoffSettingsRequest
  property_count: 4
  slug: helicone-updateautotopoffsettingsrequest
- name: UpdateEvaluatorParams
  property_count: 5
  slug: helicone-updateevaluatorparams
- name: UpdateProviderKeyRequest
  property_count: 4
  slug: helicone-updateproviderkeyrequest
- name: UpgradeToProRequest
  property_count: 3
  slug: helicone-upgradetoprorequest
- name: UpgradeToTeamBundleRequest
  property_count: 1
  slug: helicone-upgradetoteambundlerequest
- name: UsageStatsResponse
  property_count: 4
  slug: helicone-usage-stats-response
- name: UsageStatsResponse
  property_count: 4
  slug: helicone-usagestatsresponse
- name: UserFilterNode
  property_count: 0
  slug: helicone-user-filter-node
- name: UserMetricsQueryParams
  property_count: 6
  slug: helicone-user-metrics-query-params
- name: UserQueryParams
  property_count: 2
  slug: helicone-user-query-params
- name: UserEndpointConfig
  property_count: 11
  slug: helicone-userendpointconfig
- name: UserFilterBranch
  property_count: 3
  slug: helicone-userfilterbranch
- name: UserFilterNode
  property_count: 0
  slug: helicone-userfilternode
- name: UserMetricsQueryParams
  property_count: 6
  slug: helicone-usermetricsqueryparams
- name: UserMetricsResult
  property_count: 11
  slug: helicone-usermetricsresult
- name: UserQueryParams
  property_count: 2
  slug: helicone-userqueryparams
- name: UsersOverTime
  property_count: 2
  slug: helicone-usersovertime
- name: ValidationResult
  property_count: 2
  slug: helicone-validation-result
- name: ValidationError
  property_count: 2
  slug: helicone-validationerror
- name: ValidationResult
  property_count: 2
  slug: helicone-validationresult
- name: WebhookData
  property_count: 3
  slug: helicone-webhook-data
- name: WebhookData
  property_count: 3
  slug: helicone-webhookdata
- name: WrappedStats
  property_count: 5
  slug: helicone-wrappedstats
json_structures:
- name: Helicone Structure
  property_count: 0
  slug: helicone-structure
jsonld:
- class_count: 120
  name: Helicone Context
  property_count: 249
  slug: helicone-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.helicone.ai over HTTP; 3 tools listed.
  name: Helicone MCP Server
  slug: helicone
modified: '2026-05-19'
name: Helicone
nav: Providers
network: true
overview: 'Helicone publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Agent API, API Key API, Comparison API, and 29 more. Tagged areas include AI Gateway, AI Monitoring, Gateways, LLM Observability, and LLM Routing.


  The Helicone catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Helicone''s developer surface includes authentication, documentation, getting-started guide, signup flow, developer portal, pricing, engineering blog, and 46 more developer resources.'
plans:
- name: Helicone Plans Pricing
  plan_count: 4
  slug: helicone-plans-pricing
- name: Helicone Price Estimates
  plan_count: 0
  slug: helicone-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Helicone Rate Limits
  slug: helicone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Helicone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: helicone-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Helicone API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 9
  slug: helicone-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.07
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/helicone/helicone-2026-06-20T182620.png
security:
- kind: authentication
  name: Helicone Authentication
  slug: helicone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Helicone Domain Security
  slug: helicone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: helicone-create-and-test-stripe-integration
  slug: helicone-create-and-test-stripe-integration
  url: https://artifacts.apis.io/helicone/skills/helicone-create-and-test-stripe-integration.md
- name: helicone-get-request-and-feedback
  slug: helicone-get-request-and-feedback
  url: https://artifacts.apis.io/helicone/skills/helicone-get-request-and-feedback.md
- name: helicone-stripe-manage-subscription
  slug: helicone-stripe-manage-subscription
  url: https://artifacts.apis.io/helicone/skills/helicone-stripe-manage-subscription.md
slug: helicone
tags:
- AI Gateway
- AI Monitoring
- Gateways
- LLM Observability
- LLM Routing
- Prompt Management
website: https://www.helicone.ai/
---
