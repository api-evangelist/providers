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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Buildkite Agentic Access
  operation_count: 32
  slug: buildkite-com-agentic-access
  summary_line: 32 operations · 9 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: GraphQL endpoint that returns deeply nested data on organizations, pipelines, builds, jobs, agents, clusters, queues, teams, audit events, suites, test executions, and package registries in a single r
  name: Buildkite GraphQL API
  slug: buildkite-graphql-api
- description: 'Backplane consumed by the Buildkite Agent (open source, Go) to register, deregister, accept and finish jobs, upload artifacts, stream job logs, and emit metrics for cluster autoscaling. Authenticated '
  name: Buildkite Agent API
  slug: buildkite-agent-api
- description: Outbound HTTP notifications fired in response to build, job, agent, ping, deployment, and package events across Pipelines, Test Engine, and Package Registries. Verified with the `X-Buildkite-Token` he
  name: Buildkite Webhooks
  slug: buildkite-webhooks
- description: Official Model Context Protocol server that exposes Buildkite REST API surfaces (pipelines, builds, jobs, agents, artifacts, annotations) as MCP tools and toolsets for AI coding agents. Available as b
  name: Buildkite MCP Server
  slug: buildkite-mcp-server
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Access Token API from Buildkite — 1 operation(s) for access token.
  name: Buildkite Access Token API
  phrasing_intents:
  - id: getAccessToken
    intent: Inspect the API access token in use
    question: Which scopes does the Buildkite API token I'm using right now have?
  - id: revokeAccessToken
    intent: Revoke the API access token in use
    question: How do I revoke the access token I'm currently authenticating with?
  phrasing_ops: 2
  slug: buildkite-com-access-token-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Agent Tokens API from Buildkite — 1 operation(s) for agent tokens.
  name: Buildkite Agent Tokens API
  phrasing_intents:
  - id: listAgentTokens
    intent: List agent tokens for a cluster
    question: Which agent registration tokens exist for one of my clusters?
  phrasing_ops: 1
  slug: buildkite-com-agent-tokens-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Agents API from Buildkite — 3 operation(s) for agents.
  name: Buildkite Agents API
  phrasing_intents:
  - id: listAgents
    intent: List an organization's agents
    question: Which build agents are connected to my organization right now?
  - id: getAgent
    intent: Get details of one agent
    question: What's the status and hostname of a specific build agent?
  - id: stopAgent
    intent: Stop a running agent
    question: How do I stop a build agent remotely?
  phrasing_ops: 3
  slug: buildkite-com-agents-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Annotations API from Buildkite — 1 operation(s) for annotations.
  name: Buildkite Annotations API
  phrasing_intents:
  - id: listAnnotations
    intent: List annotations on a build
    question: How do I read the annotations steps added to a build?
  phrasing_ops: 1
  slug: buildkite-com-annotations-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Artifacts API from Buildkite — 1 operation(s) for artifacts.
  name: Buildkite Artifacts API
  phrasing_intents:
  - id: listArtifactsForBuild
    intent: List artifacts produced by a build
    question: Which files did a build upload as artifacts?
  phrasing_ops: 1
  slug: buildkite-com-artifacts-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Builds API from Buildkite — 4 operation(s) for builds.
  name: Buildkite Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List builds for a pipeline
    question: How do I see the recent builds of one of my pipelines?
  - id: createBuild
    intent: Trigger a new build of a pipeline
    question: How do I trigger a new build through the Buildkite API?
  - id: getBuild
    intent: Get one build by number
    question: What's the state of a specific build number?
  - id: cancelBuild
    intent: Cancel a running build
    question: How do I cancel a build that's still running?
  - id: rebuildBuild
    intent: Rebuild a previous build
    question: How do I re-run an entire build with the same commit and settings?
  phrasing_ops: 5
  slug: buildkite-com-builds-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Clusters API from Buildkite — 1 operation(s) for clusters.
  name: Buildkite Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List an organization's clusters
    question: Which clusters are set up in my Buildkite organization?
  phrasing_ops: 1
  slug: buildkite-com-clusters-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Emojis API from Buildkite — 1 operation(s) for emojis.
  name: Buildkite Emojis API
  phrasing_intents:
  - id: listEmojis
    intent: List an organization's custom emojis
    question: What custom emojis has my organization uploaded?
  phrasing_ops: 1
  slug: buildkite-com-emojis-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Jobs API from Buildkite — 2 operation(s) for jobs.
  name: Buildkite Jobs API
  phrasing_intents:
  - id: retryJob
    intent: Retry a job in a build
    question: How do I retry a single failed job without rebuilding everything?
  - id: getJobLog
    intent: Get a job's log output
    question: How do I download the log output of a job?
  phrasing_ops: 2
  slug: buildkite-com-jobs-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Meta API from Buildkite — 1 operation(s) for meta.
  name: Buildkite Meta API
  phrasing_intents:
  - id: getMeta
    intent: Get Buildkite platform meta information
    question: What general meta information does the Buildkite API publish about the platform?
  phrasing_ops: 1
  slug: buildkite-com-meta-api
