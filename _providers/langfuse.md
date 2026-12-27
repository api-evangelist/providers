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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: half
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Langfuse Agentic Access
  operation_count: 130
  slug: langfuse-agentic-access
  summary_line: 130 operations · 66 acting
api_count: 2
apis:
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The BlobStorageIntegrations API from Langfuse — 2 operation(s) for blobstorageintegrations.
  name: Langfuse BlobStorageIntegrations API
  phrasing_intents:
  - id: blobStorageIntegrations_getBlobStorageIntegrations
    intent: List blob storage integrations
    question: Which blob storage integrations are configured for my organization?
  - id: blobStorageIntegrations_upsertBlobStorageIntegration
    intent: Configure a blob storage integration
    question: How do I export my Langfuse data to an S3 bucket?
  - id: blobStorageIntegrations_getBlobStorageIntegrationStatus
    intent: Check a blob storage integration's sync status
    question: Is my blob storage integration currently syncing?
  - id: blobStorageIntegrations_deleteBlobStorageIntegration
    intent: Delete a blob storage integration
    question: How do I remove a blob storage integration I no longer use?
  phrasing_ops: 4
  slug: langfuse-blobstorageintegrations-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Comments API from Langfuse — 2 operation(s) for comments.
  name: Langfuse Comments API
  phrasing_intents:
  - id: comments_create
    intent: Comment on a trace, observation, session or prompt
    question: Can I leave a comment on a trace?
  - id: comments_get
    intent: List comments on traces, observations, sessions or prompts
    question: Can I see all the comments left on a trace?
  - id: comments_get-by-id
    intent: Get one comment
    question: Can I fetch a single comment by its ID?
  phrasing_ops: 3
  slug: langfuse-comments-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The DatasetItems API from Langfuse — 2 operation(s) for datasetitems.
  name: Langfuse DatasetItems API
  phrasing_intents:
  - id: datasetItems_create
    intent: Add an item to a dataset
    question: How do I add a prompt and expected output to a dataset?
  - id: datasetItems_list
    intent: List items in a dataset
    question: What items are in a dataset?
  - id: datasetItems_get
    intent: Get a dataset item
    question: What input and expected output does a dataset item have?
  - id: datasetItems_delete
    intent: Delete a dataset item
    question: How do I remove a dataset item and its runs?
  phrasing_ops: 4
  slug: langfuse-datasetitems-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The DatasetRunItems API from Langfuse — 1 operation(s) for datasetrunitems.
  name: Langfuse DatasetRunItems API
  phrasing_intents:
  - id: datasetRunItems_create
    intent: Score an item in a dataset run
    question: How do I record that a model scored an item in a dataset run?
  - id: datasetRunItems_list
    intent: List items of a dataset run
    question: How do I see the items a dataset run scored?
  phrasing_ops: 2
  slug: langfuse-datasetrunitems-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Datasets API from Langfuse — 4 operation(s) for datasets.
  name: Langfuse Datasets API
  phrasing_intents:
  - id: datasets_list
    intent: List evaluation datasets
    question: Which evaluation datasets exist in my Langfuse project?
  - id: datasets_create
    intent: Create an evaluation dataset
    question: How do I create a new dataset for evaluating prompts?
  - id: datasets_get
    intent: Get an evaluation dataset
    question: What are the details of one dataset?
  - id: datasets_getRun
    intent: Get a dataset run and its items
    question: How do I see the items a dataset run produced?
  - id: datasets_deleteRun
    intent: Delete a dataset run
    question: Can I delete a dataset run and its items?
  - id: datasets_getRuns
    intent: List a dataset's runs
    question: Which runs have been run on a dataset?
  phrasing_ops: 6
  slug: langfuse-datasets-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Health API from Langfuse — 1 operation(s) for health.
  name: Langfuse Health API
  phrasing_intents:
  - id: health_health
    intent: Check API and database health
    question: Is the Langfuse API up?
  phrasing_ops: 1
  slug: langfuse-health-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Ingestion API from Langfuse — 1 operation(s) for ingestion.
  name: Langfuse Ingestion API
  phrasing_intents:
  - id: ingestion_batch
    intent: Ingest a batch of tracing events
    question: How do I send a batch of trace events to Langfuse for observability?
  phrasing_ops: 1
  slug: langfuse-ingestion-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The LegacyMetricsV1 API from Langfuse — 1 operation(s) for legacymetricsv1.
  name: Langfuse LegacyMetricsV1 API
  phrasing_intents:
  - id: legacy_metricsV1_metrics
    intent: Query legacy metrics
    question: Can I still run a legacy metrics query against my project?
  phrasing_ops: 1
  slug: langfuse-legacymetricsv1-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The LegacyObservationsV1 API from Langfuse — 2 operation(s) for legacyobservationsv1.
  name: Langfuse LegacyObservationsV1 API
  phrasing_intents:
  - id: legacy_observationsV1_get
    intent: Get a legacy observation
    question: How do I fetch a single event, span or generation by its observation ID?
  - id: legacy_observationsV1_getMany
    intent: List legacy observations
    question: Which events, spans or generations were logged in a trace?
  phrasing_ops: 2
  slug: langfuse-legacyobservationsv1-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The LegacyScoreV1 API from Langfuse — 2 operation(s) for legacyscorev1.
  name: Langfuse LegacyScoreV1 API
  phrasing_intents:
  - id: legacy_scoreV1_create
    intent: Score a trace or session
    question: How do I score a trace or session with a value?
  - id: legacy_scoreV1_delete
    intent: Delete a score
    question: How do I delete a score I added by mistake?
  phrasing_ops: 2
  slug: langfuse-legacyscorev1-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The LlmConnections API from Langfuse — 2 operation(s) for llmconnections.
  name: Langfuse LlmConnections API
  phrasing_intents:
  - id: llmConnections_list
    intent: List LLM connections
    question: Which LLM connections are configured in my Langfuse project?
  - id: llmConnections_upsert
    intent: Create or update an LLM connection
    question: How do I connect my own LLM gateway to Langfuse?
  - id: llmConnections_delete
    intent: Delete an LLM connection
    question: What happens to evaluators when I delete an LLM connection?
  phrasing_ops: 3
  slug: langfuse-llmconnections-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Media API from Langfuse — 2 operation(s) for media.
  name: Langfuse Media API
  phrasing_intents:
  - id: media_get
    intent: Get a media record
    question: How do I fetch a media record by its ID?
  - id: media_patch
    intent: Update a media record's upload details
    question: How do I record that a media file was uploaded?
  - id: media_getUploadUrl
    intent: Get a presigned upload URL for media
    question: How do I upload a media file for a trace or observation?
  phrasing_ops: 3
  slug: langfuse-media-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Metrics API from Langfuse — 1 operation(s) for metrics.
  name: Langfuse Metrics API
  phrasing_intents:
  - id: metrics_metrics
    intent: Query Langfuse metrics
    question: How do I pull observation-level metrics from Langfuse?
  phrasing_ops: 1
  slug: langfuse-metrics-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Models API from Langfuse — 2 operation(s) for models.
  name: Langfuse Models API
  phrasing_intents:
  - id: models_create
    intent: Create a model
    question: How do I add a custom model definition?
  - id: models_list
    intent: List models
    question: Which models are available for my project?
  - id: models_get
    intent: Get a model
    question: How do I look up one model definition?
  - id: models_delete
    intent: Delete a model
    question: How do I delete a custom model?
  phrasing_ops: 4
  slug: langfuse-models-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Observations API from Langfuse — 1 operation(s) for observations.
  name: Langfuse Observations API
  phrasing_intents:
  - id: observations_getMany
    intent: List observations in a trace
    question: How do I see all the steps a trace took?
  phrasing_ops: 1
  slug: langfuse-observations-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Organizations API from Langfuse — 4 operation(s) for organizations.
  name: Langfuse Organizations API
  phrasing_intents:
  - id: organizations_getOrganizationMemberships
    intent: List members of my organization
    question: Who are the members of the organization my API key belongs to?
  - id: organizations_updateOrganizationMembership
    intent: Add or change an organization member
    question: How do I add a new member to my organization?
  - id: organizations_deleteOrganizationMembership
    intent: Remove an organization member
    question: How do I remove someone from my organization?
  - id: organizations_getProjectMemberships
    intent: List members of a project
    question: Who has access to a particular project?
  - id: organizations_updateProjectMembership
    intent: Add or change a project member
    question: How do I add a user to a project?
  - id: organizations_deleteProjectMembership
    intent: Remove a project member
    question: How do I remove someone from a project?
  - id: organizations_getOrganizationProjects
    intent: List my organization's projects
    question: What projects exist in my organization?
  - id: organizations_getOrganizationApiKeys
    intent: List my organization's API keys
    question: Which API keys does my organization have?
  phrasing_ops: 8
  slug: langfuse-organizations-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Projects API from Langfuse — 4 operation(s) for projects.
  name: Langfuse Projects API
  phrasing_intents:
  - id: projects_get
    intent: List projects accessible to my key
    question: Which Langfuse projects can my current API key access?
  - id: projects_create
    intent: Create a new project
    question: How do I create a new Langfuse project?
  - id: projects_update
    intent: Update a project's name or retention
    question: Can I rename an existing project?
  - id: projects_delete
    intent: Delete a project
    question: How do I delete a Langfuse project?
  - id: projects_getApiKeys
    intent: List a project's API keys
    question: What API keys exist for my project?
  - id: projects_createApiKey
    intent: Create an API key for a project
    question: How do I generate a new API key for a project?
  - id: projects_deleteApiKey
    intent: Revoke a project API key
    question: How do I revoke a project's API key?
  phrasing_ops: 7
  slug: langfuse-projects-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Prompts API from Langfuse — 2 operation(s) for prompts.
  name: Langfuse Prompts API
  phrasing_intents:
  - id: prompts_get
    intent: Get a prompt version
    question: How do I fetch a specific version of a prompt by name?
  - id: prompts_delete
    intent: Delete prompt versions
    question: How do I delete a prompt's production version?
  - id: prompts_list
    intent: List prompt versions
    question: Which prompt versions exist in my project?
  - id: prompts_create
    intent: Create a new prompt version
    question: How do I add a new version to an existing prompt?
  phrasing_ops: 4
  slug: langfuse-prompts-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The PromptVersion API from Langfuse — 1 operation(s) for promptversion.
  name: Langfuse PromptVersion API
  phrasing_intents:
  - id: promptVersion_update
    intent: Update labels on a prompt version
    question: Can I change the labels on a specific version of a prompt?
  phrasing_ops: 1
  slug: langfuse-promptversion-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Scim API from Langfuse — 5 operation(s) for scim.
  name: Langfuse Scim API
  phrasing_intents:
  - id: scim_getServiceProviderConfig
    intent: Get the SCIM service provider configuration
    question: What SCIM capabilities does Langfuse support?
  - id: scim_getResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM support, like users or groups?
  - id: scim_getSchemas
    intent: List SCIM schemas
    question: What attribute schemas exist for provisioning users?
  - id: scim_listUsers
    intent: List users provisioned via SCIM
    question: Which users have been provisioned through SCIM?
  - id: scim_createUser
    intent: Provision a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: scim_getUser
    intent: Get a SCIM-provisioned user
    question: What details are stored for a SCIM-provisioned user?
  - id: scim_deleteUser
    intent: Remove a SCIM-provisioned user
    question: How do I deprovision a user from the organization?
  phrasing_ops: 7
  slug: langfuse-scim-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The ScoreConfigs API from Langfuse — 2 operation(s) for scoreconfigs.
  name: Langfuse ScoreConfigs API
  phrasing_intents:
  - id: scoreConfigs_create
    intent: Create a score configuration
    question: How do I define a new score config with categories?
  - id: scoreConfigs_get
    intent: List score configurations
    question: What score configurations are defined for my project?
  - id: scoreConfigs_get-by-id
    intent: Get a score configuration
    question: What categories and range does one score config have?
  - id: scoreConfigs_update
    intent: Update a score configuration
    question: Can I archive a score config I no longer use?
  phrasing_ops: 4
  slug: langfuse-scoreconfigs-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Scores API from Langfuse — 2 operation(s) for scores.
  name: Langfuse Scores API
  phrasing_intents:
  - id: scores_get-many
    intent: List scores across traces and sessions
    question: How do I pull back all the scores a trace received?
  - id: scores_get-by-id
    intent: Get one score
    question: How do I look up a single score by its ID?
  phrasing_ops: 2
  slug: langfuse-scores-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Sessions API from Langfuse — 2 operation(s) for sessions.
  name: Langfuse Sessions API
  phrasing_intents:
  - id: sessions_list
    intent: List sessions
    question: How do I list all sessions in a project?
  - id: sessions_get
    intent: Get a session
    question: How do I fetch one session by its ID?
  phrasing_ops: 2
  slug: langfuse-sessions-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Trace API from Langfuse — 2 operation(s) for trace.
  name: Langfuse Trace API
  phrasing_intents:
  - id: trace_get
    intent: Get a trace
    question: How do I fetch one trace by its ID?
  - id: trace_delete
    intent: Delete a trace
    question: How do I delete a single trace?
  - id: trace_list
    intent: List traces
    question: How do I list all traces for a user?
  - id: trace_deleteMultiple
    intent: Delete several traces at once
    question: How do I delete many traces in one request?
  phrasing_ops: 4
  slug: langfuse-trace-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The UnstableEvaluationRules API from Langfuse — 2 operation(s) for unstableevaluationrules.
  name: Langfuse UnstableEvaluationRules API
  phrasing_intents:
  - id: unstable_evaluationRules_create
    intent: Create an evaluation rule
    question: How do I start evaluating observations or experiments automatically?
  - id: unstable_evaluationRules_list
    intent: List evaluation rules in the project
    question: Which evaluation rules are set up in my project?
  - id: unstable_evaluationRules_get
    intent: Get an evaluation rule
    question: What evaluator and mapping does a specific evaluation rule use?
  - id: unstable_evaluationRules_update
    intent: Update an evaluation rule
    question: Can I change which evaluator an existing rule uses?
  - id: unstable_evaluationRules_delete
    intent: Delete an evaluation rule
    question: How do I stop live evaluation for a rule without deleting the evaluator?
  phrasing_ops: 5
  slug: langfuse-unstableevaluationrules-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The UnstableEvaluators API from Langfuse — 2 operation(s) for unstableevaluators.
  name: Langfuse UnstableEvaluators API
  phrasing_intents:
  - id: unstable_evaluators_create
    intent: Create an evaluator for scoring data
    question: How do I define how Langfuse scores my data?
  - id: unstable_evaluators_list
    intent: List evaluators available to my project
    question: Which evaluators can I use to score my data?
  - id: unstable_evaluators_get
    intent: Get one evaluator's prompt and settings
    question: What prompt and model does a specific evaluator use?
  phrasing_ops: 3
  slug: langfuse-unstableevaluators-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The EvaluationRules API from Langfuse — 2 operation(s) for evaluationrules.
  name: Langfuse Evaluation Rules API
  phrasing_intents:
  - id: evaluationRules_create
    intent: Create an evaluation rule
    question: How do I start evaluating incoming observations against my evaluators?
  - id: evaluationRules_list
    intent: List evaluation rules
    question: Which evaluation rules are set up for my observability data?
  - id: evaluationRules_get
    intent: Get an evaluation rule
    question: What filter and evaluators does a specific evaluation rule use?
  - id: evaluationRules_update
    intent: Update an evaluation rule
    question: Can I change the filter on an existing evaluation rule?
  - id: evaluationRules_delete
    intent: Delete an evaluation rule
    question: How do I remove an evaluation rule without deleting its evaluators or scores?
  phrasing_ops: 5
  slug: langfuse-evaluationrules-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Evaluators API from Langfuse — 3 operation(s) for evaluators.
  name: Langfuse Evaluators API
  phrasing_intents:
  - id: evaluators_create
    intent: Create an evaluator
    question: How do I define how Langfuse scores data?
  - id: evaluators_list
    intent: List evaluators in a project
    question: Which evaluators exist in my Langfuse project?
  - id: evaluators_get
    intent: Get an evaluator
    question: What definition and rules does a specific evaluator have?
  - id: evaluators_update
    intent: Update an evaluator
    question: How do I change an existing evaluator's definition?
  - id: evaluators_delete
    intent: Delete an evaluator
    question: Can I delete an evaluator and all its versions?
  - id: evaluators_listVersions
    intent: List an evaluator's version history
    question: What versions has an evaluator had?
  phrasing_ops: 6
  slug: langfuse-evaluators-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Experiments API from Langfuse — 2 operation(s) for experiments.
  name: Langfuse Experiments API
  phrasing_intents:
  - id: experiments_list
    intent: List experiments
    question: Which experiments have been run in my project?
  - id: experiments_listItems
    intent: List experiment items
    question: What inputs and outputs did each experiment item produce?
  phrasing_ops: 2
  slug: langfuse-experiments-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The Feedback API from Langfuse — 1 operation(s) for feedback.
  name: Langfuse Feedback API
  phrasing_intents:
  - id: feedback_submit
    intent: Submit user feedback about Langfuse
    question: How do I report a bug or suggest an improvement for a Langfuse skill or tool?
  phrasing_ops: 1
  slug: langfuse-feedback-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The UnstableDashboards API from Langfuse — 4 operation(s) for unstabledashboards.
  name: Langfuse Unstable Dashboards API
  phrasing_intents:
  - id: unstable_dashboards_list
    intent: List dashboards in a project
    question: Which dashboards exist in my Langfuse project?
  - id: unstable_dashboards_create
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: unstable_dashboards_get
    intent: Get a dashboard
    question: What are the name and definition of a dashboard?
  - id: unstable_dashboards_update
    intent: Update a dashboard
    question: Can I rename or change the filters of an existing dashboard?
  - id: unstable_dashboards_delete
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: unstable_dashboards_addPlacement
    intent: Add a tile to a dashboard
    question: How do I add a widget tile to a Langfuse dashboard grid?
  - id: unstable_dashboards_updatePlacement
    intent: Move or resize a dashboard tile
    question: Can I move a widget tile to a different position on a dashboard?
  - id: unstable_dashboards_deletePlacement
    intent: Remove a tile from a dashboard
    question: How do I remove a widget tile from a dashboard without deleting the widget?
  phrasing_ops: 8
  slug: langfuse-unstabledashboards-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The UnstableDashboardWidgets API from Langfuse — 2 operation(s) for unstabledashboardwidgets.
  name: Langfuse Unstable Dashboard Widgets API
  phrasing_intents:
  - id: unstable_dashboardWidgets_list
    intent: List dashboard widgets
    question: Which charts are defined as dashboard widgets in my project?
  - id: unstable_dashboardWidgets_create
    intent: Create a dashboard widget
    question: How do I create a standalone chart widget for a dashboard?
  - id: unstable_dashboardWidgets_get
    intent: Get a dashboard widget
    question: What view and metrics does a particular widget use?
  - id: unstable_dashboardWidgets_update
    intent: Update a dashboard widget
    question: Can I change the chart type of an existing widget?
  - id: unstable_dashboardWidgets_delete
    intent: Delete a dashboard widget
    question: How do I remove a widget I no longer use?
  phrasing_ops: 5
  slug: langfuse-unstabledashboardwidgets-api
