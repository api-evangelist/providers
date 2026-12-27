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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: CircleCI Agentic Access
  operation_count: 247
  slug: circleci-agentic-access
  summary_line: 247 operations · 118 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://runner.circleci.com
  baseurl_source: declared
  description: The CircleCI Self-Hosted Runner API enables management and execution of jobs on self-hosted runner infrastructure. It provides endpoints for listing available runners, managing runner tasks, and query
  name: CircleCI Self-Hosted Runner API
  phrasing_intents:
  - id: listRunners
    intent: List self-hosted runners
    question: Which self-hosted runners are connected to my account?
  phrasing_ops: 1
  slug: runner-api
- baseURL: https://api.example.com
  baseurl_source: declared
  description: CircleCI Webhooks allow developers to receive real-time notifications about events in their CI/CD pipelines by configuring HTTP callbacks. Webhooks can be set up through project settings to notify ext
  name: CircleCI Webhooks
  slug: webhooks
- description: CircleCI Orbs are shareable, reusable packages of CircleCI configuration that simplify build setup and integration with third-party tools. The Orbs Registry on the CircleCI Developer Hub provides a se
  name: CircleCI Orbs Registry
  slug: orbs
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for listing and downloading build artifacts.
  name: CircleCI Artifact API
  phrasing_intents:
  - id: listBuildArtifacts
    intent: List artifacts from a build
    question: What files were produced by a specific build?
  - id: listLatestArtifacts
    intent: List artifacts from the latest build
    question: What did the most recent build of my project produce?
  phrasing_ops: 2
  slug: circleci-artifact-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for retrieving build details, triggering builds, retrying builds, and canceling builds.
  name: CircleCI Build API
  phrasing_intents:
  - id: listProjectBuilds
    intent: List builds for a project
    question: What builds have run on my repository recently?
  - id: triggerBuild
    intent: Trigger a new build
    question: How do I kick off a new build of my project?
  - id: triggerBranchBuild
    intent: Trigger a build on a specific branch
    question: Can I trigger a build on a branch that isn't the default one?
  - id: getBuild
    intent: Get details of one build
    question: What steps and timing did a specific build go through?
  - id: retryBuild
    intent: Retry a failed build
    question: Can I retry a build that failed without changing its revision?
  - id: cancelBuild
    intent: Cancel a running build
    question: Can I stop a build that is still running?
  - id: listRecentBuilds
    intent: List recent builds across projects
    question: Which builds have run across all my followed projects recently?
  phrasing_ops: 7
  slug: circleci-build-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for managing contexts, which are used to secure and share environment variables across projects.
  name: CircleCI Context API
  phrasing_intents:
  - id: listContexts
    intent: List contexts
    question: Which contexts exist for my organization?
  - id: createContext
    intent: Create a context
    question: How do I create a context to share environment variables across projects?
  - id: getContext
    intent: Get a context
    question: What are the details of a specific context?
  - id: deleteContext
    intent: Delete a context
    question: How do I delete a context and all its environment variables?
  - id: listContextEnvironmentVariables
    intent: List a context's environment variables
    question: Which environment variables are stored in a context?
  - id: addOrUpdateContextEnvironmentVariable
    intent: Add or update an environment variable in a context
    question: How do I add a new environment variable to a context?
  - id: deleteContextEnvironmentVariable
    intent: Remove an environment variable from a context
    question: How do I remove an environment variable from a context?
  phrasing_ops: 7
  slug: circleci-context-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for retrieving workflow and job metrics, summary data, and test performance insights.
  name: CircleCI Insights API
  phrasing_intents:
  - id: getProjectWorkflowMetrics
    intent: Get workflow success and duration metrics
    question: What is the success rate of workflows in my project?
  - id: getWorkflowRuns
    intent: List recent runs of a workflow
    question: What is the status of the latest runs of a workflow?
  - id: getWorkflowJobMetrics
    intent: Get job success and duration metrics
    question: What are the success rates of jobs in a workflow?
  - id: getWorkflowTestMetrics
    intent: Get failing and slow tests in a workflow
    question: Which tests fail most often in a workflow?
  phrasing_ops: 4
  slug: circleci-insights-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for retrieving job details, artifacts, and test metadata associated with pipeline jobs.
  name: CircleCI Job API
  phrasing_intents:
  - id: getJob
    intent: Get a job's status and duration
    question: How long did a particular job run and what executor did it use?
  - id: cancelJob
    intent: Cancel a running job
    question: How do I stop a job that is still running?
  - id: listJobArtifacts
    intent: List the artifacts a job produced
    question: Where can I download the artifacts from one job?
  - id: listJobTests
    intent: List test results for a job
    question: What test results were collected for a job?
  phrasing_ops: 4
  slug: circleci-job-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for triggering, retrieving, and managing pipelines and their configurations.
  name: CircleCI Pipeline API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines for projects I follow
    question: Which pipelines have been built on the projects I follow?
  - id: continuePipeline
    intent: Continue a pipeline from setup
    question: How do I continue a pipeline after a setup workflow?
  - id: getPipeline
    intent: Get a pipeline by ID
    question: What is the status of a specific pipeline?
  - id: getPipelineConfig
    intent: Get a pipeline's configuration
    question: Where can I see the source configuration of a pipeline?
  - id: listPipelineWorkflows
    intent: List workflows in a pipeline
    question: Which workflows are in a pipeline?
  - id: listProjectPipelines
    intent: List a project's pipelines
    question: Which pipelines exist for a given branch of a project?
  - id: triggerPipeline
    intent: Trigger a new pipeline
    question: How do I kick off a new build on a project?
  - id: listMyProjectPipelines
    intent: List pipelines I triggered on a project
    question: Which pipelines on a project did I trigger?
  phrasing_ops: 8
  slug: circleci-pipeline-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for listing followed projects and managing project settings.
  name: CircleCI Project API
  phrasing_intents:
  - id: listProjects
    intent: List followed projects
    question: Which projects am I following on CircleCI?
  - id: followProject
    intent: Follow a project
    question: How do I start following a new repository?
  - id: getProject
    intent: Get a project by slug
    question: What are the details of a project given its slug?
  - id: listCheckoutKeys
    intent: List a project's checkout keys
    question: Which SSH keys are set up for a project?
  - id: createCheckoutKey
    intent: Create a checkout key
    question: How do I add a new SSH key to a project?
  - id: getCheckoutKey
    intent: Get a checkout key
    question: What does a specific checkout key look like?
  - id: deleteCheckoutKey
    intent: Delete a checkout key
    question: How do I remove an old SSH key from a project?
  - id: listProjectEnvironmentVariables
    intent: List a project's environment variables
    question: Which environment variables are set on a project?
  phrasing_ops: 11
  slug: circleci-project-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for managing runner resource classes, which define the compute resources available for self-hosted runner jobs.
  name: CircleCI Resource Class API
  phrasing_intents:
  - id: listResourceClasses
    intent: List self-hosted runner resource classes
    question: Which runner resource classes are available for my self-hosted runners?
  - id: createResourceClass
    intent: Create a self-hosted runner resource class
    question: How do I define a new compute resource class for my self-hosted runners?
  - id: getResourceClass
    intent: Get a self-hosted runner resource class
    question: What are the details of one runner resource class?
  - id: deleteResourceClass
    intent: Delete a self-hosted runner resource class
    question: How do I stop runners from using a resource class?
  phrasing_ops: 4
  slug: circleci-resource-class-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for querying task counts and managing tasks assigned to self-hosted runners.
  name: CircleCI Runner Task API
  phrasing_intents:
  - id: getUnclaimedTaskCount
    intent: Count unclaimed runner tasks
    question: How many runner tasks are waiting to be claimed for a resource class?
  - id: getRunningTaskCount
    intent: Count running runner tasks
    question: How many runner tasks are currently running for a resource class?
  phrasing_ops: 2
  slug: circleci-runner-task-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for creating, updating, and managing scheduled pipeline triggers.
  name: CircleCI Schedule API
  phrasing_intents:
  - id: listSchedules
    intent: List a project's scheduled pipeline triggers
    question: Which pipelines are scheduled to run on my project?
  - id: createSchedule
    intent: Schedule a pipeline to run on a timetable
    question: How do I run a pipeline automatically every night?
  - id: getSchedule
    intent: Get a scheduled trigger
    question: What timetable does a particular schedule use?
  - id: updateSchedule
    intent: Change a scheduled trigger's timetable or parameters
    question: Can I change when a scheduled pipeline runs?
  - id: deleteSchedule
    intent: Delete a scheduled trigger
    question: How do I stop a pipeline from running on a schedule?
  phrasing_ops: 5
  slug: circleci-schedule-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for managing SSH keys and checkout keys for projects.
  name: CircleCI SSH Key API
  phrasing_intents:
  - id: addSSHKey
    intent: Add an SSH key to a project
    question: How do I let builds clone from a private repo over SSH?
  - id: listCheckoutKeys
    intent: List a project's checkout keys
    question: Which SSH keys are checked out on my project?
  - id: createCheckoutKey
    intent: Create a checkout key
    question: Can CircleCI generate a new checkout key for a project?
  - id: getCheckoutKey
    intent: Get a checkout key by fingerprint
    question: How do I look up one checkout key by its fingerprint?
  - id: deleteCheckoutKey
    intent: Delete a checkout key
    question: How do I remove an old checkout key?
  phrasing_ops: 5
  slug: circleci-ssh-key-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for retrieving test metadata collected during builds.
  name: CircleCI Test Metadata API
  phrasing_intents:
  - id: listBuildTests
    intent: List test metadata for a build
    question: How do I get the test results collected from a build?
  phrasing_ops: 1
  slug: circleci-test-metadata-api
