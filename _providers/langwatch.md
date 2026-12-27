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
    agent_skills: verified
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 231
  human_in_the_loop: 16
  name: LangWatch Agentic Access
  operation_count: 393
  slug: langwatch-agentic-access
  summary_line: 393 operations · 231 acting · 16 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Agents API from LangWatch — 2 operation(s) for agents.
  name: LangWatch Agents API
  phrasing_intents:
  - id: listAgents
    intent: List my agents and their presence
    question: Which agents exist in my project and are online?
  - id: createAgent
    intent: Create an authored agent
    question: How do I create a new agent through the API?
  - id: getAgent
    intent: Get one agent
    question: What type and config does a specific agent have?
  - id: updateAgent
    intent: Update an authored agent
    question: Can I change just an agent's name or type?
  - id: replaceAgent
    intent: Replace an authored agent's config
    question: How do I overwrite an agent's full configuration?
  - id: archiveAgent
    intent: Archive an agent
    question: Can I archive an agent but keep its runs?
  - id: callConnectedAgent
    intent: Send a turn to a connected agent
    question: How do I send a message to an online connected agent?
  - id: registerConnectedAgentInstance
    intent: Register connected agent instances
    question: How do I register the agents my process hosts?
  phrasing_ops: 11
  slug: langwatch-agents-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Analytics API from LangWatch — 1 operation(s) for analytics.
  name: LangWatch Analytics API
  phrasing_intents:
  - id: postApiAnalyticsTimeseries
    intent: Query analytics timeseries (v1 path)
    question: How do I get usage metrics over time for my traces?
  - id: postApiAnalytics
    intent: Query analytics timeseries (legacy path)
    question: Is there an older endpoint for analytics timeseries that still works?
  phrasing_ops: 2
  slug: langwatch-analytics-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Annotations API from LangWatch — 3 operation(s) for annotations.
  name: LangWatch Annotations API
  phrasing_intents:
  - id: getApiAnnotations
    intent: List annotations in my project
    question: Which annotations have I made in my project?
  - id: getApiAnnotationsId
    intent: Get one annotation
    question: How do I read a single annotation I made?
  - id: patchApiAnnotationsId
    intent: Update an annotation's comment and thumbs up
    question: How do I change the comment on an annotation I made?
  - id: deleteApiAnnotationsId
    intent: Delete an annotation
    question: How do I delete an annotation I no longer need?
  - id: getApiAnnotationsTraceId
    intent: List annotations on a trace
    question: Which annotations have been made on a particular trace?
  - id: postApiAnnotationsTraceId
    intent: Annotate a trace without attributing it
    question: How do I annotate a trace without leaving my email?
  phrasing_ops: 6
  slug: langwatch-annotations-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Api Keys API from LangWatch — 2 operation(s) for api keys.
  name: LangWatch Api Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created in this organization?
  - id: createApiKey
    intent: Create an API key
    question: How do I mint a new API key for my organization?
  - id: getApiKey
    intent: Get an API key's details
    question: What roles and permissions does a particular API key have?
  - id: updateApiKey
    intent: Update an API key's permissions
    question: Can I rename an API key or change its permissions?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from authenticating?
  - id: createIngestionApiKey
    intent: Create an ingestion key for a project
    question: How do I mint an ingestion key for the project my session is bound to?
  - id: createFullAccessApiKey
    intent: Create a full-access key for a project
    question: How do I mint a key that can do everything in my project?
  phrasing_ops: 7
  slug: langwatch-api-keys-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Dashboards API from LangWatch — 3 operation(s) for dashboards.
  name: LangWatch Dashboards API
  phrasing_intents:
  - id: getApiDashboards
    intent: List project dashboards with graph counts
    question: Which dashboards exist in my project and how many graphs does each have?
  - id: postApiDashboards
    intent: Create a new dashboard
    question: How do I create a new dashboard for my project?
  - id: putApiDashboardsReorder
    intent: Reorder dashboards
    question: How do I change the order of my dashboards?
  - id: getApiDashboardsById
    intent: Get a dashboard and its graphs
    question: How do I view one dashboard along with all of its graphs?
  - id: patchApiDashboardsById
    intent: Rename a dashboard
    question: How do I rename an existing dashboard?
  - id: deleteApiDashboardsById
    intent: Delete a dashboard and its graphs
    question: How do I delete a dashboard and all of its graphs?
  phrasing_ops: 6
  slug: langwatch-dashboards-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Dataset API from LangWatch — 7 operation(s) for dataset.
  name: LangWatch Dataset API
  phrasing_intents:
  - id: getApiDataset
    intent: List non-archived datasets
    question: Which datasets exist in my project?
  - id: postApiDataset
    intent: Create a dataset
    question: How do I create a new dataset?
  - id: postApiDatasetBySlugOrIdRecords
    intent: Batch add records to a dataset
    question: How do I add many records to a dataset at once?
  - id: getApiDatasetBySlugOrIdRecords
    intent: List a dataset's records
    question: What records are in a dataset?
  - id: deleteApiDatasetBySlugOrIdRecords
    intent: Delete records from a dataset
    question: How do I remove specific rows from a dataset?
  - id: postApiDatasetBySlugEntries
    intent: Add entries to a dataset
    question: How do I add new entries to a dataset?
  - id: getApiDatasetBySlugEntries
    intent: List a dataset's entries
    question: What entries does a dataset contain?
  - id: postApiDatasetImports
    intent: Create a dataset from an uploaded file
    question: How do I create a dataset from an uploaded file?
  phrasing_ops: 17
  slug: langwatch-dataset-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Evaluators API from LangWatch — 3 operation(s) for evaluators.
  name: LangWatch Evaluators API
  phrasing_intents:
  - id: getApiEvaluators
    intent: List evaluators in a project
    question: Which evaluators are defined in my LangWatch project?
  - id: postApiEvaluators
    intent: Create an evaluator
    question: How do I define a new evaluator for my project?
  - id: getApiEvaluatorsByIdOrSlug
    intent: Get an evaluator by ID or slug
    question: How do I fetch one evaluator by its slug?
  - id: putApiEvaluatorsById
    intent: Update an evaluator
    question: Can I rename an existing evaluator?
  - id: deleteApiEvaluatorsById
    intent: Archive an evaluator
    question: How do I archive an evaluator I no longer use?
  phrasing_ops: 5
  slug: langwatch-evaluators-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Graphs API from LangWatch — 2 operation(s) for graphs.
  name: LangWatch Graphs API
  phrasing_intents:
  - id: getApiGraphs
    intent: List custom graphs
    question: Which custom graphs have I created?
  - id: postApiGraphs
    intent: Create a custom graph
    question: How do I add a custom graph to a dashboard?
  - id: getApiGraphsById
    intent: Get a custom graph
    question: How do I view one custom graph?
  - id: patchApiGraphsById
    intent: Update a custom graph
    question: How do I rename a custom graph?
  - id: deleteApiGraphsById
    intent: Delete a custom graph
    question: How do I remove a custom graph?
  phrasing_ops: 5
  slug: langwatch-graphs-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Model Defaults API from LangWatch — 2 operation(s) for model defaults.
  name: LangWatch Model Defaults API
  phrasing_intents:
  - id: getApiModelDefaults
    intent: Get the project's default model settings
    question: What default model resolution does my project currently use?
  - id: postApiModelDefaults
    intent: Create default model settings for scopes
    question: How do I set default models for roles like FAST or LANGY?
  - id: putApiModelDefaultsById
    intent: Update or delete a default model config
    question: Can I change the model config or scopes of an existing default model setting?
  - id: deleteApiModelDefaultsById
    intent: Delete a default model config
    question: How do I remove a default model setting?
  phrasing_ops: 4
  slug: langwatch-model-defaults-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Model Providers API from LangWatch — 2 operation(s) for model providers.
  name: LangWatch Model Providers API
  phrasing_intents:
  - id: getApiModelProviders
    intent: List model providers for a project
    question: Which model providers are configured for my project?
  - id: putApiModelProvidersByProvider
    intent: Create or update a model provider
    question: How do I add a new model provider to my project?
  phrasing_ops: 2
  slug: langwatch-model-providers-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Monitors API from LangWatch — 3 operation(s) for monitors.
  name: LangWatch Monitors API
  phrasing_intents:
  - id: getApiMonitors
    intent: List online evaluation monitors
    question: Which monitors are running on my project?
  - id: postApiMonitors
    intent: Create an online evaluation monitor
    question: How do I create a new monitor to check my API responses?
  - id: getApiMonitorsById
    intent: Get an online evaluation monitor
    question: What check type and settings does one monitor have?
  - id: patchApiMonitorsById
    intent: Update an online evaluation monitor
    question: How do I rename a monitor or change its enabled state?
  - id: deleteApiMonitorsById
    intent: Delete an online evaluation monitor
    question: How do I delete a monitor I no longer need?
  - id: postApiMonitorsByIdToggle
    intent: Enable or disable a monitor
    question: Can I pause a monitor temporarily instead of deleting it?
  phrasing_ops: 6
  slug: langwatch-monitors-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Projects API from LangWatch — 2 operation(s) for projects.
  name: LangWatch Projects API
  phrasing_intents:
  - id: listProjects
    intent: List non-archived projects
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project
    question: How do I create a project to send traces into?
  - id: getProject
    intent: Get a project
    question: What language and framework is a project using?
  - id: updateProject
    intent: Update a project
    question: Can I change a project's language or framework?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project?
  - id: getProjectApiKey
    intent: Get a project's API key (deprecated)
    question: Can I still fetch a project's API key through the API?
  - id: regenerateProjectApiKey
    intent: Regenerate a project's API key (deprecated)
    question: Can I still rotate a project's API key through the API?
  phrasing_ops: 7
  slug: langwatch-projects-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Prompts API from LangWatch — 8 operation(s) for prompts.
  name: LangWatch Prompts API
  phrasing_intents:
  - id: getApiPrompts
    intent: List prompts in a project
    question: Which prompts are defined in my LangWatch project?
  - id: postApiPrompts
    intent: Create a prompt with a default version
    question: How do I create a new prompt with a default initial version?
  - id: putApiPromptsByIdTagsByTag
    intent: Tag a prompt version
    question: How do I mark a specific prompt version as production?
  - id: getApiPromptsTags
    intent: List prompt tag definitions
    question: What prompt tags are defined for my organization?
  - id: postApiPromptsTags
    intent: Create a custom prompt tag
    question: How do I add a custom prompt tag like staging?
  - id: putApiPromptsTagsByTag
    intent: Rename a prompt tag
    question: How do I rename an existing prompt tag?
  - id: deleteApiPromptsTagsByTag
    intent: Delete a prompt tag
    question: How do I delete a prompt tag and remove it from all prompts?
  - id: getApiPromptsByIdVersions
    intent: List a prompt's versions
    question: What versions exist for a prompt?
  phrasing_ops: 13
  slug: langwatch-prompts-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Scenario Events API from LangWatch — 1 operation(s) for scenario events.
  name: LangWatch Scenario Events API
  phrasing_intents:
  - id: postApiScenarioEvents
    intent: Record an event for a scenario run
    question: How do I log an event for a simulation run?
  - id: deleteApiScenarioEvents
    intent: Archive simulation runs
    question: How do I archive a simulation run?
  - id: postApiScenarioEventsBrowserTab
    intent: Send a batch run to an open simulations tab
    question: Can I push a batch run to a simulations tab already open on my machine?
  phrasing_ops: 3
  slug: langwatch-scenario-events-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Scenarios API from LangWatch — 2 operation(s) for scenarios.
  name: LangWatch Scenarios API
  phrasing_intents:
  - id: getApiScenarios
    intent: List test scenarios
    question: What test scenarios have I defined for my LangWatch project?
  - id: postApiScenarios
    intent: Create a test scenario
    question: How do I define a new test scenario with a situation and criteria?
  - id: getApiScenariosById
    intent: Get a test scenario
    question: What situation and criteria does one scenario contain?
  - id: putApiScenariosById
    intent: Replace a test scenario
    question: How do I overwrite a scenario's situation and criteria in full?
  - id: patchApiScenariosById
    intent: Update a test scenario
    question: Can I change just the judge model of an existing scenario?
  - id: deleteApiScenariosById
    intent: Archive a test scenario
    question: How do I archive a scenario I no longer need?
  - id: getApiScenariosByIdVersions
    intent: List a scenario's saved versions
    question: Which versions of a scenario have been saved?
  - id: getApiScenariosByIdVersionsByVersion
    intent: Get one version of a scenario
    question: What did a scenario look like in a particular saved version?
  phrasing_ops: 8
  slug: langwatch-scenarios-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Secrets API from LangWatch — 2 operation(s) for secrets.
  name: LangWatch Secrets API
  phrasing_intents:
  - id: getApiSecrets
    intent: List a project's secrets
    question: Which secrets are stored in my LangWatch project?
  - id: postApiSecrets
    intent: Create a project secret
    question: How do I store a new secret in my project?
  - id: getApiSecretsById
    intent: Get a project secret's metadata
    question: What do I know about one secret without its value?
  - id: putApiSecretsById
    intent: Replace a project secret's value
    question: How do I rotate a secret's value?
  - id: deleteApiSecretsById
    intent: Delete a project secret
    question: How do I remove a secret from my project?
  phrasing_ops: 5
  slug: langwatch-secrets-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Simulation Runs API from LangWatch — 3 operation(s) for simulation runs.
  name: LangWatch Simulation Runs API
  phrasing_intents:
  - id: getApiSimulationRuns
    intent: List simulation runs
    question: How do I see the results of a batch of API simulations?
  - id: getApiSimulationRunsByScenarioRunId
    intent: Get one simulation run
    question: How do I fetch a single simulation run by its ID?
  - id: getApiSimulationRunsBatchesList
    intent: List batch summaries for a scenario set
    question: How do I get pass and fail counts per batch for a scenario set?
  - id: getApiSimulationRunsBatchesByBatchRunId
    intent: Get a batch run summary
    question: Has a particular batch run finished?
  phrasing_ops: 4
  slug: langwatch-simulation-runs-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Suites API from LangWatch — 4 operation(s) for suites.
  name: LangWatch Suites API
  phrasing_intents:
  - id: getApiSuites
    intent: List run plans and test suites
    question: Which run plans and test suites exist in my project?
  - id: postApiSuites
    intent: Create a run plan or test suite
    question: How do I create a new run plan?
  - id: getApiSuitesById
    intent: Get a run plan or test suite
    question: What scenarios and targets does a particular run plan cover?
  - id: patchApiSuitesById
    intent: Update a run plan or test suite
    question: Can I change the scenarios in a run plan?
  - id: deleteApiSuitesById
    intent: Archive a run plan or test suite
    question: How do I archive a run plan?
  - id: postApiSuitesByIdDuplicate
    intent: Duplicate a run plan or test suite
    question: How do I make a copy of a run plan?
  - id: postApiSuitesByIdRun
    intent: Run a suite
    question: How do I trigger a run of a run plan?
  phrasing_ops: 7
  slug: langwatch-suites-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Traces API from LangWatch — 3 operation(s) for traces.
  name: LangWatch Traces API
  phrasing_intents:
  - id: getApiTraceId
    intent: Get a single trace by ID
    question: Can I fetch one trace's details from its ID?
  - id: postApiTraceIdShare
    intent: Share a trace publicly
    question: How do I generate a public link to share a trace?
  - id: postApiTraceIdUnshare
    intent: Remove a trace's public link
    question: Can I revoke a public link to a trace?
  - id: postApiTraceSearch
    intent: Search traces in the legacy /api endpoint
    question: Can I search traces through the older /api traces endpoint?
  - id: postApiTracesSearch
    intent: Search traces in the v1 traces search
    question: How do I find traces in a project with the v1 traces search?
  - id: getApiTracesFacets
    intent: Discover values for trace filter fields
    question: What values can I filter traces by?
  - id: getApiTracesByTraceIdTranscript
    intent: Get a coding-agent transcript for a trace
    question: What did the coding agent do in a trace, step by step?
  - id: patchApiTracesByTraceIdMetadata
    intent: Update a trace's metadata
    question: Can I add or change metadata on a trace after it's created?
  phrasing_ops: 9
  slug: langwatch-traces-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Triggers API from LangWatch — 2 operation(s) for triggers.
  name: LangWatch Triggers API
  phrasing_intents:
  - id: getApiTriggers
    intent: List automations
    question: Which automations are set up in my project?
  - id: postApiTriggers
    intent: Create an automation
    question: How do I create a new automation that sends an alert on a metric?
  - id: getApiTriggersById
    intent: Get an automation
    question: What are the settings of one automation?
  - id: patchApiTriggersById
    intent: Update an automation
    question: How do I pause or resume an automation?
  - id: deleteApiTriggersById
    intent: Delete an automation
    question: How do I delete an automation?
  - id: getApiTriggersByIdFires
    intent: List an automation's fires
    question: What has an automation fired on recently?
  - id: postApiTriggersByIdEnable
    intent: Resume a paused automation
    question: How do I make a paused report go back on schedule?
  - id: postApiTriggersByIdDisable
    intent: Pause an automation
    question: How do I pause a report so it stops claiming its schedule?
  phrasing_ops: 11
  slug: langwatch-triggers-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Workflows API from LangWatch — 2 operation(s) for workflows.
  name: LangWatch Workflows API
  phrasing_intents:
  - id: postApiWorkflowsByIdEvaluate
    intent: Evaluate a workflow version against a dataset
    question: How do I run an evaluation of a workflow's committed version?
  - id: getApiWorkflows
    intent: List non-archived workflows
    question: Which workflows are available in my project?
  - id: getApiWorkflowsById
    intent: Get a workflow
    question: How do I fetch one workflow by its ID?
  - id: patchApiWorkflowsById
    intent: Update a workflow's metadata
    question: Can I rename a workflow or change its icon?
  - id: deleteApiWorkflowsById
    intent: Archive a workflow
    question: How do I archive a workflow?
  - id: postApiOptimizationByWorkflowIdByVersionId
    intent: Run a pinned workflow version (legacy)
    question: Is there an older path for running a pinned version of an Optimization Studio workflow?
  - id: postApiWorkflowsByWorkflowIdRun
    intent: Run a workflow synchronously
    question: How do I run an Optimization Studio workflow and get its output right away?
  - id: postApiWorkflowsByWorkflowIdByVersionIdRun
    intent: Run a pinned workflow version synchronously
    question: Can I run a specific version of an Optimization Studio workflow and keep getting the same version?
  phrasing_ops: 8
  slug: langwatch-workflows-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Admin API from LangWatch — 2 operation(s) for admin.
  name: LangWatch Admin API
  phrasing_intents:
  - id: startAdminImpersonation
    intent: Start admin impersonation
    question: How do I log in as another user as an admin?
  - id: stopAdminImpersonation
    intent: Stop admin impersonation
    question: How do I stop impersonating a user?
  - id: runAdminOperation
    intent: Run an admin operation
    question: How do I run an admin operation on a resource?
  phrasing_ops: 3
  slug: langwatch-admin-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Agent Cache API from LangWatch — 2 operation(s) for agent cache.
  name: LangWatch Agent Cache API
  phrasing_intents:
  - id: getApiAgentCacheByName
    intent: Read an agent cache entry
    question: How do I read a cached value for an agent?
  - id: putApiAgentCacheByName
    intent: Store an agent cache entry
    question: How do I store a value in the agent cache?
  - id: deleteApiAgentCacheByName
    intent: Delete an agent cache entry
    question: How do I remove an entry from the agent cache?
  - id: postApiAgentCacheByNameClaim
    intent: Store a cached value only if the name is free
    question: How do I store a cached value only when the name is still free?
  phrasing_ops: 4
  slug: langwatch-agent-cache-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Analytics / LangWatchQL API from LangWatch — 8 operation(s) for analytics / langwatchql.
  name: LangWatch Analytics / LangWatchQL API
  phrasing_intents:
  - id: getApiV1ProjectsByProjectIdAnalyticsDashboardWidgets
    intent: List dashboard widgets
    question: Which saved LangWatchQL charts and workbench charts are in my project?
  - id: postApiV1ProjectsByProjectIdAnalyticsDashboardWidgets
    intent: Save a saved query as a dashboard widget
    question: How do I turn a saved LangWatchQL query into a widget on my dashboard?
  - id: getApiV1ProjectsByProjectIdAnalyticsDashboardWidgetsByWidgetId
    intent: Get a dashboard widget
    question: What queries does a saved dashboard widget run?
  - id: patchApiV1ProjectsByProjectIdAnalyticsDashboardWidgetsByWidgetId
    intent: Update a dashboard widget
    question: Can I rename a dashboard widget or change its queries?
  - id: deleteApiV1ProjectsByProjectIdAnalyticsDashboardWidgetsByWidgetId
    intent: Delete a dashboard widget
    question: How do I remove a dashboard widget from my project?
  - id: postApiV1ProjectsByProjectIdAnalyticsDashboardWidgetsByWidgetIdDashboard
    intent: Add a widget to a dashboard
    question: How do I place a saved widget on a dashboard?
  - id: getApiV1ProjectsByProjectIdAnalyticsBoards
    intent: List Dashboards boards
    question: Which boards are in my project's Dashboards area?
  - id: getApiV1ProjectsByProjectIdAnalyticsBoardsByBoardId
    intent: Get a Dashboards board
    question: What does one Dashboards board contain?
  phrasing_ops: 15
  slug: langwatch-analytics-langwatchql-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  conformant_ops: 0
  description: The Auth API from LangWatch — 25 operation(s) for auth.
  name: LangWatch Auth API
  phrasing_intents:
  - id: startCliDeviceCode
    intent: Start a device code login for the CLI
    question: How do I sign in to the LangWatch CLI with a device code?
  - id: exchangeCliDeviceCode
    intent: Exchange a device code for a CLI session
    question: How do I turn a device code into a CLI session?
  - id: refreshCliDeviceSession
    intent: Refresh an expired CLI device session
    question: How do I keep a CLI device session alive after it expires?
  - id: lookupCliDeviceCode
    intent: Look up a CLI device code by user code
    question: Has a user code been used to sign in to the CLI yet?
  - id: approveCliDeviceCode
    intent: Approve a CLI device code
    question: How do I approve a pending CLI device login?
  - id: denyCliDeviceCode
    intent: Deny a CLI device code
    question: How do I reject a CLI device code login?
  - id: endCliDeviceSession
    intent: End a CLI device session
    question: How do I sign out of the CLI?
  - id: watchCliDeviceApproval
    intent: Watch a CLI device code approval
    question: Is my CLI device code approved yet?
  phrasing_ops: 26
  slug: langwatch-auth-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Browser telemetry API from LangWatch — 1 operation(s) for browser telemetry.
  name: LangWatch Browser telemetry API
  phrasing_intents:
  - id: ingestBrowserTraces
    intent: Report browser traces from the LangWatch app
    question: How does the LangWatch app send its own browser traces?
  phrasing_ops: 1
  slug: langwatch-browser-telemetry-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Bug Reports API from LangWatch — 1 operation(s) for bug reports.
  name: LangWatch Bug Reports API
  phrasing_intents:
  - id: submitBugReport
    intent: File a bug report from a coding agent
    question: How do I report a bug my agent found while running?
  phrasing_ops: 1
  slug: langwatch-bug-reports-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Checkup API from LangWatch — 2 operation(s) for checkup.
  name: LangWatch Checkup API
  phrasing_intents:
  - id: getApiCheckup
    intent: Run the free checks of a self-hosted install
    question: How do I run the free checks of my self-hosted LangWatch install?
  - id: postApiCheckupRun
    intent: Run the checks that open a connection or spend money
    question: How do I run the egress and paid checks of a self-hosted install?
  phrasing_ops: 2
  slug: langwatch-checkup-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Coding Agent API from LangWatch — 3 operation(s) for coding agent.
  name: LangWatch Coding Agent API
  phrasing_intents:
  - id: getApiCodingAgentSessionsBySessionIdEvents
    intent: List events from a coding agent session
    question: What did my coding agent do in a session, like model calls and tool runs?
  - id: getApiCodingAgentPullRequestUsage
    intent: Get coding agent usage for a personal project PR
    question: How much did my personal LangWatch account spend on coding agent usage for a pull request?
  - id: getPullRequestUsage
    intent: Get coding agent usage for an org PR
    question: How much did my organization's pull request cost on the coding agent?
  phrasing_ops: 3
  slug: langwatch-coding-agent-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Datasets API from LangWatch — 1 operation(s) for datasets.
  name: LangWatch Datasets API
  phrasing_intents:
  - id: postApiDatasetEvaluate
    intent: Evaluate a saved dataset
    question: How do I run an evaluator against a saved dataset?
  phrasing_ops: 1
  slug: langwatch-datasets-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Elevenlabs API from LangWatch — 1 operation(s) for elevenlabs.
  name: LangWatch Elevenlabs API
  phrasing_intents:
  - id: receiveElevenLabsWebhook
    intent: Receive ElevenLabs webhook events
    question: How do I get ElevenLabs webhook events into LangWatch?
  phrasing_ops: 1
  slug: langwatch-elevenlabs-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  conformant_ops: 1
  description: The Evaluations API from LangWatch — 5 operation(s) for evaluations.
  name: LangWatch Evaluations API
  phrasing_intents:
  - id: getApiEvaluationsList
    intent: List built-in evaluators
    question: Which built-in evaluators does the evaluation server ship with?
  - id: postApiEvaluationsByEvaluatorEvaluate
    intent: Score one input with an evaluator
    question: How do I score a single input with an evaluator?
  - id: postApiEvaluationsByEvaluatorBySubpathEvaluate
    intent: Score one input with a namespaced evaluator
    question: Can I run a two-segment evaluator like ragas/faithfulness in a namespaced way?
  - id: postApiGuardrailsByEvaluatorEvaluate
    intent: Run an evaluator as a guardrail
    question: How do I run an evaluator inline and gate on one boolean?
  - id: postApiEvaluationsBatchLogResults
    intent: Report batch evaluation results
    question: How do I report the rows of a batch evaluation so scores show up in the app?
  phrasing_ops: 5
  slug: langwatch-evaluations-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Events API from LangWatch — 2 operation(s) for events.
  name: LangWatch Events API
  phrasing_intents:
  - id: postApiEventsTrack
    intent: Record a user event on a trace
    question: How do I record a thumbs up or down on a trace?
  - id: postApiTrackEvent
    intent: Record a customer event on a trace (legacy)
    question: Is the legacy /api/track_event still supported for customer events?
  phrasing_ops: 2
  slug: langwatch-events-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Experiments API from LangWatch — 11 operation(s) for experiments.
  name: LangWatch Experiments API
  phrasing_intents:
  - id: postApiExperimentsBySlugRun
    intent: Run a saved experiment
    question: How do I kick off a saved experiment by its slug?
  - id: getApiExperimentsRuns
    intent: List an experiment's runs
    question: Which runs have been run for an experiment?
  - id: getApiExperimentsRunsByRunId
    intent: Poll an experiment run
    question: How far along is a particular experiment run?
  - id: getApiExperimentsRunsByRunIdResults
    intent: Read an experiment run's results
    question: What did each dataset row predict in an experiment run?
  - id: getApiExperimentsBySlugWorkbenchState
    intent: Read an experiment's setup
    question: What datasets, targets and evaluators does an experiment use?
  - id: putApiExperimentsBySlugWorkbenchState
    intent: Save an experiment's setup
    question: How do I save the datasets, targets and evaluators of an experiment?
  - id: getApiExperimentsBySlugVersions
    intent: List an experiment's versions
    question: What versions of an experiment's setup have been saved?
  - id: postApiExperimentsBySlugVersionsByVersionRestore
    intent: Restore an experiment version
    question: How do I bring an experiment back to an earlier setup?
  phrasing_ops: 13
  slug: langwatch-experiments-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Files API from LangWatch — 3 operation(s) for files.
  name: LangWatch Files API
  phrasing_intents:
  - id: readNamedProjectStoredObjectBytes
    intent: Read a stored object's bytes by filename
    question: How do I download a specific file stored in a project?
  - id: readProjectStoredObjectBytes
    intent: Read a stored object's bytes
    question: How do I get the bytes of a stored object in a project?
  - id: readStoredObjectBytes
    intent: Read stored object bytes
    question: How do I fetch the bytes of a stored object?
  phrasing_ops: 3
  slug: langwatch-files-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Gateway API from LangWatch — 14 operation(s) for gateway.
  name: LangWatch Gateway API
  phrasing_intents:
  - id: getApiGatewayV1VirtualKeys
    intent: List virtual keys
    question: Which virtual keys can my API key see?
  - id: postApiGatewayV1VirtualKeys
    intent: Create a virtual key
    question: How do I mint a new virtual key for a service account?
  - id: getApiGatewayV1VirtualKeysById
    intent: Get a virtual key
    question: What scopes and expiry does a specific virtual key have?
  - id: patchApiGatewayV1VirtualKeysById
    intent: Update a virtual key
    question: Can I change the scopes or expiry of an existing virtual key?
  - id: getApiGatewayV1VirtualKeysByIdSpend
    intent: Read a virtual key's spend
    question: How much has a virtual key spent this month?
  - id: postApiGatewayV1VirtualKeysByIdRotate
    intent: Rotate a virtual key's secret
    question: How do I rotate an existing virtual key's secret?
  - id: postApiGatewayV1VirtualKeysByIdDisable
    intent: Disable a virtual key
    question: How do I temporarily stop a virtual key from being used?
  - id: postApiGatewayV1VirtualKeysByIdEnable
    intent: Enable a virtual key
    question: How do I turn a disabled virtual key back on?
  phrasing_ops: 24
  slug: langwatch-gateway-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Gateway Spend API from LangWatch — 4 operation(s) for gateway spend.
  name: LangWatch Gateway Spend API
  phrasing_intents:
  - id: getApiGatewayV1SpendSummaries
    intent: Summarize spend by dimension
    question: How much did my team spend on the API gateway last month?
  - id: getApiGatewayV1SpendEvents
    intent: List per-request spend events
    question: What exactly was charged for each request in a window?
  - id: getApiGatewayV1EndUsersByIdSpend
    intent: Get one end user's spend
    question: How much has a particular end user spent?
  - id: postApiGatewayV1SpendEventsReplay
    intent: Replay spend events to an endpoint
    question: Can I re-deliver spent events to a downstream biller?
  phrasing_ops: 4
  slug: langwatch-gateway-spend-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Governance / Ingestion Templates API from LangWatch — 5 operation(s) for governance / ingestion templates.
  name: LangWatch Governance / Ingestion Templates API
  phrasing_intents:
  - id: getApiGovernanceIngestionTemplates
    intent: List ingestion templates
    question: Which ingestion templates are available to my organization?
  - id: postApiGovernanceIngestionTemplates
    intent: Create an ingestion template
    question: How do I create a new ingestion template for my organization?
  - id: getApiGovernanceIngestionTemplatesAdmin
    intent: List ingestion templates with OTTL
    question: Can I see the OTTL rules for every ingestion template?
  - id: getApiGovernanceIngestionTemplatesById
    intent: Get an ingestion template
    question: What source type and rules does a specific ingestion template have?
  - id: deleteApiGovernanceIngestionTemplatesById
    intent: Archive an ingestion template
    question: How do I archive an ingestion template I no longer use?
  - id: patchApiGovernanceIngestionTemplatesByIdOttlRules
    intent: Replace an ingestion template's OTTL
    question: Can I edit the OTTL rules on an ingestion template?
  - id: postApiGovernanceIngestionTemplatesClone
    intent: Clone a platform ingestion template
    question: How do I copy a platform-published ingestion template into my org?
  phrasing_ops: 7
  slug: langwatch-governance-ingestion-templates-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Grants API from LangWatch — 2 operation(s) for grants.
  name: LangWatch Grants API
  phrasing_intents:
  - id: listGrants
    intent: List role grants
    question: Which users, groups or API keys hold which roles in my organization?
  - id: createGrant
    intent: Grant a role to a principal
    question: How do I give a user admin access to a project?
  - id: getGrant
    intent: Get a grant
    question: What role and scope does a specific grant confer?
  - id: updateGrant
    intent: Change a grant's role
    question: How do I downgrade a user's role on a project?
  - id: revokeGrant
    intent: Revoke a grant
    question: How do I take away a user's access to a project?
  phrasing_ops: 5
  slug: langwatch-grants-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Groups API from LangWatch — 6 operation(s) for groups.
  name: LangWatch Groups API
  phrasing_intents:
  - id: getApiGroups
    intent: List user groups
    question: Which user groups exist in my organization?
  - id: postApiGroups
    intent: Create a user group
    question: How do I create a new group of users?
  - id: getApiGroupsById
    intent: Get a user group with its members and bindings
    question: What members and role bindings does a particular group have?
  - id: patchApiGroupsById
    intent: Rename a user group
    question: How do I rename an existing group?
  - id: deleteApiGroupsById
    intent: Delete a user group
    question: How do I delete a group I no longer need?
  - id: getApiGroupsByIdMembers
    intent: List a group's members
    question: Who are the members of a given group?
  - id: postApiGroupsByIdMembers
    intent: Add a user to a group
    question: How do I add a user to an existing group?
  - id: deleteApiGroupsByIdMembersByUserId
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 11
  slug: langwatch-groups-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Instant Evals API from LangWatch — 6 operation(s) for instant evals.
  name: LangWatch Instant Evals API
  phrasing_intents:
  - id: createInstantEvalRun
    intent: Start an instant eval run
    question: How do I judge a SQL statement against my eval functions in one go?
  - id: listInstantEvalRuns
    intent: List instant eval runs
    question: Which instant eval runs have I started in LangWatch?
  - id: estimateInstantEvalRun
    intent: Estimate the cost of an instant eval run
    question: How much will it cost to score a million traces in an instant eval run?
  - id: getInstantEvalRun
    intent: Get an instant eval run
    question: How far along is a particular instant eval run?
  - id: cancelInstantEvalRun
    intent: Cancel an instant eval run
    question: Can I stop an eval run that is still running?
  - id: listInstantEvalRunResults
    intent: Read an eval run's judgements
    question: What did each row of an eval run judge?
  - id: sampleInstantEvalRun
    intent: Preview a few rows of an eval run
    question: Can I see a few rows of an eval run with their verdicts without reading the whole thing?
  phrasing_ops: 7
  slug: langwatch-instant-evals-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Internal API from LangWatch — 3 operation(s) for internal.
  name: LangWatch Internal API
  phrasing_intents:
  - id: ingestTurnResult
    intent: Record the result of a turn in a conversation
    question: How do I report that a turn in a conversation failed?
  - id: revokeWorkerSessionKey
    intent: Revoke a worker session key
    question: How do I invalidate a worker's session key?
  - id: streamRelayFrames
    intent: Stream frames to the relay
    question: How do I send frames to the Langy relay?
  phrasing_ops: 3
  slug: langwatch-internal-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Invites API from LangWatch — 2 operation(s) for invites.
  name: LangWatch Invites API
  phrasing_intents:
  - id: listOrganizationInvites
    intent: List pending organization invites
    question: Who has been invited to my organization and which invites are still pending?
  - id: createOrganizationInvites
    intent: Invite people to the organization
    question: How do I invite several people to my organization at once?
  - id: revokeOrganizationInvite
    intent: Revoke a pending organization invite
    question: How do I cancel an invitation that hasn't been accepted yet?
  phrasing_ops: 3
  slug: langwatch-invites-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Langy API from LangWatch — 16 operation(s) for langy.
  name: LangWatch Langy API
  phrasing_intents:
  - id: startLangyConversationTurn
    intent: Start a Langy conversation turn
    question: How do I kick off a Langy conversation with a single turn?
  - id: continueLangyConversationTurn
    intent: Continue a Langy conversation turn
    question: How do I send another turn to an existing Langy conversation?
  - id: langyUiActionsDispatch
    intent: Dispatch a Langy UI action
    question: How do I trigger a Langy UI action from the command line?
  - id: langyUiActionsList
    intent: List Langy UI actions
    question: What actions can I dispatch through Langy's UI?
  - id: langyLocalWorkspace
    intent: Get the local workspace status
    question: What is the status of my local Langy workspace?
  - id: langyLocalCreateRequest
    intent: Record a local request
    question: How do I record a request made in my local Langy workspace?
  - id: langyLocalStartCall
    intent: Start a local Langy call
    question: How do I start a local call in Langy?
  - id: langyLocalReadCall
    intent: Read a local Langy call
    question: Has my local Langy call finished yet?
  phrasing_ops: 17
  slug: langwatch-langy-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Me API from LangWatch — 2 operation(s) for me.
  name: LangWatch Me API
  phrasing_intents:
  - id: getApiMeUsage
    intent: Get my personal AI usage
    question: How much have I spent on AI this month?
  - id: getApiMeProject
    intent: Get the project my API key belongs to
    question: Which project does my API key belong to?
  phrasing_ops: 2
  slug: langwatch-me-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Members API from LangWatch — 3 operation(s) for members.
  name: LangWatch Members API
  phrasing_intents:
  - id: listOrganizationMembers
    intent: List members of my organization
    question: Who are the members of my organization, including disabled ones?
  - id: getOrganizationMember
    intent: Get one organization member
    question: What role does a specific member hold in my organization?
  - id: updateOrganizationMember
    intent: Change a member's role or disable them
    question: How do I change a member's organization role?
  - id: removeOrganizationMember
    intent: Remove a member from the organization
    question: How do I remove someone from my organization?
  - id: getOrganizationMemberAccess
    intent: Break down a member's access
    question: What permissions does a member have across the organization?
  phrasing_ops: 5
  slug: langwatch-members-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Ops API from LangWatch — 1 operation(s) for ops.
  name: LangWatch Ops API
  phrasing_intents:
  - id: explainClickHouseQuery
    intent: Explain a ClickHouse query
    question: Can I get a human-readable explanation of a ClickHouse query?
  phrasing_ops: 1
  slug: langwatch-ops-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Organization API from LangWatch — 1 operation(s) for organization.
  name: LangWatch Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get the organization profile
    question: What is our organization's name, slug and support contact?
  - id: updateOrganization
    intent: Update the organization profile
    question: How do I change our organization's name or support contact?
  phrasing_ops: 2
  slug: langwatch-organization-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Organizations (Self-Hosted) API from LangWatch — 2 operation(s) for organizations (self-hosted).
  name: LangWatch Organizations (Self-Hosted) API
  phrasing_intents:
  - id: provisionOrganization
    intent: Provision a new organization
    question: How do I create a new organization with its first team and admin key?
  - id: listOrganizations
    intent: List organizations on the instance
    question: Which organizations does this LangWatch instance host?
  - id: getOrganizationById
    intent: Get an organization's provisioning summary
    question: What provisioning summary does a specific organization have?
  phrasing_ops: 3
  slug: langwatch-organizations-self-hosted-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Platform Health API from LangWatch — 2 operation(s) for platform health.
  name: LangWatch Platform Health API
  phrasing_intents:
  - id: getPlatformHealth
    intent: Check whether the platform is healthy
    question: Is the LangWatch platform up right now?
  - id: getPlatformHealthSubsystem
    intent: Check one subsystem's health
    question: Is a particular subsystem, like the indexing service, up?
  phrasing_ops: 2
  slug: langwatch-platform-health-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Query API from LangWatch — 3 operation(s) for query.
  name: LangWatch Query API
  phrasing_intents:
  - id: postApiV1Query
    intent: Run a LangWatchQL query
    question: How do I run a SQL-like query over my analytics views?
  - id: getApiV1QuerySchema
    intent: See the analytics query schema
    question: What analytics views and columns can I query?
  - id: getApiV1QueryReference
    intent: Compare LangWatchQL and trace filters
    question: Which query language answers which kind of question?
  phrasing_ops: 3
  slug: langwatch-query-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Role Bindings API from LangWatch — 2 operation(s) for role bindings.
  name: LangWatch Role Bindings API
  phrasing_intents:
  - id: listRoleBindings
    intent: List role bindings
    question: Who has what role in my organization?
  - id: createRoleBinding
    intent: Grant a role to a principal
    question: How do I give a user a role on a project?
  - id: updateRoleBinding
    intent: Change a role binding's role
    question: Can I change the role on an existing binding?
  - id: deleteRoleBinding
    intent: Revoke a role binding
    question: How do I take away a user's role?
  phrasing_ops: 4
  slug: langwatch-role-bindings-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Roles API from LangWatch — 3 operation(s) for roles.
  name: LangWatch Roles API
  phrasing_intents:
  - id: listRoles
    intent: List the organization's roles
    question: Which custom roles exist in my organization?
  - id: createRole
    intent: Create a custom role
    question: How do I create a custom role with its own set of permissions?
  - id: listRolePermissions
    intent: List the permission catalog
    question: What permissions can I use to build a custom role?
  - id: getRole
    intent: Get a role
    question: What permissions does a particular role grant?
  - id: updateRole
    intent: Update a custom role
    question: Can I change the permissions of an existing custom role?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I delete a custom role that is no longer used?
  phrasing_ops: 6
  slug: langwatch-roles-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Run Plans API from LangWatch — 4 operation(s) for run plans.
  name: LangWatch Run Plans API
  phrasing_intents:
  - id: listRunPlans
    intent: List run plans
    question: Which run plans exist in my project?
  - id: runRunPlan
    intent: Run a configuration under a run plan name
    question: How do I run a set of scenarios under a name?
  - id: getRunPlan
    intent: Get a run plan
    question: What does a particular run plan cover?
  - id: archiveRunPlan
    intent: Archive a run plan
    question: How do I archive a run plan so it stops showing up?
  - id: rerunRunPlan
    intent: Run a run plan again
    question: Can I rerun a run plan with its existing configuration?
  phrasing_ops: 5
  slug: langwatch-run-plans-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The SCIM API from LangWatch — 8 operation(s) for scim.
  name: LangWatch SCIM API
  phrasing_intents:
  - id: scimGetServiceProviderConfig
    intent: Get SCIM service provider config
    question: Which SCIM operations does this service support, like filtering and bulk?
  - id: scimListResourceTypes
    intent: List SCIM resource types
    question: What resources can SCIM provision, such as User and Group?
  - id: scimListSchemas
    intent: List SCIM resource schemas
    question: What attributes does a provisioned user have, per SCIM schema?
  - id: scimListUsers
    intent: List provisioned SCIM users
    question: Which members of my organization are provisioned as SCIM users?
  - id: scimCreateUser
    intent: Provision a SCIM user
    question: How do I add a new member to the organization through SCIM?
  - id: scimGetUser
    intent: Get a provisioned SCIM user
    question: What are the attributes of one provisioned SCIM user?
  - id: scimReplaceUser
    intent: Replace a provisioned user (whole resource)
    question: How do I sync a user's attributes to SCIM in one full write?
  - id: scimPatchUser
    intent: Update a provisioned SCIM user
    question: How do I deactivate a provisioned SCIM user?
  phrasing_ops: 16
  slug: langwatch-scim-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The SCIM Tokens API from LangWatch — 2 operation(s) for scim tokens.
  name: LangWatch SCIM Tokens API
  phrasing_intents:
  - id: listScimTokens
    intent: List SCIM bearer tokens
    question: Which SCIM tokens exist for my organization?
  - id: createScimToken
    intent: Create a SCIM bearer token
    question: How do I mint a SCIM bearer token for my identity provider?
  - id: revokeScimToken
    intent: Revoke a SCIM bearer token
    question: How do I revoke a SCIM token so it stops working?
  phrasing_ops: 3
  slug: langwatch-scim-tokens-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Slack connections API from LangWatch — 1 operation(s) for slack connections.
  name: LangWatch Slack connections API
  phrasing_intents:
  - id: getApiSlackConnections
    intent: List Slack connections available to a project
    question: Which Slack connections can my LangWatch project deliver through?
  phrasing_ops: 1
  slug: langwatch-slack-connections-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Stored Objects API from LangWatch — 3 operation(s) for stored objects.
  name: LangWatch Stored Objects API
  phrasing_intents:
  - id: createStoredObjectUpload
    intent: Start an upload for a stored object
    question: How do I upload a file to be stored and referenced later?
  - id: confirmStoredObjectUpload
    intent: Confirm a stored object upload
    question: How do I confirm an upload so the stored object is created?
  - id: getStoredObject
    intent: Get a stored object's capability
    question: How do I get a fresh capability to a stored object?
  - id: deleteStoredObject
    intent: Delete a stored object
    question: How do I delete a stored object?
  phrasing_ops: 4
  slug: langwatch-stored-objects-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Teams API from LangWatch — 5 operation(s) for teams.
  name: LangWatch Teams API
  phrasing_intents:
  - id: getApiTeams
    intent: List my organization's teams
    question: Which teams exist in my organization?
  - id: postApiTeams
    intent: Create a team
    question: How do I group projects and members under a team?
  - id: getApiTeamsById
    intent: Get a team
    question: What is the name and details of one team?
  - id: patchApiTeamsById
    intent: Rename a team
    question: Can I change the name of a team?
  - id: deleteApiTeamsById
    intent: Archive a team
    question: How do I archive a team instead of deleting it?
  - id: getApiTeamsByIdMembers
    intent: List the members of a team
    question: Who are the members of a given team?
  - id: postApiTeamsByIdMembers
    intent: Add a member to a team
    question: How do I add a user to a team?
  - id: deleteApiTeamsByIdMembersByUserId
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  phrasing_ops: 9
  slug: langwatch-teams-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Test Suites API from LangWatch — 3 operation(s) for test suites.
  name: LangWatch Test Suites API
  phrasing_intents:
  - id: listTestSuites
    intent: List test suites
    question: Which test suites exist in my project?
  - id: createTestSuite
    intent: Create a test suite
    question: How do I create a new test suite?
  - id: getTestSuite
    intent: Read a test suite
    question: What scenarios are filed into a test suite?
  - id: updateTestSuite
    intent: Update a test suite
    question: How do I rename a test suite?
  - id: archiveTestSuite
    intent: Archive a test suite
    question: How do I archive a test suite?
  - id: runTestSuite
    intent: Run a test suite against targets
    question: How do I run every scenario in a test suite against a set of targets?
  phrasing_ops: 6
  slug: langwatch-test-suites-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The User Avatar API from LangWatch — 1 operation(s) for user avatar.
  name: LangWatch User Avatar API
  phrasing_intents:
  - id: readUserAvatarBytes
    intent: Get a user avatar image
    question: How do I download a user's avatar image?
  phrasing_ops: 1
  slug: langwatch-user-avatar-api
