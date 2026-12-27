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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 0
  name: Coval Agentic Access
  operation_count: 151
  slug: coval-agentic-access
  summary_line: 151 operations · 85 acting
api_count: 20
apis:
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for AI agent configurations
  name: Coval Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agent configurations
    question: Which agent configurations have I set up?
  - id: createAgent
    intent: Connect an agent
    question: How do I connect a new agent to coval?
  - id: getAgent
    intent: Get an agent configuration
    question: What are the settings of one specific agent?
  - id: updateAgent
    intent: Update an agent's configuration
    question: Can I change the prompt or phone number of an existing agent?
  - id: deleteAgent
    intent: Soft-delete an agent
    question: How do I deactivate an agent without deleting its record?
  - id: duplicateAgent
    intent: Clone an agent
    question: How do I copy an existing agent into a new one?
  - id: listAgentVersions
    intent: List an agent's version history
    question: What changes have been made to an agent over time?
  - id: revertAgentVersion
    intent: Revert an agent to a prior version
    question: How do I roll back an agent to an earlier configuration?
  phrasing_ops: 8
  slug: coval-agents-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Manage API keys for your organization
  name: Coval API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my app?
  - id: listApiKeys
    intent: List API keys
    question: Which API keys does my organization have?
  - id: updateApiKeyStatus
    intent: Revoke or suspend an API key
    question: How do I suspend an API key without deleting it?
  - id: deleteApiKey
    intent: Permanently delete an API key
    question: How do I revoke an API key for good?
  phrasing_ops: 4
  slug: coval-api-keys-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Upload audio for evaluation and access conversation audio files
  name: Coval Audio API
  phrasing_intents:
  - id: createAudioUpload
    intent: Get a presigned URL to upload audio
    question: How do I upload an audio file for a conversation evaluation?
  - id: getConversationAudio
    intent: Get a download URL for conversation audio
    question: How do I download the audio of a conversation evaluation?
  phrasing_ops: 2
  slug: coval-audio-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Submit and manage real-world conversation monitoring evaluations
  name: Coval Conversations API
  phrasing_intents:
  - id: submitConversation
    intent: Submit a conversation for evaluation
    question: How do I send a call transcript in for monitoring evaluation?
  - id: listConversations
    intent: List conversations
    question: Which conversations have been submitted for evaluation?
  - id: getConversation
    intent: Get a conversation's details
    question: What was the outcome of a specific conversation evaluation?
  - id: deleteConversation
    intent: Delete or cancel a conversation evaluation
    question: How do I cancel a conversation evaluation I submitted by mistake?
  - id: patchConversation
    intent: Attach audio to a conversation
    question: My recording URL wasn't ready when the call ended; can I add it later?
  - id: listConversationMetrics
    intent: List metrics computed for a conversation
    question: Which metrics were computed for a conversation?
  - id: getConversationMetric
    intent: Get a conversation's metric output
    question: What did a specific metric score on a conversation?
  phrasing_ops: 7
  slug: coval-conversations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Dashboard CRUD operations
  name: Coval Dashboards API
  phrasing_intents:
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard for my organization?
  - id: listDashboards
    intent: List organization dashboards
    question: Which dashboards exist in my organization?
  - id: getDashboard
    intent: Get a dashboard
    question: How do I view the widgets and config of one dashboard?
  - id: updateDashboard
    intent: Update a dashboard
    question: How do I rename or reposition an existing dashboard?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer need?
  phrasing_ops: 5
  slug: coval-dashboards-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Retrieve metric computation results for simulations
  name: Coval Metric Outputs API
  phrasing_intents:
  - id: listMetrics
    intent: List metric outputs of a simulation
    question: What metric outputs did my simulation produce?
  - id: getMetric
    intent: Get a simulation metric output
    question: How do I fetch one metric output from a simulation?
  phrasing_ops: 2
  slug: coval-metric-outputs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for custom evaluation metrics
  name: Coval Metrics API
  phrasing_intents:
  - id: listMetrics
    intent: List evaluation metrics
    question: Which custom evaluation metrics have I defined for testing?
  - id: createMetric
    intent: Create a custom evaluation metric
    question: How do I create a metric that judges whether an agent's output is correct?
  - id: listMetricTemplateVariables
    intent: List variables usable in metric prompts
    question: What template variables can I use in an LLM-judge metric prompt?
  - id: getMetric
    intent: Get an evaluation metric
    question: What prompt and type does one of my metrics have?
  - id: updateMetric
    intent: Update an evaluation metric
    question: Can I change the prompt on an existing metric?
  - id: deleteMetric
    intent: Soft-delete an evaluation metric
    question: How do I delete a metric I no longer use?
  - id: listMetricVersions
    intent: List a metric's version history
    question: What changes have been made to a metric over time?
  - id: revertMetricVersion
    intent: Revert a metric to an earlier version
    question: Can I undo a change to a metric by rolling it back to a previous version?
  phrasing_ops: 22
  slug: coval-metrics-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Monitor evaluation event history
  name: Coval Monitor Events API
  phrasing_intents:
  - id: listMonitorEvents
    intent: List events for a monitor
    question: What happened when a run triggered my monitor?
  phrasing_ops: 1
  slug: coval-monitor-events-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for monitor definitions
  name: Coval Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List active monitors
    question: Which monitors are set up to alert on my runs?
  - id: createMonitor
    intent: Create a monitor
    question: How do I get an alert when a run's metric crosses a threshold?
  - id: getMonitor
    intent: Get a monitor
    question: What conditions and channels does a specific monitor have?
  - id: updateMonitor
    intent: Update a monitor
    question: Can I change the conditions or channels of an existing monitor?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I stop a monitor from sending alerts without deleting it?
  - id: testEvaluateMonitor
    intent: Dry-run a monitor against a run
    question: What would a monitor's alert message look like for a specific run?
  phrasing_ops: 6
  slug: coval-monitors-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for agent configuration mutations
  name: Coval Mutations API
  phrasing_intents:
  - id: listMutations
    intent: List an agent's configuration mutations
    question: What configuration variants have I created for an agent?
  - id: createMutation
    intent: Create a configuration mutation for an agent
    question: How do I create a new variant of an agent's configuration?
  - id: getMutation
    intent: Get an agent mutation
    question: What config overrides does a specific mutation apply?
  - id: updateMutation
    intent: Update an agent mutation
    question: Can I rename an existing agent mutation?
  - id: deleteMutation
    intent: Delete an agent mutation
    question: How do I remove a configuration variant from an agent?
  phrasing_ops: 5
  slug: coval-mutations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Organization-level configuration for conversation metrics — the default and conditional metrics run on conversations.
  name: Coval Organization Conversations Config API
  phrasing_intents:
  - id: getMonitoringMetrics
    intent: Get the organization's conversation metrics config
    question: Which metrics run on every conversation in my organization?
  - id: updateMonitoringMetrics
    intent: Update the organization's conversation metrics config
    question: How do I add default metrics that run on every conversation?
  phrasing_ops: 2
  slug: coval-organization-conversations-config-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Persona CRUD operations
  name: Coval Personas API
  phrasing_intents:
  - id: listPersonas
    intent: List simulated personas
    question: Which simulated personas have I created for voice evaluations?
  - id: createPersona
    intent: Create a simulated persona
    question: How do I create a simulated persona with a specific voice and language?
  - id: getPersona
    intent: Get a simulated persona
    question: What voice and language settings does one persona have?
  - id: updatePersona
    intent: Update a simulated persona
    question: How do I change the voice speed of an existing persona?
  - id: deletePersona
    intent: Delete a simulated persona
    question: How do I delete a persona I no longer need?
  - id: duplicatePersona
    intent: Clone a simulated persona
    question: Can I make a copy of an existing persona?
  - id: listPersonaVersions
    intent: List a persona's prior versions
    question: What changes have been made to a persona over time?
  - id: revertPersonaVersion
    intent: Revert a persona to an earlier version
    question: How do I undo a persona's changes and go back to a prior version?
  phrasing_ops: 14
  slug: coval-personas-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for saved multi-run reports
  name: Coval Reports API
  phrasing_intents:
  - id: listReports
    intent: List saved reports
    question: Which saved reports exist for my organization?
  - id: createReport
    intent: Save a report from runs
    question: How do I save a report from several simulation runs?
  - id: getReport
    intent: Get a saved report
    question: What runs and settings does a saved report contain?
  - id: updateReport
    intent: Update a saved report
    question: Can I change which runs a saved report includes?
  - id: deleteReport
    intent: Delete a saved report
    question: How do I delete a saved report?
  phrasing_ops: 5
  slug: coval-reports-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Annotation CRUD operations
  name: Coval Review Annotations API
  phrasing_intents:
  - id: listReviewAnnotations
    intent: List review annotations
    question: Which review annotations have been assigned to me?
  - id: createReviewAnnotation
    intent: Create a review annotation
    question: How do I assign a review annotation to a reviewer?
  - id: getReviewAnnotation
    intent: Get a review annotation
    question: What notes and priority does a specific review annotation have?
  - id: updateReviewAnnotation
    intent: Update a review annotation
    question: How do I change the priority of a review annotation?
  - id: deleteReviewAnnotation
    intent: Delete a review annotation
    question: How do I remove a review annotation I assigned by mistake?
  - id: getReviewMetricHealthStats
    intent: Get human-vs-machine agreement health for a metric
    question: How well do human reviewers agree on a metric compared to the model?
  - id: getReviewAnnotationsWithMetricOutputs
    intent: List review annotations with metric outputs
    question: Can I see review annotations alongside the latest metric outputs for a simulation?
  phrasing_ops: 7
  slug: coval-review-annotations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Project CRUD operations
  name: Coval Review Projects API
  phrasing_intents:
  - id: listReviewProjects
    intent: List review projects
    question: Which review projects exist in my organization?
  - id: createReviewProject
    intent: Create a review project
    question: How do I create a review project for a set of simulations and metrics?
  - id: getReviewProject
    intent: Get a review project
    question: What are the details of one review project?
  - id: updateReviewProject
    intent: Update a review project
    question: Can I add or remove simulations from an existing review project?
  - id: deleteReviewProject
    intent: Delete a review project
    question: How do I permanently delete a review project?
  - id: getReviewProjectMetricAgreement
    intent: Get metric agreement for a review project
    question: How much do human reviewers agree with the machine scores on each metric in a project?
  - id: getReviewProjectInsights
    intent: Get human-review insights for a project
    question: What do human reviewers say about the labels in a project over a date range?
  phrasing_ops: 7
  slug: coval-review-projects-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for reusable run configurations
  name: Coval Run Templates API
  phrasing_intents:
  - id: listRunTemplates
    intent: List reusable run templates
    question: Which reusable run templates are saved for my evaluations?
  - id: createRunTemplate
    intent: Create a reusable run template
    question: How do I save a reusable configuration of agent, persona and test set?
  - id: getRunTemplate
    intent: Get a run template
    question: What settings does a particular run template use?
  - id: updateRunTemplate
    intent: Update a run template
    question: Can I change the test set on an existing run template?
  - id: deleteRunTemplate
    intent: Delete a run template
    question: How do I delete a run template I no longer need?
  phrasing_ops: 5
  slug: coval-run-templates-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Launch and manage simulation runs
  name: Coval Runs API
  phrasing_intents:
  - id: listRuns
    intent: List simulation runs
    question: Which agent evaluations have I launched?
  - id: launchRun
    intent: Launch an agent evaluation run
    question: How do I test an agent against a test set with a persona?
  - id: getRun
    intent: Get a simulation run
    question: What is the status of a specific evaluation run?
  - id: deleteRun
    intent: Delete or cancel a simulation run
    question: How do I cancel an evaluation run that is still running?
  - id: updateRun
    intent: Replace the tags on a simulation run
    question: How do I retag an evaluation run?
  phrasing_ops: 5
  slug: coval-runs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for scheduled evaluations
  name: Coval Scheduled Runs API
  phrasing_intents:
  - id: listScheduledRuns
    intent: List recurring evaluation schedules
    question: Which recurring evaluation schedules are set up in Coval?
  - id: createScheduledRun
    intent: Schedule a recurring evaluation
    question: How do I run a run template every night?
  - id: getScheduledRun
    intent: Get a recurring evaluation schedule
    question: What template and schedule does a particular recurring evaluation use?
  - id: updateScheduledRun
    intent: Update a recurring evaluation schedule
    question: Can I pause a recurring evaluation schedule without deleting it?
  - id: deleteScheduledRun
    intent: Delete a recurring evaluation schedule
    question: How do I stop a recurring evaluation schedule for good?
  - id: listScheduledRunHistory
    intent: List runs produced by a schedule
    question: What runs has a recurring evaluation schedule actually produced?
  phrasing_ops: 6
  slug: coval-scheduled-runs-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Launch and manage individual simulation executions
  name: Coval Simulations API
  phrasing_intents:
  - id: listSimulations
    intent: List voice simulations
    question: Which voice simulations have I run?
  - id: getSimulation
    intent: Get a voice simulation
    question: What persona and test case did a simulation use?
  - id: updateSimulation
    intent: Update a simulation's notes or visibility
    question: Can I make a simulation public so others can see it?
  - id: deleteSimulation
    intent: Cancel or delete a simulation
    question: Can I cancel a simulation that is still running?
  - id: resimulateSimulation
    intent: Rerun a simulation
    question: Can I rerun a simulation with the same persona and test case?
  - id: rerunMetrics
    intent: Re-score metrics against existing simulations
    question: Can I re-score existing simulations against new metrics without rerunning them?
  - id: getAudioURL
    intent: Get a simulation's audio recording
    question: Where do I download the audio recording of a simulation?
  phrasing_ops: 7
  slug: coval-simulations-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for resource tags
  name: Coval Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags
    question: What tags exist in my organization?
  - id: createTag
    intent: Create a tag
    question: How do I create a tag to group my agents?
  - id: getTag
    intent: Get a tag
    question: What color is a given tag?
  - id: updateTag
    intent: Update a tag
    question: Can I change a tag's color?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag from everything?
  phrasing_ops: 5
  slug: coval-tags-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Operations for managing test cases
  name: Coval Test Cases API
  phrasing_intents:
  - id: listTestCases
    intent: List test cases
    question: Which test cases are in my test sets?
  - id: createTestCase
    intent: Create a test case
    question: How do I add a new test input to a test set?
  - id: getTestCase
    intent: Get a test case
    question: What input and expected output does a specific test case have?
  - id: updateTestCase
    intent: Update a test case
    question: Can I change the expected behaviors of an existing test case?
  - id: deleteTestCase
    intent: Delete a test case
    question: How do I permanently remove a test case?
  phrasing_ops: 5
  slug: coval-test-cases-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Operations for managing test sets
  name: Coval Test Sets API
  phrasing_intents:
  - id: listTestSets
    intent: List test sets
    question: Which test sets exist in my organization?
  - id: createTestSet
    intent: Create a test set
    question: How do I create a test set for a scenario?
  - id: getTestSet
    intent: Get a test set
    question: What are the parameters of a test set?
  - id: updateTestSet
    intent: Update a test set
    question: Can I change the parameters of an existing test set?
  - id: deleteTestSet
    intent: Delete a test set
    question: How do I delete a test set?
  - id: duplicateTestSet
    intent: Duplicate a test set
    question: How do I clone a test set along with its test cases?
  - id: listTestSetVersions
    intent: List a test set's version history
    question: What changes have been made to a test set over time?
  - id: revertTestSetVersion
    intent: Revert a test set to an earlier version
    question: How do I roll back a test set to an earlier version?
  phrasing_ops: 11
  slug: coval-test-sets-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: OTLP trace ingestion for simulations and monitoring conversations.
  name: Coval Traces API
  phrasing_intents:
  - id: ingestTraces
    intent: Send OpenTelemetry traces to Coval
    question: How do I send OpenTelemetry trace data to Coval for a simulation?
  phrasing_ops: 1
  slug: coval-traces-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: CRUD operations for event webhooks
  name: Coval Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhooks
    question: Which webhooks are registered for my organization?
  - id: createWebhook
    intent: Register a webhook
    question: How do I get notified when a run finishes?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from being called?
  phrasing_ops: 4
  slug: coval-webhooks-api
