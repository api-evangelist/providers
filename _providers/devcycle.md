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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 3
  name: DevCycle Agentic Access
  operation_count: 112
  slug: devcycle-agentic-access
  summary_line: 112 operations · 65 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Audiences API from DevCycle — 3 operation(s) for audiences.
  name: DevCycle Audiences API
  phrasing_intents:
  - id: AudiencesController_create
    intent: Create an audience
    question: How do I create a new audience to segment users?
  - id: AudiencesController_findAll
    intent: List audiences in a project
    question: What audiences have been created in my project?
  - id: AudiencesController_findOne
    intent: Get an audience
    question: How do I look up one audience by key?
  - id: AudiencesController_update
    intent: Update an audience
    question: How do I change the filters of an existing audience?
  - id: AudiencesController_remove
    intent: Delete an audience
    question: How do I delete an audience I no longer need?
  - id: AudiencesController_findUsages
    intent: List where an audience is used
    question: Which features or audiences use a given audience?
  phrasing_ops: 6
  slug: devcycle-audiences-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Audit Log API from DevCycle — 1 operation(s) for audit log.
  name: DevCycle Audit Log API
  phrasing_intents:
  - id: AuditLogController_findAll
    intent: Get the audit log for a feature
    question: Who changed a feature in my project and when?
  phrasing_ops: 1
  slug: devcycle-audit-log-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The [Beta] Semantic Patch API from DevCycle — 1 operation(s) for [beta] semantic patch.
  name: DevCycle [Beta] Semantic Patch API
  phrasing_intents:
  - id: SemanticPatchController_semanticUpdate
    intent: Patch an audience with semantic instructions
    question: Can I change an audience's name or description with a semantic patch?
  phrasing_ops: 1
  slug: devcycle-beta-semantic-patch-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Bucketing API API from DevCycle — 4 operation(s) for bucketing api.
  name: DevCycle Bucketing API
  phrasing_intents:
  - id: getVariableByKey
    intent: Get one variable value for a user
    question: How do I read a single feature variable value for a user?
  - id: getVariables
    intent: Get all variables for a user
    question: How do I fetch every feature variable value for a user at once?
  - id: getFeatures
    intent: Get all feature flags for a user
    question: How do I get all feature flags and their values for a user?
  - id: postEvents
    intent: Track user events
    question: How do I send custom events for a user to DevCycle?
  phrasing_ops: 4
  slug: devcycle-bucketing-api-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Custom Properties API from DevCycle — 2 operation(s) for custom properties.
  name: DevCycle Custom Properties API
  phrasing_intents:
  - id: CustomPropertiesController_create
    intent: Create a custom property
    question: How do I add a custom property for feature flags?
  - id: CustomPropertiesController_findAll
    intent: List custom properties in a project
    question: What custom properties have been defined in my DevCycle project?
  - id: CustomPropertiesController_findOne
    intent: Get a custom property
    question: How do I look up a custom property by its key?
  - id: CustomPropertiesController_update
    intent: Update a custom property
    question: How do I rename a custom property?
  - id: CustomPropertiesController_remove
    intent: Delete a custom property
    question: How do I delete a custom property I no longer use?
  phrasing_ops: 5
  slug: devcycle-custom-properties-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The [Deprecated] Features v1 API from DevCycle — 7 operation(s) for [deprecated] features v1.
  name: DevCycle [Deprecated] Features v1 API
  phrasing_intents:
  - id: FeaturesController_create_v1
    intent: Create a feature
    question: How do I create a new feature with its own variation configurations?
  - id: FeaturesController_findAll_v1
    intent: List features in a project
    question: What features exist in my DevCycle project?
  - id: FeaturesController_createMultiple_v1
    intent: Create several features at once
    question: Can I create many features in one request?
  - id: FeaturesController_findOne_v1
    intent: Get a feature by key or ID
    question: How do I look up a feature's key and control variation by its ID?
  - id: FeaturesController_update_v1
    intent: Update a feature's settings and variations
    question: How do I change the control variation or settings of an existing feature?
  - id: FeaturesController_remove_v1
    intent: Delete a feature and its variables
    question: How do I delete a feature along with its variables?
  - id: FeaturesController_updateStatus_v1
    intent: Set a feature's status
    question: How do I mark an existing feature as complete?
  - id: FeaturesController_findStaticConfiguration_v1
    intent: Get a completed feature's static configuration
    question: What values are set for each variable in a completed feature?
  phrasing_ops: 12
  slug: devcycle-deprecated-features-v1-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The EdgeDB API from DevCycle — 1 operation(s) for edgedb.
  name: DevCycle EdgeDB API
  phrasing_intents:
  - id: patchV1EdgedbByUserId
    intent: Update a user's EdgeDB record
    question: How do I update a user's language or country in EdgeDB?
  phrasing_ops: 1
  slug: devcycle-edgedb-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Environments API from DevCycle — 4 operation(s) for environments.
  name: DevCycle Environments API
  phrasing_intents:
  - id: EnvironmentsController_create
    intent: Create an environment
    question: How do I add a new development or staging environment?
  - id: EnvironmentsController_findAll
    intent: List environments in a project
    question: What environments exist in my DevCycle project?
  - id: EnvironmentsController_findOne
    intent: Get an environment
    question: What type and color is a particular environment?
  - id: EnvironmentsController_update
    intent: Update an environment
    question: How do I rename an environment or change its color?
  - id: EnvironmentsController_remove
    intent: Delete an environment
    question: How do I delete an environment I no longer use?
  - id: SdkKeysController_generate
    intent: Rotate SDK keys for an environment
    question: How do I rotate the client SDK keys for an environment?
  - id: SdkKeysController_invalidate
    intent: Invalidate an SDK key
    question: How do I immediately stop an SDK from working by invalidating its key?
  phrasing_ops: 7
  slug: devcycle-environments-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Feature Change Requests API from DevCycle — 7 operation(s) for feature change requests.
  name: DevCycle Feature Change Requests API
  phrasing_intents:
  - id: FeatureChangeRequestsController_createChangeRequest
    intent: Create a change request for a feature
    question: How do I propose a change to a feature?
  - id: FeatureChangeRequestsController_getPendingFeatureChangeRequests
    intent: List pending change requests for a feature
    question: Which change requests are waiting on a feature?
  - id: FeatureChangeRequestsController_getLatestFeatureChangeRequest
    intent: Get the latest non-draft change request
    question: What is the most recent change request on a feature that isn't a draft?
  - id: FeatureChangeRequestsController_getFeatureChangeRequest
    intent: Get a feature change request
    question: How do I view one change request by ID?
  - id: FeatureChangeRequestsController_submitChangeRequestForReview
    intent: Submit a change request for review
    question: How do I send a change request to reviewers?
  - id: FeatureChangeRequestsController_reviewFeatureChangeRequest
    intent: Review a pending feature change request
    question: How do I approve or reject a pending feature change request?
  - id: FeatureChangeRequestsController_applyFeatureChangeRequest
    intent: Approve or reject a feature change request
    question: Can I merge a pending change request into a feature?
  - id: FeatureChangeRequestsController_cancelFeatureChangeRequest
    intent: Cancel a pending feature change request
    question: How do I cancel a change request that's still pending?
  phrasing_ops: 8
  slug: devcycle-feature-change-requests-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Feature Configurations API from DevCycle — 1 operation(s) for feature configurations.
  name: DevCycle Feature Configurations API
  phrasing_intents:
  - id: FeatureConfigsController_findAll
    intent: List a feature's configurations across environments
    question: What configurations exist for a feature across all environments?
  - id: FeatureConfigsController_update
    intent: Update a feature's configuration in an environment
    question: How do I change the status of a feature configuration?
  phrasing_ops: 2
  slug: devcycle-feature-configurations-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Feature Opt-in API from DevCycle — 2 operation(s) for feature opt-in.
  name: DevCycle Feature Opt-in API
  phrasing_intents:
  - id: getV1OptInConfig
    intent: Get the feature opt-in config
    question: Which features can a user opt in to on the client?
  - id: putV1OptInsByUserId
    intent: Update a user's feature opt-in preferences
    question: How do I record a user's feature opt-in choices?
  phrasing_ops: 2
  slug: devcycle-feature-opt-in-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Features v2 API from DevCycle — 6 operation(s) for features v2.
  name: DevCycle Features v2 API
  phrasing_intents:
  - id: FeaturesController_update
    intent: Update a feature's details
    question: Can I rename a feature or change its description?
  - id: FeaturesController_findOne
    intent: Get a feature by key or ID
    question: Can I fetch a feature's details using its key instead of its ID?
  - id: FeaturesController_create
    intent: Create a feature
    question: How do I create a new feature with a key and configurations?
  - id: FeaturesController_findAll
    intent: List features in a project
    question: Which features exist in my project?
  - id: FeaturesController_findStaticConfiguration
    intent: Get a feature's static configuration
    question: What values does a feature return in each environment when it is complete?
  - id: FeaturesController_updateStaticConfiguration
    intent: Update a feature's static configuration
    question: Can I change the static values of a completed feature?
  - id: FeaturesController_updateStatus
    intent: Set a feature's status
    question: How do I turn a feature on or off?
  - id: FeaturesController_getStaleness
    intent: Check whether a feature is stale
    question: Is one of my feature flags considered stale?
  phrasing_ops: 10
  slug: devcycle-features-v2-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: 'The Integrations: Dynatrace API from DevCycle — 2 operation(s) for integrations: dynatrace.'
  name: 'DevCycle Integrations: Dynatrace API'
  phrasing_intents:
  - id: DynatraceIntegrationController_createIntegration
    intent: Connect a Dynatrace environment
    question: How do I connect a Dynatrace environment to DevCycle?
  - id: DynatraceIntegrationController_getIntegrations
    intent: List Dynatrace integrations
    question: Which Dynatrace environments are integrated with DevCycle?
  - id: DynatraceIntegrationController_deleteEnvironment
    intent: Disconnect a Dynatrace environment
    question: How do I disconnect a Dynatrace environment from DevCycle?
  phrasing_ops: 3
  slug: devcycle-integrations-dynatrace-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: 'The Integrations: Jira API from DevCycle — 3 operation(s) for integrations: jira.'
  name: 'DevCycle Integrations: Jira API'
  phrasing_intents:
  - id: JiraIntegrationController_remove
    intent: Remove the deprecated Jira integration
    question: How do I remove the legacy Jira integration configuration?
  - id: JiraIntegrationController_removeOrganizationConnection
    intent: Remove an organization-wide Jira integration
    question: How do I disconnect Jira from my whole organization?
  - id: JiraIntegrationController_removeProjectConnection
    intent: Remove a Jira integration from one project
    question: How do I disconnect Jira from a single project?
  phrasing_ops: 3
  slug: devcycle-integrations-jira-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Metric Associations API from DevCycle — 1 operation(s) for metric associations.
  name: DevCycle Metric Associations API
  phrasing_intents:
  - id: MetricAssociationsController_findAll
    intent: List metric-feature associations
    question: Which metrics are associated with a given feature?
  - id: MetricAssociationsController_create
    intent: Associate a metric with a feature
    question: How do I track a metric against a feature?
  - id: MetricAssociationsController_remove
    intent: Remove a metric-feature association
    question: How do I stop tracking a metric on a feature?
  phrasing_ops: 3
  slug: devcycle-metric-associations-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Metrics API from DevCycle — 4 operation(s) for metrics.
  name: DevCycle Metrics API
  phrasing_intents:
  - id: MetricsController_create
    intent: Create a metric
    question: How do I define a new metric that tracks a custom event?
  - id: MetricsController_findAll
    intent: List metrics in a project
    question: What metrics are defined in my DevCycle project?
  - id: MetricsController_findOne
    intent: Get a metric
    question: What event and dimension does a particular metric use?
  - id: MetricsController_update
    intent: Update a metric
    question: Can I change the event a metric tracks?
  - id: MetricsController_remove
    intent: Delete a metric
    question: How do I delete a metric I no longer track?
  - id: MetricsController_fetchResults
    intent: Get a metric's results for a feature
    question: How many users saw a feature in a given time window?
  - id: TestMetricResultsController_fetch
    intent: Test metric results for an experiment
    question: What would a metric return for an A/B test with a control and an optimize variation?
  phrasing_ops: 7
  slug: devcycle-metrics-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: 'See the OpenFeature documentation for more information: https://github.com/open-feature/protocol'
  name: DevCycle OpenFeature Remote Evaluation API (OFREP) API
  phrasing_intents:
  - id: postOfrepV1EvaluateFlagsByKey
    intent: Evaluate one flag for a user
    question: How do I check whether a single flag is on for a user?
  - id: postOfrepV1EvaluateFlags
    intent: Evaluate all flags for a user
    question: How do I get every flag value for a user at once?
  phrasing_ops: 2
  slug: devcycle-openfeature-remote-evaluation-api-ofrep-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Overrides API from DevCycle — 3 operation(s) for overrides.
  name: DevCycle Overrides API
  phrasing_intents:
  - id: OverridesController_updateFeatureOverride
    intent: Change the current override for a feature
    question: How do I force a feature to a specific variation for the current user?
  - id: OverridesController_findOne
    intent: Get a feature's override for the current user
    question: Which variation am I currently forced into for a feature?
  - id: OverridesController_deleteOverridesForFeature
    intent: Remove the current override for a feature
    question: How do I clear a user's override on a feature?
  - id: OverridesController_findOverridesForFeature
    intent: List overrides for a feature
    question: Which users have overrides set for a feature?
  - id: OverridesController_findOverridesForProject
    intent: List all current overrides for a project
    question: What overrides has the current user set across the whole project?
  - id: OverridesController_deleteOverridesForProject
    intent: Clear all current overrides for a project
    question: How do I clear every override the current user has set in a project?
  phrasing_ops: 6
  slug: devcycle-overrides-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Project Change Requests API from DevCycle — 1 operation(s) for project change requests.
  name: DevCycle Project Change Requests API
  phrasing_intents:
  - id: ProjectChangeRequestsController_getFeatureChangeRequests
    intent: List feature change requests
    question: Which feature change requests are open in my project?
  phrasing_ops: 1
  slug: devcycle-project-change-requests-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Projects API from DevCycle — 5 operation(s) for projects.
  name: DevCycle Projects API
  phrasing_intents:
  - id: ProjectsController_create
    intent: Create a feature project
    question: How do I create a new project to organize my features?
  - id: ProjectsController_findAll
    intent: List feature projects
    question: Which feature projects do I have access to in DevCycle?
  - id: ProjectsController_findOne
    intent: Get a feature project
    question: What are the details of one project?
  - id: ProjectsController_update
    intent: Rename or recolor a project
    question: Can I rename a project or change its color?
  - id: ProjectsController_remove
    intent: Delete a feature project
    question: How do I delete a project I no longer use?
  - id: ProjectsController_updateSettings
    intent: Update publisher-restricted project settings
    question: How do I update settings on a project that only publishers can change?
  - id: ProjectsController_updateProtectedSettings
    intent: Update a project's protected settings
    question: How do I update the protected settings of a project?
  - id: ProjectsController_getStaleness
    intent: Find stale features in a project
    question: Which features in a project have been stale for a while?
  phrasing_ops: 8
  slug: devcycle-projects-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Results API from DevCycle — 3 operation(s) for results.
  name: DevCycle Results API
  phrasing_intents:
  - id: ResultsController_getTotalEvaluationsPerHourByFeature
    intent: Get total variable evaluations per hour for a feature
    question: How many times has a feature's variable been evaluated each hour?
  - id: ResultsController_getEvaluationsPerHourByProject
    intent: Report hourly variable evaluations per user
    question: How many unique users evaluated a variable each hour in my project?
  - id: ResultsController_getTotalEvaluationsPerHourByProject
    intent: Get total variable evaluations per hour for a project
    question: What is the total number of variable evaluations per hour across my whole project?
  phrasing_ops: 3
  slug: devcycle-results-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The User Profiles API from DevCycle — 1 operation(s) for user profiles.
  name: DevCycle User Profiles API
  phrasing_intents:
  - id: UserProfilesController_findAll
    intent: Get the current user's profile
    question: What feature flags and variables does the current user have in a project?
  - id: UserProfilesController_createOrUpdate
    intent: Create or update the current user's profile
    question: How do I set a user ID on the current user's profile?
  phrasing_ops: 2
  slug: devcycle-user-profiles-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Variables API from DevCycle — 3 operation(s) for variables.
  name: DevCycle Variables API
  phrasing_intents:
  - id: VariablesController_create
    intent: Create a variable
    question: How do I add a new variable to a feature?
  - id: VariablesController_findAll
    intent: List variables in a project
    question: What variables are defined in my DevCycle project?
  - id: VariablesController_findOne
    intent: Get a variable
    question: What type and validation schema does a variable have?
  - id: VariablesController_update
    intent: Update a variable
    question: How do I change a variable's type or validation schema?
  - id: VariablesController_remove
    intent: Delete a variable
    question: How do I delete a variable?
  - id: VariablesController_updateStatus
    intent: Archive or activate a variable
    question: How do I archive a variable I no longer use?
  phrasing_ops: 6
  slug: devcycle-variables-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Variations API from DevCycle — 2 operation(s) for variations.
  name: DevCycle Variations API
  phrasing_intents:
  - id: VariationsController_create
    intent: Create a variation for a feature
    question: How do I add a new variation to a feature?
  - id: VariationsController_findAll
    intent: List a feature's variations
    question: What variations exist for a feature?
  - id: VariationsController_findOne
    intent: Get a feature variation
    question: How do I look up one variation of a feature by key?
  - id: VariationsController_update
    intent: Update a feature variation
    question: Can I rename an existing variation?
  phrasing_ops: 4
  slug: devcycle-variations-api
