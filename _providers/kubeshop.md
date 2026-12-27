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
  - scopes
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
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 174
  human_in_the_loop: 1
  name: Kubeshop Agentic Access
  operation_count: 365
  slug: kubeshop-agentic-access
  summary_line: 365 operations · 174 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Artifact operations
  name: Kubeshop Artifacts API
  phrasing_intents:
  - id: getExecutionArtifacts
    intent: List artifacts of a test execution
    question: What artifacts were produced by a test execution?
  - id: downloadFile
    intent: Download one artifact file from a test execution
    question: How do I download a single output file from a test execution?
  - id: downloadArchive
    intent: Download all artifacts of a test execution as a zip
    question: Can I download every output file from a test execution as a zip archive?
  - id: getTestWorkflowExecutionArtifacts
    intent: List artifacts of a test workflow execution
    question: What artifacts did a test workflow execution produce?
  - id: downloadTestWorkflowArtifact
    intent: Download a test workflow artifact
    question: How do I download a single test artifact from a test workflow execution?
  - id: downloadTestWorkflowArtifactArchive
    intent: Download a test workflow execution's artifact archive
    question: How do I get all the artifacts from a Testkube workflow run bundled into a single archive?
  phrasing_ops: 6
  slug: kubeshop-artifacts-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The cluster-resources API from Kubeshop — 1 operation(s) for cluster-resources.
  name: Kubeshop Cluster Resources API
  phrasing_intents:
  - id: listClusterResources
    intent: List resources the agent can watch
    question: Which Kubernetes resources can the agent list and watch?
  phrasing_ops: 1
  slug: kubeshop-cluster-resources-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Executions API from Kubeshop — 19 operation(s) for executions.
  name: Kubeshop Executions API
  phrasing_intents:
  - id: executeTestSuite
    intent: Run a test suite
    question: How do I kick off a test suite run?
  - id: listTestSuiteExecutions
    intent: List executions of one test suite
    question: How do I see all the runs of a single test suite?
  - id: getTestSuiteExecution
    intent: Get one test suite execution
    question: What status and duration did one test suite run have?
  - id: abortTestSuiteExecution
    intent: Abort a test suite execution
    question: How do I stop a test suite run that's still running?
  - id: getTestSuiteExecutionArtifactsByTestsuite
    intent: Get artifacts of a test suite execution
    question: Where do I download the logs and reports from a test suite run?
  - id: executeTestSuites
    intent: Run several test suites at once
    question: How do I kick off multiple test suites in one request?
  - id: listAllTestSuiteExecutions
    intent: List all test suite executions
    question: How do I see every test suite run across all suites?
  - id: getTestSuiteExecutionByID
    intent: Get a test suite execution by ID
    question: What happened in a test suite run when I only have its execution ID?
  phrasing_ops: 26
  slug: kubeshop-executions-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Executor operations
  name: Kubeshop Executor API
  phrasing_intents:
  - id: listExecutors
    intent: List test executors in the cluster
    question: Which executors are available to run my tests in the cluster?
  - id: createExecutor
    intent: Create a new test executor
    question: How do I create a new executor to run my API or Postman tests?
  - id: deleteExecutors
    intent: Delete executors by label selector
    question: How do I delete several executors at once?
  - id: deleteExecutor
    intent: Delete an executor
    question: How do I delete one executor by name?
  - id: getExecutor
    intent: Get an executor's details and executions
    question: What image and command does a specific executor use?
  - id: updateExecutor
    intent: Update an executor
    question: How do I change an executor's image or command?
  - id: getExecutorByType
    intent: Find executors for a test type
    question: Which executor runs a given test type like Postman or cURL?
  phrasing_ops: 7
  slug: kubeshop-executor-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Keymap for fields in a form
  name: Kubeshop Keymap API
  phrasing_intents:
  - id: getKeyMap
    intent: Get the test trigger keymap
    question: Which fields does the test trigger UI accept?
  phrasing_ops: 1
  slug: kubeshop-keymap-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Listing all available labels
  name: Kubeshop Labels API
  phrasing_intents:
  - id: listLabels
    intent: List available labels
    question: What labels are available to tag my test runs?
  phrasing_ops: 1
  slug: kubeshop-labels-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Log operations
  name: Kubeshop Logs API
  phrasing_intents:
  - id: getExecutionLogs
    intent: Get logs of a test execution (v1)
    question: How do I read the logs from a test execution with the older logs endpoint?
  - id: getExecutionLogsV2
    intent: Get logs of a test execution (v2)
    question: How do I fetch the logs of a test execution with the newer v2 logs endpoint?
  phrasing_ops: 2
  slug: kubeshop-logs-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Organizations API from Kubeshop — 104 operation(s) for organizations.
  name: Kubeshop Organizations API
  slug: kubeshop-organizations-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The repository API from Kubeshop — 1 operation(s) for repository.
  name: Kubeshop Repository API
  phrasing_intents:
  - id: validateRepository
    intent: Validate a Git repository before adding it
    question: Can I check a Git repository's URI and branch before adding it to Testkube?
  phrasing_ops: 1
  slug: kubeshop-repository-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The secrets API from Kubeshop — 2 operation(s) for secrets.
  name: Kubeshop Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List secrets in the cluster
    question: Which secrets are available in my cluster?
  - id: createSecret
    intent: Create a secret
    question: How do I store a password or API key as a secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret from the cluster?
  - id: updateSecret
    intent: Update a secret
    question: Can I rotate the data in an existing secret?
  - id: getSecret
    intent: Get a secret
    question: What data is stored in a particular secret?
  phrasing_ops: 5
  slug: kubeshop-secrets-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Status Pages API from Kubeshop — 2 operation(s) for status pages.
  name: Kubeshop Status Pages API
  phrasing_intents:
  - id: getPublicStatusPageByID
    intent: Get a status page
    question: How do I view the status page for a Testkube cluster?
  - id: getPublicIncidentsByStatusPageID
    intent: List incidents on a status page
    question: What incidents are currently affecting a status page?
  phrasing_ops: 2
  slug: kubeshop-status-pages-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The tags API from Kubeshop — 1 operation(s) for tags.
  name: Kubeshop Tags API
  phrasing_intents:
  - id: listTags
    intent: List available tags
    question: What tags are available to label my test runs?
  phrasing_ops: 1
  slug: kubeshop-tags-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The template API from Kubeshop — 2 operation(s) for template.
  name: Kubeshop Template API
  phrasing_intents:
  - id: createTemplate
    intent: Create a test template
    question: How do I create a reusable test template in Testkube?
  - id: deleteTemplates
    intent: Delete templates by label selector
    question: How do I bulk delete templates matching a label selector?
  - id: deleteTemplate
    intent: Delete a test template
    question: How do I delete a single template by name?
  - id: getTemplate
    intent: Get a test template
    question: What type and body does a specific template have?
  - id: updateTemplate
    intent: Update a test template
    question: How do I change the body of an existing template?
  phrasing_ops: 5
  slug: kubeshop-template-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The templates API from Kubeshop — 1 operation(s) for templates.
  name: Kubeshop Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List test templates
    question: Which test templates are available in my cluster?
  phrasing_ops: 1
  slug: kubeshop-templates-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The test-sources API from Kubeshop — 2 operation(s) for test-sources.
  name: Kubeshop Test Sources API
  phrasing_intents:
  - id: listTestSources
    intent: List test sources in the cluster
    question: Which test sources are available in my cluster?
  - id: createTestSource
    intent: Create a test source
    question: How do I add a new test source from a Git repository or inline data?
  - id: processTestSourceBatch
    intent: Create, update or delete test sources in bulk
    question: Can I create, update or delete test sources in one batch?
  - id: deleteTestSources
    intent: Delete test sources by label selector
    question: How do I delete several test sources at once?
  - id: updateTestSource
    intent: Update a test source
    question: How do I change the data or Git repository of an existing test source?
  - id: deleteTestSource
    intent: Delete a test source
    question: How do I delete a single test source by name?
  - id: getTestSource
    intent: Get a test source's data
    question: What data does a specific test source contain?
  phrasing_ops: 7
  slug: kubeshop-test-sources-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Test suites orchestration operations
  name: Kubeshop Test Suites API
  phrasing_intents:
  - id: createTestSuite
    intent: Create a test suite
    question: How do I define a new test suite?
  - id: listTestSuites
    intent: List test suites
    question: Which test suites are defined in Testkube?
  - id: deleteTestSuites
    intent: Delete test suites by selector
    question: How do I delete every test suite matching a label?
  - id: getTestSuiteByID
    intent: Get a test suite
    question: What steps and schedule does a test suite have?
  - id: updateTestSuite
    intent: Update a test suite
    question: How do I change the steps or schedule of an existing test suite?
  - id: deleteTestSuite
    intent: Delete a test suite
    question: How do I delete a single test suite?
  - id: listTestSuiteTests
    intent: List the tests in a test suite
    question: Which individual tests are part of a test suite?
  - id: abortTestSuiteExecutions
    intent: Abort all executions of a test suite
    question: How do I stop every running execution of a test suite?
  phrasing_ops: 17
  slug: kubeshop-test-suites-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Test Triggers CRUD operations
  name: Kubeshop Test Triggers API
  phrasing_intents:
  - id: listTestTriggers
    intent: List test triggers
    question: Which Kubernetes resources trigger my tests?
  - id: createTestTrigger
    intent: Create a test trigger
    question: How do I run a test when a Kubernetes resource changes?
  - id: bulkUpdateTestTriggers
    intent: Update many test triggers at once
    question: Can I update several test triggers in one request?
  - id: deleteTestTriggers
    intent: Delete test triggers
    question: How do I delete all test triggers in a namespace?
  - id: getTestTriggerByID
    intent: Get a test trigger
    question: What event, action and execution does a test trigger use?
  - id: updateTestTrigger
    intent: Update a test trigger
    question: Can I change the event a test trigger watches?
  - id: deleteTestTrigger
    intent: Delete a test trigger
    question: How do I delete one test trigger?
  phrasing_ops: 7
  slug: kubeshop-test-triggers-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Test Workflows API from Kubeshop — 22 operation(s) for test workflows.
  name: Kubeshop Test Workflows API
  phrasing_intents:
  - id: listTestWorkflows
    intent: List test workflows in the cluster
    question: Which test workflows are defined in my Kubernetes cluster?
  - id: deleteTestWorkflows
    intent: Delete test workflows
    question: How do I remove test workflows from the cluster?
  - id: createTestWorkflow
    intent: Create a test workflow
    question: How do I define a new test workflow in Kubernetes?
  - id: validateTestWorkflow
    intent: Validate a test workflow spec
    question: How do I check a test workflow specification against the CRD schema before creating it?
  - id: listTestWorkflowWithExecutions
    intent: List test workflows with latest execution
    question: What is the latest execution status of each test workflow?
  - id: getTestWorkflowWithExecution
    intent: Get a test workflow with its latest execution
    question: What is the latest execution of a specific test workflow?
  - id: listTestWorkflowWithExecutionTags
    intent: List execution tags for a test workflow
    question: Which tags have been applied to the executions of a test workflow?
  - id: listTestWorkflowExecutionsByTestWorkflow
    intent: List executions of a test workflow
    question: What runs have been executed for a given test workflow?
  phrasing_ops: 34
  slug: kubeshop-test-workflows-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Tests operations
  name: Kubeshop Tests API
  phrasing_intents:
  - id: getTestSuiteMetrics
    intent: Get metrics for a test suite's executions
    question: How did a test suite perform across its recent executions?
  - id: executeTests
    intent: Start a batch of test executions
    question: How do I kick off several tests in one request?
  - id: listTests
    intent: List available tests
    question: Which tests are available to run?
  - id: createTest
    intent: Create a new test
    question: How do I create a new test from a file or Git URL?
  - id: deleteTests
    intent: Delete several tests at once
    question: Can I delete all tests matching a label?
  - id: updateTest
    intent: Update a test
    question: Can I change a test's schedule after it's created?
  - id: getTest
    intent: Get a single test
    question: What is the content and schedule of one test?
  - id: deleteTest
    intent: Delete a single test
    question: How do I delete one test?
  phrasing_ops: 17
  slug: kubeshop-tests-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Users API from Kubeshop — 2 operation(s) for users.
  name: Kubeshop Users API
  phrasing_intents:
  - id: getUserSettings
    intent: Get a user's global settings
    question: What global settings does a Testkube Pro or Enterprise user have?
  - id: updateUserSettings
    intent: Update a user's setting
    question: How do I change a single setting for a user?
  - id: createUserPreferences
    intent: Create user preferences
    question: How do I save a user's preferences?
  phrasing_ops: 3
  slug: kubeshop-users-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: Webhook operations
  name: Kubeshop Webhook API
  phrasing_intents:
  - id: listWebhooks
    intent: List test event webhooks
    question: Which webhooks are configured to receive test events?
  - id: createWebhook
    intent: Create a test event webhook
    question: How do I send test results to a webhook URL when a test runs?
  - id: deleteWebhooks
    intent: Delete webhooks by label selector
    question: How do I remove several webhooks at once?
  - id: deleteWebhook
    intent: Delete a webhook by ID
    question: How do I stop one webhook from receiving events?
  - id: getWebhook
    intent: Get a webhook's details
    question: What URL and events does a specific webhook send to?
  - id: updateWebhook
    intent: Update a webhook's URL or events
    question: How do I change the URL a webhook posts to?
  phrasing_ops: 6
  slug: kubeshop-webhook-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The webhook-template API from Kubeshop — 2 operation(s) for webhook-template.
  name: Kubeshop Webhook Template API
  phrasing_intents:
  - id: listWebhookTemplates
    intent: List webhook templates
    question: Which webhook templates are available in my cluster?
  - id: createWebhookTemplate
    intent: Create a webhook template
    question: How do I create a webhook template that posts test results to a URL?
  - id: deleteWebhookTemplates
    intent: Delete several webhook templates at once
    question: How do I delete all webhook templates matching a label selector?
  - id: deleteWebhookTemplate
    intent: Delete one webhook template
    question: How do I delete a single webhook template by name?
  - id: getWebhookTemplate
    intent: Get a webhook template
    question: What URL and events does a specific webhook template use?
  - id: updateWebhookTemplate
    intent: Update a webhook template
    question: How do I change the URL a webhook template posts to?
  phrasing_ops: 6
  slug: kubeshop-webhook-template-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Config API from Kubeshop — 1 operation(s) for config.
  name: Kubeshop Config API
  phrasing_intents:
  - id: updateConfigKey
    intent: Update the cluster config
    question: How do I turn telemetry on for a cluster?
  - id: getConfig
    intent: Get the cluster config
    question: Where is the cluster config stored?
  phrasing_ops: 2
  slug: kubeshop-config-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Debug API from Kubeshop — 1 operation(s) for debug.
  name: Kubeshop Debug API
  phrasing_intents:
  - id: getDebugInfo
    intent: Get debug information for bug reports
    question: What debug info should I include when opening a Testkube bug report?
  phrasing_ops: 1
  slug: kubeshop-debug-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The Export API from Kubeshop — 1 operation(s) for export.
  name: Kubeshop Export API
  phrasing_intents:
  - id: exportExecutions
    intent: Export execution metadata and logs
    question: How do I download all Testkube execution logs as a compressed archive?
  phrasing_ops: 1
  slug: kubeshop-export-api
