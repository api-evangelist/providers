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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 180
  human_in_the_loop: 8
  name: Nuon Agentic Access
  operation_count: 426
  slug: nuon-agentic-access
  summary_line: 426 operations · 180 acting · 8 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: accounts
  name: Nuon Accounts API
  phrasing_intents:
  - id: GetCurrentAccount
    intent: Get my current account
    question: Which Nuon account am I signed in to?
  - id: CreateStaticToken
    intent: Create a long-lived static API token
    question: How do I get a long-lived API token for my organization?
  - id: ListStaticTokens
    intent: List my organization's static API tokens
    question: Which long-lived API tokens exist for my organization?
  - id: DeleteStaticToken
    intent: Delete a static API token
    question: How do I revoke a static API token and its service account?
  - id: GetUserJourneys
    intent: Get all user journeys for my account
    question: What user journeys are set up for the current user account?
  - id: CreateUserJourney
    intent: Create a user journey
    question: How do I add a new journey with steps to track user progress?
  - id: CompleteUserJourney
    intent: Mark all steps of a journey as complete
    question: How do I mark every remaining step of a journey as complete?
  - id: ResetUserJourney
    intent: Reset a user journey's steps
    question: How do I clear a journey's completion status so users can start over?
  phrasing_ops: 9
  slug: nuon-accounts-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: actions
  name: Nuon Actions API
  phrasing_intents:
  - id: GetActionWorkflowConfig
    intent: Get an action workflow's configuration
    question: What does a particular action workflow configuration contain?
  - id: DeleteActionWorkflow
    intent: Delete an action workflow
    question: How do I delete an action workflow?
  - id: GetActionWorkflow
    intent: Get an action workflow
    question: How do I look up an action workflow by ID?
  - id: UpdateAppActionWorkflow
    intent: Update an action workflow
    question: How do I rename an action workflow?
  - id: GetActionWorkflowConfigs
    intent: List an action workflow's configurations
    question: What configurations exist for an action workflow?
  - id: CreateActionWorkflowConfig
    intent: Create an action workflow configuration
    question: How do I create a new configuration for an action workflow?
  - id: GetActionWorkflowLatestConfig
    intent: Get the latest config of an action workflow
    question: What is the latest configuration of an action workflow?
  - id: GetActionWorkflows
    intent: List an app's action workflows
    question: Which action workflows exist for my app?
  phrasing_ops: 35
  slug: nuon-actions-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: actions/runner
  name: Nuon Actions/runner API
  phrasing_intents:
  - id: GetActionWorkflowConfig
    intent: Get an action workflow configuration
    question: How do I see the configuration of an app action workflow?
  - id: GetInstallActionWorkflowRun
    intent: Get an install action workflow run
    question: How do I see the result of a specific action workflow run on an install?
  phrasing_ops: 2
  slug: nuon-actions-runner-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: apps
  name: Nuon Apps API
  phrasing_intents:
  - id: GetApps
    intent: List apps in my organization
    question: Which apps have I created in Nuon?
  - id: CreateApp
    intent: Create an app
    question: How do I create a new app?
  - id: DeleteApp
    intent: Delete an app
    question: How do I delete an app I no longer use?
  - id: GetApp
    intent: Get an app
    question: What configuration does a particular app have?
  - id: UpdateApp
    intent: Update an app's configuration
    question: How do I change an app's configuration repo?
  - id: GetAppBranches
    intent: List an app's branches
    question: What branches exist for an app?
  - id: CreateAppBranch
    intent: Create a branch on an app
    question: How do I create a new branch on an app?
  - id: DeleteAppBranch
    intent: Delete an app branch
    question: How do I delete an app branch?
  phrasing_ops: 73
  slug: nuon-apps-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: auth
  name: Nuon Auth API
  phrasing_intents:
  - id: GetAuthMe
    intent: Get my authenticated account profile
    question: Which identity profile is my token authenticated as?
  - id: ValidateToken
    intent: Check whether an auth token is valid
    question: Is this authentication token still valid?
  phrasing_ops: 2
  slug: nuon-auth-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: components
  name: Nuon Components API
  phrasing_intents:
  - id: GetAppComponent
    intent: Get one component of an app
    question: How do I look up a single component by name in an app?
  - id: GetAppComponents
    intent: List an app's components
    question: Which components are in my app?
  - id: CreateComponent
    intent: Create a component in an app
    question: How do I add a new component to an app?
  - id: BuildAllComponents
    intent: Build all components of an app
    question: How do I trigger a build of every component in an app at once?
  - id: GetComponentLabelKeys
    intent: List label keys across an app's components
    question: What label keys are used across my app's components?
  - id: DeleteAppComponent
    intent: Delete a component from an app
    question: How do I remove a component from an app?
  - id: UpdateAppComponent
    intent: Update a component's configuration
    question: How do I change a component's configuration?
  - id: GetAppComponentBuilds
    intent: List builds of a component
    question: What builds have been run for a component?
  phrasing_ops: 47
  slug: nuon-components-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  conformant_ops: 1
  description: general
  name: Nuon General API
  phrasing_intents:
  - id: GetCLIConfig
    intent: Get the Nuon CLI configuration
    question: What settings does the Nuon CLI use?
  - id: GetCloudPlatformRegions
    intent: List regions for a cloud platform
    question: Which regions does Nuon support for AWS or GCP?
  - id: GetConfigSchema
    intent: Get a config schema by source
    question: Can I get the JSON schema for a config file type?
  - id: GetConfigSchemaByType
    intent: Get a config schema for a config file type
    question: What does a sandbox or runner config schema look like?
  - id: GetCurrentUser
    intent: Get the current user account
    question: Which user account is my API token authenticated as?
  - id: CreateWaitlist
    intent: Add an organization to the waitlist
    question: How do I put my organization on the waitlist?
  phrasing_ops: 6
  slug: nuon-general-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: installs
  name: Nuon Installs API
  phrasing_intents:
  - id: GetAppInstalls
    intent: List installs for an app
    question: Which installations of a particular app exist?
  - id: CreateInstall
    intent: Install an app on a cloud account
    question: How do I install an app on an AWS account?
  - id: GetInstallWorkflow
    intent: Get an install workflow
    question: What does a given install workflow contain?
  - id: UpdateInstallWorkflow
    intent: Change an install workflow's approval setting
    question: How do I change whether an install workflow needs approval?
  - id: CancelInstallWorkflow
    intent: Cancel an install workflow
    question: How do I stop an install workflow that is still running?
  - id: GetInstallWorkflowSteps
    intent: List steps of an install workflow
    question: What steps make up an install workflow?
  - id: GetInstallWorkflowStep
    intent: Get one step of an install workflow
    question: What does a specific step in an install workflow do?
  - id: GetInstallWorkflowStepApproval
    intent: Get an install workflow step approval
    question: Did a specific approval on an install workflow step go through?
  phrasing_ops: 97
  slug: nuon-installs-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: notebooks
  name: Nuon Notebooks API
  phrasing_intents:
  - id: GetNotebooks
    intent: List a notebook install's notebooks
    question: Which notebooks are in my notebook install?
  - id: CreateNotebook
    intent: Create a notebook in a notebook install
    question: How do I create a new notebook in a notebook install?
  - id: DeleteNotebook
    intent: Delete a notebook
    question: How do I delete a notebook from a notebook install?
  - id: GetNotebook
    intent: Get a notebook with its cells and latest runs
    question: What cells does a notebook contain and what was the latest run of each?
  - id: UpdateNotebook
    intent: Rename or change a notebook's status
    question: Can I rename a notebook or change its status?
  - id: CreateNotebookCell
    intent: Add a cell to a notebook
    question: How do I add a new cell to an existing notebook?
  - id: ReorderNotebookCells
    intent: Reorder a notebook's cells
    question: How do I change the order of cells in a notebook?
  - id: DeleteNotebookCell
    intent: Delete a cell from a notebook
    question: How do I remove a cell from a notebook?
  phrasing_ops: 12
  slug: nuon-notebooks-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: onboarding
  name: Nuon Onboarding API
  phrasing_intents:
  - id: CreateOnboarding
    intent: Start a new onboarding session
    question: How do I kick off a fresh onboarding session for my account?
  - id: AbandonOnboarding
    intent: Abandon the current onboarding session
    question: How do I abandon the onboarding session I started?
  - id: GetCurrentOnboarding
    intent: Get the current onboarding session
    question: What stage is my current onboarding session at?
  - id: CompleteOnboardingDeployStep
    intent: Advance past the deploy step
    question: How do I move past the deploy monitoring step?
  - id: CompleteOnboardingGetStartedStep
    intent: Mark onboarding as completed
    question: How do I finish onboarding and mark it complete?
  - id: CompleteOnboardingInstallStep
    intent: Create an install and advance to install status
    question: How do I create an install and move to the install status step?
  - id: CompleteOnboardingOrganizationStep
    intent: Create or attach a sandbox organization
    question: How do I create a sandbox organization during onboarding?
  - id: CompleteOnboardingYourStackStep
    intent: Configure the application profile and advance
    question: How do I choose the cloud provider and app type for my stack?
  phrasing_ops: 9
  slug: nuon-onboarding-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: orgs
  name: Nuon Orgs API
  phrasing_intents:
  - id: GetOrgs
    intent: List my organizations
    question: Which organizations do I belong to?
  - id: CreateOrg
    intent: Create an organization
    question: How do I create a new organization?
  - id: DeleteOrg
    intent: Delete my organization
    question: How do I delete my Nuon organization?
  - id: GetOrg
    intent: Get my organization
    question: What are the details of my Nuon organization?
  - id: UpdateOrg
    intent: Rename my organization
    question: Can I rename the organization I am logged in as?
  - id: GetOrgAcounts
    intent: List users in my organization
    question: Who are the users in my organization?
  - id: GetCurrentOrgFeatures
    intent: List my organization's feature flags
    question: Which feature flags are currently on for my organization?
  - id: UpdateOrgFeatures
    intent: Toggle my organization's feature flags
    question: How do I turn an organization feature on or off myself?
  phrasing_ops: 21
  slug: nuon-orgs-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: policy-reports
  name: Nuon Policy Reports API
  phrasing_intents:
  - id: GetPolicyAnalyticsBreakdown
    intent: Break down policy violations by dimension
    question: Which policies, installs or lifecycle stages produce the most violations?
  - id: GetPolicyAnalyticsSummary
    intent: Summarize policy evaluation counts
    question: How many policy evaluations did my app have over a time range?
  - id: GetPolicyAnalyticsTimeseries
    intent: Chart policy evaluation counts over time
    question: How have policy evaluations trended over time?
  - id: GetPolicyReports
    intent: List policy reports
    question: What policy reports exist for my organization?
  - id: GetPolicyReport
    intent: Get a policy report
    question: What did a specific policy report find?
  - id: ExportPolicyReport
    intent: Export a policy report
    question: Can I export a policy report as JSON, SARIF or PDF?
  phrasing_ops: 6
  slug: nuon-policy-reports-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: queues
  name: Nuon Queues API
  phrasing_intents:
  - id: ListQueues
    intent: List queues
    question: Which queues exist in my Nuon account?
  - id: GetQueue
    intent: Get a queue
    question: What is the configuration of one queue?
  - id: GetQueueSignals
    intent: List signals in a queue
    question: What signals are in a queue?
  - id: GetQueueSignal
    intent: Get a queue signal
    question: What happened when a specific queue signal ran?
  - id: AwaitQueueSignal
    intent: Wait for a queue signal to finish
    question: How do I wait for a queue signal to complete?
  - id: GetQueueSignalGraph
    intent: Get a queue signal's execution graph
    question: Which signals did a queue signal spawn?
  - id: GetQueueStatus
    intent: Get a queue's live status
    question: How many signals are in a queue right now?
  phrasing_ops: 7
  slug: nuon-queues-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: runbooks
  name: Nuon Runbooks API
  phrasing_intents:
  - id: GetRunbooks
    intent: List an app's runbooks
    question: What runbooks are available in my app?
  - id: CreateRunbook
    intent: Create a runbook in an app
    question: How do I add a new runbook to an app?
  - id: DeleteRunbook
    intent: Delete an app runbook
    question: How do I remove a runbook from an app?
  - id: GetRunbook
    intent: Get an app runbook
    question: What steps and description does a particular app runbook have?
  - id: UpdateRunbook
    intent: Update a runbook
    question: Can I rename a runbook or change its description?
  - id: GetRunbookConfigs
    intent: List a runbook's configs
    question: Which configurations have been set up for a runbook?
  - id: CreateRunbookConfig
    intent: Create a runbook config
    question: How do I add a new step to a runbook?
  - id: GetInstallRunbookRuns
    intent: List runbook runs on an install
    question: Which runbooks have run on my install?
  phrasing_ops: 12
  slug: nuon-runbooks-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: runners
  name: Nuon Runners API
  phrasing_intents:
  - id: GetLogStream
    intent: Get a log stream
    question: What are the details of a log stream?
  - id: LogStreamReadLogs
    intent: Read logs from a log stream
    question: How do I read the OpenTelemetry logs from a log stream?
  - id: LogStreamTailLogs
    intent: Long-poll tail a log stream
    question: How do I keep reading new logs from a log stream as they arrive?
  - id: LogStreamReadSpans
    intent: Read trace spans from a log stream
    question: How do I get the OpenTelemetry trace spans recorded for a log stream?
  - id: ListRunnerJobs
    intent: List runner jobs on the control plane
    question: Which runner jobs have run on my control plane?
  - id: GetRunnerJob
    intent: Get a runner job
    question: What are the details of one runner job?
  - id: CancelRunnerJob
    intent: Cancel a runner job
    question: How do I cancel a runner job that is still running?
  - id: GetRunnerJobCompositePlan
    intent: Get a runner job's composite plan
    question: What does the composite plan look like for a runner job?
  phrasing_ops: 51
  slug: nuon-runners-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: runners/runner
  name: Nuon Runners/runner API
  phrasing_intents:
  - id: GetRunnerJob
    intent: Get a runner job
    question: How do I check the status of a runner job?
  - id: GetRunnerJobCompositePlan
    intent: Get a runner job's composite plan
    question: What does a runner job plan look like when it's built from several plans?
  - id: GetRunnerJobPlan
    intent: Get the plan for a runner job
    question: What steps will a runner job execute according to its plan?
  - id: GetTerraformCurrentStateData
    intent: Get the current Terraform state
    question: What is the current Terraform state?
  - id: UpdateTerraformState
    intent: Update the Terraform state
    question: How do I update the Terraform state?
  - id: GetTerraformWorkspaces
    intent: List Terraform workspaces
    question: Which Terraform workspaces exist?
  - id: CreateTerraformWorkspaceV2
    intent: Create a Terraform workspace
    question: How do I create a new Terraform workspace?
  - id: DeleteTerraformWorkspace
    intent: Delete a Terraform workspace
    question: How do I delete a Terraform workspace?
  phrasing_ops: 11
  slug: nuon-runners-runner-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: slack
  name: Nuon Slack API
  phrasing_intents:
  - id: SlackSlashCommand
    intent: Handle the /nuon slash command in Slack
    question: How does a user run the /nuon command in a Slack channel?
  - id: SlackEvents
    intent: Receive Slack lifecycle events
    question: How do I verify the handshake when a user installs the app?
  - id: SlackInteractions
    intent: Handle Slack interactive payloads
    question: How do I handle modal submissions and block actions from the /nuon command?
  - id: SlackOAuthCallback
    intent: Complete the Slack OAuth install flow
    question: How does a user install the app on their Slack workspace?
  - id: ListSlackChannelSubscriptions
    intent: List Slack channel subscriptions for an org
    question: Which Slack channels is my org subscribed to?
  - id: CreateSlackChannelSubscription
    intent: Subscribe a Slack channel to events
    question: How do I route Slack events to a specific channel?
  - id: DeleteSlackChannelSubscription
    intent: Unsubscribe a Slack channel
    question: How do I stop Slack events going to a channel?
  - id: UpdateSlackChannelSubscription
    intent: Change a Slack channel subscription
    question: Can I change the keyword match on an existing channel subscription?
  phrasing_ops: 14
  slug: nuon-slack-api