- baseURL: https://agent.buildkite.com/v3
  baseurl_source: contract
  description: The Metrics API from Buildkite — 1 operation(s) for metrics.
  name: Buildkite Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get agent and job counts for a cluster
    question: How many jobs are waiting and how many agents are idle in my cluster?
  phrasing_ops: 1
  slug: buildkite-com-metrics-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Organizations API from Buildkite — 2 operation(s) for organizations.
  name: Buildkite Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I belong to
    question: Which Buildkite organizations can my token access?
  - id: getOrganization
    intent: Get one organization
    question: Can I fetch the details of a single organization by its slug?
  phrasing_ops: 2
  slug: buildkite-com-organizations-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Pipeline Templates API from Buildkite — 1 operation(s) for pipeline templates.
  name: Buildkite Pipeline Templates API
  phrasing_intents:
  - id: listPipelineTemplates
    intent: List an organization's pipeline templates
    question: Which pipeline templates are available in my organization?
  phrasing_ops: 1
  slug: buildkite-com-pipeline-templates-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Pipelines API from Buildkite — 2 operation(s) for pipelines.
  name: Buildkite Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List an organization's pipelines
    question: What pipelines exist in my organization?
  - id: createPipeline
    intent: Create a new pipeline
    question: How do I create a pipeline for a repository through the API?
  - id: getPipeline
    intent: Get one pipeline's settings
    question: Can I see the repository and default branch a specific pipeline uses?
  - id: updatePipeline
    intent: Update an existing pipeline
    question: How do I change the settings of a pipeline that already exists?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline I no longer need?
  phrasing_ops: 5
  slug: buildkite-com-pipelines-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Queues API from Buildkite — 1 operation(s) for queues.
  name: Buildkite Queues API
  phrasing_intents:
  - id: listQueues
    intent: List queues in a cluster
    question: Which queues are defined in one of my clusters?
  phrasing_ops: 1
  slug: buildkite-com-queues-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Rules API from Buildkite — 1 operation(s) for rules.
  name: Buildkite Rules API
  phrasing_intents:
  - id: listRules
    intent: List an organization's rules
    question: What rules are set up in my organization?
  phrasing_ops: 1
  slug: buildkite-com-rules-api
- baseURL: https://agent.buildkite.com/v3
  baseurl_source: contract
  description: The Stacks API from Buildkite — 1 operation(s) for stacks.
  name: Buildkite Stacks API
  phrasing_intents:
  - id: getStacks
    intent: Get stack configuration for a self-hosted queue
    question: How does a self-hosted queue controller get its desired stack configuration?
  phrasing_ops: 1
  slug: buildkite-com-stacks-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The Teams API from Buildkite — 1 operation(s) for teams.
  name: Buildkite Teams API
  phrasing_intents:
  - id: listTeams
    intent: List an organization's teams
    question: Which teams exist in my Buildkite organization?
  phrasing_ops: 1
  slug: buildkite-com-teams-api
- baseURL: https://api.buildkite.com/v2
  baseurl_source: declared
  description: The User API from Buildkite — 1 operation(s) for user.
  name: Buildkite User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the authenticated user
    question: Who is the user behind the API token I'm using?
  phrasing_ops: 1
  slug: buildkite-com-user-api
arazzos:
- description: Inspect a finished build, then pull its annotations and artifacts for triage.
  name: Buildkite Build Failure Triage
  slug: buildkite-com-build-failure-triage-workflow
- description: Find the latest running build on a pipeline and cancel it.
  name: Buildkite Cancel Running Build
  slug: buildkite-com-cancel-running-build-workflow