- baseURL: https://api.testkube.io
  baseurl_source: declared
  description: The pro API from Kubeshop — 18 operation(s) for pro.
  name: Kubeshop Pro API
  phrasing_intents:
  - id: listTestWorkflows
    intent: List test workflows in the cluster
    question: Which test workflows are defined in my Kubernetes cluster?
  - id: deleteTestWorkflows
    intent: Delete test workflows
    question: How do I delete test workflows from the cluster?
  - id: createTestWorkflow
    intent: Create a test workflow
    question: How do I create a test workflow in a Kubernetes namespace?
  - id: validateTestWorkflow
    intent: Validate a test workflow spec
    question: How do I check a test workflow spec against the CRD schema before saving it?
  - id: listTestWorkflowWithExecutions
    intent: List test workflows with their latest execution
    question: What is the latest execution status of each test workflow?
  - id: getTestWorkflowWithExecution
    intent: Get a test workflow with its latest execution
    question: How do I see the latest execution of one test workflow?
  - id: listTestWorkflowExecutionsByTestWorkflow
    intent: List a test workflow's executions
    question: Which executions have run for a given test workflow?
  - id: executeTestWorkflow
    intent: Run a test workflow
    question: How do I execute a test workflow in Kubernetes?
  phrasing_ops: 30
  slug: kubeshop-pro-api