- baseURL: https://cloud.langfuse.com/api/public
  baseurl_source: declared
  description: The UnstableSkills API from Langfuse — 4 operation(s) for unstableskills.
  name: Langfuse Unstable Skills API
  phrasing_intents:
  - id: unstable_skills_list
    intent: List skills with metadata and timestamps
    question: Which skills have a given tag?
  - id: unstable_skills_createVersion
    intent: Create a new skill version
    question: How do I upload a new version of a skill?
  - id: unstable_skills_get
    intent: Get a skill's metadata and files
    question: What does a skill contain, and which version is in production?
  - id: unstable_skills_update
    intent: Replace a skill's shared tags
    question: How do I change the tags on every version of a skill?
  - id: unstable_skills_getFileContents
    intent: Read skill file contents by hash
    question: How do I read the text of skill files from their SHA-256 hashes?
  - id: unstable_skills_setLabels
    intent: Move labels between skill versions
    question: How do I promote a skill version to production by moving its label?
  - id: unstable_skills_deleteVersion
    intent: Delete an immutable skill version
    question: How do I delete an old version of a skill?
  phrasing_ops: 7
  slug: langfuse-unstableskills-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The OrganizationModels API from Langfuse, for organizationmodels.
  name: Langfuse Organization Models API
  slug: langfuse-organizationmodels-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The Skills API from Langfuse, for skills.
  name: Langfuse Skills API
  slug: langfuse-skills-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The UnstableBillableUnits API from Langfuse, for unstablebillableunits.
  name: Langfuse Unstable Billable Units API
  slug: langfuse-unstablebillableunits-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The UnstableTopics API from Langfuse, for unstabletopics.
  name: Langfuse Unstable Topics API
  slug: langfuse-unstabletopics-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The Annotation Queues API from Langfuse, for annotation queues.
  name: Langfuse Annotation Queues API
  phrasing_intents:
  - id: annotationQueues_listQueues
    intent: List annotation queues
    question: Which annotation queues exist in my project?
  - id: annotationQueues_createQueue
    intent: Create an annotation queue
    question: How do I create a new queue for annotators to review?
  - id: annotationQueues_getQueue
    intent: Get an annotation queue
    question: What are the details of one annotation queue?
  - id: annotationQueues_listQueueItems
    intent: List items in an annotation queue
    question: What items are waiting in an annotation queue?
  - id: annotationQueues_createQueueItem
    intent: Add an item to an annotation queue
    question: How do I add a model output to an annotation queue?
  - id: annotationQueues_getQueueItem
    intent: Get an item from an annotation queue
    question: What is the current status of one annotation item?
  - id: annotationQueues_updateQueueItem
    intent: Update an annotation queue item
    question: Can I change the status of an item in an annotation queue?
  - id: annotationQueues_deleteQueueItem
    intent: Remove an item from an annotation queue
    question: How do I take an item out of an annotation queue?
  phrasing_ops: 10
  slug: langfuse-annotation-queues-api
