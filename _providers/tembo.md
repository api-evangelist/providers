---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 3
  name: Tembo Agentic Access
  operation_count: 152
  slug: tembo-agentic-access
  summary_line: 152 operations · 75 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Agents API from Tembo — 13 operation(s) for agents.
  name: Tembo Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents in my organization
    question: Which AI agents are available in my organization?
  - id: createAgent
    intent: Create an agent from instructions or a template
    question: How do I create an AI agent that runs on a cron schedule?
  - id: listAgentTemplates
    intent: List reusable agent templates
    question: What reusable agent templates are available to me?
  - id: retrieveAgentTemplate
    intent: Get an agent template's instructions
    question: What instructions and required parameters does a specific agent template have?
  - id: retrieveAgent
    intent: Get an agent's configuration and run summary
    question: What configuration and repository associations does a particular agent have?
  - id: updateAgent
    intent: Update an agent's configuration
    question: How do I change an agent's instructions or enable it?
  - id: deleteAgent
    intent: Delete an agent and its schedules
    question: How do I delete an agent and stop its scheduled and triggered jobs?
  - id: listAgentContentRevisions
    intent: List an agent's instruction revisions
    question: Which saved revisions of an agent's instructions exist?
  phrasing_ops: 23
  slug: tembo-agents-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The API Keys API from Tembo — 2 operation(s) for api keys.
  name: Tembo API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List active API keys
    question: Which API keys are active in my organization?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: retrieveApiKey
    intent: Get an API key without its token
    question: Can I see an API key's details without exposing its full token?
  - id: updateApiKey
    intent: Rename an API key
    question: Can I rename an existing API key?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key so it stops authenticating requests?
  phrasing_ops: 5
  slug: tembo-api-keys-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Artifacts API from Tembo — 2 operation(s) for artifacts.
  name: Tembo Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List artifacts from a session
    question: Which artifacts did a session produce?
  - id: createArtifact
    intent: Create an artifact for a session
    question: How do I attach a file artifact to a session?
  - id: retrieveArtifact
    intent: Get an artifact
    question: What content is in a specific artifact?
  - id: deleteArtifact
    intent: Delete an artifact
    question: Can I delete an artifact and its backing asset?
  phrasing_ops: 4
  slug: tembo-artifacts-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Authentication API from Tembo — 1 operation(s) for authentication.
  name: Tembo Authentication API
  phrasing_intents:
  - id: retrieveMcpAuthContext
    intent: Get the authenticated principal
    question: Which user or service identity does my current token belong to?
  phrasing_ops: 1
  slug: tembo-authentication-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Billing API from Tembo — 2 operation(s) for billing.
  name: Tembo Billing API
  phrasing_intents:
  - id: retrieveBilling
    intent: Get organization billing and credit info
    question: How much does my organization owe Tembo, and how much credit do we have?
  - id: listBillingUsage
    intent: List session usage billing
    question: How many sessions has my organization used this billing period?
  phrasing_ops: 2
  slug: tembo-billing-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Insights API from Tembo — 3 operation(s) for insights.
  name: Tembo Insights API
  phrasing_intents:
  - id: retrieveInsight
    intent: Get pull request contribution insights
    question: What does pull request insight collection status say for my organization?
  - id: updateInsight
    intent: Enable or disable PR insights
    question: How do I turn on pull request insight collection?
  - id: listInsightMembers
    intent: List members in PR insights
    question: Which organization members are included in pull request insights?
  - id: listInsightRepositories
    intent: List repositories in PR insights
    question: Which repositories are included in pull request insights?
  phrasing_ops: 4
  slug: tembo-insights-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Integrations API from Tembo — 13 operation(s) for integrations.
  name: Tembo Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are set up for my organization?
  - id: createIntegration
    intent: Create an integration
    question: How do I set up an integration that doesn't need an OAuth callback?
  - id: syncIntegrations
    intent: Queue sync jobs for integrations
    question: How do I queue sync jobs for all integrations with enabled repositories?
  - id: retrieveIntegrationSyncStatus
    intent: Count active integration sync jobs
    question: How many integration sync jobs are running right now?
  - id: listIntegrationProviders
    intent: List integration providers
    question: Which integration providers can my organization use?
  - id: listIntegrationTriggers
    intent: List automation triggers by provider
    question: Which automation triggers are available for each integration provider?
  - id: discoverSnykOrganizations
    intent: List Snyk organizations from credentials
    question: How do I validate my Snyk service account and list the organizations I can access?
  - id: retrieveIntegration
    intent: Get an integration and its configuration
    question: How do I see the settings of one integration?
  phrasing_ops: 16
  slug: tembo-integrations-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The MCP Connections API from Tembo — 4 operation(s) for mcp connections.
  name: Tembo MCP Connections API
  phrasing_intents:
  - id: listMcpConnections
    intent: List MCP connections
    question: Which MCP connections exist in my organization?
  - id: createMcpConnection
    intent: Create an MCP connection
    question: How do I create a new MCP connection for my agent?
  - id: retrieveMcpConnection
    intent: Get an MCP connection's configuration
    question: What configuration and authentication does an MCP connection have?
  - id: updateMcpConnection
    intent: Update an MCP connection's configuration
    question: How do I change the configuration of an existing MCP connection?
  - id: deleteMcpConnection
    intent: Delete an MCP connection
    question: How do I delete an MCP connection from my organization?
  - id: authorizeMcpConnection
    intent: Authorize a remote MCP connection
    question: How do I connect or authorize a remote MCP connection?
  - id: testMcpConnection
    intent: Test a remote MCP connection
    question: How do I test that a remote MCP connection can reach its server?
  phrasing_ops: 7
  slug: tembo-mcp-connections-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Messages API from Tembo — 3 operation(s) for messages.
  name: Tembo Messages API
  phrasing_intents:
  - id: messageLiveTicket
    intent: Authorize live message changes
    question: How do I get a WebSocket ticket to listen to live message changes?
  - id: messageLive
    intent: Listen for live message changes
    question: How do I get live changes to messages in my session?
  - id: listMessages
    intent: List messages in a session or thread
    question: What messages exist in a session or thread?
  - id: createMessage
    intent: Send a message to a session agent
    question: How do I send a message to a session and have the agent reply?
  - id: retrieveMessage
    intent: Get a message
    question: What content did a particular message contain?
  - id: updateMessage
    intent: Edit a message before processing
    question: Can I edit a message before the agent starts processing it?
  - id: deleteMessage
    intent: Delete a message and cancel its jobs
    question: How do I delete a message and cancel its queued jobs?
  phrasing_ops: 7
  slug: tembo-messages-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Models API from Tembo — 2 operation(s) for models.
  name: Tembo Models API
  phrasing_intents:
  - id: listModels
    intent: List the models available to my organization
    question: Which models are available to my organization?
  - id: updateModel
    intent: Enable, disable or switch a model's inference provider
    question: How do I disable a model my organization no longer uses?
  phrasing_ops: 2
  slug: tembo-models-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The OAuth API from Tembo — 1 operation(s) for oauth.
  name: Tembo OAuth API
  phrasing_intents:
  - id: retrieveOAuthContext
    intent: Get the authenticated OAuth identity
    question: Which user and organization is my access token authenticated as?
  phrasing_ops: 1
  slug: tembo-oauth-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Organizations API from Tembo — 10 operation(s) for organizations.
  name: Tembo Organizations API
  phrasing_intents:
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization and make myself its admin?
  - id: retrieveOrganization
    intent: Get an organization's profile
    question: What are the details of an organization I belong to?
  - id: updateOrganization
    intent: Update an organization's profile or onboarding
    question: Can I rename an organization or mark its onboarding as complete?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization from Tembo?
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the active members and pending invitations in my organization?
  - id: createOrganizationMember
    intent: Invite or add a user to an organization
    question: How do I invite a teammate to my organization?
  - id: retrieveOrganizationMember
    intent: Get an organization member
    question: What role does a specific member hold in my organization?
  - id: updateOrganizationMember
    intent: Change an organization member's role
    question: How do I promote a teammate to admin in my organization?
  phrasing_ops: 19
  slug: tembo-organizations-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Projects API from Tembo — 12 operation(s) for projects.
  name: Tembo Projects API
  phrasing_intents:
  - id: updateProjectDefaults
    intent: Set the organization's default project and sandbox size
    question: How do I pick which project and sandbox size new workspaces start with?
  - id: listProjects
    intent: List projects in the organization
    question: Which reusable project environments have I created?
  - id: createProject
    intent: Create a reusable project environment
    question: How do I create a reusable project environment with a setup script?
  - id: retrieveProject
    intent: Get a project's configuration
    question: What configuration does a specific project have?
  - id: updateProject
    intent: Update a project's configuration
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project and disable its schedule
    question: How do I delete a project and stop its schedule?
  - id: listProjectEnvironmentVariables
    intent: List a project's environment variable names
    question: Which environment variables are set on a project?
  - id: createProjectEnvironmentVariables
    intent: Create encrypted project environment variables
    question: How do I add encrypted secrets to a project?
  phrasing_ops: 22
  slug: tembo-projects-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Pull requests API from Tembo — 2 operation(s) for pull requests.
  name: Tembo Pull requests API
  phrasing_intents:
  - id: listPullRequests
    intent: List pull requests
    question: Which pull requests have been opened in my organization?
  - id: retrievePullRequest
    intent: Get a pull request
    question: How do I view one pull request's details?
  phrasing_ops: 2
  slug: tembo-pull-requests-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Repositories API from Tembo — 2 operation(s) for repositories.
  name: Tembo Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List repositories in my organization
    question: Which repositories are connected to my Tembo organization?
  - id: retrieveRepository
    intent: Get a repository's configuration
    question: What base and target branches does a repository use?
  - id: updateRepository
    intent: Enable, disable or reconfigure a repository
    question: How do I change a repository's base branch?
  phrasing_ops: 3
  slug: tembo-repositories-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Runtimes API from Tembo — 1 operation(s) for runtimes.
  name: Tembo Runtimes API
  phrasing_intents:
  - id: listRuntimes
    intent: List execution runtimes and compatible models
    question: Which execution runtimes and compatible model references exist for my organization?
  phrasing_ops: 1
  slug: tembo-runtimes-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Sessions API from Tembo — 10 operation(s) for sessions.
  name: Tembo Sessions API
  phrasing_intents:
  - id: sessionLiveTicket
    intent: Issue a ticket for live session changes
    question: How do I get a WebSocket ticket to watch live session changes?
  - id: sessionLive
    intent: Listen for live session changes
    question: How do I get live changes to a session as they happen?
  - id: listSessionSources
    intent: List sources a session can use
    question: Which source integrations can a session use?
  - id: retrieveSessionSource
    intent: Get one session source
    question: What are the settings of a specific session source?
  - id: listSessions
    intent: List sessions
    question: Which sessions do I have access to?
  - id: createSession
    intent: Start a session for a task
    question: How do I start a session to work on a task?
  - id: forkSession
    intent: Fork a session into a new one
    question: How do I start a new session from an existing one?
  - id: retrieveSession
    intent: Get a session
    question: What are the details of a session I have access to?
  phrasing_ops: 14
  slug: tembo-sessions-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Skills API from Tembo — 4 operation(s) for skills.
  name: Tembo Skills API
  phrasing_intents:
  - id: listMarketplaceSkills
    intent: Browse the marketplace catalog of skills
    question: Which marketplace skills are most popular?
  - id: retrieveMarketplaceSkill
    intent: Download a marketplace skill
    question: How do I download the files of a marketplace skill?
  - id: listSkills
    intent: List organization skills
    question: Which skills does my organization have?
  - id: createSkill
    intent: Create an organization skill
    question: How do I create a new skill with its files?
  - id: retrieveSkill
    intent: Retrieve an organization skill
    question: How do I view the files of an organization skill?
  - id: updateSkill
    intent: Update an organization skill
    question: How do I rename an organization skill?
  - id: deleteSkill
    intent: Delete an organization skill
    question: How do I remove a skill from my organization?
  phrasing_ops: 7
  slug: tembo-skills-api