artifact_total: 70
asyncapis:
- description: ''
  name: Kubeshop Testkube Webhooks
  slug: kubeshop-testkube-webhooks
collections:
- collection_type: open
  name: Testkube Standalone Agent api API
  slug: open-kubeshop-api-api
- collection_type: open
  name: Testkube Standalone Agent api artifacts API
  slug: open-kubeshop-artifacts-api
- collection_type: open
  name: Testkube Standalone Agent api cluster-resources API
  slug: open-kubeshop-cluster-resources-api
- collection_type: open
  name: Testkube Standalone Agent api Executions API
  slug: open-kubeshop-executions-api
- collection_type: open
  name: Testkube Standalone Agent api executor API
  slug: open-kubeshop-executor-api
- collection_type: open
  name: Testkube Standalone Agent api keymap API
  slug: open-kubeshop-keymap-api
- collection_type: open
  name: Testkube Standalone Agent api labels API
  slug: open-kubeshop-labels-api
- collection_type: open
  name: Testkube Standalone Agent api logs API
  slug: open-kubeshop-logs-api
- collection_type: open
  name: Testkube Standalone Agent api Organizations API
  slug: open-kubeshop-organizations-api
- collection_type: open
  name: Testkube Standalone Agent api pro API
  slug: open-kubeshop-pro-api