- baseURL: https://cloud.langfuse.com
  baseurl_source: declared
  description: The Open Telemetry API from Langfuse, for open telemetry.
  name: Langfuse Open Telemetry API
  phrasing_intents:
  - id: opentelemetry_exportTraces
    intent: Ingest OpenTelemetry traces
    question: How do I send OpenTelemetry traces to Langfuse for observability?
  phrasing_ops: 1
  slug: langfuse-open-telemetry-api
artifact_total: 217
collections:
- collection_type: open
  name: langfuse AnnotationQueues API
  slug: open-langfuse-annotationqueues-api
- collection_type: open
  name: langfuse AnnotationQueues BlobStorageIntegrations API
  slug: open-langfuse-blobstorageintegrations-api
- collection_type: open
  name: langfuse AnnotationQueues Comments API
  slug: open-langfuse-comments-api
- collection_type: open
  name: langfuse AnnotationQueues DatasetItems API
  slug: open-langfuse-datasetitems-api
- collection_type: open
  name: langfuse AnnotationQueues DatasetRunItems API
  slug: open-langfuse-datasetrunitems-api
- collection_type: open
  name: langfuse AnnotationQueues Datasets API
  slug: open-langfuse-datasets-api
- collection_type: open
  name: langfuse AnnotationQueues Health API
  slug: open-langfuse-health-api