- baseURL: https://app.langwatch.ai
  baseurl_source: spec
  description: The Webhooks API from LangWatch — 10 operation(s) for webhooks.
  name: LangWatch Webhooks API
  phrasing_intents:
  - id: receiveStripeWebhook
    intent: Receive Stripe webhook events
    question: How do I receive Stripe payment events through LangWatch webhooks?
  - id: postApiWebhooksV1Endpoints
    intent: Create a webhook endpoint
    question: How do I send events to an HTTP URL when something happens?
  - id: getApiWebhooksV1Endpoints
    intent: List webhook endpoints
    question: What webhook endpoints have I set up?
  - id: getApiWebhooksV1EndpointsById
    intent: Get a webhook endpoint
    question: What URL and events does a particular webhook endpoint subscribe to?
  - id: patchApiWebhooksV1EndpointsById
    intent: Update a webhook endpoint
    question: How do I change the URL a webhook endpoint sends to?
  - id: deleteApiWebhooksV1EndpointsById
    intent: Archive a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: postApiWebhooksV1EndpointsByIdRollSecret
    intent: Roll a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: postApiWebhooksV1EndpointsByIdTest
    intent: Send a test event to a webhook endpoint
    question: How do I check that my webhook endpoint actually receives events?
  phrasing_ops: 13
  slug: langwatch-webhooks-api