- collection_type: open
  name: Testkube Standalone Agent api repository API
  slug: open-kubeshop-repository-api
- collection_type: open
  name: Testkube Standalone Agent api secrets API
  slug: open-kubeshop-secrets-api
- collection_type: open
  name: Testkube Standalone Agent api Status Pages API
  slug: open-kubeshop-status-pages-api
- collection_type: open
  name: Testkube Standalone Agent api tags API
  slug: open-kubeshop-tags-api
- collection_type: open
  name: Testkube Standalone Agent api template API
  slug: open-kubeshop-template-api
- collection_type: open
  name: Testkube Standalone Agent api templates API
  slug: open-kubeshop-templates-api
- collection_type: open
  name: Testkube Standalone Agent api test-sources API
  slug: open-kubeshop-test-sources-api
- collection_type: open
  name: Testkube Standalone Agent api test-suites API
  slug: open-kubeshop-test-suites-api
- collection_type: open
  name: Testkube Standalone Agent api test-triggers API
  slug: open-kubeshop-test-triggers-api
- collection_type: open
  name: Testkube Standalone Agent api Test Workflow Executions API
  slug: open-kubeshop-test-workflow-executions-api
- collection_type: open
  name: Testkube Standalone Agent api Test Workflow Templates API
  slug: open-kubeshop-test-workflow-templates-api