- baseURL: https://api.nuon.co
  baseurl_source: declared
  description: vcs
  name: Nuon VCS API
  phrasing_intents:
  - id: CreateVCSConnectionCallback
    intent: Complete a VCS connection via callback
    question: How do I finish a GitHub App connection using the callback URL?
  - id: GetOrgVCSConnections
    intent: List an organization's VCS connections
    question: Which GitHub App installations are connected to my organization?
  - id: CreateVCSConnection
    intent: Create a VCS connection for GitHub
    question: How do I create a GitHub App connection for version control?
  - id: DeleteVCSConnection
    intent: Delete a VCS connection
    question: How do I disconnect a GitHub App from Nuon?
  - id: GetVCSConnection
    intent: Get a VCS connection
    question: Is a particular GitHub App connection still active?
  - id: GetVCSConnectionRepoBranches
    intent: List branches of a connected repository
    question: What branches exist in a repository my VCS connection can see?
  - id: CheckVCSConnectionStatus
    intent: Check a VCS connection's real-time status
    question: Is my GitHub App installation active or suspended?
  - id: getV1VcsConnectionsByConnectionIdRepos
    intent: List repositories a VCS connection can access
    question: Which repositories can my GitHub App installation see?
  phrasing_ops: 12
  slug: nuon-vcs-api