- collection_type: open
  name: langfuse AnnotationQueues Ingestion API
  slug: open-langfuse-ingestion-api
- collection_type: open
  name: langfuse AnnotationQueues LegacyMetricsV1 API
  slug: open-langfuse-legacymetricsv1-api
- collection_type: open
  name: langfuse AnnotationQueues LegacyObservationsV1 API
  slug: open-langfuse-legacyobservationsv1-api
- collection_type: open
  name: langfuse AnnotationQueues LegacyScoreV1 API
  slug: open-langfuse-legacyscorev1-api
- collection_type: open
  name: langfuse AnnotationQueues LlmConnections API
  slug: open-langfuse-llmconnections-api
- collection_type: open
  name: langfuse AnnotationQueues Media API
  slug: open-langfuse-media-api
- collection_type: open
  name: langfuse AnnotationQueues Metrics API
  slug: open-langfuse-metrics-api
- collection_type: open
  name: langfuse AnnotationQueues Models API
  slug: open-langfuse-models-api
- collection_type: open
  name: langfuse AnnotationQueues Observations API
  slug: open-langfuse-observations-api
- collection_type: open
  name: langfuse AnnotationQueues Opentelemetry API
  slug: open-langfuse-opentelemetry-api
- collection_type: open
  name: langfuse AnnotationQueues Organizations API
  slug: open-langfuse-organizations-api