- baseURL: https://api.coval.dev/v1
  baseurl_source: declared
  description: Dashboard widget CRUD operations
  name: Coval Widgets API
  phrasing_intents:
  - id: createWidget
    intent: Add a widget to a dashboard
    question: How do I add a new chart or table to a dashboard?
  - id: listWidgets
    intent: List the widgets on a dashboard
    question: Which widgets are on a particular dashboard?
  - id: getWidget
    intent: Get a dashboard widget
    question: What type and position is a specific widget on a dashboard?
  - id: updateWidget
    intent: Update a dashboard widget
    question: Can I move or resize an existing widget?
  - id: deleteWidget
    intent: Delete a widget from a dashboard
    question: How do I remove a widget from a dashboard?
  phrasing_ops: 5
  slug: coval-widgets-api
artifact_total: 86
asyncapis:
- description: ''
  name: Coval Webhooks
  slug: coval-webhooks
collections:
- collection_type: postman
  name: Coval Agents API
  slug: postman-coval-agents-api
- collection_type: postman
  name: Coval Agents API Keys API
  slug: postman-coval-api-keys-api
- collection_type: postman
  name: Coval Agents Audio API
  slug: postman-coval-audio-api
- collection_type: postman
  name: Coval Agents Conversations API
  slug: postman-coval-conversations-api