- baseURL: https://api.tembo.io
  baseurl_source: declared
  description: The Users API from Tembo — 8 operation(s) for users.
  name: Tembo Users API
  phrasing_intents:
  - id: retrieveCurrentUser
    intent: Get the signed-in user
    question: Who am I signed in as?
  - id: retrieveUser
    intent: Get a user profile
    question: Can I look up another user's profile?
  - id: deleteUser
    intent: Delete my user account
    question: How do I permanently delete my account?
  - id: listUserConnectedAccounts
    intent: List a user's connected accounts
    question: Which identity providers is a user connected to?
  - id: retrieveUserConnectedAccount
    intent: Get one connected account
    question: Can I fetch a single identity provider connection?
  - id: retrieveUserSettings
    intent: Get a user's settings
    question: What preferences are saved for a user?
  - id: updateUserSettings
    intent: Update a user's settings
    question: How do I change my default project or theme?
  - id: retrieveUserSubscriptions
    intent: Get a user's subscription status
    question: Is my ChatGPT and Claude subscription active?
  phrasing_ops: 12
  slug: tembo-users-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/tembo/capabilities/tembo-capability-edges.yml
  title: Tembo Business Capability Map
  type: CapabilityMap
  url: capabilities/tembo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tembo/agentic-access/tembo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tembo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tembo/plans/tembo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tembo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tembo/rules/tembo-rules.yml
  title: ''
  type: Spectral
  url: rules/tembo-rules.yml