- baseURL: https://api.devcycle.com/v1
  baseurl_source: declared
  description: The Webhooks API from DevCycle — 2 operation(s) for webhooks.
  name: DevCycle Webhooks API
  phrasing_intents:
  - id: WebhooksController_create
    intent: Create a webhook
    question: How do I get feature events sent to a URL when they fire?
  - id: WebhooksController_findAll
    intent: List a project's webhooks
    question: Which webhooks are configured for my project?
  - id: WebhooksController_update
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: WebhooksController_findOne
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: WebhooksController_remove
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: devcycle-webhooks-api
arazzos:
- description: Create a feature flag, a variable, and a variation via the DevCycle Management API.
  name: DevCycle - create a feature with a variable and variation
  slug: devcycle-create-feature
- description: Fetch all variables and features for a user context and report an event.
  name: DevCycle - evaluate feature flags for a user (Bucketing API)
  slug: devcycle-evaluate-flags
artifact_total: 89
asyncapis:
- description: ''
  name: Devcycle Webhooks
  slug: devcycle-webhooks
collections:
- collection_type: postman
  name: DevCycle Bucketing Audiences API
  slug: postman-devcycle-audiences-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Audit Log API
  slug: postman-devcycle-audit-log-api
- collection_type: postman
  name: DevCycle Bucketing Audiences [Beta] Semantic Patch API
  slug: postman-devcycle-beta-semantic-patch-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Bucketing API API
  slug: postman-devcycle-bucketing-api-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Custom Properties API
  slug: postman-devcycle-custom-properties-api