- baseURL: https://circleci.com/api/v1.1
  baseurl_source: contract
  description: Endpoints for retrieving information about the authenticated user.
  name: CircleCI User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the authenticated user
    question: Who am I authenticated as in CircleCI?
  - id: getCollaborations
    intent: List organizations and accounts I collaborate with
    question: Which organizations and accounts am I a collaborator on?
  phrasing_ops: 2
  slug: circleci-user-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for creating, updating, listing, and deleting outbound webhook subscriptions.
  name: CircleCI Webhook API
  phrasing_intents:
  - id: listWebhooks
    intent: List outbound webhooks
    question: Which webhooks are sending CircleCI events to my URL?
  - id: createWebhook
    intent: Create an outbound webhook
    question: How do I send CircleCI build events to my own server?
  - id: getWebhook
    intent: Get an outbound webhook
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Update an outbound webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete an outbound webhook
    question: How do I stop CircleCI from sending events to a URL?
  phrasing_ops: 5
  slug: circleci-webhook-api
- baseURL: https://circleci.com/api/v2
  baseurl_source: declared
  description: Endpoints for retrieving workflow details, managing workflow status, and rerunning workflows.
  name: CircleCI Workflow API
  phrasing_intents:
  - id: getWorkflow
    intent: Get a workflow's status and timing
    question: What is the status of a particular workflow?
  - id: approveWorkflowJob
    intent: Approve a pending job in a workflow
    question: How do I approve a job that is waiting on approval?
  - id: cancelWorkflow
    intent: Cancel a running workflow
    question: How do I stop a workflow that is still running?
  - id: rerunWorkflow
    intent: Rerun a workflow
    question: How do I rerun a workflow that failed?
  - id: listWorkflowJobs
    intent: List the jobs in a workflow
    question: Which jobs belong to a given workflow?
  phrasing_ops: 5
  slug: circleci-workflow-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Credit spend aggregated by job, workflow or pipeline.
  name: CircleCI Analysis API
  phrasing_intents:
  - id: post-analysis-charges
    intent: Rank entities by what they were charged
    question: Which jobs, workflows or pipelines cost the most in credits?
  - id: post-analysis-jobs
    intent: Aggregate job results across runs
    question: How flaky are the jobs across my projects?
  - id: post-analysis-tests
    intent: Aggregate test results across runs
    question: Which tests flaked most in my projects?
  - id: post-analysis-usage
    intent: Rank entities by resource usage
    question: Which jobs, workflows or pipelines used the most CPU and memory?
  phrasing_ops: 4
  slug: circleci-analysis-api