- group: design
  href: https://artifacts.apis.io/tembo/json-ld/tembo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tembo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tembo/vocabulary/tembo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tembo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tembo/data-model/tembo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tembo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tembo/changelog/tembo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tembo-changelog.yml
- group: design
  href: https://artifacts.apis.io/tembo/conventions/tembo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tembo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tembo/conventions/tembo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tembo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tembo.io/
- group: design
  href: https://artifacts.apis.io/tembo/errors/tembo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tembo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tembo/conformance/tembo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tembo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tembo/llms/tembo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tembo-llms.txt
- group: agent
  href: https://artifacts.apis.io/tembo/mcp/tembo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tembo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tembo/well-known/tembo-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tembo-status-security.txt
- group: agent
  href: https://artifacts.apis.io/tembo/well-known/tembo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tembo-well-known.yml
- group: other
  href: https://artifacts.apis.io/tembo/hosts/tembo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tembo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tembo/vendors/tembo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tembo-vendors.yml
- group: build
  href: https://artifacts.apis.io/tembo/packages/tembo-packages.yml
  title: ''
  type: Packages
  url: packages/tembo-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tembo.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.tembo.io/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://www.tembo.io/sdk
- group: auth
  href: https://artifacts.apis.io/tembo/authentication/tembo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tembo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tembo.io