- description: Look up a build, confirm it finished, then list its artifacts.
  name: Buildkite Collect Build Artifacts
  slug: buildkite-com-collect-build-artifacts-workflow
- description: Read a build, pick a finished job, and fetch its log output.
  name: Buildkite Fetch Job Log
  slug: buildkite-com-fetch-job-log-workflow
- description: Create a pipeline in an organization, then trigger its first build.
  name: Buildkite Provision Pipeline And First Build
  slug: buildkite-com-provision-pipeline-and-first-build-workflow
- description: Find the most recent build on a pipeline, rebuild it, then poll the new build.
  name: Buildkite Rebuild Latest Build
  slug: buildkite-com-rebuild-latest-build-workflow
- description: Find a failed job in a build, retry it, then poll the build to completion.
  name: Buildkite Retry Failed Job
  slug: buildkite-com-retry-failed-job-workflow
- description: List agents, inspect one, and stop it when it is no longer connected.
  name: Buildkite Stop Disconnected Agent
  slug: buildkite-com-stop-disconnected-agent-workflow
- description: Create a build on a pipeline, then poll until it reaches a terminal state.
  name: Buildkite Trigger And Poll Build
  slug: buildkite-com-trigger-and-poll-build-workflow
artifact_total: 118
asyncapis:
- description: ''
  name: Buildkite Com Webhooks
  slug: buildkite-com-webhooks
collections:
- collection_type: postman
  name: Buildkite REST API
  slug: postman-buildkite-rest-api
- collection_type: open
  name: Buildkite Agent API
  slug: open-buildkite-agent-api
- collection_type: open
  name: Buildkite Agent Access Token API
  slug: open-buildkite-com-access-token-api
- collection_type: open
  name: Buildkite Agent Access Token Agent Tokens API
  slug: open-buildkite-com-agent-tokens-api
- collection_type: open
  name: Buildkite Agent Access Token Agents API
  slug: open-buildkite-com-agents-api
- collection_type: open
  name: Buildkite Agent Access Token Annotations API
  slug: open-buildkite-com-annotations-api
- collection_type: open
  name: Buildkite Agent Access Token Artifacts API
  slug: open-buildkite-com-artifacts-api
- collection_type: open
  name: Buildkite Agent Access Token Builds API
  slug: open-buildkite-com-builds-api
- collection_type: open
  name: Buildkite Agent Access Token Clusters API
  slug: open-buildkite-com-clusters-api
- collection_type: open
  name: Buildkite Agent Access Token Emojis API
  slug: open-buildkite-com-emojis-api
- collection_type: open
  name: Buildkite Agent Access Token Jobs API
  slug: open-buildkite-com-jobs-api
- collection_type: open
  name: Buildkite Agent Access Token Meta API
  slug: open-buildkite-com-meta-api
- collection_type: open
  name: Buildkite Agent Access Token Metrics API
  slug: open-buildkite-com-metrics-api
- collection_type: open
  name: Buildkite Agent Access Token Organizations API
  slug: open-buildkite-com-organizations-api
- collection_type: open
  name: Buildkite Agent Access Token Pipeline Templates API
  slug: open-buildkite-com-pipeline-templates-api
- collection_type: open
  name: Buildkite Agent Access Token Pipelines API
  slug: open-buildkite-com-pipelines-api
- collection_type: open
  name: Buildkite Agent Access Token Queues API
  slug: open-buildkite-com-queues-api
- collection_type: open
  name: Buildkite Agent Access Token Rules API
  slug: open-buildkite-com-rules-api
- collection_type: open
  name: Buildkite Agent Access Token Stacks API
  slug: open-buildkite-com-stacks-api
- collection_type: open
  name: Buildkite Agent Access Token Teams API
  slug: open-buildkite-com-teams-api
- collection_type: open
  name: Buildkite Agent Access Token User API
  slug: open-buildkite-com-user-api
- collection_type: open
  name: Buildkite REST API
  slug: open-buildkite-rest-api
common:
- group: design
  href: https://artifacts.apis.io/buildkite-com/rules/buildkite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/buildkite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/rules/buildkite-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/buildkite-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/asyncapi/buildkite-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/buildkite-com-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.buildkite.com/
- group: operate
  href: https://artifacts.apis.io/buildkite-com/lifecycle/buildkite-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/buildkite-com-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/buildkite-com/mcp/buildkite-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/buildkite-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/buildkite-com/hosts/buildkite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildkite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildkite-com/vendors/buildkite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildkite-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://buildkite.com/about/press/