- collection_type: postman
  name: DevCycle Bucketing Audiences [Deprecated] Features v1 API
  slug: postman-devcycle-deprecated-features-v1-api
- collection_type: postman
  name: DevCycle Bucketing Audiences EdgeDB API
  slug: postman-devcycle-edgedb-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Environments API
  slug: postman-devcycle-environments-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Feature Change Requests API
  slug: postman-devcycle-feature-change-requests-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Feature Configurations API
  slug: postman-devcycle-feature-configurations-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Feature Opt-in API
  slug: postman-devcycle-feature-opt-in-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Features v2 API
  slug: postman-devcycle-features-v2-api
- collection_type: postman
  name: 'DevCycle Bucketing Audiences Integrations: Dynatrace API'
  slug: postman-devcycle-integrations-dynatrace-api
- collection_type: postman
  name: 'DevCycle Bucketing Audiences Integrations: Jira API'
  slug: postman-devcycle-integrations-jira-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Metric Associations API
  slug: postman-devcycle-metric-associations-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Metrics API
  slug: postman-devcycle-metrics-api
- collection_type: postman
  name: DevCycle Bucketing Audiences OpenFeature Remote Evaluation API (OFREP) API
  slug: postman-devcycle-openfeature-remote-evaluation-api-ofrep-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Overrides API
  slug: postman-devcycle-overrides-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Project Change Requests API
  slug: postman-devcycle-project-change-requests-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Projects API
  slug: postman-devcycle-projects-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Results API
  slug: postman-devcycle-results-api