- group: auth
  href: https://artifacts.apis.io/tembo/security/tembo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tembo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tembo/security/tembo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tembo-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tembo.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tembo.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tembo.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tembo.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.tembo.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.tembo.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tembo.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tembo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tembo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tembo.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tembo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tembo.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tembo.io
- group: commercial
  href: https://artifacts.apis.io/tembo/terms/tembo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tembo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tembo/privacy/tembo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tembo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tembo/eligibility/tembo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tembo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tembo/data-license/tembo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tembo-data-license.yml
created: '2026-10-13'
description: 'Tembo (tembo.io) is a cloud platform for running AI coding agents (Claude Code, Codex, Cursor, Amp, OpenCode and others) in isolated, shareable sandbox environments connected to repositories, issue trackers, observability tools and databases, with a self-hosted Enterprise option. It publishes a public REST API (OpenAPI 3.1, 152 operations at api.tembo.io), TypeScript and Python SDKs, and an official remote MCP server at mcp.tembo.io. Surfaced by the databases-postgres market-gap harvest: Tembo was previously known for its managed Postgres platform, but its current site, docs and API describe the agent platform only, and the former tembo-io GitHub organization lists 0 public repositories (checked 2026-10-13).'
finops:
- has_sources: true
  method: derived
  name: Tembo Finops
  primary_unit: subscription
  service_category: ''
  slug: tembo-finops
  template: false
image: https://www.tembo.io/images/og-image.png
json_schemas:
- name: AgentOptionsInput
  property_count: 0
  slug: tembo-agent-options-input
- name: AgentOptions
  property_count: 4
  slug: tembo-agent-options
- name: AgentState
  property_count: 0
  slug: tembo-agent-state
- name: SessionEventData
  property_count: 16
  slug: tembo-session-event-data
- name: TipTapDocument
  property_count: 0
  slug: tembo-tip-tap-document
- name: TriggerFilters
  property_count: 0
  slug: tembo-trigger-filters
jsonld:
- class_count: 53
  name: Tembo Context
  property_count: 73
  slug: tembo-context
layout: provider
mcp_servers:
- description: Official Tembo MCP server. Per the docs, its tools are generated from the same OpenAPI schema as the Tembo API reference and TypeScript SDK, and it can perform the same API operations available to the
  name: Tembo MCP Server
  slug: tembo-mcp-server
modified: '2026-10-13'
name: Tembo
nav: Providers
network: true
overview: 'Tembo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agents API, API Keys API, Artifacts API, and 16 more. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and Sandbox.


  The Tembo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tembo''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: Tembo Plans Pricing
  plan_count: 4
  slug: tembo-plans-pricing
- name: Tembo Price Estimates
  plan_count: 0
  slug: tembo-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Tembo API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 6
  slug: tembo-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.85
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 79.7
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 42.9
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tembo/tembo-2026-11-03T144424.png
security:
- kind: authentication
  name: Tembo Authentication
  slug: tembo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tembo Domain Security
  slug: tembo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tembo Trust Center
  slug: tembo-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: tembo
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- Sandbox
- MCP
- Automation
website: https://www.tembo.io
---