- collection_type: open
  name: Testkube Standalone Agent api Test Workflow With Executions API
  slug: open-kubeshop-test-workflow-with-executions-api
- collection_type: open
  name: Testkube Standalone Agent api Test Workflows API
  slug: open-kubeshop-test-workflows-api
- collection_type: open
  name: Testkube Standalone Agent api tests API
  slug: open-kubeshop-tests-api
- collection_type: open
  name: Testkube Standalone Agent api Triggers API
  slug: open-kubeshop-triggers-api
- collection_type: open
  name: Testkube Standalone Agent api Users API
  slug: open-kubeshop-users-api
- collection_type: open
  name: Testkube Standalone Agent api webhook API
  slug: open-kubeshop-webhook-api
- collection_type: open
  name: Testkube Standalone Agent api webhook-template API
  slug: open-kubeshop-webhook-template-api
- collection_type: open
  name: Testkube Standalone Agent api Webhook Templates API
  slug: open-kubeshop-webhook-templates-api
- collection_type: open
  name: Testkube Standalone Agent api Webhooks API
  slug: open-kubeshop-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/kubeshop/plans/kubeshop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubeshop-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://testkube.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/kubeshop/capabilities/kubeshop-capability-edges.yml
  title: Kubeshop Business Capability Map
  type: CapabilityMap
  url: capabilities/kubeshop-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kubeshop/overlays/kubeshop-testkube-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kubeshop-testkube-agent-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kubeshop/testkube/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kubeshop/testkube/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kubeshop/testkube/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kubeshop/testkube/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://testkube.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.testkube.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.testkube.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.testkube.io/openapi/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.testkube.io/articles/tutorial/quickstart