- collection_type: postman
  name: DevCycle Bucketing Audiences User Profiles API
  slug: postman-devcycle-user-profiles-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Variables API
  slug: postman-devcycle-variables-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Variations API
  slug: postman-devcycle-variations-api
- collection_type: postman
  name: DevCycle Bucketing Audiences Webhooks API
  slug: postman-devcycle-webhooks-api
- collection_type: open
  name: DevCycle Bucketing Audiences API
  slug: open-devcycle-audiences-api
- collection_type: open
  name: DevCycle Bucketing Audiences Audit Log API
  slug: open-devcycle-audit-log-api
- collection_type: open
  name: DevCycle Bucketing Audiences [Beta] Semantic Patch API
  slug: open-devcycle-beta-semantic-patch-api
- collection_type: open
  name: DevCycle Bucketing Audiences Bucketing API API
  slug: open-devcycle-bucketing-api-api
- collection_type: open
  name: DevCycle Bucketing Audiences Custom Properties API
  slug: open-devcycle-custom-properties-api
- collection_type: open
  name: DevCycle Bucketing Audiences [Deprecated] Features v1 API
  slug: open-devcycle-deprecated-features-v1-api
- collection_type: open
  name: DevCycle Bucketing Audiences EdgeDB API
  slug: open-devcycle-edgedb-api