artifact_total: 117
collections:
- collection_type: open
  name: LangWatch Agents API
  slug: open-langwatch-agents-api
- collection_type: open
  name: LangWatch Agents Analytics API
  slug: open-langwatch-analytics-api
- collection_type: open
  name: LangWatch Agents Annotations API
  slug: open-langwatch-annotations-api
- collection_type: open
  name: LangWatch Agents Api Keys API
  slug: open-langwatch-api-keys-api
- collection_type: open
  name: LangWatch Agents Budgets API
  slug: open-langwatch-budgets-api
- collection_type: open
  name: LangWatch Agents Cache Rules API
  slug: open-langwatch-cache-rules-api
- collection_type: open
  name: LangWatch Agents Dashboards API
  slug: open-langwatch-dashboards-api
- collection_type: open
  name: LangWatch Agents Dataset API
  slug: open-langwatch-dataset-api
- collection_type: open
  name: LangWatch Agents Evaluations V3 API
  slug: open-langwatch-evaluations-v3-api
- collection_type: open
  name: LangWatch Agents Evaluators API
  slug: open-langwatch-evaluators-api
- collection_type: open
  name: LangWatch Agents Graphs API
  slug: open-langwatch-graphs-api
- collection_type: open
  name: LangWatch Agents LangWatch API API
  slug: open-langwatch-langwatch-api-api