- collection_type: open
  name: langfuse AnnotationQueues Projects API
  slug: open-langfuse-projects-api
- collection_type: open
  name: langfuse AnnotationQueues Prompts API
  slug: open-langfuse-prompts-api
- collection_type: open
  name: langfuse AnnotationQueues PromptVersion API
  slug: open-langfuse-promptversion-api
- collection_type: open
  name: langfuse AnnotationQueues Scim API
  slug: open-langfuse-scim-api
- collection_type: open
  name: langfuse AnnotationQueues ScoreConfigs API
  slug: open-langfuse-scoreconfigs-api
- collection_type: open
  name: langfuse AnnotationQueues Scores API
  slug: open-langfuse-scores-api
- collection_type: open
  name: langfuse AnnotationQueues Sessions API
  slug: open-langfuse-sessions-api
- collection_type: open
  name: langfuse AnnotationQueues Trace API
  slug: open-langfuse-trace-api
- collection_type: open
  name: langfuse AnnotationQueues UnstableEvaluationRules API
  slug: open-langfuse-unstableevaluationrules-api
- collection_type: open
  name: langfuse AnnotationQueues UnstableEvaluators API
  slug: open-langfuse-unstableevaluators-api
- collection_type: open
  name: langfuse
  slug: open-langfuse
common:
- group: design
  href: https://artifacts.apis.io/langfuse/rules/langfuse-rules.yml
  title: ''
  type: Spectral
  url: rules/langfuse-rules.yml
- group: design
  href: https://artifacts.apis.io/langfuse/json-ld/langfuse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/langfuse-context.jsonld
- group: design
  href: https://artifacts.apis.io/langfuse/vocabulary/langfuse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/langfuse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/langfuse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/langfuse/data-model/langfuse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/langfuse-data-model.yml
- group: operate
  href: https://artifacts.apis.io/langfuse/changelog/langfuse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/langfuse-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://langfuse.com/security
- group: design
  href: https://artifacts.apis.io/langfuse/errors/langfuse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/langfuse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/langfuse/conformance/langfuse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/langfuse-conformance.yml
- group: other
  href: https://artifacts.apis.io/langfuse/overlays/langfuse-annotation-queues-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/langfuse-annotation-queues-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/langfuse/llms/langfuse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/langfuse-llms.txt
- group: agent
  href: https://artifacts.apis.io/langfuse/mcp/langfuse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/langfuse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/langfuse/well-known/langfuse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/langfuse-well-known.yml
- group: other
  href: https://artifacts.apis.io/langfuse/hosts/langfuse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/langfuse-hosts.yml
- group: build
  href: https://artifacts.apis.io/langfuse/integrations/langfuse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/langfuse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/langfuse/vendors/langfuse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/langfuse-vendors.yml
- group: build
  href: https://artifacts.apis.io/langfuse/packages/langfuse-packages.yml
  title: ''
  type: SDKs
  url: packages/langfuse-packages.yml
- group: build
  href: https://artifacts.apis.io/langfuse/packages/langfuse-packages.yml
  title: ''
  type: Packages
  url: packages/langfuse-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://langfuse.com/terms
- group: operate
  title: ''
  type: Support
  url: https://langfuse.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.langfuse.com
- group: auth
  title: ''
  type: Security
  url: https://langfuse.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://langfuse.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://langfuse.com/press
- group: other
  title: ''
  type: Leadership
  url: https://langfuse.com/handbook/chapters/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://langfuse.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://langfuse.com/docs/gateway/get-started/first-request
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.reference.langfuse.com\
- group: company
  title: ''
  type: Blog
  url: https://langfuse.com/blog