- group: operate
  title: ''
  type: Support
  url: https://testkube.io/contact
- group: company
  title: ''
  type: Blog
  url: https://testkube.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kubeshop
- group: commercial
  title: ''
  type: Pricing
  url: https://testkube.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://testkube.io/get-started
- group: start
  title: ''
  type: Login
  url: https://app.testkube.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://testkube.io/terms-and-conditions/202602
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://testkube.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://testkube.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.testkube.io/changelog
- group: operate
  href: https://artifacts.apis.io/kubeshop/changelog/kubeshop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kubeshop-changelog.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/lifecycle/kubeshop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kubeshop-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kubeshop/authentication/kubeshop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kubeshop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kubeshop/scopes/kubeshop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kubeshop-scopes.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/conventions/kubeshop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kubeshop-conventions.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/errors/kubeshop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kubeshop-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/kubeshop/rate-limits/kubeshop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kubeshop-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/conformance/kubeshop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kubeshop-conformance.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/data-model/kubeshop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kubeshop-data-model.yml
- group: build
  href: https://artifacts.apis.io/kubeshop/packages/kubeshop-packages.yml
  title: ''
  type: Packages
  url: packages/kubeshop-packages.yml
- group: build
  href: https://artifacts.apis.io/kubeshop/packages/kubeshop-packages.yml
  title: ''
  type: SDKs
  url: packages/kubeshop-packages.yml
- group: build
  href: https://artifacts.apis.io/kubeshop/cli/kubeshop-cli.yml
  title: ''
  type: CLI
  url: cli/kubeshop-cli.yml
- group: agent
  href: https://artifacts.apis.io/kubeshop/mcp/kubeshop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kubeshop-mcp.yml
- group: design
  href: https://artifacts.apis.io/kubeshop/asyncapi/kubeshop-testkube-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kubeshop-testkube-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kubeshop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kubeshop/agentic-access/kubeshop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kubeshop-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/kubeshop/grpc/kubeshop-testkube-service.proto
  title: ''
  type: Protobuf
  url: grpc/kubeshop-testkube-service.proto
- group: agent
  href: https://artifacts.apis.io/kubeshop/well-known/kubeshop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kubeshop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kubeshop/llms/kubeshop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kubeshop-llms.txt