- baseURL: https://circleci.com
  baseurl_source: declared
  conformant_ops: 0
  description: Resource classes and images available to each executor.
  name: CircleCI Catalog API
  phrasing_intents:
  - id: get-catalog-offerings
    intent: List executor images each resource class accepts
    question: Which Docker images can I use for each resource class?
  - id: get-catalog-resource-classes
    intent: List resource classes per executor
    question: What CPU and RAM does each resource class offer for an executor?
  phrasing_ops: 2
  slug: circleci-catalog-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Configuration compilation and validation.
  name: CircleCI Configs API
  phrasing_intents:
  - id: post-configs-compile
    intent: Compile a pipeline config with orbs
    question: How do I expand orbs and resolve parameters in a pipeline config before saving it?
  phrasing_ops: 1
  slug: circleci-configs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Restrictions that limit which projects, groups, or expressions may use a context.
  name: CircleCI Context Restrictions API
  phrasing_intents:
  - id: get-context-restrictions
    intent: List a context's restrictions
    question: Which projects, groups or expressions are restricted from using a context?
  - id: post-context-restrictions
    intent: Restrict a context to projects, groups or expressions
    question: How do I limit which projects can read a context?
  - id: delete-context-restrictions-by-id
    intent: Delete a context restriction
    question: How do I remove a project or group restriction from a context?
  phrasing_ops: 3
  slug: circleci-context-restrictions-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Secret contexts that provide environment variables to jobs at runtime.
  name: CircleCI Contexts API
  phrasing_intents:
  - id: get-contexts
    intent: List an organization's contexts
    question: Which contexts exist in my CircleCI organization?
  - id: post-contexts
    intent: Create an organization context
    question: How do I create a new context to hold secrets for my organization?
  - id: get-contexts-by-id
    intent: Get a context
    question: What restrictions apply to a specific context?
  - id: delete-contexts-by-id
    intent: Delete a context
    question: How do I remove a context I no longer need?
  - id: get-contexts-by-id-env-vars
    intent: List a context's environment variables
    question: Which environment variables are stored in a context?
  - id: delete-contexts-by-id-env-vars
    intent: Delete an environment variable from a context
    question: How do I remove one environment variable from a context?
  - id: post-contexts-by-id-env-vars-set
    intent: Set an environment variable in a context
    question: How do I store a secret in a context?
  phrasing_ops: 7
  slug: circleci-contexts-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Release tracker components representing deployable units.
  name: CircleCI Deploy Components API
  phrasing_intents:
  - id: get-deploy-components
    intent: List deploy components
    question: Which deploy components exist in my organization?
  - id: get-deploy-components-by-id
    intent: Get a deploy component
    question: What is the current state of one deploy component?
  - id: get-deploy-components-by-id-versions
    intent: List a component's versions
    question: Which versions of a component have been deployed?
  phrasing_ops: 3
  slug: circleci-deploy-components-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Async requests to validate a CircleCI config and generate a suggested deploy config.
  name: CircleCI Deploy Config Suggestions API
  phrasing_intents:
  - id: post-deploy-config-suggestions
    intent: Suggest a deploy or rollback config
    question: Can CircleCI suggest a deploy pipeline config for my project?
  - id: get-deploy-config-suggestions-by-id
    intent: Check a deploy config suggestion request
    question: Has my deploy config suggestion request finished?
  phrasing_ops: 2
  slug: circleci-deploy-config-suggestions-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: A deployment is one attempt to move a deploy component to a target version in an environment. Read in the scope of an organization via filter[org_id].
  name: CircleCI Deploy Deployments API
  phrasing_intents:
  - id: get-deploy-deployments
    intent: List an organization's deployments
    question: What deployments have been made in my CircleCI organization, newest first?
  phrasing_ops: 1
  slug: circleci-deploy-deployments-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Async requests to generate a human-readable summary of a code diff.
  name: CircleCI Deploy Diff Summaries API
  phrasing_intents:
  - id: post-deploy-diff-summaries
    intent: Summarize a deployment diff asynchronously
    question: How do I get a summary of a deployment diff without waiting for it?
  - id: get-deploy-diff-summaries-by-id
    intent: Check a deployment diff summary request
    question: Has my async deployment diff summary finished?
  phrasing_ops: 2
  slug: circleci-deploy-diff-summaries-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Release tracker environments for deployment management.
  name: CircleCI Deploy Environments API
  phrasing_intents:
  - id: get-deploy-environments
    intent: List deploy environments
    question: Which deploy environments exist in my organization?
  - id: get-deploy-environments-by-id
    intent: Get a deploy environment
    question: How do I look up one deploy environment by id?
  phrasing_ops: 2
  slug: circleci-deploy-environments-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Ingest hooks that receive deploy validation payloads from an external monitoring provider and match them against the organization's active validation plans.
  name: CircleCI Deploy Hooks API
  phrasing_intents:
  - id: post-deploy-hooks-by-id-validate
    intent: Validate a deploy hook payload
    question: How do I send a validation payload to a deploy hook?
  phrasing_ops: 1
  slug: circleci-deploy-hooks-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Per-project deploy configuration — the pipeline definitions run to deploy and to roll back. A singleton per project rather than an independently addressable resource.
  name: CircleCI Deploy Settings API
  phrasing_intents:
  - id: get-deploy-settings
    intent: Get a project's deploy settings
    question: How do I see the deploy settings for a project?
  phrasing_ops: 1
  slug: circleci-deploy-settings-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: RBAC groups within an organization. Used to scope access to resources such as the contexts a group may execute.
  name: CircleCI Groups API
  phrasing_intents:
  - id: get-groups
    intent: List groups owned by an organization
    question: Which groups does my organization own?
  - id: post-groups
    intent: Create a group owned by an organization
    question: How do I create a new group for my organization?
  - id: get-groups-by-id
    intent: Get a group by id
    question: What are the details of a specific group?
  - id: put-groups-by-id
    intent: Update a group's editable fields
    question: How do I rename a group or change its editable fields?
  - id: delete-groups-by-id
    intent: Delete a group
    question: How do I delete a group I no longer need?
  - id: post-groups-by-id-add-members
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: post-groups-by-id-add-projects
    intent: Grant a group a role on projects
    question: How do I give a group a role on a project?
  - id: get-groups-by-id-members
    intent: List the members of a group
    question: Who are the members of a group?
  phrasing_ops: 10
  slug: circleci-groups-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Individual units of work within a workflow. Each job runs in its own execution environment and produces artifacts, test results, and logs.
  name: CircleCI Jobs API
  phrasing_intents:
  - id: get-jobs
    intent: List the jobs in a workflow
    question: Which jobs ran in a particular workflow?
  - id: get-jobs-by-id
    intent: Get a job's steps and parallel executions
    question: What steps did a job run, and how did its parallel executions go?
  - id: get-jobs-by-id-artifacts
    intent: List a job's artifacts
    question: What artifacts did a job produce?
  - id: get-jobs-by-id-resource-usage
    intent: Get a job's CPU, memory and network usage
    question: How much CPU and memory did a job use?
  - id: get-jobs-by-id-stderr
    intent: Read a job step's stderr
    question: Where do I read the error output of a job step?
  - id: get-jobs-by-id-stdout
    intent: Get a job step's output
    question: How do I read the output of one step of a job?
  - id: get-jobs-by-id-stdout-condensed
    intent: Condense a job step's stdout to error lines
    question: Can I get just the most error-relevant lines of a job step's output?
  - id: get-jobs-by-id-test-atoms
    intent: Get a job's test atoms (experimental)
    question: Can I read the raw test atoms a job produced?
  phrasing_ops: 10
  slug: circleci-jobs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Time-bucketed count metrics (test result counts and test flake counts) over a time window.
  name: CircleCI Metric API
  phrasing_intents:
  - id: post-metric-counts
    intent: Get time-bucketed counts for a metric
    question: How do I get test result counts over time for a project?
  - id: post-metric-distributions
    intent: Get time-bucketed percentiles for a metric
    question: How do I get test duration percentiles over time?
  phrasing_ops: 2
  slug: circleci-metric-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Scoping containers that group orbs under an organization. An orb's full name is namespace/orb-name.
  name: CircleCI Namespaces API
  phrasing_intents:
  - id: get-namespaces
    intent: List namespaces
    question: Which CircleCI namespaces exist?
  - id: post-namespaces
    intent: Create a namespace
    question: How do I create a new namespace for an organization?
  - id: post-namespaces-import
    intent: Import a namespace
    question: Can I import an existing namespace into CircleCI?
  - id: get-namespaces-by-id
    intent: Get a namespace
    question: What are the details of one namespace?
  - id: delete-namespaces-by-id
    intent: Delete a namespace
    question: How do I delete a namespace?
  - id: post-namespaces-by-id-rename
    intent: Rename a namespace
    question: Can I rename an existing namespace?
  phrasing_ops: 6
  slug: circleci-namespaces-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Per-user and per-project notification channel configuration — the email address or Slack channel a notification is delivered to.
  name: CircleCI Notification Channel Configs API
  phrasing_intents:
  - id: get-notification-channel-configs
    intent: List notification channel configs
    question: Which notification channels are configured for my projects?
  - id: post-notification-channel-configs
    intent: Create or replace a notification channel config
    question: How do I create or overwrite a notification channel config?
  - id: get-notification-channel-configs-by-id
    intent: Get a notification channel config
    question: What target and settings does one notification channel config have?
  - id: delete-notification-channel-configs-by-id
    intent: Delete a notification channel config
    question: How do I remove a notification channel config?
  - id: post-notification-channel-configs-by-id-update
    intent: Enable or disable a notification channel config
    question: Can I turn a notification channel config on or off without resending it?
  phrasing_ops: 5
  slug: circleci-notification-channel-configs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Currently Slack workspace integrations for an organization. Manage the connection used to deliver CircleCI notifications.
  name: CircleCI Notification Integrations API
  phrasing_intents:
  - id: get-notification-integrations
    intent: List notification integrations
    question: Which Slack integrations are set up for my CircleCI org?
  - id: get-notification-integrations-by-id
    intent: Get a notification integration
    question: How do I see the details of one notification integration?
  - id: delete-notification-integrations-by-id
    intent: Revoke a notification integration
    question: How do I revoke a Slack integration and its token?
  - id: post-notification-integrations-by-id-set-status
    intent: Enable or disable a notification integration
    question: How do I turn off delivery through a Slack integration?
  phrasing_ops: 4
  slug: circleci-notification-integrations-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: 'Links between a CircleCI user and an external identity on a third-party connection (e.g. a Slack user). Used to deliver notifications, enable interactivity, and tag authors on that identity. Keyed by '
  name: CircleCI Notification Links API
  phrasing_intents:
  - id: get-notification-links
    intent: List external identity notification links
    question: Which external identity links are connected to my user account?
  - id: delete-notification-links
    intent: Remove an external identity link
    question: How do I remove a notification link for my own identity on CircleCI?
  phrasing_ops: 2
  slug: circleci-notification-links-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Per-user and per-project notification preference matrix. Read the matrix or bulk-toggle entries; scoped via filter[scope]=user|project.
  name: CircleCI Notification Preferences API
  phrasing_intents:
  - id: get-notification-preferences
    intent: Get notification preferences for an org or project
    question: What notification preferences does my CircleCI organization have?
  - id: post-notification-preferences
    intent: Update notification preferences in bulk
    question: How do I change several notification settings at once?
  phrasing_ops: 2
  slug: circleci-notification-preferences-api