artifact_total: 49
asyncapis:
- description: 'Org-scoped webhooks deliver workflow and workflow-step lifecycle events for a Nuon Org as CloudEvents v1.0 JSON envelopes over HTTP POST. Best-effort delivery (no retries or replay); handlers must be '
  name: Nuon Org Webhooks
  slug: nuon-webhooks-asyncapi
collections:
- collection_type: open
  name: Nuon accounts API
  slug: open-nuon-accounts-api
- collection_type: open
  name: Nuon accounts actions API
  slug: open-nuon-actions-api
- collection_type: open
  name: Nuon accounts actions/runner API
  slug: open-nuon-actions-runner-api
- collection_type: open
  name: Nuon accounts apps API
  slug: open-nuon-apps-api
- collection_type: open
  name: Nuon accounts auth API
  slug: open-nuon-auth-api
- collection_type: open
  name: Nuon accounts components API
  slug: open-nuon-components-api
- collection_type: open
  name: Nuon accounts general API
  slug: open-nuon-general-api
- collection_type: open
  name: Nuon accounts installs API
  slug: open-nuon-installs-api
- collection_type: open
  name: Nuon accounts notebooks API
  slug: open-nuon-notebooks-api
- collection_type: open
  name: Nuon accounts onboarding API
  slug: open-nuon-onboarding-api