- collection_type: open
  name: DevCycle Bucketing Audiences Environments API
  slug: open-devcycle-environments-api
- collection_type: open
  name: DevCycle Bucketing Audiences Feature Change Requests API
  slug: open-devcycle-feature-change-requests-api
- collection_type: open
  name: DevCycle Bucketing Audiences Feature Configurations API
  slug: open-devcycle-feature-configurations-api
- collection_type: open
  name: DevCycle Bucketing Audiences Feature Opt-in API
  slug: open-devcycle-feature-opt-in-api
- collection_type: open
  name: DevCycle Bucketing Audiences Features v2 API
  slug: open-devcycle-features-v2-api
- collection_type: open
  name: 'DevCycle Bucketing Audiences Integrations: Dynatrace API'
  slug: open-devcycle-integrations-dynatrace-api
- collection_type: open
  name: 'DevCycle Bucketing Audiences Integrations: Jira API'
  slug: open-devcycle-integrations-jira-api
- collection_type: open
  name: DevCycle Bucketing Audiences Metric Associations API
  slug: open-devcycle-metric-associations-api
- collection_type: open
  name: DevCycle Bucketing Audiences Metrics API
  slug: open-devcycle-metrics-api
- collection_type: open
  name: DevCycle Bucketing Audiences OpenFeature Remote Evaluation API (OFREP) API
  slug: open-devcycle-openfeature-remote-evaluation-api-ofrep-api