- group: start
  title: ''
  type: Login
  url: https://buildkite.com/login
- group: company
  title: ''
  type: Website
  url: https://www.buildkite.com/
- group: agent
  href: https://artifacts.apis.io/buildkite-com/agentic-access/buildkite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buildkite-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buildkite-com/security/buildkite-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buildkite-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/buildkite-com/security/buildkite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildkite-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/buildkite-com/authentication/buildkite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildkite-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/buildkite-com/scopes/buildkite-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buildkite-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/buildkite-com/packages/buildkite-com-packages.yml
  title: ''
  type: Packages
  url: packages/buildkite-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/buildkite-com/well-known/buildkite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildkite-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/buildkite-com/mcp/buildkite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buildkite-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buildkite-com/llms/buildkite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildkite-com-llms.txt
- group: build
  href: https://artifacts.apis.io/buildkite-com/cli/buildkite-com-cli.yml
  title: ''
  type: CLI
  url: cli/buildkite-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/buildkite-com/changelog/buildkite-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/buildkite-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/lifecycle/buildkite-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buildkite-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/conventions/buildkite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buildkite-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/conformance/buildkite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildkite-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/errors/buildkite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buildkite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/data-model/buildkite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buildkite-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/buildkite-com/overlays/buildkite-com-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buildkite-com-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/buildkite-com/overlays/buildkite-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buildkite-com-agent-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/buildkite/overview
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-build-failure-triage-workflow.yml
  title: Buildkite Build Failure Triage
  type: Arazzo
  url: arazzo/buildkite-com-build-failure-triage-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-cancel-running-build-workflow.yml
  title: Buildkite Cancel Running Build
  type: Arazzo
  url: arazzo/buildkite-com-cancel-running-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-collect-build-artifacts-workflow.yml
  title: Buildkite Collect Build Artifacts
  type: Arazzo
  url: arazzo/buildkite-com-collect-build-artifacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-fetch-job-log-workflow.yml
  title: Buildkite Fetch Job Log
  type: Arazzo
  url: arazzo/buildkite-com-fetch-job-log-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-provision-pipeline-and-first-build-workflow.yml
  title: Buildkite Provision Pipeline And First Build
  type: Arazzo
  url: arazzo/buildkite-com-provision-pipeline-and-first-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-rebuild-latest-build-workflow.yml
  title: Buildkite Rebuild Latest Build
  type: Arazzo
  url: arazzo/buildkite-com-rebuild-latest-build-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-retry-failed-job-workflow.yml
  title: Buildkite Retry Failed Job
  type: Arazzo
  url: arazzo/buildkite-com-retry-failed-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-stop-disconnected-agent-workflow.yml
  title: Buildkite Stop Disconnected Agent
  type: Arazzo
  url: arazzo/buildkite-com-stop-disconnected-agent-workflow.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/arazzo/buildkite-com-trigger-and-poll-build-workflow.yml
  title: Buildkite Trigger And Poll Build
  type: Arazzo
  url: arazzo/buildkite-com-trigger-and-poll-build-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://buildkite.com
- group: docs
  title: ''
  type: Documentation
  url: https://buildkite.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://buildkite.com/docs/tutorials/getting-started
- group: start
  title: ''
  type: Signup
  url: https://buildkite.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://buildkite.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildkite.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildkite.com/legal/privacy-policy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://buildkite.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://buildkite.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://buildkitestatus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://buildkite.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://buildkite.com/blog
- group: operate
  title: ''
  type: Forums
  url: https://forum.buildkite.community
- group: operate
  title: ''
  type: Support
  url: https://buildkite.com/support
- group: auth
  title: ''
  type: Authentication
  url: https://buildkite.com/docs/apis/managing-api-tokens
- group: operate
  title: ''
  type: RateLimits
  url: https://buildkite.com/docs/apis/rest-api#rate-limits
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildkite
- group: build
  title: Buildkite Agent (Go)
  type: SourceCode
  url: https://github.com/buildkite/agent
- group: build
  title: Buildkite CLI
  type: CLI
  url: https://github.com/buildkite/cli
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/buildkite/go-buildkite
- group: build
  title: Go Pipeline DSL
  type: SDKs
  url: https://github.com/buildkite/go-pipeline