- group: auth
  href: https://artifacts.apis.io/kubeshop/security/kubeshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubeshop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kubeshop/terms/kubeshop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kubeshop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kubeshop/privacy/kubeshop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kubeshop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kubeshop/compliance/kubeshop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kubeshop-compliance.yml
- group: other
  href: https://artifacts.apis.io/kubeshop/eligibility/kubeshop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kubeshop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kubeshop/ai-preferences/kubeshop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kubeshop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kubeshop/data-license/kubeshop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kubeshop-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kubeshop/testkube-skills
created: '2026-07-17'
description: Kubeshop is the company behind Testkube, an open-core, Kubernetes-native test orchestration platform. Testkube runs agents inside Kubernetes clusters under a central control plane, orchestrating tests written for existing frameworks — Cypress, Playwright, k6, JMeter, pytest and others — then aggregating executions, logs, artifacts, JUnit reports, flakiness metrics and cross-environment insights for engineering teams. It is configured declaratively through Kubernetes Custom Resource Definitions (TestWorkflow, Webhook, TestTrigger), installed via Helm, and driven by a first-party CLI. Kubeshop publishes three OpenAPI 3.0.1 documents — an open-source API, a standalone agent API and a commercial control-plane API — plus a gRPC service definition and a hosted Model Context Protocol server exposing 30 tools to AI assistants over OAuth 2.1. The company is backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Kubeshop Finops
  primary_unit: ai sessions pack
  service_category: ''
  slug: kubeshop-finops
  template: false
image: https://cdn.prod.website-files.com/61e00b3936e571a4ea7a5a4c/623ca8e3c6062e36c7d5c173_Testkube-symbol.png
layout: provider
mcp_servers:
- description: Testkube's hosted MCP server lets AI assistants list and run test workflows, inspect executions, fetch logs and artifacts, and query results. The endpoint is scoped per organization and environment; o
  name: Kubeshop MCP Server
  slug: testkube
modified: '2026-10-06'
name: Kubeshop
nav: Providers
network: true
overview: 'Kubeshop publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Artifacts API, Cluster Resources API, Executions API, and 23 more. Tagged areas include Company, Testing, Kubernetes, Continuous Integration, and Developer Tools.


  The Kubeshop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kubeshop''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Kubeshop Plans Pricing
  plan_count: 6
  slug: kubeshop-plans-pricing
- name: Kubeshop Price Estimates
  plan_count: 0
  slug: kubeshop-price-estimates
random_paper: 25
rate_limits:
- limit_count: 0
  name: Kubeshop Rate Limits
  slug: kubeshop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Kubeshop API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 12
  slug: kubeshop-rules
scopes:
- name: Kubeshop Scopes
  scope_count: 1
  slug: kubeshop-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.79
  coverage:
    artifact_dirs: 43
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 73.8
    discoverability: 73.3
    operational_transparency: 26.2
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 12.5
      derived: 0
      marker_coverage: 30.8
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kubeshop/kubeshop-2026-07-25T224316.png
security:
- kind: authentication
  name: Kubeshop Authentication
  slug: kubeshop-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Kubeshop Domain Security
  slug: kubeshop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run a Testkube test workflow and collect the result
  slug: kubeshop-run-test-workflow
  url: https://artifacts.apis.io/kubeshop/skills/kubeshop-run-test-workflow.md
- name: Triage a failed Testkube execution
  slug: kubeshop-triage-failed-execution
  url: https://artifacts.apis.io/kubeshop/skills/kubeshop-triage-failed-execution.md
- name: Wire Testkube webhook notifications
  slug: kubeshop-wire-webhook-notifications
  url: https://artifacts.apis.io/kubeshop/skills/kubeshop-wire-webhook-notifications.md
slug: kubeshop
tags:
- Company
- Testing
- Kubernetes
- Continuous Integration
- Developer Tools
- Test Automation
- Observability
- DevOps
- Cloud-Native
- Quality Assurance
- Open Source
- MCP
website: https://testkube.io/
---