- baseURL: https://circleci.com
  baseurl_source: declared
  conformant_ops: 0
  description: Taxonomy labels for organizing and discovering orbs in the registry.
  name: CircleCI Orb Categories API
  phrasing_intents:
  - id: get-orb-categories
    intent: List orb categories
    question: What orb categories are available for CircleCI orbs?
  phrasing_ops: 1
  slug: circleci-orb-categories-api
- baseURL: https://circleci.com
  baseurl_source: declared
  conformant_ops: 0
  description: Reusable configuration packages published to the orb registry. Each orb belongs to a namespace and has one or more versioned releases.
  name: CircleCI Orb Packages API
  phrasing_intents:
  - id: get-orb-packages
    intent: List orb packages
    question: Which CircleCI orbs are listed in a namespace?
  - id: post-orb-packages
    intent: Create an orb package
    question: How do I publish a new orb package?
  - id: post-orb-packages-import
    intent: Import an orb package
    question: Can an admin import an orb from YAML?
  - id: post-orb-packages-validate
    intent: Validate orb YAML
    question: Is this orb YAML valid before I publish it?
  - id: get-orb-packages-by-id
    intent: Get an orb package
    question: How do I look up one orb package by ID?
  - id: post-orb-packages-by-id-add-category
    intent: Add a category to an orb
    question: How do I tag an orb with a category?
  - id: post-orb-packages-by-id-remove-category
    intent: Remove a category from an orb
    question: How do I untag an orb from a category?
  - id: post-orb-packages-by-id-set-listed
    intent: List or unlist an orb
    question: How do I make an orb visible in the orb registry?
  phrasing_ops: 8
  slug: circleci-orb-packages-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Individual published releases of an orb, identified by semantic version. Each version contains the orb's source configuration.
  name: CircleCI Orb Versions API
  phrasing_intents:
  - id: get-orb-versions
    intent: List an orb's versions
    question: Which versions exist for a given orb?
  - id: post-orb-versions
    intent: Create an orb version from YAML
    question: How do I publish a new version of an orb from its YAML source?
  - id: post-orb-versions-import
    intent: Admin-import an orb version
    question: Can an admin import an orb version by its YAML and version number?
  - id: get-orb-versions-by-id
    intent: Get an orb version
    question: How do I look up a single orb version by ID?
  - id: post-orb-versions-by-id-promote
    intent: Promote an orb version to a channel
    question: How do I promote an orb version to a channel?
  - id: get-orb-versions-by-id-source
    intent: Get an orb version's raw YAML
    question: How do I download the raw YAML source of an orb version?
  phrasing_ops: 6
  slug: circleci-orb-versions-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Organizations are the top-level account entity. All projects, pipelines, and billing belong to an org.
  name: CircleCI Orgs API
  phrasing_intents:
  - id: get-orgs
    intent: List organizations I belong to
    question: Which CircleCI organizations does my API token have access to?
  - id: get-orgs-by-id
    intent: Get an organization by UUID
    question: How do I fetch an organization's details from its UUID?
  - id: get-orgs-by-id-settings
    intent: Get an organization's settings
    question: What settings are configured for my organization?
  - id: get-orgs-by-id-sso-group-mappings
    intent: List an organization's SSO group mappings
    question: Which SSO groups are mapped to roles in my organization?
  - id: put-orgs-by-id-sso-group-mappings
    intent: Replace an organization's SSO group mappings
    question: How do I update the SSO group-to-role mappings in an organization?
  - id: post-orgs-by-id-update-settings
    intent: Update an organization's settings
    question: How do I disable AI agents for my organization?
  phrasing_ops: 6
  slug: circleci-orgs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Pipeline definitions describe how to build, test, and deploy a project.
  name: CircleCI Pipelines API
  phrasing_intents:
  - id: get-pipelines
    intent: List a project's pipelines
    question: Which pipelines are configured in my project?
  - id: post-pipelines
    intent: Create a pipeline
    question: How do I add a new pipeline to a project?
  - id: get-pipelines-by-id
    intent: Get a pipeline
    question: How do I fetch one pipeline by its ID?
  - id: delete-pipelines-by-id
    intent: Delete a pipeline
    question: How do I remove a pipeline?
  - id: post-pipelines-by-id-update
    intent: Partially update a pipeline
    question: How do I rename or change the config file of an existing pipeline?
  phrasing_ops: 5
  slug: circleci-pipelines-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Projects represent a source code repository connected to CircleCI. A project typically contains pipelines, environment variables, and settings.
  name: CircleCI Projects API
  phrasing_intents:
  - id: get-projects
    intent: Find projects matching filters
    question: Which projects does the authenticated user follow?
  - id: get-projects-by-id
    intent: Get a project by UUID
    question: How do I look up a single project's details from its UUID?
  - id: get-projects-by-id-environment-variables
    intent: List a project's environment variables
    question: What environment variables are set on a project?
  - id: post-projects-by-id-environment-variables
    intent: Set an environment variable on a project
    question: How do I add a secret to a project's environment variables?
  - id: delete-projects-by-id-environment-variables-by-name
    intent: Remove an environment variable from a project
    question: How do I remove a secret from a project?
  - id: post-projects-by-id-rollback
    intent: Roll back a deployed component
    question: How do I roll back a deployed component to an earlier version?
  - id: get-projects-by-id-settings
    intent: Get a project's settings
    question: What settings are configured for a project?
  - id: post-projects-by-id-update-settings
    intent: Update a project's settings
    question: How do I disable SSH on a project?
  phrasing_ops: 8
  slug: circleci-projects-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: VCS provider branches available to a project.
  name: CircleCI Provider Branches API
  phrasing_intents:
  - id: get-provider-branches
    intent: List branches of a repository
    question: Which branches exist in my GitHub repository?
  phrasing_ops: 1
  slug: circleci-provider-branches-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Connections between an organization and a VCS provider. Setup returns where to send the user; nothing is connected until they finish at the provider.
  name: CircleCI Provider Connections API
  phrasing_intents:
  - id: get-provider-connections
    intent: List an organization's provider connections
    question: Which GitHub App installations does CircleCI have access to for my organization?
  - id: post-provider-connections-setup
    intent: Start connecting a provider to an organization
    question: How do I connect a GitHub App installation to my organization?
  - id: delete-provider-connections-by-id
    intent: Delete a provider connection
    question: How do I disconnect CircleCI from a provider installation?
  phrasing_ops: 3
  slug: circleci-provider-connections-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Repositories an organization's provider installation can reach, as the calling user sees them. Scoped via filter[org_id] and filter[provider]; cursor-paged.
  name: CircleCI Provider Repositories API
  phrasing_intents:
  - id: get-provider-repositories
    intent: List repositories for an installation
    question: Which repositories can my organization's installation see?
  phrasing_ops: 1
  slug: circleci-provider-repositories-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Self-hosted runner agents connected to a resource class. Read-only, scoped via filter[resource_class].
  name: CircleCI Runner Agents API
  phrasing_intents:
  - id: get-runner-agents
    intent: List runner agents
    question: Which runner agents are available for my organization?
  phrasing_ops: 1
  slug: circleci-runner-agents-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Self-hosted runner fleets — active/idle/disconnected agent counts and embedded agent summary for a resource class.
  name: CircleCI Runner Fleets API
  phrasing_intents:
  - id: get-runner-fleets
    intent: List runner fleets
    question: Which runner fleets exist in my namespace?
  - id: get-runner-fleets-by-id
    intent: Get a runner fleet
    question: How do I look up one runner fleet by ID?
  phrasing_ops: 2
  slug: circleci-runner-fleets-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Self-hosted runner resource classes — the pool identifier agents register against and jobs request work from.
  name: CircleCI Runner Resource Classes API
  phrasing_intents:
  - id: get-runner-resource-classes
    intent: List runner resource classes
    question: Which runner resource classes exist in my organization?
  - id: post-runner-resource-classes
    intent: Create a runner resource class
    question: How do I define a new runner resource class for my organization?
  - id: get-runner-resource-classes-by-id
    intent: Get a runner resource class
    question: What are the details of one runner resource class?
  - id: delete-runner-resource-classes-by-id
    intent: Delete a runner resource class
    question: How do I delete a runner resource class?
  - id: post-runner-resource-classes-by-id-update
    intent: Update a runner resource class
    question: Can I change the description of an existing runner resource class?
  phrasing_ops: 5
  slug: circleci-runner-resource-classes-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Authentication tokens for self-hosted runners.
  name: CircleCI Runner Tokens API
  phrasing_intents:
  - id: get-runner-tokens
    intent: List runner resource-class tokens
    question: Which runner tokens exist for a resource class?
  - id: post-runner-tokens
    intent: Create a runner resource-class token
    question: How do I create a token for a runner resource class?
  - id: get-runner-tokens-by-id
    intent: Get a runner resource-class token
    question: Can I fetch one runner token by id?
  - id: delete-runner-tokens-by-id
    intent: Delete a runner resource-class token
    question: How do I revoke a runner resource-class token?
  phrasing_ops: 4
  slug: circleci-runner-tokens-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Runs record each trigger firing and group the workflows they produce. A run carries VCS context, parameter overrides, and pre-workflow errors.
  name: CircleCI Runs API
  phrasing_intents:
  - id: get-runs
    intent: List pipeline runs
    question: Which pipeline runs have failed across my projects?
  - id: post-runs
    intent: Fire a pipeline run immediately
    question: How do I kick off a pipeline run right now?
  - id: get-runs-facet-values
    intent: List distinct facet values for runs
    question: What are the distinct statuses seen across a project's runs?
  - id: post-runs-facet-values-search
    intent: Search distinct facet values across runs
    question: Can I search distinct values of a run facet across a project?
  - id: post-runs-search
    intent: Search pipeline runs
    question: How do I find runs that failed in a particular workflow?
  - id: get-runs-by-id
    intent: Get a pipeline run
    question: What is the current outcome of a specific run?
  phrasing_ops: 6
  slug: circleci-runs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Commands sent to a sidecar instance for execution.
  name: CircleCI Sidecar Commands API
  phrasing_intents:
  - id: get-sidecar-commands-by-id
    intent: Get a sidecar command
    question: How do I look up a sidecar command by its ID?
  - id: get-sidecar-commands-by-id-output
    intent: Stream a sidecar command's output
    question: How do I stream the stdout and stderr of a sidecar command?
  phrasing_ops: 2
  slug: circleci-sidecar-commands-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Lightweight microVM environments that mirror a project's stack for inner-loop validation.
  name: CircleCI Sidecar Instances API
  phrasing_intents:
  - id: get-sidecar-instances
    intent: List sidecar instances
    question: Which sidecar instances exist in my organization?
  - id: post-sidecar-instances
    intent: Create a sidecar instance
    question: How do I spin up a new sidecar instance for my builds?
  - id: post-sidecar-instances-prune
    intent: Delete sidecar instances
    question: How do I clean up my sidecar instances?
  - id: get-sidecar-instances-by-id
    intent: Get a sidecar instance
    question: What image and size is a particular sidecar instance running?
  - id: delete-sidecar-instances-by-id
    intent: Delete a sidecar instance
    question: How do I delete a sidecar instance I no longer need?
  - id: post-sidecar-instances-by-id-exec
    intent: Run a command in a sidecar instance
    question: How do I run a command inside a sidecar instance?
  - id: post-sidecar-instances-by-id-ssh-add-key
    intent: Add an SSH key to a sidecar instance
    question: How do I add an SSH public key to a sidecar instance?
  phrasing_ops: 7
  slug: circleci-sidecar-instances-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Point-in-time snapshots of a sidecar instance's filesystem and state.
  name: CircleCI Sidecar Snapshots API
  phrasing_intents:
  - id: get-sidecar-snapshots
    intent: List sidecar snapshots
    question: Which sidecar snapshots have been taken for my project?
  - id: post-sidecar-snapshots
    intent: Create a sidecar snapshot
    question: How do I create a new sidecar snapshot?
  - id: get-sidecar-snapshots-by-id
    intent: Get a sidecar snapshot
    question: How do I retrieve one sidecar snapshot by its ID?
  phrasing_ops: 3
  slug: circleci-sidecar-snapshots-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Apple code-signing certificates used to sign iOS builds.
  name: CircleCI Signing Certificates API
  phrasing_intents:
  - id: get-signing-certificates
    intent: List iOS signing certificates for an org
    question: Which iOS signing certificates are uploaded to my CircleCI org?
  - id: post-signing-certificates
    intent: Upload an iOS signing certificate
    question: How do I upload a new iOS distribution certificate?
  - id: get-signing-certificates-by-id
    intent: Get one iOS signing certificate
    question: What are the details of a specific iOS signing certificate?
  - id: delete-signing-certificates-by-id
    intent: Delete an iOS signing certificate
    question: How do I remove an old iOS signing certificate?
  phrasing_ops: 4
  slug: circleci-signing-certificates-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: iOS signing configurations pairing a certificate with provisioning profiles.
  name: CircleCI Signing Configs API
  phrasing_intents:
  - id: get-signing-configs
    intent: List iOS signing configurations
    question: Which iOS signing configurations exist for my organization?
  - id: post-signing-configs
    intent: Create an iOS signing configuration
    question: How do I add a new iOS signing configuration for my organization?
  - id: delete-signing-configs-by-id
    intent: Delete an iOS signing configuration
    question: How do I remove an iOS signing configuration?
  - id: post-signing-configs-by-id-remove-profile
    intent: Remove a provisioning profile from a signing config
    question: How do I detach a provisioning profile from an iOS signing configuration?
  - id: post-signing-configs-by-id-update-profile
    intent: Replace the provisioning profile in a signing config
    question: How do I upload a new provisioning profile to an iOS signing configuration?
  phrasing_ops: 5
  slug: circleci-signing-configs-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Occurrences of a test that failed and then later passed within the same pipeline. Read-only, scoped to a project.
  name: CircleCI Test Flakes API
  phrasing_intents:
  - id: get-test-flakes
    intent: List test flakes for a project
    question: Which tests in a project keep flaking between runs?
  - id: post-test-flakes-search
    intent: Search flaky test occurrences
    question: Can I search flaky test runs across several projects?
  phrasing_ops: 2
  slug: circleci-test-flakes-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Test results collected from a job. Read-only, scoped to a job.
  name: CircleCI Test Results API
  phrasing_intents:
  - id: get-test-results
    intent: Get per-execution test results for a job
    question: How do I see which tests passed or failed in a specific job?
  - id: post-test-results-search
    intent: Search per-execution test results
    question: Can I search test results across jobs with a query?
  phrasing_ops: 2
  slug: circleci-test-results-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: 'Released versions of the tools CircleCI distributes, such as circleci-cli, chunk-cli and circleci-yaml-language-server. Requires filter[tool], whose values are the tools'' GitHub repository names, and '
  name: CircleCI Tool Releases API
  phrasing_intents:
  - id: get-tool-releases
    intent: List tool releases
    question: Which versions of the CircleCI tool are available to download?
  phrasing_ops: 1
  slug: circleci-tool-releases-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: 'A trigger defines what causes a pipeline to run: a VCS event, a custom webhook, or a cron schedule.'
  name: CircleCI Triggers API
  phrasing_intents:
  - id: get-triggers
    intent: List a project's triggers
    question: Which triggers are set up on my project?
  - id: post-triggers
    intent: Create a trigger on a pipeline
    question: How do I create a trigger that fires a pipeline run?
  - id: get-triggers-by-id
    intent: Get a trigger by ID
    question: What does a specific trigger look like?
  - id: delete-triggers-by-id
    intent: Delete a trigger by ID
    question: How do I remove a trigger?
  - id: post-triggers-by-id-update
    intent: Update a trigger
    question: Can I disable a trigger without deleting it?
  phrasing_ops: 5
  slug: circleci-triggers-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Usage and billing data exports.
  name: CircleCI Usage API
  phrasing_intents:
  - id: post-usage-exports
    intent: Export usage data
    question: How do I export my usage data for billing?
  - id: get-usage-exports-by-id
    intent: Get a usage export
    question: Has my usage export finished?
  phrasing_ops: 2
  slug: circleci-usage-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Authenticated identities (human or machine). Use ?filter[user_id]=me to resolve the authenticated identity.
  name: CircleCI Users API
  phrasing_intents:
  - id: get-users
    intent: Look up a user by ID
    question: Which user does a particular user ID belong to?
  - id: get-users-by-id
    intent: Get a user's profile and preferences
    question: What preferences does a user have set?
  - id: post-users-by-id-update-preferences
    intent: Update a user's preferences
    question: How do I change a user's theme or time display?
  phrasing_ops: 3
  slug: circleci-users-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Outbound webhook subscriptions that notify external systems of CircleCI events.
  name: CircleCI Webhooks API
  phrasing_intents:
  - id: get-webhooks
    intent: List a project's webhooks
    question: Which webhooks are configured for my project?
  - id: post-webhooks
    intent: Add a webhook to a project
    question: How do I receive a notification when a workflow or job finishes?
  - id: get-webhooks-by-id
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: delete-webhooks-by-id
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: post-webhooks-by-id-ping
    intent: Ping a webhook
    question: Can I test that my webhook URL is reachable?
  - id: post-webhooks-by-id-set-enabled
    intent: Pause or resume a webhook
    question: How do I temporarily stop a webhook without deleting it?
  - id: post-webhooks-by-id-update
    intent: Update a webhook
    question: Can I change the URL or events a webhook subscribes to?
  phrasing_ops: 7
  slug: circleci-webhooks-api