- collection_type: postman
  name: Coval Agents Dashboards API
  slug: postman-coval-dashboards-api
- collection_type: postman
  name: Coval Agents Metric Outputs API
  slug: postman-coval-metric-outputs-api
- collection_type: postman
  name: Coval Agents Metrics API
  slug: postman-coval-metrics-api
- collection_type: postman
  name: Coval Agents Monitor Events API
  slug: postman-coval-monitor-events-api
- collection_type: postman
  name: Coval Agents Monitors API
  slug: postman-coval-monitors-api
- collection_type: postman
  name: Coval Agents Mutations API
  slug: postman-coval-mutations-api
- collection_type: postman
  name: Coval Agents Organization Conversations Config API
  slug: postman-coval-organization-conversations-config-api
- collection_type: postman
  name: Coval Agents Personas API
  slug: postman-coval-personas-api
- collection_type: postman
  name: Coval Agents Reports API
  slug: postman-coval-reports-api
- collection_type: postman
  name: Coval Agents Review Annotations API
  slug: postman-coval-review-annotations-api
- collection_type: postman
  name: Coval Agents Review Projects API
  slug: postman-coval-review-projects-api
- collection_type: postman
  name: Coval Agents Run Templates API
  slug: postman-coval-run-templates-api
- collection_type: postman
  name: Coval Agents Runs API
  slug: postman-coval-runs-api