- collection_type: open
  name: DevCycle Bucketing Audiences Overrides API
  slug: open-devcycle-overrides-api
- collection_type: open
  name: DevCycle Bucketing Audiences Project Change Requests API
  slug: open-devcycle-project-change-requests-api
- collection_type: open
  name: DevCycle Bucketing Audiences Projects API
  slug: open-devcycle-projects-api
- collection_type: open
  name: DevCycle Bucketing Audiences Results API
  slug: open-devcycle-results-api
- collection_type: open
  name: DevCycle Bucketing Audiences User Profiles API
  slug: open-devcycle-user-profiles-api
- collection_type: open
  name: DevCycle Bucketing Audiences Variables API
  slug: open-devcycle-variables-api
- collection_type: open
  name: DevCycle Bucketing Audiences Variations API
  slug: open-devcycle-variations-api
- collection_type: open
  name: DevCycle Bucketing Audiences Webhooks API
  slug: open-devcycle-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/devcycle/plans/devcycle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devcycle-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.devcycle.com/rss/
- group: other
  href: https://artifacts.apis.io/devcycle/capabilities/devcycle-capability-edges.yml
  title: DevCycle Business Capability Map
  type: CapabilityMap
  url: capabilities/devcycle-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/devcycle/overlays/devcycle-bucketing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devcycle-bucketing-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/devcycle/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.devcycle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devcycle.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.devcycle.com/management-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devcycle.com/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.devcycle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://devcycle.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devcycle.com/company/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devcycle.com/company/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docs.devcycle.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.devcycle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevCycleHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://devcycle.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.devcycle.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.devcycle.com/sdk/lifecycle/
- group: auth
  title: ''
  type: Compliance
  url: https://devcycle.com/security
- group: company
  title: ''
  type: Website
  url: https://www.devcycle.com/
- group: build
  href: https://artifacts.apis.io/devcycle/packages/devcycle-packages.yml
  title: ''
  type: Packages
  url: packages/devcycle-packages.yml
- group: build
  href: https://artifacts.apis.io/devcycle/packages/devcycle-packages.yml
  title: ''
  type: SDKs
  url: packages/devcycle-packages.yml
- group: build
  href: https://artifacts.apis.io/devcycle/cli/devcycle-cli.yml
  title: ''
  type: CLI
  url: cli/devcycle-cli.yml