- group: docs
  title: Pipeline JSON Schema
  type: JSONSchema
  url: https://github.com/buildkite/pipeline-schema
- group: build
  title: Buildkite MCP Server
  type: Tools
  url: https://github.com/buildkite/buildkite-mcp-server
- group: build
  title: Buildkite AI Coding Skills
  type: Tools
  url: https://github.com/buildkite/skills
- group: build
  title: Agent Stack for Kubernetes
  type: Tools
  url: https://github.com/buildkite/agent-stack-k8s
- group: build
  title: Elastic CI Stack for AWS
  type: Tools
  url: https://github.com/buildkite/elastic-ci-stack-for-aws
- group: build
  title: Agent Auto-Scaler (Lambda)
  type: Tools
  url: https://github.com/buildkite/buildkite-agent-scaler
- group: build
  title: Cleanroom microVM sandboxes
  type: Tools
  url: https://github.com/buildkite/cleanroom
- group: build
  title: Buildkite Emoji set
  type: Tools
  url: https://github.com/buildkite/emojis
- group: build
  title: Buildkite Documentation Source
  type: SourceCode
  url: https://github.com/buildkite/docs
- group: commercial
  href: https://artifacts.apis.io/buildkite-com/plans/buildkite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildkite-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/buildkite-com/rate-limits/buildkite-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buildkite-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buildkite-com/finops/buildkite-com-finops.yml
  title: ''
  type: FinOps
  url: finops/buildkite-com-finops.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/vocabulary/buildkite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buildkite-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/buildkite-com/rules/buildkite-rules.yml
  title: ''
  type: Spectral
  url: rules/buildkite-rules.yml
- group: other
  href: https://artifacts.apis.io/buildkite-com/capabilities/buildkite-com-capability-edges.yml
  title: Buildkite Business Capability Map
  type: CapabilityMap
  url: capabilities/buildkite-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/buildkite-com/compliance/buildkite-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/buildkite-com-compliance.yml
created: '2026-05-25T00:00:00.000Z'
description: Buildkite is a hybrid CI/CD platform that combines a hosted control plane (pipelines.buildkite.com) with self-hosted or Buildkite-Hosted agents that run jobs on customer-controlled infrastructure. The platform spans three core products — Pipelines, Test Engine, and Package Registries — and exposes them through a v2 REST API, a Relay-compliant GraphQL API at graphql.buildkite.com/v1, an Agent API at agent.buildkite.com/v3 consumed by the open-source Go agent, webhooks, and an official MCP server that surfaces those APIs to AI coding agents. Customers route work to specific agent pools through clusters and queues, define pipelines as YAML with dynamic uploads, and integrate with the major source control, cloud, identity, secrets, and observability vendors.
examples:
- key_count: 2
  name: Buildkite Create Build Example
  slug: buildkite-create-build-example
- key_count: 2
  name: Buildkite Graphql Builds Example
  slug: buildkite-graphql-builds-example
- key_count: 2
  name: Buildkite List Agents Example
  slug: buildkite-list-agents-example
features:
- Hybrid CI/CD — self-hosted agents on customer infrastructure plus optional Buildkite Hosted Agents
- Pipelines as YAML with dynamic pipeline upload from inside jobs
- Open source agent (Go) running on Linux, macOS, Windows, FreeBSD
- Clusters and Queues for routing jobs to specific agent pools
- Pipeline Templates for standardizing pipelines across teams
- Rules engine for organizational policies and automation
- Annotations, artifacts, and job logs as first-class API resources
- Buildkite Hosted Agents — Linux, Mac M4, with cache volumes and tunable vCPU sizes
- Test Engine with flaky test management, real-time test analytics, and intelligent test splitting
- Test Engine duration-threshold monitor for long-running test alerts
- Package Registries for npm, PyPI, RubyGems, Maven, Container, Debian, RPM, Terraform, Helm
- SLSA provenance, license checks, and threat scanning on Enterprise Package Registries
- OIDC and OAuth Token Exchange (RFC 8693) for short-lived API tokens from identity providers
- bktec build tooling with automatic OIDC token generation
- Per-user API rate limits with org-wide caps
- GraphQL Portals for scoped, schema-filtered API access
- Batch retry API for failed jobs with optional state filtering
- GitHub webhook trigger expansion (PR reviews, releases, issue comments, deployment status)
- Build page redesign with searchable job list and state-based filters
- SCIM, SAML, ADFS for Enterprise identity
- Audit logs and build exports for compliance and FinOps
- Official MCP server for AI coding agent integration
- Buildkite Skills for Claude Code and Cursor
finops:
- has_sources: true
  method: derived
  name: Buildkite Finops
  primary_unit: vcpu minute
  service_category: ''
  slug: buildkite-com-finops
  template: false