- baseURL: https://circleci.com
  baseurl_source: declared
  description: Workflows organise jobs into a dependency graph. A run may produce multiple workflows that execute in parallel or sequence.
  name: CircleCI Workflows API
  phrasing_intents:
  - id: get-workflows
    intent: List workflows in a run
    question: Which workflows ran in a particular build?
  - id: get-workflows-by-id
    intent: Get a workflow
    question: What is the status of one workflow?
  - id: post-workflows-by-id-cancel
    intent: Cancel a workflow
    question: How do I stop a running workflow?
  - id: post-workflows-by-id-rerun
    intent: Rerun a workflow
    question: Can I rerun only the failed jobs in a workflow?
  phrasing_ops: 4
  slug: circleci-workflows-api
artifact_total: 218
asyncapis:
- description: CircleCI Webhooks allow developers to receive real-time notifications about events in their CI/CD pipelines by configuring HTTP callbacks. Webhooks can be set up through project settings or the API to
  name: CircleCI Webhooks
  slug: circleci-webhooks-asyncapi
- description: ''
  name: Circleci Webhooks
  slug: circleci-webhooks
collections:
- collection_type: postman
  name: CircleCI REST API v1 Artifact API
  slug: postman-circleci-artifact-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Build API
  slug: postman-circleci-build-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Context API
  slug: postman-circleci-context-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Insights API
  slug: postman-circleci-insights-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Job API
  slug: postman-circleci-job-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Pipeline API
  slug: postman-circleci-pipeline-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Project API
  slug: postman-circleci-project-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Resource Class API
  slug: postman-circleci-resource-class-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Runner API
  slug: postman-circleci-runner-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Runner Task API
  slug: postman-circleci-runner-task-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Schedule API
  slug: postman-circleci-schedule-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact SSH Key API
  slug: postman-circleci-ssh-key-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Test Metadata API
  slug: postman-circleci-test-metadata-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact User API
  slug: postman-circleci-user-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Webhook API
  slug: postman-circleci-webhook-api
