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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Neon Agentic Access
  operation_count: 46
  slug: neon-agentic-access
  summary_line: 46 operations · 26 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: The Neon Data API provides a secure, stateless HTTP interface to Neon Postgres databases, allowing developers to access and manage data directly from web browsers, serverless functions, and edge runti
  name: Neon Data API
  slug: data-api
- description: The Neon Serverless Driver is a low-latency JavaScript and TypeScript driver that enables querying Neon Postgres databases from serverless and edge environments over HTTP or WebSockets in place of TCP
  name: Neon Serverless Driver
  slug: serverless-driver
- description: Neon Auth is a managed authentication service built on Better Auth that connects directly to a Neon Postgres database. It stores authentication data including users, sessions, and OAuth configurations
  name: Neon Auth
  slug: auth
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage API keys for authentication. API keys are used to authenticate requests to the Neon API via Bearer token.
  name: Neon API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created for the Neon API?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my Neon account?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from working?
  phrasing_ops: 3
  slug: neon-api-keys-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Neon Auth configuration for branches, including OAuth providers, webhooks, and authentication settings.
  name: Neon Auth API
  phrasing_intents:
  - id: getNeonAuth
    intent: Get the auth configuration of a branch
    question: Is auth enabled on my Neon branch and what OAuth providers are configured?
  - id: updateProjectBranchAuth
    intent: Enable or disable auth on a branch
    question: How do I turn on Neon Auth for a branch?
  - id: listNeonAuthOAuthProviders
    intent: List OAuth providers on a branch
    question: Which OAuth providers are configured on my branch?
  - id: createNeonAuthOAuthProvider
    intent: Add an OAuth provider to a branch
    question: How do I add Google or GitHub login to a branch?
  - id: updateNeonAuthOAuthProvider
    intent: Update an OAuth provider on a branch
    question: How do I rotate the client secret of an OAuth provider on a branch?
  - id: deleteNeonAuthOAuthProvider
    intent: Remove an OAuth provider from a branch
    question: How do I remove a login method from a branch?
  phrasing_ops: 6
  slug: neon-auth-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage branches within a project. Branches are copies of your data created using copy-on-write technology for development, testing, and preview environments.
  name: Neon Branches API
  phrasing_intents:
  - id: listProjectBranches
    intent: List branches in a project
    question: What branches exist in my Neon project?
  - id: createProjectBranch
    intent: Create a branch
    question: How do I create a new branch from a parent branch?
  - id: getProjectBranch
    intent: Get a branch's details
    question: What is the parent branch of a given branch?
  - id: updateProjectBranch
    intent: Rename or update a branch
    question: Can I rename an existing branch?
  - id: deleteProjectBranch
    intent: Delete a branch
    question: How do I delete a branch and everything in it?
  - id: restoreProjectBranch
    intent: Restore a branch to a point in time
    question: How do I recover a branch to a point in time?
  phrasing_ops: 6
  slug: neon-branches-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Query consumption metrics for projects and accounts. Available for Scale, Business, and Enterprise plan accounts.
  name: Neon Consumption API
  phrasing_intents:
  - id: getConsumptionHistoryPerProject
    intent: Get consumption per project
    question: How much did each project in my account consume?
  - id: getConsumptionHistoryPerAccount
    intent: Get total account consumption
    question: How much has my whole account consumed across all projects?
  phrasing_ops: 2
  slug: neon-consumption-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Data API configuration for branches, including enabling and disabling the PostgREST-compatible HTTP interface.
  name: Neon Data API
  phrasing_intents:
  - id: getProjectBranchDataApi
    intent: Get a branch's Data API settings
    question: Is the Data API enabled on my branch?
  - id: updateProjectBranchDataApi
    intent: Update a branch's Data API settings
    question: How do I turn the Data API on for a branch?
  phrasing_ops: 2
  slug: neon-data-api-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage databases within a branch. A branch can contain multiple databases.
  name: Neon Databases API
  phrasing_intents:
  - id: listProjectBranchDatabases
    intent: List databases in a branch
    question: Which databases exist on a Neon branch?
  - id: createProjectBranchDatabase
    intent: Create a database in a branch
    question: How do I create a new database on a branch?
  - id: getProjectBranchDatabase
    intent: Get a database's details
    question: Who owns a database and when was it created?
  - id: updateProjectBranchDatabase
    intent: Rename or reassign a database
    question: Can I rename a database on a branch?
  - id: deleteProjectBranchDatabase
    intent: Delete a database from a branch
    question: How do I drop a database from a branch?
  phrasing_ops: 5
  slug: neon-databases-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage compute endpoints for branches. Compute endpoints provide the processing resources for database queries. A branch can have one read-write and multiple read-only endpoints.
  name: Neon Endpoints API
  phrasing_intents:
  - id: listProjectEndpoints
    intent: List a project's compute endpoints
    question: Which read-write and read-only endpoints exist in my Neon project?
  - id: createProjectEndpoint
    intent: Create a compute endpoint on a branch
    question: How do I add a new compute endpoint to a Neon project?
  - id: getProjectEndpoint
    intent: Get a compute endpoint's details
    question: What host and autoscaling settings does a specific endpoint have?
  - id: updateProjectEndpoint
    intent: Update a compute endpoint's configuration
    question: Can I change the autoscaling settings of an endpoint?
  - id: deleteProjectEndpoint
    intent: Delete a compute endpoint
    question: How do I remove an endpoint I no longer need?
  - id: startProjectEndpoint
    intent: Start a suspended compute endpoint
    question: How do I resume a suspended endpoint?
  - id: suspendProjectEndpoint
    intent: Suspend a compute endpoint
    question: How do I stop an endpoint from consuming compute without deleting it?
  - id: restartProjectEndpoint
    intent: Restart a compute endpoint
    question: How do I restart an endpoint after a configuration change?
  phrasing_ops: 9
  slug: neon-endpoints-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: View and manage operations for a project. Operations track the progress and status of actions performed on project resources.
  name: Neon Operations API
  phrasing_intents:
  - id: listProjectOperations
    intent: List operations on a project
    question: What actions have been run on my Neon project recently?
  - id: getProjectOperation
    intent: Get a project operation's status
    question: Has a particular operation on my project finished?
  phrasing_ops: 2
  slug: neon-operations-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Neon projects. A project is the top-level object in the Neon hierarchy containing branches, databases, roles, and compute endpoints.
  name: Neon Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my Neon projects
    question: Which Neon projects do I have access to?
  - id: createProject
    intent: Create a Neon project
    question: How do I create a new serverless Postgres project?
  - id: getProject
    intent: Get a Neon project's details
    question: What region and Postgres version is my project on?
  - id: updateProject
    intent: Update a Neon project
    question: Can I rename a project?
  - id: deleteProject
    intent: Delete a Neon project
    question: How do I delete a project and everything in it?
  - id: getConnectionUri
    intent: Get a connection URI for a project
    question: How do I get the connection URI for a project's database?
  phrasing_ops: 6
  slug: neon-projects-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: Manage Postgres roles within a branch. Roles control database access and permissions.
  name: Neon Roles API
  phrasing_intents:
  - id: listProjectBranchRoles
    intent: List roles on a branch
    question: Which PostgreSQL roles exist on a Neon branch?
  - id: createProjectBranchRole
    intent: Create a role on a branch
    question: How do I create a new PostgreSQL role on a branch?
  - id: getProjectBranchRole
    intent: Get a role's details
    question: What are the details of a specific PostgreSQL role on a branch?
  - id: deleteProjectBranchRole
    intent: Delete a role from a branch
    question: How do I remove a PostgreSQL role from a branch?
  - id: resetProjectBranchRolePassword
    intent: Reset a role's password
    question: How do I reset a PostgreSQL role's password on a branch?
  phrasing_ops: 5
  slug: neon-roles-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to inspect the AI Gateway endpoint for your Neon branches.
  name: Neon AI Gateway API
  slug: neon-ai-gateway-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage API keys for your Neon account. For related information, see [Manage API keys](https://neon.com/docs/manage/api-keys).
  name: Neon API Key API
  slug: neon-api-key-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage Neon Auth projects. Deprecated. See routes with the `Auth` tag instead.
  name: Neon Auth (legacy) API
  slug: neon-auth-legacy-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage branches in your Neon project. For related information, see [Manage branches](https://neon.com/docs/manage/branches).
  name: Neon Branch API
  slug: neon-branch-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage branchable object storage buckets and their objects.
  name: Neon Buckets API
  slug: neon-buckets-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to issue and manage scoped credentials on your Neon branches.
  name: Neon Credentials API
  slug: neon-credentials-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: The DataAPI API from Neon, for dataapi.
  name: Neon Data API
  slug: neon-dataapi-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage compute endpoints in your Neon project. For related information, see [Manage compute endpoints](https://neon.com/docs/manage/endpoints).
  name: Neon Endpoint API
  slug: neon-endpoint-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage functions on your Neon branches.
  name: Neon Functions API
  slug: neon-functions-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to query logs emitted by services running on your Neon branches.
  name: Neon Logs API
  slug: neon-logs-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to view operation details for your Neon project. For related information, see [Operations](https://neon.com/docs/manage/operations).
  name: Neon Operation API
  slug: neon-operation-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to manage your Neon organizations.
  name: Neon Organizations API
  slug: neon-organizations-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage Neon projects. For related information, see [Manage projects](https://neon.com/docs/manage/projects).
  name: Neon Project API
  slug: neon-project-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to enable and manage Realtime on your branches.
  name: Neon Realtime API
  slug: neon-realtime-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to inspect Neon regions.
  name: Neon Region API
  slug: neon-region-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to create and manage snapshots.
  name: Neon Snapshot API
  slug: neon-snapshot-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to inspect branchable object storage state for Neon branches.
  name: Neon Storage API
  slug: neon-storage-api
- baseURL: https://console.neon.tech/api/v2
  baseurl_source: declared
  description: These methods allow you to manage your Neon user account.
  name: Neon Users API
  slug: neon-users-api
artifact_total: 213
asyncapis:
- description: 'Neon Auth webhooks deliver HTTP POST requests when authentication events occur, including OTP delivery, magic link delivery, and user creation. Webhooks can be used to replace built-in email delivery '
  name: Neon Auth Webhook Events
  slug: neon-auth-webhooks-asyncapi
- description: ''
  name: Neon Webhooks
  slug: neon-webhooks
collections:
- collection_type: postman
  name: Neon Management API Keys API
  slug: postman-neon-api-keys-api
- collection_type: postman
  name: Neon Management API Keys Auth API
  slug: postman-neon-auth-api
- collection_type: postman
  name: Neon Management API Keys Branches API
  slug: postman-neon-branches-api
- collection_type: postman
  name: Neon Management API Keys Consumption API
  slug: postman-neon-consumption-api
- collection_type: postman
  name: Neon Management API Keys Data API API
  slug: postman-neon-data-api-api
- collection_type: postman
  name: Neon Management API Keys Databases API
  slug: postman-neon-databases-api
- collection_type: postman
  name: Neon Management API Keys Endpoints API
  slug: postman-neon-endpoints-api
- collection_type: postman
  name: Neon Management API Keys Operations API
  slug: postman-neon-operations-api
- collection_type: postman
  name: Neon Management API Keys Projects API
  slug: postman-neon-projects-api
- collection_type: postman
  name: Neon Management API Keys Roles API
  slug: postman-neon-roles-api
- collection_type: open
  name: Neon Management API Keys API
  slug: open-neon-api-keys-api
- collection_type: open
  name: Neon Management API Keys Auth API
  slug: open-neon-auth-api
- collection_type: open
  name: Neon Management API Keys Branches API
  slug: open-neon-branches-api
- collection_type: open
  name: Neon Management API Keys Consumption API
  slug: open-neon-consumption-api
- collection_type: open
  name: Neon Management API Keys Data API API
  slug: open-neon-data-api-api
- collection_type: open
  name: Neon Management API Keys Databases API
  slug: open-neon-databases-api
- collection_type: open
  name: Neon Management API Keys Endpoints API
  slug: open-neon-endpoints-api
- collection_type: open
  name: Neon Management API
  slug: open-neon-management-api
- collection_type: open
  name: Neon Management API Keys Operations API
  slug: open-neon-operations-api
- collection_type: open
  name: Neon Management API Keys Projects API
  slug: open-neon-projects-api
- collection_type: open
  name: Neon Management API Keys Roles API
  slug: open-neon-roles-api
common:
- group: auth
  href: https://artifacts.apis.io/neon/well-known/neon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neon-security.txt
- group: design
  href: https://artifacts.apis.io/neon/rules/neon-rules.yml
  title: ''
  type: Spectral
  url: rules/neon-rules.yml
- group: design
  href: https://artifacts.apis.io/neon/rules/neon-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/neon-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/neon/rules/neon-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/neon-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/neon/json-ld/neon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neon-context.jsonld
- group: design
  href: https://artifacts.apis.io/neon/vocabulary/neon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neon/asyncapi/neon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/neon-webhooks.yml
- group: design
  href: https://artifacts.apis.io/neon/asyncapi/neon-auth-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/neon-auth-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/neon/data-model/neon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neon-data-model.yml
- group: build
  href: https://artifacts.apis.io/neon/cli/neon-cli.yml
  title: ''
  type: CLI
  url: cli/neon-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neon.com/
- group: design
  href: https://artifacts.apis.io/neon/errors/neon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neon/conformance/neon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neon-conformance.yml
- group: other
  href: https://artifacts.apis.io/neon/overlays/neon-api-keys-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neon-api-keys-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/neon/llms/neon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neon-llms.txt
- group: agent
  href: https://artifacts.apis.io/neon/well-known/neon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neon-well-known.yml
- group: other
  href: https://artifacts.apis.io/neon/hosts/neon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neon-hosts.yml
- group: build
  href: https://artifacts.apis.io/neon/integrations/neon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/neon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/neon/vendors/neon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neon-vendors.yml
- group: build
  href: https://artifacts.apis.io/neon/packages/neon-packages.yml
  title: ''
  type: SDKs
  url: packages/neon-packages.yml
- group: build
  href: https://artifacts.apis.io/neon/packages/neon-packages.yml
  title: ''
  type: Packages
  url: packages/neon-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://neon.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://neon.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://neon.com/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://neon.com/docs/realtime/quickstart
- group: other
  href: https://artifacts.apis.io/neon/capabilities/neon-capability-edges.yml
  title: Neon Business Capability Map
  type: CapabilityMap
  url: capabilities/neon-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/neon/plans/neon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neon/rate-limits/neon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neon/finops/neon-finops.yml
  title: ''
  type: FinOps
  url: finops/neon-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/neon/overview
- group: agent
  href: https://artifacts.apis.io/neon/agentic-access/neon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neon/security/neon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neon/authentication/neon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neon-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/agent-skills
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neondatabase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neondatabase
- group: start
  title: ''
  type: Portal
  url: https://neon.com/docs
- group: company
  title: ''
  type: Blog
  url: https://neon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://neon.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.neon.tech
- group: start
  title: ''
  type: Signup
  url: https://console.neon.tech/signup
- group: operate
  title: ''
  type: Support
  url: https://neon.com/docs/introduction/support
- group: operate
  title: ''
  type: StatusPage
  url: https://neonstatus.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neon.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neon.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://neon.com
- group: agent
  title: ''
  type: LlmsText
  url: https://api-docs.neon.tech/llms.txt
- group: commercial
  href: https://artifacts.apis.io/neon/terms/neon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neon/eligibility/neon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neon-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/postgres-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/electric
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/neon-for-agent-platforms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/mcp-server-neon
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/examples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neondatabase/neon-pkgs
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://neon.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://neon.com/.well-known/skills/index.json
created: '2025-03-07'
description: Neon is a serverless Postgres platform that provides fully managed, scalable PostgreSQL databases optimized for modern cloud and edge application development. Their developer platform offers management APIs, data APIs, authentication services, and serverless drivers for building and automating database-driven workflows.
features:
- 'Free: 100 CU-hours/project, 0.5 GB storage, 60K MAU'
- 'Launch: $0.106/CU-hour, $0.35/GB-month, up to 16 CU autoscale'
- 'Scale: $0.222/CU-hour, up to 56 CU fixed, HIPAA/SOC 2'
- Postgres-compatible (latest versions supported)
- Branching for safe schema changes
- Bottomless storage (S3-backed)
- Compute autoscale to zero
- Read replicas
- pgvector for embeddings
- Neon Auth (Stack Auth integration)
- 'Management API: 700 req/hour/org'
- Connection pooling built-in (PgBouncer)
- Time travel (restore to any point in window)
- Private networking (VPC peering) on Scale
- IP allow rules on Scale
- Acquired by Databricks (Q4 2025)
finops:
- has_sources: true
  method: derived
  name: Neon Finops
  primary_unit: usage-based
  service_category: ''
  slug: neon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neon.png
json_schemas:
- name: ActiveRegionsResponse
  property_count: 1
  slug: neon-active-regions-response
- name: AddProjectJWKSRequest
  property_count: 6
  slug: neon-add-project-jwksrequest
- name: AdvisorIssue
  property_count: 10
  slug: neon-advisor-issue
- name: AnonymizedBranchStatusResponse
  property_count: 8
  slug: neon-anonymized-branch-status-response
- name: ApiKeyCreateRequest
  property_count: 1
  slug: neon-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 2
  slug: neon-api-key-create-response
- name: ApiKeyRevokeResponse
  property_count: 7
  slug: neon-api-key-revoke-response
- name: ApiKey
  property_count: 5
  slug: neon-api-key
- name: ApiKeysListResponseItem
  property_count: 6
  slug: neon-api-keys-list-response-item
- name: ApiKey
  property_count: 5
  slug: neon-apikey
- name: ApiKeyCreateRequest
  property_count: 1
  slug: neon-apikeycreaterequest
- name: ApiKeyCreateResponse
  property_count: 2
  slug: neon-apikeycreateresponse
- name: AuthConfig
  property_count: 4
  slug: neon-auth-config
- name: AuthConfigUpdate
  property_count: 1
  slug: neon-auth-config-update
- name: AuthDetailsResponse
  property_count: 3
  slug: neon-auth-details-response
- name: AuthConfig
  property_count: 4
  slug: neon-authconfig
- name: AuthConfigUpdate
  property_count: 1
  slug: neon-authconfigupdate
- name: BackupSchedule
  property_count: 1
  slug: neon-backup-schedule
- name: BranchAiGateway
  property_count: 2
  slug: neon-branch-ai-gateway
- name: BranchAnonymizedCreateRequest
  property_count: 4
  slug: neon-branch-anonymized-create-request
- name: BranchCreateRequest
  property_count: 2
  slug: neon-branch-create-request
- name: BranchRestoreRequest
  property_count: 4
  slug: neon-branch-restore-request
- name: Neon Branch
  property_count: 11
  slug: neon-branch
- name: BranchStorage
  property_count: 4
  slug: neon-branch-storage
- name: BranchUpdateRequest
  property_count: 1
  slug: neon-branch-update-request
- name: BranchCreateRequest
  property_count: 2
  slug: neon-branchcreaterequest
- name: BranchUpdateRequest
  property_count: 1
  slug: neon-branchupdaterequest
- name: BucketCreateRequest
  property_count: 2
  slug: neon-bucket-create-request
- name: BucketObjectsDeletePrefixResponse
  property_count: 1
  slug: neon-bucket-objects-delete-prefix-response
- name: BucketObjectsListResponse
  property_count: 5
  slug: neon-bucket-objects-list-response
- name: BucketsListResponse
  property_count: 1
  slug: neon-buckets-list-response
- name: ConnectionUri
  property_count: 2
  slug: neon-connection-uri
- name: ConnectionUri
  property_count: 2
  slug: neon-connectionuri
- name: ConsumptionHistoryPerAccount
  property_count: 1
  slug: neon-consumption-history-per-account
- name: ConsumptionHistoryPerProject
  property_count: 2
  slug: neon-consumption-history-per-project
- name: ConsumptionHistoryPerAccount
  property_count: 1
  slug: neon-consumptionhistoryperaccount
- name: ConsumptionHistoryPerProject
  property_count: 2
  slug: neon-consumptionhistoryperproject
- name: ConsumptionMetric
  property_count: 6
  slug: neon-consumptionmetric
- name: CreateCredentialRequest
  property_count: 4
  slug: neon-create-credential-request
- name: CreateCredentialResponse
  property_count: 9
  slug: neon-create-credential-response
- name: CredentialSecret
  property_count: 3
  slug: neon-credential-secret
- name: CurrentUserInfoResponse
  property_count: 14
  slug: neon-current-user-info-response
- name: CustomDomainRegisterRequest
  property_count: 3
  slug: neon-custom-domain-register-request
- name: CustomDomain
  property_count: 8
  slug: neon-custom-domain
- name: DataApiConfig
  property_count: 5
  slug: neon-data-api-config
- name: DataApiConfigUpdate
  property_count: 5
  slug: neon-data-api-config-update
- name: DataAPICreateRequest
  property_count: 7
  slug: neon-data-apicreate-request
- name: DataAPICreateResponse
  property_count: 1
  slug: neon-data-apicreate-response
- name: DataAPIReponse
  property_count: 9
  slug: neon-data-apireponse
- name: DataAPIUpdateRequest
  property_count: 1
  slug: neon-data-apiupdate-request
- name: DataApiConfig
  property_count: 5
  slug: neon-dataapiconfig
- name: DataApiConfigUpdate
  property_count: 5
  slug: neon-dataapiconfigupdate
- name: DatabaseCreateRequest
  property_count: 1
  slug: neon-database-create-request
- name: Database
  property_count: 6
  slug: neon-database
- name: DatabaseUpdateRequest
  property_count: 1
  slug: neon-database-update-request
- name: DatabaseCreateRequest
  property_count: 1
  slug: neon-databasecreaterequest
- name: DatabaseUpdateRequest
  property_count: 1
  slug: neon-databaseupdaterequest
- name: EmptyResponse
  property_count: 0
  slug: neon-empty-response
- name: EndpointCreateRequest
  property_count: 1
  slug: neon-endpoint-create-request
- name: EndpointOperations
  property_count: 2
  slug: neon-endpoint-operations
- name: EndpointResponse
  property_count: 1
  slug: neon-endpoint-response
- name: Neon Compute Endpoint
  property_count: 14
  slug: neon-endpoint
- name: EndpointUpdateRequest
  property_count: 1
  slug: neon-endpoint-update-request
- name: EndpointCreateRequest
  property_count: 1
  slug: neon-endpointcreaterequest
- name: EndpointsResponse
  property_count: 1
  slug: neon-endpoints-response
- name: EndpointUpdateRequest
  property_count: 1
  slug: neon-endpointupdaterequest
- name: FunctionDeployRequest
  property_count: 4
  slug: neon-function-deploy-request
- name: JWKS
  property_count: 9
  slug: neon-jwks
- name: ListCredentialsResponse
  property_count: 1
  slug: neon-list-credentials-response
- name: Member
  property_count: 5
  slug: neon-member
- name: NeonAuthAddOAuthProviderRequest
  property_count: 6
  slug: neon-neon-auth-add-oauth-provider-request
- name: NeonAuthCreateIntegrationRequest
  property_count: 5
  slug: neon-neon-auth-create-integration-request
- name: NeonAuthCreateIntegrationResponse
  property_count: 8
  slug: neon-neon-auth-create-integration-response
- name: NeonAuthCreateNewUserRequest
  property_count: 4
  slug: neon-neon-auth-create-new-user-request
- name: NeonAuthOauthProvider
  property_count: 7
  slug: neon-neon-auth-oauth-provider
- name: NeonAuthUpdateOAuthProviderRequest
  property_count: 5
  slug: neon-neon-auth-update-oauth-provider-request
- name: NeonFunctionUpdateRequest
  property_count: 1
  slug: neon-neon-function-update-request
- name: OAuthProviderCreateRequest
  property_count: 4
  slug: neon-oauth-provider-create-request
- name: OAuthProvider
  property_count: 6
  slug: neon-oauth-provider
- name: OAuthProviderUpdateRequest
  property_count: 3
  slug: neon-oauth-provider-update-request
- name: OAuthProvider
  property_count: 6
  slug: neon-oauthprovider
- name: OAuthProviderCreateRequest
  property_count: 4
  slug: neon-oauthprovidercreaterequest
- name: OAuthProviderUpdateRequest
  property_count: 3
  slug: neon-oauthproviderupdaterequest
- name: OperationResponse
  property_count: 1
  slug: neon-operation-response
- name: Neon Operation
  property_count: 10
  slug: neon-operation
- name: OperationsResponse
  property_count: 1
  slug: neon-operations-response
- name: OrganizationMembersResponse
  property_count: 1
  slug: neon-organization-members-response
- name: Organization
  property_count: 10
  slug: neon-organization
- name: OrganizationsResponse
  property_count: 1
  slug: neon-organizations-response
- name: Pagination
  property_count: 4
  slug: neon-pagination
- name: PresignRequest
  property_count: 3
  slug: neon-presign-request
- name: PresignResponse
  property_count: 4
  slug: neon-presign-response
- name: ProjectBranchLogFieldValuesResponse
  property_count: 2
  slug: neon-project-branch-log-field-values-response
- name: ProjectBranchLogFieldsResponse
  property_count: 1
  slug: neon-project-branch-log-fields-response
- name: ProjectBranchLogsQueryRequest
  property_count: 14
  slug: neon-project-branch-logs-query-request
- name: ProjectBranchLogsQueryResponse
  property_count: 3
  slug: neon-project-branch-logs-query-response
- name: ProjectCreateRequest
  property_count: 1
  slug: neon-project-create-request
- name: ProjectMemberRoleResponse
  property_count: 12
  slug: neon-project-member-role-response
- name: Neon Project
  property_count: 15
  slug: neon-project
- name: ProjectUpdateRequest
  property_count: 1
  slug: neon-project-update-request
- name: ProjectCreateRequest
  property_count: 1
  slug: neon-projectcreaterequest
- name: ProjectUpdateRequest
  property_count: 1
  slug: neon-projectupdaterequest
- name: RealtimeOptions
  property_count: 1
  slug: neon-realtime-options
- name: Realtime
  property_count: 5
  slug: neon-realtime
- name: RealtimeSecret
  property_count: 2
  slug: neon-realtime-secret
- name: RegionVPCEndpointServicesResponse
  property_count: 2
  slug: neon-region-vpcendpoint-services-response
- name: RoleCreateRequest
  property_count: 1
  slug: neon-role-create-request
- name: Role
  property_count: 6
  slug: neon-role
- name: RoleCreateRequest
  property_count: 1
  slug: neon-rolecreaterequest
- name: RotateCredentialResponse
  property_count: 10
  slug: neon-rotate-credential-response
- name: Snapshot
  property_count: 10
  slug: neon-snapshot
- name: SnapshotUpdateRequest
  property_count: 1
  slug: neon-snapshot-update-request
- name: SpendingLimitUpdateRequest
  property_count: 1
  slug: neon-spending-limit-update-request
- name: TransferProjectsToOrganizationRequest
  property_count: 2
  slug: neon-transfer-projects-to-organization-request
- name: TriggerCreateRequest
  property_count: 0
  slug: neon-trigger-create-request
- name: TriggerUpdateRequest
  property_count: 0
  slug: neon-trigger-update-request
- name: VPCEndpointDetails
  property_count: 5
  slug: neon-vpcendpoint-details
json_structures:
- name: Neon Structure
  property_count: 0
  slug: neon-structure
jsonld:
- class_count: 0
  name: Neon Context
  property_count: 7
  slug: neon-context
layout: provider
modified: '2026-09-16'
name: Neon
nav: Providers
network: true
overview: 'Neon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Auth, API Keys API, Auth API, and 28 more. Tagged areas include Database, Serverless, PostgreSQL, Infrastructure, and Authentication.


  The Neon catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Neon''s developer surface includes CLI, changelog, API reference, getting-started guide, authentication, developer portal, engineering blog, and 53 more developer resources.'
plans:
- name: Neon Plans Pricing
  plan_count: 5
  slug: neon-plans-pricing
- name: Neon Price Estimates
  plan_count: 0
  slug: neon-price-estimates
random_paper: 32
rate_limits:
- limit_count: 3
  name: Neon Rate Limits
  slug: neon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Neon — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: neon-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Neon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: neon-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Neon API Rules
  rule_count: 64
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 18
  slug: neon-rules
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.91
  coverage:
    artifact_dirs: 45
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 68.4
    developer_ergonomics: 79.5
    discoverability: 80.4
    operational_transparency: 57.1
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neon/neon-2026-06-20T190138.png
security:
- kind: authentication
  name: Neon Authentication
  slug: neon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Neon Domain Security
  slug: neon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Neon Vulnerability Disclosure
  slug: neon-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Neon Trust Center
  slug: neon-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 12
skills:
- name: claimable-postgres
  slug: claimable-postgres
- name: neon
  slug: neon-2
- name: neon-ai-gateway
  slug: neon-ai-gateway
- name: neon-functions
  slug: neon-functions
- name: neon-object-storage
  slug: neon-object-storage
- name: neon-postgres
  slug: neon-postgres-2
- name: neon-postgres-branches
  slug: neon-postgres-branches-2
- name: neon-postgres-branches
  slug: neon-postgres-branches
- name: neon-postgres-egress-optimizer
  slug: neon-postgres-egress-optimizer
- name: neon-postgres
  slug: neon-postgres
- name: neon
  slug: neon
- name: score-eval
  slug: score-eval
slug: neon
tags:
- Database
- Serverless
- PostgreSQL
- Infrastructure
- Authentication
- Edge
website: https://neon.com
---