- collection_type: open
  name: LangWatch Agents Model Defaults API
  slug: open-langwatch-model-defaults-api
- collection_type: open
  name: LangWatch Agents Model Providers API
  slug: open-langwatch-model-providers-api
- collection_type: open
  name: LangWatch Agents Monitors API
  slug: open-langwatch-monitors-api
- collection_type: open
  name: LangWatch Agents Projects API
  slug: open-langwatch-projects-api
- collection_type: open
  name: LangWatch Agents Prompts API
  slug: open-langwatch-prompts-api
- collection_type: open
  name: LangWatch Agents Providers API
  slug: open-langwatch-providers-api
- collection_type: open
  name: LangWatch Agents Scenario Events API
  slug: open-langwatch-scenario-events-api
- collection_type: open
  name: LangWatch Agents Scenarios API
  slug: open-langwatch-scenarios-api
- collection_type: open
  name: LangWatch Agents Secrets API
  slug: open-langwatch-secrets-api
- collection_type: open
  name: LangWatch Agents Simulation Runs API
  slug: open-langwatch-simulation-runs-api
- collection_type: open
  name: LangWatch Agents Suites API
  slug: open-langwatch-suites-api
- collection_type: open
  name: LangWatch Agents Trace API
  slug: open-langwatch-trace-api