- collection_type: postman
  name: Coval Agents Scheduled Runs API
  slug: postman-coval-scheduled-runs-api
- collection_type: postman
  name: Coval Agents Simulations API
  slug: postman-coval-simulations-api
- collection_type: postman
  name: Coval Agents Tags API
  slug: postman-coval-tags-api
- collection_type: postman
  name: Coval Agents Test Cases API
  slug: postman-coval-test-cases-api
- collection_type: postman
  name: Coval Agents Test Sets API
  slug: postman-coval-test-sets-api
- collection_type: postman
  name: Coval Agents Traces API
  slug: postman-coval-traces-api
- collection_type: postman
  name: Coval Agents Webhooks API
  slug: postman-coval-webhooks-api
- collection_type: postman
  name: Coval Agents Widgets API
  slug: postman-coval-widgets-api
- collection_type: open
  name: Coval Agents API
  slug: open-coval-agents-api
- collection_type: open
  name: Coval Agents API Keys API
  slug: open-coval-api-keys-api
- collection_type: open
  name: Coval Agents Audio API
  slug: open-coval-audio-api
- collection_type: open
  name: Coval Agents Conversations API
  slug: open-coval-conversations-api
- collection_type: open
  name: Coval Agents Dashboards API
  slug: open-coval-dashboards-api