- collection_type: open
  name: Nuon accounts orgs API
  slug: open-nuon-orgs-api
- collection_type: open
  name: Nuon accounts policy-reports API
  slug: open-nuon-policy-reports-api
- collection_type: open
  name: Nuon accounts queues API
  slug: open-nuon-queues-api
- collection_type: open
  name: Nuon accounts runbooks API
  slug: open-nuon-runbooks-api
- collection_type: open
  name: Nuon accounts runners API
  slug: open-nuon-runners-api
- collection_type: open
  name: Nuon accounts runners/runner API
  slug: open-nuon-runners-runner-api
- collection_type: open
  name: Nuon accounts slack API
  slug: open-nuon-slack-api
- collection_type: open
  name: Nuon accounts vcs API
  slug: open-nuon-vcs-api
common:
- group: commercial
  href: https://artifacts.apis.io/nuon/plans/nuon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuon-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://nuon.co/rss.xml
- group: other
  href: https://artifacts.apis.io/nuon/capabilities/nuon-capability-edges.yml
  title: Nuon Business Capability Map
  type: CapabilityMap
  url: capabilities/nuon-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nuon/overlays/nuon-oapi-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nuon-oapi-v3-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nuon/security/nuon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nuon/agentic-access/nuon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuon/authentication/nuon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuon-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nuon.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nuon.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nuon.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nuon.co/nuon-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nuon.co/get-started/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://docs.nuon.co/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.nuon.co/support/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.nuon.co