- collection_type: postman
  name: CircleCI REST API v1 Artifact Workflow API
  slug: postman-circleci-workflow-api
- collection_type: open
  name: CircleCI REST API v1 Artifact API
  slug: open-circleci-artifact-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Build API
  slug: open-circleci-build-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Context API
  slug: open-circleci-context-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Insights API
  slug: open-circleci-insights-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Job API
  slug: open-circleci-job-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Pipeline API
  slug: open-circleci-pipeline-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Project API
  slug: open-circleci-project-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Resource Class API
  slug: open-circleci-resource-class-api
- collection_type: open
  name: CircleCI REST API v1
  slug: open-circleci-rest-api-v1
- collection_type: open
  name: CircleCI REST API v2
  slug: open-circleci-rest-api-v2
- collection_type: open
  name: CircleCI REST API v1 Artifact Runner API
  slug: open-circleci-runner-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Runner Task API
  slug: open-circleci-runner-task-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Schedule API
  slug: open-circleci-schedule-api
- collection_type: open
  name: CircleCI REST API v1 Artifact SSH Key API
  slug: open-circleci-ssh-key-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Test Metadata API
  slug: open-circleci-test-metadata-api
- collection_type: open
  name: CircleCI REST API v1 Artifact User API
  slug: open-circleci-user-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Webhook API
  slug: open-circleci-webhook-api
- collection_type: open
  name: CircleCI REST API v1 Artifact Workflow API
  slug: open-circleci-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/circleci/finops/circleci-finops.yml
  title: ''
  type: FinOps
  url: finops/circleci-finops.yml