- group: agent
  href: https://artifacts.apis.io/devcycle/mcp/devcycle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devcycle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/devcycle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/devcycle/asyncapi/devcycle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/devcycle-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/devcycle/well-known/devcycle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devcycle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/devcycle/well-known/devcycle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/devcycle-security.txt
- group: agent
  href: https://artifacts.apis.io/devcycle/llms/devcycle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devcycle-llms.txt
- group: auth
  href: https://artifacts.apis.io/devcycle/authentication/devcycle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devcycle-authentication.yml
- group: design
  href: https://artifacts.apis.io/devcycle/conventions/devcycle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devcycle-conventions.yml
- group: design
  href: https://artifacts.apis.io/devcycle/errors/devcycle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/devcycle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/devcycle/lifecycle/devcycle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devcycle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/devcycle/data-model/devcycle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devcycle-data-model.yml
- group: design
  href: https://artifacts.apis.io/devcycle/conformance/devcycle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devcycle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/devcycle/agentic-access/devcycle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devcycle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/devcycle/security/devcycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devcycle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/devcycle/security/devcycle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/devcycle-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/DevCycleHQ/.github/blob/main/.github/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/devcycle/security/devcycle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devcycle-trust-center.yml
- group: design
  href: https://artifacts.apis.io/devcycle/arazzo/devcycle-create-feature.yml
  title: Create a feature with a variable and variation
  type: Arazzo
  url: arazzo/devcycle-create-feature.yml
- group: design
  href: https://artifacts.apis.io/devcycle/arazzo/devcycle-evaluate-flags.yml
  title: Evaluate feature flags for a user
  type: Arazzo
  url: arazzo/devcycle-evaluate-flags.yml
- group: commercial
  href: https://artifacts.apis.io/devcycle/terms/devcycle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devcycle-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/devcycle/deprecation/devcycle-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/devcycle-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/devcycle/compliance/devcycle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/devcycle-compliance.yml
- group: other
  href: https://artifacts.apis.io/devcycle/eligibility/devcycle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devcycle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/devcycle/ai-preferences/devcycle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/devcycle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/devcycle/data-license/devcycle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devcycle-data-license.yml
created: '2026-07-17'
description: DevCycle is an OpenFeature-native feature flag and feature management platform (a Dynatrace company) for creating, targeting, rolling out, and cleaning up feature flags without disrupting developer workflow. It exposes a Management API for administering projects, environments, features, variables, variations, and audiences, and a Bucketing API for server-side flag evaluation, backed by client and server SDKs across every major language, OpenFeature providers, a `dvc` CLI, a Terraform provider, and an official hosted MCP server for AI coding agents.
finops:
- has_sources: true
  method: derived
  name: DevCycle Finops
  primary_unit: subscription
  service_category: ''
  slug: devcycle-finops
  template: false
image: https://devcycle.com/social-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.devcycle.com; 22 tools listed.
  name: DevCycle MCP Server
  slug: devcycle
modified: '2026-10-06'
name: DevCycle
nav: Providers
network: true
overview: 'DevCycle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Audiences API, Audit Log API, [Beta] Semantic Patch API, and 22 more. Tagged areas include Company, Enterprise Saas, Feature Flags, Feature Management, and Feature Flags as a Service.


  The DevCycle catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DevCycle''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 42 more developer resources.'
plans:
- name: DevCycle Plans Pricing
  plan_count: 4
  slug: devcycle-plans-pricing
- name: DevCycle Price Estimates
  plan_count: 0
  slug: devcycle-price-estimates
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: DevCycle API Rules
  rule_count: 56
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 14
  slug: devcycle-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.55
  coverage:
    artifact_dirs: 45
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 90.4
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 80.2
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/devcycle/devcycle-2026-07-25T211810.png
security:
- kind: authentication
  name: DevCycle Authentication
  slug: devcycle-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: DevCycle Domain Security
  slug: devcycle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DevCycle Vulnerability Disclosure
  slug: devcycle-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: DevCycle Trust Center
  slug: devcycle-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 1
skills:
- name: Create and roll out a DevCycle feature flag
  slug: devcycle-create-feature-flag
  url: https://artifacts.apis.io/devcycle/skills/devcycle-create-feature-flag.md
slug: devcycle
tags:
- Company
- Enterprise Saas
- Feature Flags
- Feature Management
- Feature Flags as a Service
- Experimentation
- OpenFeature
- Developer Tools
- DevOps
website: https://www.devcycle.com/
---