- group: company
  title: ''
  type: Blog
  url: https://nuon.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nuonco
- group: commercial
  title: ''
  type: Pricing
  url: https://nuon.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.nuon.co/api/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuon.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuon.co/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nuon.co
- group: operate
  href: https://artifacts.apis.io/nuon/changelog/nuon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nuon-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nuon.co/updates/updates
- group: auth
  title: ''
  type: Compliance
  url: https://trust.nuon.co
- group: auth
  href: https://artifacts.apis.io/nuon/security/nuon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuon-trust-center.yml
- group: build
  href: https://artifacts.apis.io/nuon/packages/nuon-packages.yml
  title: ''
  type: Packages
  url: packages/nuon-packages.yml
- group: build
  href: https://artifacts.apis.io/nuon/packages/nuon-packages.yml
  title: ''
  type: SDKs
  url: packages/nuon-packages.yml
- group: build
  href: https://artifacts.apis.io/nuon/cli/nuon-cli.yml
  title: ''
  type: CLI
  url: cli/nuon-cli.yml
- group: agent
  href: https://artifacts.apis.io/nuon/mcp/nuon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nuon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nuon/llms/nuon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuon-llms.txt
- group: agent
  href: https://artifacts.apis.io/nuon/well-known/nuon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuon-well-known.yml