- group: operate
  href: https://artifacts.apis.io/circleci/rate-limits/circleci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/circleci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/circleci/plans/circleci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/circleci-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/circleci/rules/circleci-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/circleci-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/circleci/rules/circleci-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/circleci-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/circleci/vocabulary/circleci-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/circleci-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/circleci/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/circleci/asyncapi/circleci-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/circleci-webhooks.yml
- group: design
  href: https://artifacts.apis.io/circleci/asyncapi/circleci-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/circleci-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/circleci/data-model/circleci-data-model.yml
  title: ''
  type: DataModel
  url: data-model/circleci-data-model.yml
- group: build
  href: https://artifacts.apis.io/circleci/cli/circleci-cli.yml
  title: ''
  type: CLI
  url: cli/circleci-cli.yml
- group: operate
  href: https://artifacts.apis.io/circleci/changelog/circleci-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/circleci-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.circleci.com/
- group: design
  href: https://artifacts.apis.io/circleci/errors/circleci-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/circleci-problem-types.yml
- group: design
  href: https://artifacts.apis.io/circleci/conformance/circleci-conformance.yml
  title: ''
  type: Conformance
  url: conformance/circleci-conformance.yml
- group: other
  href: https://artifacts.apis.io/circleci/overlays/circleci-artifact-api-overlay.yml
  title: ''
  type: Overlay
  url: overlays/circleci-artifact-api-overlay.yml
- group: agent
  href: https://artifacts.apis.io/circleci/llms/circleci-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/circleci-llms.txt
- group: agent
  href: https://artifacts.apis.io/circleci/mcp/circleci-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/circleci-mcp.yml
- group: agent
  href: https://artifacts.apis.io/circleci/well-known/circleci-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circleci-well-known.yml
- group: other
  href: https://artifacts.apis.io/circleci/hosts/circleci-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circleci-hosts.yml
- group: other
  href: https://artifacts.apis.io/circleci/vendors/circleci-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circleci-vendors.yml
- group: build
  href: https://artifacts.apis.io/circleci/packages/circleci-packages.yml
  title: ''
  type: SDKs
  url: packages/circleci-packages.yml
- group: build
  href: https://artifacts.apis.io/circleci/packages/circleci-packages.yml
  title: ''
  type: Packages
  url: packages/circleci-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://circleci.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://circleci.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://circleci.com/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://circleci.com/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://circleci.com/docs/guides/getting-started/getting-started/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/circleci/overview
- group: agent
  href: https://artifacts.apis.io/circleci/agentic-access/circleci-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/circleci-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/circleci/security/circleci-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/circleci-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/circleci/security/circleci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/circleci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/circleci/security/circleci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circleci-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/circleci/authentication/circleci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/circleci-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/circleci
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/circleci
- group: company
  title: ''
  type: Website
  url: https://circleci.com/
- group: start
  title: ''
  type: Portal
  url: https://circleci.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://circleci.com/docs/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.circleci.com/
- group: operate
  title: ''
  type: Support
  url: https://support.circleci.com/
- group: company
  title: ''
  type: Blog
  url: https://circleci.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circleci.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://circleci.com/terms-of-service/
- group: start
  title: ''
  type: Login
  url: https://app.circleci.com/
- group: design
  href: https://artifacts.apis.io/circleci/json-ld/circleci-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/circleci-context.jsonld
- group: docs
  href: https://artifacts.apis.io/circleci/json-schema/circleci-pipeline-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/circleci-pipeline-schema.json
- group: docs
  href: https://artifacts.apis.io/circleci/json-schema/circleci-workflow-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/circleci-workflow-schema.json
- group: docs
  href: https://artifacts.apis.io/circleci/json-schema/circleci-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/circleci-webhook-event-schema.json
- group: design
  href: https://artifacts.apis.io/circleci/rules/circleci-rules.yml
  title: ''
  type: Spectral
  url: rules/circleci-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://circleci.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://circleci.com/llms.txt
- group: other
  href: https://artifacts.apis.io/circleci/capabilities/circleci-capability-edges.yml
  title: CircleCI Business Capability Map
  type: CapabilityMap
  url: capabilities/circleci-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/circleci/terms/circleci-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/circleci-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/circleci/privacy/circleci-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circleci-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/circleci/eligibility/circleci-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/circleci-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/circleci/data-license/circleci-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/circleci-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://circleci.com/.well-known/agent-skills/index.json
created: '2025-03-05'
description: CircleCI is a continuous integration and continuous delivery (CI/CD) platform that automates software build, test, and deployment pipelines. Their developer surface includes the REST API v2 (the recommended modern interface), the legacy v1 REST API, a Self-Hosted Runner API, webhooks for real-time event notifications, and the Orbs Registry of reusable configuration packages. Authentication is via a personal or project Circle-Token sent in the Circle-Token header; responses are JSON.
features:
- 'Free: 30K credits/mo, 6K build minutes, 5 active users'
- 'Performance from $15/mo: 30K credits + $15/25K credits, 80x concurrency'
- 'Scale: custom annual, 200 GB storage, GPU, SSO, config policies'
- REST API v2 at circleci.com/api/v2
- Default 3,000 req/min API rate limit
- Self-hosted runners (Linux, Windows, macOS, Arm)
- Docker layer caching (Performance+)
- Orbs marketplace for reusable config
- Webhooks for pipeline events
- OAuth 2.0 + personal API tokens
- Test splitting and parallel execution
- GPU executors (Scale)
- Insights API for build analytics
- OIDC token federation for cloud auth
- Config policies for governance (Scale)
- SOC 2, FedRAMP Moderate (Scale)
finops:
- has_sources: true
  method: derived
  name: CircleCI Finops
  primary_unit: subscription
  service_category: ''
  slug: circleci-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/circleci.png
json_schemas:
- name: ArtifactList
  property_count: 2
  slug: circleci-artifact-list
- name: Artifact
  property_count: 4
  slug: circleci-artifact
- name: ArtifactList
  property_count: 2
  slug: circleci-artifactlist
- name: BuildDetail
  property_count: 23
  slug: circleci-build-detail
- name: Build
  property_count: 19
  slug: circleci-build
- name: BuildSummary
  property_count: 4
  slug: circleci-build-summary
- name: BuildDetail
  property_count: 4
  slug: circleci-builddetail
- name: BuildSummary
  property_count: 4
  slug: circleci-buildsummary
- name: CheckoutKeyList
  property_count: 2
  slug: circleci-checkout-key-list
- name: CheckoutKey
  property_count: 5
  slug: circleci-checkout-key
- name: CheckoutKey
  property_count: 6
  slug: circleci-checkoutkey
- name: CheckoutKeyList
  property_count: 2
  slug: circleci-checkoutkeylist
- name: Collaboration
  property_count: 5
  slug: circleci-collaboration
- name: ContextList
  property_count: 2
  slug: circleci-context-list
- name: Context
  property_count: 3
  slug: circleci-context
- name: ContextList
  property_count: 2
  slug: circleci-contextlist
- name: CreateContextRequest
  property_count: 2
  slug: circleci-create-context-request
- name: CreateScheduleRequest
  property_count: 5
  slug: circleci-create-schedule-request
- name: CreateWebhookRequest
  property_count: 6
  slug: circleci-create-webhook-request
- name: CreateContextRequest
  property_count: 2
  slug: circleci-createcontextrequest
- name: CreateScheduleRequest
  property_count: 5
  slug: circleci-createschedulerequest
- name: CreateWebhookRequest
  property_count: 6
  slug: circleci-createwebhookrequest
- name: EnvironmentVariableList
  property_count: 2
  slug: circleci-environment-variable-list