- group: other
  href: https://artifacts.apis.io/langfuse/capabilities/langfuse-capability-edges.yml
  title: Langfuse Business Capability Map
  type: CapabilityMap
  url: capabilities/langfuse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/langfuse/agentic-access/langfuse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langfuse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langfuse/security/langfuse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/langfuse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/langfuse/security/langfuse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/langfuse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/langfuse/security/langfuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langfuse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langfuse/authentication/langfuse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langfuse-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/langfuse
- group: company
  title: ''
  type: Website
  url: https://langfuse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://langfuse.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.reference.langfuse.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://langfuse.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/langfuse/langfuse
- group: commercial
  href: https://artifacts.apis.io/langfuse/plans/langfuse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langfuse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langfuse/rate-limits/langfuse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langfuse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langfuse/finops/langfuse-finops.yml
  title: ''
  type: FinOps
  url: finops/langfuse-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://langfuse.com/integrations
- group: other
  href: https://artifacts.apis.io/langfuse/compliance/langfuse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/langfuse-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/langfuse/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/langfuse/langfuse-docs
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://langfuse.com/.well-known/agent-skills/index.json
created: '2026-05-08'
description: Langfuse is an open-source LLM engineering platform offering tracing, evaluations, prompt management, datasets, and metrics. The Langfuse API supports both self-hosted and multi-region cloud deployments (US, EU, Japan, HIPAA-compliant US) and integrates with LangChain, LlamaIndex, OpenTelemetry, and any LLM stack.
finops:
- has_sources: true
  method: generated
  name: Langfuse Finops
  primary_unit: ''
  service_category: AI
  slug: langfuse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langfuse.png
json_schemas:
- name: AnnotationQueueItem
  property_count: 8
  slug: langfuse-annotation-queue-item
- name: AnnotationQueue
  property_count: 6
  slug: langfuse-annotation-queue
- name: ApiKeyDeletionResponse
  property_count: 1
  slug: langfuse-api-key-deletion-response
- name: ApiKeyList
  property_count: 1
  slug: langfuse-api-key-list
- name: ApiKeyResponse
  property_count: 6
  slug: langfuse-api-key-response
- name: BlobStorageIntegrationDeletionResponse
  property_count: 1
  slug: langfuse-blob-storage-integration-deletion-response
- name: BlobStorageIntegrationResponse
  property_count: 21
  slug: langfuse-blob-storage-integration-response
- name: BlobStorageIntegrationStatusResponse
  property_count: 8
  slug: langfuse-blob-storage-integration-status-response
- name: BlobStorageIntegrationsResponse
  property_count: 1
  slug: langfuse-blob-storage-integrations-response
- name: Comment
  property_count: 8
  slug: langfuse-comment
- name: CreateAnnotationQueueItemRequest
  property_count: 3
  slug: langfuse-create-annotation-queue-item-request
- name: CreateAnnotationQueueRequest
  property_count: 3
  slug: langfuse-create-annotation-queue-request
- name: CreateBlobStorageIntegrationRequest
  property_count: 15
  slug: langfuse-create-blob-storage-integration-request
- name: CreateCommentRequest
  property_count: 5
  slug: langfuse-create-comment-request
- name: CreateCommentResponse
  property_count: 1
  slug: langfuse-create-comment-response
- name: CreateDatasetItemRequest
  property_count: 8
  slug: langfuse-create-dataset-item-request
- name: CreateDatasetRequest
  property_count: 5
  slug: langfuse-create-dataset-request
- name: CreateDatasetRunItemRequest
  property_count: 8
  slug: langfuse-create-dataset-run-item-request
- name: CreateEvaluationRuleRequest
  property_count: 5
  slug: langfuse-create-evaluation-rule-request
- name: CreateEvaluatorRequest
  property_count: 0
  slug: langfuse-create-evaluator-request
- name: CreateModelRequest
  property_count: 10
  slug: langfuse-create-model-request
- name: CreatePromptRequest
  property_count: 0
  slug: langfuse-create-prompt-request
- name: CreateScoreConfigRequest
  property_count: 6
  slug: langfuse-create-score-config-request
- name: CreateSkillVersionRequest
  property_count: 2
  slug: langfuse-create-skill-version-request
- name: DatasetItem
  property_count: 11
  slug: langfuse-dataset-item
- name: DatasetRunItem
  property_count: 8
  slug: langfuse-dataset-run-item
- name: DatasetRunWithItems
  property_count: 9
  slug: langfuse-dataset-run-with-items
- name: Dataset
  property_count: 9
  slug: langfuse-dataset
- name: DeleteDatasetItemResponse
  property_count: 1
  slug: langfuse-delete-dataset-item-response
- name: DeleteDatasetRunResponse
  property_count: 1
  slug: langfuse-delete-dataset-run-response
- name: DeleteLlmConnectionResponse
  property_count: 1
  slug: langfuse-delete-llm-connection-response
- name: DeleteOrganizationModelResponse
  property_count: 1
  slug: langfuse-delete-organization-model-response
- name: DeleteTraceResponse
  property_count: 1
  slug: langfuse-delete-trace-response
- name: DeletedEvaluationRule
  property_count: 1
  slug: langfuse-deleted-evaluation-rule
- name: DeletedEvaluator
  property_count: 1
  slug: langfuse-deleted-evaluator
- name: EvaluationRule
  property_count: 9
  slug: langfuse-evaluation-rule
- name: EvaluationRulesPage
  property_count: 2
  slug: langfuse-evaluation-rules-page
- name: Evaluator
  property_count: 0
  slug: langfuse-evaluator
- name: EvaluatorVersionsPage
  property_count: 2
  slug: langfuse-evaluator-versions-page
- name: EvaluatorsPage
  property_count: 2
  slug: langfuse-evaluators-page
- name: ExperimentItemsResponse
  property_count: 2
  slug: langfuse-experiment-items-response