graphqls:
- description: GraphQL endpoint that returns deeply nested data on organizations, pipelines, builds, jobs, agents, clusters, queues, teams, audit events, suites, test executions, and package registries in a single r
  name: Buildkite GraphQL API
  slug: buildkite-com-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buildkite-com.png
integrations:
- GitHub, GitLab, Bitbucket source control providers
- GitHub App, Apps for GitLab and Bitbucket Cloud
- AWS (Elastic CI Stack, EC2, ECS, EKS, Lambda autoscaler)
- Google Cloud (GCE, GKE)
- Microsoft Azure (AKS, Azure DevOps)
- Kubernetes via agent-stack-k8s
- Terraform provider community modules
- Slack, Microsoft Teams, email notifications
- PagerDuty, Opsgenie, Datadog observability
- Honeycomb, OpenTelemetry tracing
- 1Password, HashiCorp Vault, AWS Secrets Manager secrets
- Sentry, Rollbar error tracking
- Snyk, Aikido, Semgrep security scanning
- Docker, Docker Hub, ECR, GCR, GHCR container registries
- Test Engine integrations for RSpec, Jest, pytest, JUnit, Go, Cypress, Playwright
- Package Registries for npm, PyPI, RubyGems, Maven, Container, Debian, RPM, Terraform, Helm
- OIDC integrations with AWS, GCP, Azure, HashiCorp Vault
- OAuth Token Exchange (RFC 8693) for identity provider integrations
- Buildkite MCP Server for Claude, Cursor, and other AI coding agents
json_schemas:
- name: Buildkite Agent
  property_count: 15
  slug: buildkite-agent
- name: Buildkite Build
  property_count: 20
  slug: buildkite-build
- name: Buildkite Pipeline
  property_count: 20
  slug: buildkite-pipeline
json_structures:
- name: Buildkite Pipeline Structure
  property_count: 0
  slug: buildkite-com-pipeline-structure
jsonld:
- class_count: 34
  name: Buildkite Com Context
  property_count: 5
  slug: buildkite-com-context
layout: provider
mcp_servers:
- description: Buildkite operates an official Model Context Protocol server that exposes the REST API (organizations, clusters, agents, pipelines, builds, jobs, artifacts, annotations, logs, Test Engine) as MCP tool
  name: Buildkite MCP Server
  slug: buildkite
modified: '2026-06-20'
name: Buildkite
nav: Providers
network: true
overview: 'Buildkite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Access Token API, Agent Tokens API, Agents API, and 20 more. Tagged areas include CI/CD, Continuous Integration, Continuous Delivery, DevOps, and Pipelines.


  The Buildkite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Buildkite''s developer surface includes authentication, CLI, changelog, developer portal, documentation, getting-started guide, signup flow, and 69 more developer resources.'
plans:
- name: Buildkite Plans Pricing
  plan_count: 5
  slug: buildkite-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Buildkite Rate Limits
  slug: buildkite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Buildkite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: buildkite-com-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Buildkite API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: buildkite-com-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Buildkite — buildkite rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: buildkite-rules
scopes:
- name: Buildkite Scopes
  scope_count: 42
  slug: buildkite-com-scopes
  summary_line: 42 scopes
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.34
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 66.0
    developer_ergonomics: 73.3
    discoverability: 68.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buildkite-com/buildkite-com-2026-06-20T173752.png
security:
- kind: authentication
  name: Buildkite Authentication
  slug: buildkite-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Buildkite Domain Security
  slug: buildkite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Buildkite Trust Center
  slug: buildkite-com-trust-center
  summary_line: SOC 2
slug: buildkite-com
tags:
- CI/CD
- Continuous Integration
- Continuous Delivery
- DevOps
- Pipelines
- Hybrid CI
- Build Automation
- Test Engine
- Package Registries
- Agents
- GraphQL
- REST
- MCP
- Webhook
- Australia
website: https://www.buildkite.com/
---