- name: EnvironmentVariable
  property_count: 4
  slug: circleci-environment-variable
- name: EnvironmentVariable
  property_count: 4
  slug: circleci-environmentvariable
- name: EnvironmentVariableList
  property_count: 2
  slug: circleci-environmentvariablelist
- name: ErrorResponse
  property_count: 1
  slug: circleci-errorresponse
- name: InsightsJobMetrics
  property_count: 2
  slug: circleci-insights-job-metrics
- name: InsightsTestMetrics
  property_count: 4
  slug: circleci-insights-test-metrics
- name: InsightsWorkflowMetrics
  property_count: 2
  slug: circleci-insights-workflow-metrics
- name: InsightsWorkflowRuns
  property_count: 2
  slug: circleci-insights-workflow-runs
- name: InsightsJobMetrics
  property_count: 2
  slug: circleci-insightsjobmetrics
- name: InsightsTestMetrics
  property_count: 4
  slug: circleci-insightstestmetrics
- name: InsightsWorkflowMetrics
  property_count: 2
  slug: circleci-insightsworkflowmetrics
- name: InsightsWorkflowRuns
  property_count: 2
  slug: circleci-insightsworkflowruns
- name: Job
  property_count: 14
  slug: circleci-job
- name: MessageResponse
  property_count: 1
  slug: circleci-message-response
- name: MessageResponse
  property_count: 1
  slug: circleci-messageresponse
- name: PipelineConfig
  property_count: 4
  slug: circleci-pipeline-config
- name: PipelineCreation
  property_count: 4
  slug: circleci-pipeline-creation
- name: PipelineList
  property_count: 2
  slug: circleci-pipeline-list
- name: CircleCI Pipeline
  property_count: 10
  slug: circleci-pipeline
- name: PipelineConfig
  property_count: 4
  slug: circleci-pipelineconfig
- name: PipelineCreation
  property_count: 4
  slug: circleci-pipelinecreation
- name: PipelineList
  property_count: 2
  slug: circleci-pipelinelist
- name: Project_2
  property_count: 7
  slug: circleci-project-2
- name: ProjectEnvVarList
  property_count: 2
  slug: circleci-project-env-var-list
- name: Project
  property_count: 5
  slug: circleci-project
- name: ProjectEnvVar
  property_count: 2
  slug: circleci-projectenvvar
- name: ProjectEnvVarList
  property_count: 2
  slug: circleci-projectenvvarlist
- name: RerunWorkflowResponse
  property_count: 1
  slug: circleci-rerun-workflow-response
- name: RerunWorkflowResponse
  property_count: 1
  slug: circleci-rerunworkflowresponse
- name: ResourceClassCreation
  property_count: 4
  slug: circleci-resource-class-creation
- name: ResourceClass
  property_count: 3
  slug: circleci-resource-class
- name: ResourceClass
  property_count: 3
  slug: circleci-resourceclass
- name: ResourceClassCreation
  property_count: 4
  slug: circleci-resourceclasscreation
- name: Runner
  property_count: 10
  slug: circleci-runner
- name: ScheduleList
  property_count: 2
  slug: circleci-schedule-list
- name: Schedule
  property_count: 9
  slug: circleci-schedule
- name: ScheduleList
  property_count: 2
  slug: circleci-schedulelist
- name: TestList
  property_count: 2
  slug: circleci-test-list
- name: TestMetadata
  property_count: 7
  slug: circleci-test-metadata
- name: TestList
  property_count: 2
  slug: circleci-testlist
- name: TestMetadata
  property_count: 7
  slug: circleci-testmetadata
- name: Timetable
  property_count: 5
  slug: circleci-timetable
- name: TriggerPipelineRequest
  property_count: 3
  slug: circleci-trigger-pipeline-request
- name: TriggerPipelineRequest
  property_count: 3
  slug: circleci-triggerpipelinerequest
- name: UpdateScheduleRequest
  property_count: 5
  slug: circleci-update-schedule-request
- name: UpdateWebhookRequest
  property_count: 5
  slug: circleci-update-webhook-request
- name: UpdateScheduleRequest
  property_count: 5
  slug: circleci-updateschedulerequest
- name: UpdateWebhookRequest
  property_count: 5
  slug: circleci-updatewebhookrequest
- name: User
  property_count: 9
  slug: circleci-user
- name: CircleCI Webhook Event
  property_count: 9
  slug: circleci-webhook-event
- name: WebhookInfo
  property_count: 9
  slug: circleci-webhook-info
- name: WebhookList
  property_count: 2
  slug: circleci-webhook-list
- name: WebhookInfo
  property_count: 9
  slug: circleci-webhookinfo
- name: WebhookList
  property_count: 2
  slug: circleci-webhooklist
- name: WorkflowJobList
  property_count: 2
  slug: circleci-workflow-job-list
- name: WorkflowList
  property_count: 2
  slug: circleci-workflow-list
- name: CircleCI Workflow
  property_count: 10
  slug: circleci-workflow
- name: WorkflowJob
  property_count: 8
  slug: circleci-workflowjob
- name: WorkflowJobList
  property_count: 2
  slug: circleci-workflowjoblist
- name: WorkflowList
  property_count: 2
  slug: circleci-workflowlist
json_structures:
- name: CircleCI Structure
  property_count: 0
  slug: circleci-structure
jsonld:
- class_count: 0
  name: Circleci Context
  property_count: 10
  slug: circleci-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.circleci.com over HTTP.
  name: CircleCI MCP Server
  slug: circleci
modified: '2026-09-16'
name: CircleCI
nav: Providers
network: true
overview: 'CircleCI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Self-Hosted Runner API, Webhooks, Artifact API, and 62 more. Tagged areas include CI/CD, Continuous Integration, Continuous Deployment, DevOps, and Pipelines.


  The CircleCI catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CircleCI''s developer surface includes CLI, changelog, pricing, API reference, authentication, developer portal, documentation, and 51 more developer resources.'
plans:
- name: CircleCI Plans Pricing
  plan_count: 3
  slug: circleci-plans-pricing
- name: CircleCI Price Estimates
  plan_count: 0
  slug: circleci-price-estimates
random_paper: 30
rate_limits:
- limit_count: 4
  name: CircleCI Rate Limits
  slug: circleci-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: CircleCI — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: circleci-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CircleCI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: circleci-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CircleCI API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: circleci-rules
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.62
  coverage:
    artifact_dirs: 43
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 63.4
    discoverability: 81.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 74.6
      total: 63
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/circleci/circleci-2026-06-20T174349.png
security:
- kind: authentication
  name: CircleCI Authentication
  slug: circleci-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CircleCI Domain Security
  slug: circleci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CircleCI Vulnerability Disclosure
  slug: circleci-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CircleCI Trust Center
  slug: circleci-trust-center
  summary_line: SOC 2, FedRAMP, GDPR, CSA STAR
skill_count: 3
skills:
- name: circleci-job-management
  slug: circleci-job-management
  url: https://artifacts.apis.io/circleci/skills/circleci-job-management.md
- name: circleci-manage-workflow
  slug: circleci-manage-workflow
  url: https://artifacts.apis.io/circleci/skills/circleci-manage-workflow.md
- name: circleci-webhook-management
  slug: circleci-webhook-management
  url: https://artifacts.apis.io/circleci/skills/circleci-webhook-management.md
slug: circleci
tags:
- CI/CD
- Continuous Integration
- Continuous Deployment
- DevOps
- Pipelines
- Workflows
- Developer Tools
website: https://circleci.com/
---