- collection_type: open
  name: LangWatch Agents Traces API
  slug: open-langwatch-traces-api
- collection_type: open
  name: LangWatch Agents Triggers API
  slug: open-langwatch-triggers-api
- collection_type: open
  name: LangWatch Agents Virtual Keys API
  slug: open-langwatch-virtual-keys-api
- collection_type: open
  name: LangWatch Agents Workflows API
  slug: open-langwatch-workflows-api
- collection_type: open
  name: LangWatch API
  slug: open-langwatch
common:
- group: company
  title: ''
  type: Website
  url: https://www.langwatch.ai/
- group: other
  href: https://artifacts.apis.io/langwatch/capabilities/langwatch-capability-edges.yml
  title: LangWatch Business Capability Map
  type: CapabilityMap
  url: capabilities/langwatch-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/langwatch/langwatch/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/langwatch/langwatch/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/langwatch/langwatch/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/langwatch/langwatch/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/langwatch/agentic-access/langwatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langwatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langwatch/security/langwatch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/langwatch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/langwatch/security/langwatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langwatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langwatch/authentication/langwatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langwatch-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://langwatch.ai
- group: docs
  title: ''
  type: Documentation
  url: https://langwatch.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://langwatch.ai/docs/integration/quickstart
- group: docs
  title: API Reference
  type: Documentation
  url: https://langwatch.ai/docs/api-reference