- group: design
  href: https://artifacts.apis.io/nuon/errors/nuon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nuon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nuon/conventions/nuon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nuon-conventions.yml
- group: design
  href: https://artifacts.apis.io/nuon/data-model/nuon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nuon-data-model.yml
- group: design
  href: https://artifacts.apis.io/nuon/conformance/nuon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuon-conformance.yml
- group: design
  href: https://artifacts.apis.io/nuon/lifecycle/nuon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nuon-lifecycle.yml
- group: docs
  href: https://artifacts.apis.io/nuon/asyncapi/nuon-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/nuon-webhooks-asyncapi.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.nuon.co/guides/webhooks
- group: agent
  href: https://artifacts.apis.io/nuon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nuon/terms/nuon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nuon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nuon/privacy/nuon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nuon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nuon/eligibility/nuon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nuon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nuon/ai-preferences/nuon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nuon-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nuonco/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nuonco/nuon-plugin
created: '2026-07-17'
description: 'Nuon is a Bring Your Own Cloud (BYOC) continuous-delivery platform for software vendors. It lets vendors package existing applications — Terraform, Pulumi, Helm charts, Kubernetes manifests, and container images — and deploy them into their customers'' own AWS, Azure, or GCP accounts while keeping a SaaS-like experience. Nuon runs a Control Plane plus egress-only Runners installed in each customer account (no cross-account IAM), and adds day-2 operations: least-privilege operation roles, drift detection, approval workflows, OPA-based policies, runbooks, secrets, actions, and org-scoped CloudEvents webhooks. The platform exposes a REST control-plane API (OpenAPI v2 + v3), a first-party CLI and TUIs, Go/Python/Elixir SDKs, and Terraform providers. Nuon''s core is open source under github.com/nuonco.'
finops:
- has_sources: true
  method: derived
  name: Nuon Finops
  primary_unit: ''
  service_category: ''
  slug: nuon-finops
  template: true
image: https://nuon.co/favicon.svg
layout: provider
modified: '2026-10-06'
name: Nuon
nav: Providers
network: true
overview: 'Nuon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Actions API, Actions/runner API, and 15 more. Tagged areas include Company, BYOC, Deployment, Continuous Delivery, and DevOps.


  The Nuon catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nuon''s developer surface includes authentication, documentation, API reference, getting-started guide, quickstart, support, engineering blog, and 39 more developer resources.'
plans:
- name: Nuon Plans Pricing
  plan_count: 2
  slug: nuon-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Nuon API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 17
  slug: nuon-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.98
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 66.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuon/nuon-2026-08-07T185744.png
security:
- kind: authentication
  name: Nuon Authentication
  slug: nuon-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Nuon Domain Security
  slug: nuon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nuon Trust Center
  slug: nuon-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: Create an install and follow its provision workflow
  slug: nuon-create-and-provision-install
  url: https://artifacts.apis.io/nuon/skills/nuon-create-and-provision-install.md
- name: Create a BYOC app and manage its config
  slug: nuon-create-and-sync-app
  url: https://artifacts.apis.io/nuon/skills/nuon-create-and-sync-app.md
- name: Add and build app components
  slug: nuon-manage-components
  url: https://artifacts.apis.io/nuon/skills/nuon-manage-components.md
- name: Create an API token and identify the current account
  slug: nuon-provision-static-token
  url: https://artifacts.apis.io/nuon/skills/nuon-provision-static-token.md
- name: Subscribe to org workflow lifecycle webhooks
  slug: nuon-subscribe-org-webhooks
  url: https://artifacts.apis.io/nuon/skills/nuon-subscribe-org-webhooks.md
slug: nuon
tags:
- Company
- BYOC
- Deployment
- Continuous Delivery
- DevOps
- Infrastructure
- Cloud
- Multi-Cloud
- Kubernetes
- Terraform
- Platform Engineering
website: https://nuon.co/
---