- name: ExperimentsResponse
  property_count: 2
  slug: langfuse-experiments-response
- name: GetCommentsResponse
  property_count: 2
  slug: langfuse-get-comments-response
- name: GetMediaResponse
  property_count: 6
  slug: langfuse-get-media-response
- name: GetMediaUploadUrlRequest
  property_count: 6
  slug: langfuse-get-media-upload-url-request
- name: GetMediaUploadUrlResponse
  property_count: 2
  slug: langfuse-get-media-upload-url-response
- name: GetScoresResponse
  property_count: 2
  slug: langfuse-get-scores-response
- name: HealthResponse
  property_count: 2
  slug: langfuse-health-response
- name: IngestionEvent
  property_count: 0
  slug: langfuse-ingestion-event
- name: IngestionResponse
  property_count: 2
  slug: langfuse-ingestion-response
- name: legacyCreateScoreRequest
  property_count: 14
  slug: langfuse-legacy-create-score-request
- name: legacyCreateScoreResponse
  property_count: 1
  slug: langfuse-legacy-create-score-response
- name: legacyMetricsResponse
  property_count: 1
  slug: langfuse-legacy-metrics-response
- name: legacyObservationsViews
  property_count: 2
  slug: langfuse-legacy-observations-views
- name: LlmConnection
  property_count: 11
  slug: langfuse-llm-connection
- name: MembershipDeletionResponse
  property_count: 2
  slug: langfuse-membership-deletion-response
- name: MembershipRequest
  property_count: 2
  slug: langfuse-membership-request
- name: MembershipResponse
  property_count: 4
  slug: langfuse-membership-response
- name: MembershipsResponse
  property_count: 1
  slug: langfuse-memberships-response
- name: MetricsV2Response
  property_count: 1
  slug: langfuse-metrics-v2-response
- name: Model
  property_count: 14
  slug: langfuse-model
- name: ObservationsV2Response
  property_count: 2
  slug: langfuse-observations-v2-response
- name: ObservationsView
  property_count: 32
  slug: langfuse-observations-view
- name: OrganizationApiKeysResponse
  property_count: 1
  slug: langfuse-organization-api-keys-response
- name: OrganizationModel
  property_count: 7
  slug: langfuse-organization-model
- name: OrganizationProjectsResponse
  property_count: 1
  slug: langfuse-organization-projects-response
- name: OtelResourceSpan
  property_count: 2
  slug: langfuse-otel-resource-span
- name: OtelTraceResponse
  property_count: 0
  slug: langfuse-otel-trace-response
- name: PaginatedAnnotationQueueItems
  property_count: 2
  slug: langfuse-paginated-annotation-queue-items
- name: PaginatedAnnotationQueues
  property_count: 2
  slug: langfuse-paginated-annotation-queues
- name: PaginatedDatasetItems
  property_count: 2
  slug: langfuse-paginated-dataset-items
- name: PaginatedDatasetRunItems
  property_count: 2
  slug: langfuse-paginated-dataset-run-items
- name: PaginatedDatasetRuns
  property_count: 2
  slug: langfuse-paginated-dataset-runs
- name: PaginatedDatasets
  property_count: 2
  slug: langfuse-paginated-datasets
- name: PaginatedLlmConnections
  property_count: 2
  slug: langfuse-paginated-llm-connections
- name: PaginatedModels
  property_count: 2
  slug: langfuse-paginated-models
- name: PaginatedOrganizationModels
  property_count: 2
  slug: langfuse-paginated-organization-models
- name: PaginatedSessions
  property_count: 2
  slug: langfuse-paginated-sessions
- name: PatchMediaBody
  property_count: 4
  slug: langfuse-patch-media-body
- name: ProjectDeletionResponse
  property_count: 2
  slug: langfuse-project-deletion-response
- name: Project
  property_count: 5
  slug: langfuse-project
- name: Projects
  property_count: 1
  slug: langfuse-projects
- name: PromptMetaListResponse
  property_count: 2
  slug: langfuse-prompt-meta-list-response
- name: Prompt
  property_count: 0
  slug: langfuse-prompt
- name: ScimUser
  property_count: 6
  slug: langfuse-scim-user
- name: ScoreConfig
  property_count: 11
  slug: langfuse-score-config
- name: ScoreConfigs
  property_count: 2
  slug: langfuse-score-configs
- name: Score
  property_count: 0
  slug: langfuse-score
- name: ServiceProviderConfig
  property_count: 10
  slug: langfuse-service-provider-config
- name: SessionWithTraces
  property_count: 5
  slug: langfuse-session-with-traces
- name: SkillFileContentsResponse
  property_count: 1
  slug: langfuse-skill-file-contents-response
- name: SkillMetaListResponse
  property_count: 2
  slug: langfuse-skill-meta-list-response
- name: SkillVersion
  property_count: 13
  slug: langfuse-skill-version
- name: SubmitFeedbackRequest
  property_count: 5
  slug: langfuse-submit-feedback-request
- name: SubmitFeedbackResponse
  property_count: 1
  slug: langfuse-submit-feedback-response
- name: TraceWithFullDetails
  property_count: 18
  slug: langfuse-trace-with-full-details
- name: Traces
  property_count: 2
  slug: langfuse-traces
- name: unstableBillableUnitsResponse
  property_count: 2
  slug: langfuse-unstable-billable-units-response
- name: unstableCreateDashboardPlacementRequest
  property_count: 0
  slug: langfuse-unstable-create-dashboard-placement-request
- name: unstableCreateDashboardRequest
  property_count: 4
  slug: langfuse-unstable-create-dashboard-request
- name: unstableCreateDashboardWidgetRequest
  property_count: 8
  slug: langfuse-unstable-create-dashboard-widget-request
- name: unstableCreateEvaluationRuleRequest
  property_count: 7
  slug: langfuse-unstable-create-evaluation-rule-request