- group: docs
  href: https://artifacts.apis.io/langwatch/openapi/_original/langwatch-openapi.json
  title: Canonical OpenAPI 3.1 spec
  type: OpenAPI
  url: openapi/_original/langwatch-openapi.json
- group: other
  title: LangWatch Cloud Dashboard
  type: Application
  url: https://app.langwatch.ai
- group: start
  title: ''
  type: Signup
  url: https://app.langwatch.ai/auth/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://langwatch.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/langwatch/plans/langwatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langwatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langwatch/rate-limits/langwatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langwatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langwatch/finops/langwatch-finops.yml
  title: ''
  type: FinOps
  url: finops/langwatch-finops.yml
- group: docs
  title: Self-Hosting Overview
  type: Documentation
  url: https://langwatch.ai/docs/self-hosting/overview
- group: docs
  title: Observability
  type: Documentation
  url: https://langwatch.ai/docs/observability
- group: docs
  title: Evaluations
  type: Documentation
  url: https://langwatch.ai/docs/evaluations
- group: docs
  title: Prompt Management
  type: Documentation
  url: https://langwatch.ai/docs/prompt-management
- group: docs
  title: Agent Simulations
  type: Documentation
  url: https://langwatch.ai/docs/simulations
- group: docs
  title: LLM Index (llms.txt)
  type: Documentation
  url: https://langwatch.ai/docs/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/langwatch
