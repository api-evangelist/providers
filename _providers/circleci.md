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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-11-28'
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
artifact_total: 171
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
- group: agent
  title: ''
  type: LlmsText
  url: https://circleci.com/llms.txt
- group: other
  href: https://artifacts.apis.io/circleci/capabilities/circleci-capability-edges.yml
  title: ''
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
overview: 'CircleCI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Self-Hosted Runner API, Webhooks, Artifact API, and 15 more. Tagged areas include CI/CD, Continuous Integration, Continuous Deployment, DevOps, and Pipelines.


  The CircleCI catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CircleCI''s developer surface includes CLI, changelog, pricing, API reference, authentication, developer portal, documentation, and 49 more developer resources.'
plans:
- name: CircleCI Plans Pricing
  plan_count: 3
  slug: circleci-plans-pricing
- name: CircleCI Price Estimates
  plan_count: 0
  slug: circleci-price-estimates
random_paper: 24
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
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.5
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
    contract_quality: 69.3
    developer_ergonomics: 62.5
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
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
- name: circleci-manage-workflow
  slug: circleci-manage-workflow
- name: circleci-webhook-management
  slug: circleci-webhook-management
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