- collection_type: open
  name: Coval Agents Metric Outputs API
  slug: open-coval-metric-outputs-api
- collection_type: open
  name: Coval Agents Metrics API
  slug: open-coval-metrics-api
- collection_type: open
  name: Coval Agents Monitor Events API
  slug: open-coval-monitor-events-api
- collection_type: open
  name: Coval Agents Monitors API
  slug: open-coval-monitors-api
- collection_type: open
  name: Coval Agents Mutations API
  slug: open-coval-mutations-api
- collection_type: open
  name: Coval Agents Organization Conversations Config API
  slug: open-coval-organization-conversations-config-api
- collection_type: open
  name: Coval Agents Personas API
  slug: open-coval-personas-api
- collection_type: open
  name: Coval Agents Reports API
  slug: open-coval-reports-api
- collection_type: open
  name: Coval Agents Run Templates API
  slug: open-coval-run-templates-api
- collection_type: open
  name: Coval Agents Runs API
  slug: open-coval-runs-api
- collection_type: open
  name: Coval Agents Scheduled Runs API
  slug: open-coval-scheduled-runs-api
- collection_type: open
  name: Coval Agents Simulations API
  slug: open-coval-simulations-api
- collection_type: open
  name: Coval Agents Tags API
  slug: open-coval-tags-api