- group: build
  title: LangWatch Monorepo
  type: SourceCode
  url: https://github.com/langwatch/langwatch
- group: build
  title: scenario — Agent Testing Framework
  type: SourceCode
  url: https://github.com/langwatch/scenario
- group: build
  title: better-agents — Standards for Building Agents
  type: SourceCode
  url: https://github.com/langwatch/better-agents
- group: build
  title: langevals — Evaluator Aggregation Platform
  type: SourceCode
  url: https://github.com/langwatch/langevals
- group: build
  title: cookbooks — Example Notebooks
  type: SourceCode
  url: https://github.com/langwatch/cookbooks
- group: build
  title: skills — Reusable Agent Skills
  type: SourceCode
  url: https://github.com/langwatch/skills
- group: build
  title: Python SDK (PyPI — `langwatch`)
  type: SDKs
  url: https://pypi.org/project/langwatch/
- group: build
  title: TypeScript SDK (npm — `langwatch`)
  type: SDKs
  url: https://www.npmjs.com/package/langwatch
- group: docs
  title: LangWatch MCP Server (`@langwatch/mcp-server`)
  type: Documentation
  url: https://www.npmjs.com/package/@langwatch/mcp-server
- group: commercial
  title: Apache-2.0 (core); `ee/` modules commercial
  type: License
  url: https://github.com/langwatch/langwatch/blob/main/LICENSE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://langwatch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://langwatch.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://langwatch.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://langwatch.ai/docs/changelog