- name: unstableCreateEvaluatorRequest
  property_count: 4
  slug: langfuse-unstable-create-evaluator-request
- name: unstableCreateSkillVersionRequest
  property_count: 2
  slug: langfuse-unstable-create-skill-version-request
- name: unstableDashboardPlacement
  property_count: 0
  slug: langfuse-unstable-dashboard-placement
- name: unstableDashboard
  property_count: 7
  slug: langfuse-unstable-dashboard
- name: unstableDashboardWidgetList
  property_count: 2
  slug: langfuse-unstable-dashboard-widget-list
- name: unstableDashboardWidget
  property_count: 11
  slug: langfuse-unstable-dashboard-widget
- name: unstableDeleteDashboardWidgetResponse
  property_count: 1
  slug: langfuse-unstable-delete-dashboard-widget-response
- name: unstableDeleteEvaluationRuleResponse
  property_count: 1
  slug: langfuse-unstable-delete-evaluation-rule-response
- name: unstableEvaluationRule
  property_count: 13
  slug: langfuse-unstable-evaluation-rule
- name: unstableEvaluationRules
  property_count: 2
  slug: langfuse-unstable-evaluation-rules
- name: unstableEvaluator
  property_count: 12
  slug: langfuse-unstable-evaluator
- name: unstableEvaluators
  property_count: 2
  slug: langfuse-unstable-evaluators
- name: unstableSkillFileContentsResponse
  property_count: 1
  slug: langfuse-unstable-skill-file-contents-response
- name: unstableSkillMetaListResponse
  property_count: 2
  slug: langfuse-unstable-skill-meta-list-response
- name: unstableSkillVersion
  property_count: 13
  slug: langfuse-unstable-skill-version
- name: unstableTopicAssignmentList
  property_count: 3
  slug: langfuse-unstable-topic-assignment-list
- name: unstableTopicFacet
  property_count: 8
  slug: langfuse-unstable-topic-facet
- name: unstableTopicList
  property_count: 4
  slug: langfuse-unstable-topic-list
- name: unstableTopicMap
  property_count: 13
  slug: langfuse-unstable-topic-map
- name: unstableTopicSummaryList
  property_count: 3
  slug: langfuse-unstable-topic-summary-list
- name: unstableTopicWithStatus
  property_count: 12
  slug: langfuse-unstable-topic-with-status
- name: unstableUpdateDashboardPlacementRequest
  property_count: 4
  slug: langfuse-unstable-update-dashboard-placement-request
- name: unstableUpdateDashboardRequest
  property_count: 4
  slug: langfuse-unstable-update-dashboard-request
- name: unstableUpdateDashboardWidgetRequest
  property_count: 8
  slug: langfuse-unstable-update-dashboard-widget-request
- name: unstableUpdateEvaluationRuleRequest
  property_count: 7
  slug: langfuse-unstable-update-evaluation-rule-request
- name: unstableUpdateSkillLabelsRequest
  property_count: 1
  slug: langfuse-unstable-update-skill-labels-request
- name: unstableUpdateSkillRequest
  property_count: 1
  slug: langfuse-unstable-update-skill-request
- name: UpdateEvaluationRuleRequest
  property_count: 5
  slug: langfuse-update-evaluation-rule-request
- name: UpdateEvaluatorRequest
  property_count: 0
  slug: langfuse-update-evaluator-request
- name: UpdateScoreConfigRequest
  property_count: 6
  slug: langfuse-update-score-config-request
- name: UpdateSkillLabelsRequest
  property_count: 1
  slug: langfuse-update-skill-labels-request
- name: UpdateSkillRequest
  property_count: 1
  slug: langfuse-update-skill-request
- name: UpsertLlmConnectionRequest
  property_count: 8
  slug: langfuse-upsert-llm-connection-request
- name: UpsertOrganizationModelRequest
  property_count: 3
  slug: langfuse-upsert-organization-model-request
jsonld:
- class_count: 120
  name: Langfuse Context
  property_count: 128
  slug: langfuse-context
layout: provider
mcp_servers:
- description: Remote MCP server at langfuse.com over HTTP; 4 tools listed.
  name: Langfuse MCP Server
  slug: langfuse
modified: '2026-10-06'
name: Langfuse
nav: Providers
network: true
overview: 'Langfuse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including BlobStorageIntegrations API, Comments API, DatasetItems API, and 36 more. Tagged areas include Artificial Intelligence, LLM, Observability, Open Source, and Evaluation.


  The Langfuse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Langfuse''s developer surface includes changelog, support, getting-started guide, engineering blog, authentication, documentation, API reference, and 42 more developer resources.'
plans:
- name: Langfuse Plans Pricing
  plan_count: 5
  slug: langfuse-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Langfuse Rate Limits
  slug: langfuse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Langfuse API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 14
  slug: langfuse-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.95
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 64.5
    discoverability: 88.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 76.9
      derived: 0
      marker_coverage: 94.9
      total: 39
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/langfuse/langfuse-2026-06-20T184307.png
security:
- kind: authentication
  name: Langfuse Authentication
  slug: langfuse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Langfuse Domain Security
  slug: langfuse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Langfuse Vulnerability Disclosure
  slug: langfuse-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Langfuse Trust Center
  slug: langfuse-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: langfuse-create-project-and-api-key
  slug: langfuse-create-project-and-api-key
  url: https://artifacts.apis.io/langfuse/skills/langfuse-create-project-and-api-key.md
- name: langfuse-dataset-items-workflow
  slug: langfuse-dataset-items-workflow
  url: https://artifacts.apis.io/langfuse/skills/langfuse-dataset-items-workflow.md
slug: langfuse
tags:
- Artificial Intelligence
- LLM
- Observability
- Open Source
- Evaluation
website: https://langfuse.com/
---