- collection_type: open
  name: Coval Agents Test Cases API
  slug: open-coval-test-cases-api
- collection_type: open
  name: Coval Agents Test Sets API
  slug: open-coval-test-sets-api
- collection_type: open
  name: Coval Agents Traces API
  slug: open-coval-traces-api
- collection_type: open
  name: Coval Agents Webhooks API
  slug: open-coval-webhooks-api
- collection_type: open
  name: Coval Agents Widgets API
  slug: open-coval-widgets-api
common:
- group: commercial
  href: https://artifacts.apis.io/coval/plans/coval-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coval-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coval/capabilities/coval-capability-edges.yml
  title: Coval Business Capability Map
  type: CapabilityMap
  url: capabilities/coval-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://coval.ai
- group: other
  href: https://artifacts.apis.io/coval/overlays/coval-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coval-agents-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coval/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coval.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coval.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coval.ai/api-reference/v1/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coval.ai/cli/overview
- group: company
  title: ''
  type: Blog
  url: https://www.coval.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coval.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.coval.dev/login
- group: start
  title: ''
  type: Login
  url: https://app.coval.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coval.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coval.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://forms.gle/frTn8eCHkcTfw67p8
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coval-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coval.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coval.ai/changelog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneleet.com/coval
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/coval
- group: auth
  href: https://artifacts.apis.io/coval/authentication/coval-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coval-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coval/security/coval-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coval-domain-security.yml
- group: build
  href: https://artifacts.apis.io/coval/packages/coval-packages.yml
  title: ''
  type: Packages
  url: packages/coval-packages.yml
- group: build
  href: https://artifacts.apis.io/coval/packages/coval-packages.yml
  title: ''
  type: SDKs
  url: packages/coval-packages.yml