- group: operate
  title: Discord Community
  type: Forums
  url: https://discord.gg/langwatch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/langwatch
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/langwatchai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@langwatch
- group: commercial
  href: https://artifacts.apis.io/langwatch/terms/langwatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/langwatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/langwatch/eligibility/langwatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/langwatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/langwatch/ai-preferences/langwatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/langwatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/langwatch/data-license/langwatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/langwatch-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/langwatch/agent-plugin
created: '2026-05-25'
description: LangWatch is an open-source LLM observability, evaluation, and AI agent testing platform. Built around OpenTelemetry-native tracing, LangWatch lets teams instrument LLM applications (LangChain, LangGraph, DSPy, OpenAI Agents, LiteLLM, Pydantic AI, CrewAI, AWS Bedrock, and more), run real-time and batch evaluations, version and deploy prompts, simulate multi-turn agent conversations against scripted scenarios and Judge Agents, manage labeled datasets, and govern model traffic through a virtual-key AI Gateway with budgets and semantic caching. The platform exposes a REST API at app.langwatch.ai, ships Python and TypeScript SDKs plus an MCP server, publishes the companion `scenario` agent-testing framework and `better-agents` standards, and runs on Apache-2.0 core (with `ee/` enterprise modules under commercial license) — deployable as LangWatch Cloud or self-hosted via Docker Compose, Helm, Kind, or full Kubernetes.
features:
- OpenTelemetry-native trace ingestion via Python and TypeScript SDKs and any OTel-compliant client
- Built-in evaluators — RAGAS, Azure Content Safety, OpenAI Moderation, PII, semantic similarity, language detection, LLM-as-Judge
- Real-time online monitors that score production traces against configured evaluators
- Batch experiments, suites, and DSPy-driven optimization workflows
- Prompt versioning with feature-flag-style deployment and `prompts/sync`/`restore`
- Multi-turn agent simulations with User Simulator and Judge Agents (open-source `scenario` framework)
- Collaborative annotation and labeling for domain experts and PMs
- Datasets — CSV upload, programmatic CRUD, trace-to-record conversion
- AI Gateway with OpenAI/Anthropic-compatible proxy, virtual keys, budgets, and semantic cache rules
- Open-source Apache-2.0 core, MIT-licensed SDKs, commercial `ee/` enterprise modules
- Self-hostable via Docker Compose, Helm, Kind, or full Kubernetes (PostgreSQL + Redis + ClickHouse + OpenSearch)
- LangWatch Cloud with three plans — Developer (free), Growth (EUR 59 / core-seat / month), Enterprise (custom)
- 14-day data retention on free tier, 30-day default on Growth, configurable on Enterprise
- MCP server (`@langwatch/mcp-server`) exposing observability, prompts, datasets, scenarios, and evaluator tools to Claude / Cursor / other MCP clients
- Integrations — OpenAI, Anthropic, Azure, AWS Bedrock, LiteLLM, LangChain, LangGraph, DSPy, OpenAI Agents, Pydantic AI, CrewAI, Autogen, Haystack
- '`better-agents` standards repository for agent project scaffolding'
- SOC 2 / ISO 27001 reports and forward-deployed engineering available under Enterprise tier
finops:
- has_sources: true
  method: derived
  name: LangWatch Finops
  primary_unit: core-seat
  service_category: ''
  slug: langwatch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langwatch.png
jsonld:
- class_count: 56
  name: Langwatch Context
  property_count: 0
  slug: langwatch-context
layout: provider
modified: '2026-09-16'
name: LangWatch
nav: Providers
network: true
overview: 'LangWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Agents API, Analytics API, Annotations API, and 59 more. Tagged areas include Artificial Intelligence, LLM, LLM Observability, LLM Evaluation, and Agent Testing.


  The LangWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LangWatch''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 44 more developer resources.'
plans:
- name: LangWatch Plans Pricing
  plan_count: 3
  slug: langwatch-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: LangWatch Rate Limits
  slug: langwatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: LangWatch API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 10
  slug: langwatch-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 55.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.84
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 13.6
    contract_quality: 68.7
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 62
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/langwatch/langwatch-2026-06-20T184318.png
security:
- kind: authentication
  name: LangWatch Authentication
  slug: langwatch-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LangWatch Domain Security
  slug: langwatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LangWatch Trust Center
  slug: langwatch-trust-center
  summary_line: ISO 27001, GDPR
slug: langwatch
tags:
- Artificial Intelligence
- LLM
- LLM Observability
- LLM Evaluation
- Agent Testing
- Agent Simulation
- Prompt Management
- Datasets
- Tracing
- OpenTelemetry
- AI Gateway
- DSPy
- LangChain
- Open Source
- MCP
- FinOps
website: https://www.langwatch.ai/
---