- group: build
  href: https://artifacts.apis.io/coval/cli/coval-cli.yml
  title: ''
  type: CLI
  url: cli/coval-cli.yml
- group: agent
  href: https://artifacts.apis.io/coval/mcp/coval-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coval-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coval/llms/coval-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coval-llms.txt
- group: agent
  href: https://artifacts.apis.io/coval/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coval/agentic-access/coval-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coval-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coval/conventions/coval-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coval-conventions.yml
- group: design
  href: https://artifacts.apis.io/coval/errors/coval-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coval-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coval/lifecycle/coval-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coval-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coval/conformance/coval-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coval-conformance.yml
- group: design
  href: https://artifacts.apis.io/coval/data-model/coval-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coval-data-model.yml
- group: design
  href: https://artifacts.apis.io/coval/asyncapi/coval-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coval-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/coval/terms/coval-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coval-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coval/privacy/coval-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coval-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coval/compliance/coval-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coval-compliance.yml
- group: other
  href: https://artifacts.apis.io/coval/eligibility/coval-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coval-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coval/ai-preferences/coval-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coval-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coval/data-license/coval-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coval-data-license.yml
created: '2026-07-17'
description: Coval is the deployment-readiness platform for voice and chat AI agents. Teams simulate thousands of realistic conversation scenarios before launch, monitor real production calls, and improve reliability with metrics and human review. Coval supports inbound/outbound voice, standard chat, chat over WebSocket, chat A2A (JSON-RPC), voice-to-voice models (OpenAI Realtime, Gemini Live), SMS, Pipecat, and LiveKit agents. Its v1 REST API, TypeScript and Python SDKs, Homebrew CLI, and hosted MCP server let developers connect agents, define personas and test sets, launch simulation runs, ingest production conversations and OpenTelemetry traces, define deterministic/statistical/ML/LLM-judge metrics, and route critical calls to human reviewers. Coval is backed by General Catalyst and is SOC 2 Type II, GDPR, and HIPAA compliant.
finops:
- has_sources: true
  method: derived
  name: Coval Finops
  primary_unit: subscription
  service_category: ''
  slug: coval-finops
  template: false
image: https://www.coval.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coval.dev over HTTP; 18 tools listed.
  name: Coval MCP Server
  slug: coval
modified: '2026-09-16'
name: Coval
nav: Providers
network: true
overview: 'Coval publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agents API, API Keys API, Audio API, and 22 more. Tagged areas include Company, AI Agents, Voice AI, Testing, and Evaluation.


  The Coval catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coval''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: Coval Plans Pricing
  plan_count: 3
  slug: coval-plans-pricing
- name: Coval Price Estimates
  plan_count: 0
  slug: coval-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Coval API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 15
  slug: coval-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.01
  coverage:
    artifact_dirs: 45
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 64.7
    developer_ergonomics: 75.0
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coval/coval-2026-07-25T210531.png
security:
- kind: authentication
  name: Coval Authentication
  slug: coval-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Coval Domain Security
  slug: coval-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coval Trust Center
  slug: coval-trust-center
  summary_line: SOC 2 Type II, GDPR, HIPAA
skill_count: 3
skills:
- name: Create a Coval metric and evaluate
  slug: coval-create-metric-and-evaluate
  url: https://artifacts.apis.io/coval/skills/coval-create-metric-and-evaluate.md
- name: Launch a Coval simulation run
  slug: coval-launch-simulation-run
  url: https://artifacts.apis.io/coval/skills/coval-launch-simulation-run.md
- name: Monitor production conversations in Coval
  slug: coval-monitor-production
  url: https://artifacts.apis.io/coval/skills/coval-monitor-production.md
slug: coval
tags:
- Company
- AI Agents
- Voice AI
- Testing
- Evaluation
- Simulation
- Observability
- Conversational AI
- LLM
- Quality Assurance
website: https://coval.ai
---
