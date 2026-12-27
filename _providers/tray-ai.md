---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: true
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: Tray.ai Agentic Access
  operation_count: 105
  slug: tray-ai-agentic-access
  summary_line: 105 operations · 63 acting
api_count: 4
apis:
- baseURL: https://tray.io
  baseurl_source: contract
  description: Generate and manage user tokens for authenticating API calls. The authorize mutation generates a user token from a master token.
  name: Tray.ai Authentication API
  phrasing_intents:
  - id: graphqlPlayground
    intent: Open the embedded GraphQL playground
    question: Is there an interactive playground for exploring the Tray Embedded GraphQL API?
  - id: authorize
    intent: Create a user access token from a master token
    question: How do I get a user-scoped token for one of my embedded end users?
  phrasing_ops: 2
  slug: tray-ai-authentication-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Create, retrieve, and delete third-party service authentications that power Tray connectors (e.g., Salesforce, Slack).
  name: Tray.ai Authentications API
  phrasing_intents:
  - id: createUserAuthentication
    intent: Create a third-party auth for an embedded user
    question: How do I store an end user's third-party credentials so a solution instance can use them?
  - id: getAuthentications
    intent: Query authentications through GraphQL
    question: With a master token, does the getAuthentications GraphQL query return every user's authentications?
  - id: deleteAuthentication
    intent: Delete an authentication with a GraphQL mutation
    question: Which token does the GraphQL delete-authentication mutation require?
  - id: get-authentications
    intent: Get user authentications from the embedded root endpoint
    question: What does the embedded API root return when I post a get-authentications query with a user or master token?
  - id: create-authentication
    intent: Create user auth via the embedded root endpoint
    question: Can I create a user auth by posting to the embedded root endpoint with either a user or master token?
  - id: delete-authentication
    intent: Delete user auth via the embedded root endpoint
    question: Is there an embedded root call that deletes a user auth with a user or master token?
  - id: listAuthentications
    intent: List authentications on the unversioned endpoint
    question: Which authentications belong to my user or organization on the plain /authentications endpoint?
  - id: createAuthentication
    intent: Create an authentication for Call Connector
    question: How do I create an authentication I can then use with the Call Connector endpoint?
  phrasing_ops: 16
  slug: tray-ai-authentications-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Call any Tray connector operation to pull data from a particular service and display it in your application.
  name: Tray.ai Call Connector API
  phrasing_intents:
  - id: callConnector
    intent: Call a connector operation via GraphQL
    question: How do I pull data from a third-party service through a connector using the GraphQL callConnector mutation?
  - id: call-connector
    intent: Call a connector through the embedded root endpoint
    question: Can I call a Tray connector by posting to the embedded root endpoint?
  phrasing_ops: 2
  slug: tray-ai-call-connector-api
- baseURL: https://api.tray.io/core/v1
  baseurl_source: declared
  description: List available connectors and their operations, and call connector operations to interact with third-party services programmatically.
  name: Tray.ai Connectors API
  phrasing_intents:
  - id: listConnectors
    intent: List connectors in the library (unversioned)
    question: Which third-party connectors are available in the Tray.ai connector library?
  - id: getConnectorVersion
    intent: Get a connector version's operations and schemas
    question: What operations and input schemas does a particular connector version expose?
  - id: callConnector
    intent: Execute a connector operation (unversioned)
    question: Is calling a connector operation billable?
  - id: get-connectors
    intent: List connectors with core v1
    question: What connectors does the core v1 API list?
  - id: get-connector-operations
    intent: List a connector version's operations
    question: Which operations can I call on a given connector version?
  - id: call-connector
    intent: Call a connector operation with core v1
    question: Can the core v1 call-connector endpoint also return the operation's output schema?
  phrasing_ops: 6
  slug: tray-ai-connectors-api
- baseURL: https://api.tray.io/core/v1
  baseurl_source: declared
  description: Deploy CDK (Connector Development Kit) connectors to the Tray platform.
  name: Tray.ai Deployments API
  phrasing_intents:
  - id: deployConnector
    intent: Deploy a CDK connector bundle
    question: How do I deploy a connector I built with the Connector Development Kit?
  - id: create-deployment
    intent: Deploy a connector from source
    question: Can Tray build and deploy my custom connector straight from source?
  - id: get-deployment-status
    intent: Check a connector deployment's status
    question: Has my connector deployment finished yet?
  phrasing_ops: 3
  slug: tray-ai-deployments-api
- baseURL: https://tray.io/graphql
  baseurl_source: contract
  description: Manage projects and solutions for environment promotion, including creating, exporting, and importing project versions.
  name: Tray.ai Projects API
  phrasing_intents:
  - id: import-project
    intent: Import a project via the embedded root endpoint
    question: Can I import a project by posting to the embedded root endpoint with a master token?
  - id: export-project
    intent: Export a project via the embedded root endpoint
    question: Is there an embedded root call that exports a whole project with a master token?
  - id: export-project-config
    intent: Export a project's config via the embedded root
    question: Can I export only a project's configuration, not the whole project?
  - id: exportProject
    intent: Export a project for environment promotion
    question: How do I move a project from my staging workspace to production?
  - id: importProject
    intent: Import exported project data into a workspace
    question: Can I import exported project data into a different target workspace?
  - id: PublicApiProjectController.createProjectVersion
    intent: Save a project version
    question: How do I snapshot a project's current state so I can release or roll back to it later?
  - id: listProjectVersions
    intent: List a project's saved versions
    question: Which saved versions exist for my project?
  - id: exportAProjectVersion
    intent: Export a specific project version as JSON
    question: Can I download the JSON for one particular saved version of a project?
  phrasing_ops: 11
  slug: tray-ai-projects-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Create, update, enable, disable, and delete solution instances for end users. Requires a user token for most operations.
  name: Tray.ai Solution Instances API
  phrasing_intents:
  - id: createSolutionInstance
    intent: Create a solution instance for an end user
    question: How do I activate a published integration for one of my end users with the GraphQL createSolutionInstance mutation?
  - id: getSolutionInstances
    intent: Query solution instances via GraphQL
    question: Does a master token return every end user's solution instances in the GraphQL query?
  - id: updateSolutionInstance
    intent: Update or enable a solution instance via GraphQL
    question: How do I enable or disable an end user's solution instance with the GraphQL mutation?
  - id: deleteSolutionInstance
    intent: Delete a solution instance via GraphQL
    question: Is deleting a solution instance through the GraphQL mutation reversible?
  - id: get-solution-instances
    intent: Get solution instances from the embedded root
    question: Can I list solution instances by posting to the embedded root endpoint with a user or master token?
  - id: create-solution-instance
    intent: Create a solution instance via the embedded root
    question: Is there an embedded root call that creates a solution instance with a user token?
  - id: update-solution-instance
    intent: Update a solution instance via the embedded root
    question: Can I change a solution instance by posting to the embedded root with a user token?
  - id: upgrade-solution-instance
    intent: Upgrade a solution instance to the latest version
    question: How do I move an end user's instance onto the newest published solution version?
  phrasing_ops: 9
  slug: tray-ai-solution-instances-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Retrieve solutions (integrations) that have been built and published on the Tray platform.
  name: Tray.ai Solutions API
  phrasing_intents:
  - id: getSolutions
    intent: Query published solutions via GraphQL
    question: Which published integrations are available in my embedded application, queried over GraphQL?
  - id: get-solutions
    intent: Get solutions via the embedded root endpoint
    question: Can I list solutions by posting to the embedded root endpoint with a master token?
  - id: PublicApiSolutionController.previewSolutionRelease
    intent: Preview the impact of publishing a solution
    question: Will publishing my draft solution introduce breaking changes for existing instances?
  - id: PublicApiSolutionController.createSolutionRelease
    intent: Publish a draft solution
    question: How do I publish my draft solution so instances get the new version?
  phrasing_ops: 4
  slug: tray-ai-solutions-api
- baseURL: https://api.tray.io/core/v1
  baseurl_source: declared
  description: List available triggers and manage trigger subscriptions to receive real-time data from third-party services.
  name: Tray.ai Triggers API
  phrasing_intents:
  - id: listTriggers
    intent: List triggers in the library (unversioned)
    question: Which real-time triggers can I subscribe to in the Tray.ai trigger library?
  - id: createSubscription
    intent: Subscribe to a trigger (unversioned)
    question: How do I start receiving real-time events from a connector trigger?
  - id: deleteSubscription
    intent: Delete a trigger subscription (unversioned)
    question: Can I stop a trigger subscription on the unversioned subscriptions endpoint?
  - id: get-triggers
    intent: List triggers with core v1
    question: What triggers does the core v1 API offer?
  - id: get-trigger-operations
    intent: List a trigger version's operations
    question: Which operations does a given trigger version support?
  - id: create-subscription
    intent: Create a trigger subscription to an endpoint
    question: Can core v1 deliver trigger events to my own endpoint URL?
  - id: get-subscriptions
    intent: List trigger subscriptions
    question: Which trigger subscriptions do I currently have?
  - id: get-subscription-by-id
    intent: Get a trigger subscription by id
    question: What are the details of a specific trigger subscription?
  phrasing_ops: 9
  slug: tray-ai-triggers-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Manage external users of your embedded application. Requires a master token for most operations.
  name: Tray.ai Users API
  phrasing_intents:
  - id: createExternalUser
    intent: Create an external user for embedded
    question: How do I add one of my customers as an external user with the GraphQL createExternalUser mutation?
  - id: getUsers
    intent: Query external users via GraphQL
    question: Which external users exist in my embedded application, queried over GraphQL?
  - id: updateExternalUser
    intent: Update an external user's properties
    question: Can I flag an existing external user as a test user after creating them?
  - id: removeUser
    intent: Remove an external user and their data
    question: Does removing an external user with the GraphQL removeUser mutation also delete their solution instances and authentications?
  - id: get-users
    intent: Get users via the embedded root endpoint
    question: Can I list embedded users by posting to the embedded root endpoint with a master token?
  - id: create-user
    intent: Create an end user via the embedded root
    question: Is there an embedded root call that creates a new end user with a master token?
  - id: create-user-token
    intent: Create a user token via the embedded root
    question: Can I mint a user token by posting to the embedded root with a master token?
  - id: create-config-wizard-auth-code
    intent: Create an auth code for the config wizard
    question: How do I get an authorization code to open the Auth or Config dialog for an end user?
  phrasing_ops: 19
  slug: tray-ai-users-api
- baseURL: https://tray.io
  baseurl_source: contract
  description: Import and export Tray workflows between embedded accounts, useful for promoting workflows from staging to production.
  name: Tray.ai Workflows API
  phrasing_intents:
  - id: exportWorkflows
    intent: Export workflows via GraphQL
    question: How do I export workflows from my embedded account to promote them from staging to production?
  - id: importWorkflows
    intent: Import workflows via GraphQL
    question: Can I load exported workflows into my production embedded account over GraphQL?
  - id: import-workflows
    intent: Import workflows via the embedded root endpoint
    question: Is there an embedded root call that imports workflows with a master token?
  - id: export-workflows
    intent: Export workflows via the embedded root endpoint
    question: Can I export workflows by posting to the embedded root with a master token?
  phrasing_ops: 4
  slug: tray-ai-workflows-api
- baseURL: https://api.tray.io/core/v1
  baseurl_source: declared
  description: Manage workspaces and workspace users. Workspaces divide your organization into sub-categories such as departments or dev/prod environments.
  name: Tray.ai Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces (unversioned)
    question: Which workspaces, like departments or dev and prod environments, does my organization have?
  - id: getWorkspace
    intent: Get a workspace by id (unversioned)
    question: What details does the unversioned workspace endpoint return for one id?
  - id: listWorkspaceUsers
    intent: List a workspace's users (unversioned)
    question: Who belongs to a given workspace, per the unversioned endpoint?
  - id: get-workspaces
    intent: List workspaces my token can access
    question: Does an org-scoped token list every workspace while a workspace token lists only one?
  - id: get-workspace-by-id
    intent: Get a workspace with core v1
    question: What does core v1 return for a workspace id?
  - id: list-users-in-workspace
    intent: List a workspace's users with core v1
    question: Can I page through a workspace's members with a cursor in core v1?
  - id: add-user-to-workspace
    intent: Add a user to a workspace
    question: How do I give an existing organization user access to a workspace?
  - id: get-workspace-user-by-id
    intent: Get one user's workspace membership
    question: What role does a specific user have in a workspace?
  phrasing_ops: 11
  slug: tray-ai-workspaces-api
- baseURL: https://api.tray.io
  baseurl_source: contract
  description: '{''$ref'': ''descriptions/trayapi/tags/agent-groups.md''}'
  name: Tray.ai Agent Groups API
  phrasing_intents:
  - id: getCoreV1WorkspacesWorkspace-idOn-prem-agent-groups
    intent: List on-prem agent groups in a workspace
    question: Which on-prem agent groups exist in my Tray.ai workspace?
  - id: postCoreV1WorkspacesWorkspace-idOn-prem-agent-groups
    intent: Create an on-prem agent group
    question: How do I set up a new group for on-prem agents in a workspace?
  - id: deleteCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-id
    intent: Delete an on-prem agent group
    question: Can I remove an on-prem agent group I no longer use?
  phrasing_ops: 3
  slug: tray-ai-agent-groups-api
- baseURL: https://api.tray.io
  baseurl_source: contract
  description: '{''$ref'': ''descriptions/trayapi/tags/agent-instances.md''}'
  name: Tray.ai Agent Instances API
  phrasing_intents:
  - id: getCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-idAgents
    intent: List agents in an on-prem agent group
    question: Which agent instances are running under one of my on-prem agent groups?
  - id: postCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-idAgents
    intent: Add an agent instance to an agent group
    question: How do I register a new on-prem agent under an existing agent group?
  - id: getCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-idAgentsAgent-id
    intent: Get details of one on-prem agent
    question: What are the details of a specific on-prem agent instance?
  - id: patchCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-idAgentsAgent-id
    intent: Enable or disable an on-prem agent
    question: Can I temporarily switch off an on-prem agent without deleting it?
  - id: deleteCoreV1WorkspacesWorkspace-idOn-prem-agent-groupsAgent-group-idAgentsAgent-id
    intent: Delete an on-prem agent instance
    question: Can I delete a single agent without removing its whole agent group?
  phrasing_ops: 5
  slug: tray-ai-agent-instances-api
- baseURL: https://api.tray.io
  baseurl_source: contract
  description: '{''$ref'': ''descriptions/trayapi/tags/permissions.md''}'
  name: Tray.ai Permissions API
  phrasing_intents:
  - id: share-with-emails
    intent: Share a custom connector with people by email
    question: How do I let other users access a custom connector I deployed?
  phrasing_ops: 1
  slug: tray-ai-permissions-api
artifact_total: 124
asyncapis:
- description: ''
  name: Tray Ai Webhooks
  slug: tray-ai-webhooks
collections:
- collection_type: postman
  name: Tray.ai Embedded Authentication API
  slug: postman-tray-ai-authentication-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Authentications API
  slug: postman-tray-ai-authentications-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Call Connector API
  slug: postman-tray-ai-call-connector-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Connectors API
  slug: postman-tray-ai-connectors-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Deployments API
  slug: postman-tray-ai-deployments-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Projects API
  slug: postman-tray-ai-projects-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Solution Instances API
  slug: postman-tray-ai-solution-instances-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Solutions API
  slug: postman-tray-ai-solutions-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Triggers API
  slug: postman-tray-ai-triggers-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Users API
  slug: postman-tray-ai-users-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Workflows API
  slug: postman-tray-ai-workflows-api
- collection_type: postman
  name: Tray.ai Embedded Authentication Workspaces API
  slug: postman-tray-ai-workspaces-api
- collection_type: open
  name: Tray.ai Embedded Authentication API
  slug: open-tray-ai-authentication-api
- collection_type: open
  name: Tray.ai Embedded Authentication Authentications API
  slug: open-tray-ai-authentications-api
- collection_type: open
  name: Tray.ai Embedded Authentication Call Connector API
  slug: open-tray-ai-call-connector-api
- collection_type: open
  name: Tray.ai Embedded Authentication Connectors API
  slug: open-tray-ai-connectors-api
- collection_type: open
  name: Tray.ai Embedded Authentication Deployments API
  slug: open-tray-ai-deployments-api
- collection_type: open
  name: Tray.ai Embedded API
  slug: open-tray-ai-embedded-api
- collection_type: open
  name: Tray.ai Platform API
  slug: open-tray-ai-platform-api
- collection_type: open
  name: Tray.ai Embedded Authentication Projects API
  slug: open-tray-ai-projects-api
- collection_type: open
  name: Tray.ai Embedded Authentication Solution Instances API
  slug: open-tray-ai-solution-instances-api
- collection_type: open
  name: Tray.ai Embedded Authentication Solutions API
  slug: open-tray-ai-solutions-api
- collection_type: open
  name: Tray.ai Embedded Authentication Triggers API
  slug: open-tray-ai-triggers-api
- collection_type: open
  name: Tray.ai Embedded Authentication Users API
  slug: open-tray-ai-users-api
- collection_type: open
  name: Tray.ai Embedded Authentication Workflows API
  slug: open-tray-ai-workflows-api
- collection_type: open
  name: Tray.ai Embedded Authentication Workspaces API
  slug: open-tray-ai-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/tray-ai/plans/tray-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tray-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/rules/tray-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tray-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/rules/tray-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tray-ai-jsonschema-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/hosts/tray-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tray-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/vendors/tray-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tray-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tray.ai/company/news/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/trayai/overview
- group: agent
  href: https://artifacts.apis.io/tray-ai/agentic-access/tray-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tray-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/security/tray-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tray-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/security/tray-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tray-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/authentication/tray-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tray-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trayio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tray-ai
- group: design
  href: https://artifacts.apis.io/tray-ai/vocabulary/tray-ai-vocabulary.yml
  title: Tray.ai Vocabulary
  type: Vocabulary
  url: vocabulary/tray-ai-vocabulary.yml
- group: commercial
  title: Tray.ai Plans & Pricing
  type: Plans
  url: https://tray.ai/packages
- group: commercial
  href: https://artifacts.apis.io/tray-ai/plans/tray-ai-plans-pricing.yml
  title: Tray.ai Plans (machine-readable)
  type: PlansSpec
  url: plans/tray-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tray-ai/rate-limits/tray-ai-rate-limits.yml
  title: Tray.ai Rate Limits
  type: RateLimits
  url: rate-limits/tray-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tray-ai/finops/tray-ai-finops.yml
  title: Tray.ai FinOps Profile
  type: FinOps
  url: finops/tray-ai-finops.yml
- group: build
  title: Connector Hub
  type: Integrations
  url: https://tray.ai/connectors?sort=alphabetical
- group: start
  title: Tray.ai Login
  type: Login
  url: https://app.tray.io/login
- group: company
  title: Blogs - All
  type: Blog
  url: https://tray.ai/blog
- group: other
  title: Customers
  type: CaseStudies
  url: https://tray.ai/customers
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://tray.ai/privacy
- group: commercial
  title: Master Subscription Agreement
  type: TermsOfService
  url: https://tray.ai/terms
- group: operate
  title: Tray.ai Status
  type: StatusPage
  url: https://status.tray.ai/
- group: other
  title: Tray.ai Status Atom Feed
  type: AtomFeed
  url: https://status.tray.ai/history.atom
- group: other
  title: Tray.ai Status RSS Feed
  type: RSSFeed
  url: https://status.tray.ai/history.rss
- group: company
  title: Tray.ai Homepage
  type: Website
  url: https://tray.ai/
- group: start
  title: Developer Portal
  type: Portal
  url: https://tray.ai/documentation/developer/
- group: other
  title: Merlin Agent Builder
  type: Product
  url: https://tray.ai/documentation/platform/artificial-intelligence/agent-builder/overview
- group: other
  title: Agent Hub
  type: Product
  url: https://tray.ai/documentation/agent-hub/
- group: other
  title: Agent Gateway for MCP
  type: Product
  url: https://tray.ai/
- group: other
  title: Universal Automation Cloud / Intelligent iPaaS
  type: Product
  url: https://tray.ai/
- group: other
  title: Tray.ai Embedded
  type: Product
  url: https://tray.ai/products/embedded
- group: build
  title: Falafel SDK
  type: SDKs
  url: https://github.com/trayio/falafel
- group: build
  title: Threadneedle
  type: SDKs
  url: https://github.com/trayio/threadneedle
- group: build
  title: CDK Examples
  type: Examples
  url: https://github.com/trayio/CDK-examples-public
- group: build
  title: Embedded Edition Sample App
  type: Examples
  url: https://github.com/trayio/embedded-edition-sample-app
- group: build
  title: Connector Tester
  type: Tools
  url: https://github.com/trayio/connector-tester-public
- group: build
  title: Script Connector Tester
  type: Tools
  url: https://github.com/trayio/script-connector-tester
- group: build
  title: Embedded CustomJS
  type: Tools
  url: https://github.com/trayio/embedded-customjs-public
- group: build
  title: Tray.ai Postman Workspace
  type: PostmanCollection
  url: https://www.postman.com/tray-docs/tray-io-s-public-workspace
- group: commercial
  title: Plan Tiers
  type: PlanTiers
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://tray.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/tray-ai/llms/tray-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tray-ai-llms.txt
- group: docs
  title: Tray Platform API (provider-published spec)
  type: OpenAPI
  url: https://tray.ai/documentation/files/openapi/trayapi.yaml
- group: docs
  title: Tray Embedded API (provider-published spec)
  type: OpenAPI
  url: https://tray.ai/documentation/files/openapi/embeddedapi.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://tray.ai/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://tray.ai/documentation/developer/
- group: start
  title: ''
  type: GettingStarted
  url: https://tray.ai/documentation/developer/getting-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://tray.ai/documentation/help/
- group: operate
  title: ''
  type: Community
  url: https://tray.ai/community/
- group: commercial
  title: ''
  type: Pricing
  url: https://tray.ai/pricing
- group: build
  href: https://artifacts.apis.io/tray-ai/packages/tray-ai-packages.yml
  title: ''
  type: Packages
  url: packages/tray-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tray-ai/packages/tray-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/tray-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tray-ai/cli/tray-ai-cli.yml
  title: ''
  type: CLI
  url: cli/tray-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/components/tray-ai-components.yml
  title: ''
  type: Components
  url: components/tray-ai-components.yml
- group: agent
  href: https://artifacts.apis.io/tray-ai/mcp/tray-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tray-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/tray-ai/mcp/tray-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tray-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tray-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tray-ai/well-known/tray-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tray-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/scopes/tray-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tray-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/conventions/tray-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tray-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/errors/tray-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tray-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/data-model/tray-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tray-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/asyncapi/tray-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tray-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tray-ai/lifecycle/tray-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tray-ai-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tray.ai/documentation/releases/deprecations/connector-builder-deprecation
- group: operate
  href: https://artifacts.apis.io/tray-ai/changelog/tray-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tray-ai-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://tray.ai/documentation/releases
- group: design
  href: https://artifacts.apis.io/tray-ai/conformance/tray-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tray-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/security/tray-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/tray-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/security/tray-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tray-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tray-ai/security/tray-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tray-ai-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/capabilities/tray-ai-capability-edges.yml
  title: Tray.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/tray-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tray-ai/terms/tray-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tray-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/privacy/tray-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tray-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/tray-ai/deprecation/tray-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tray-ai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/compliance/tray-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tray-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/tray-ai/eligibility/tray-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tray-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tray-ai/ai-preferences/tray-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tray-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tray-ai/data-license/tray-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tray-ai-data-license.yml
created: '2025-06-05'
description: Tray.ai (formerly Tray.io) is an AI-ready enterprise orchestration platform for data and AI, combining a Merlin Agent Builder for no-code AI agent creation, an Agent Gateway for governed MCP server management, and an intelligent iPaaS with 700+ pre-built connectors. It exposes a REST Platform API (Connectivity API) and a GraphQL Embedded API for building, embedding, and operating AI agents and integration automations at enterprise scale.
examples:
- key_count: 2
  name: Tray.ai Call Connector Example
  slug: tray-ai-call-connector-example
- key_count: 2
  name: Tray.ai Create Authentication Example
  slug: tray-ai-create-authentication-example
- key_count: 2
  name: Tray.ai Create Solution Instance Example
  slug: tray-ai-create-solution-instance-example
- key_count: 2
  name: Tray.ai List Connectors Example
  slug: tray-ai-list-connectors-example
features:
- name: 700+ Connectors
- name: Merlin Agent Builder
- name: Agent Gateway for MCP
- name: Agent Hub
- name: Universal Automation Cloud
- name: Connectivity API
- name: Embedded Bundle
- name: Connector Development Kit (CDK)
- name: Connector Builder
- name: Composable Templates
- name: Auth API
- name: Auth Collector
- name: Management API
- name: Trigger API
- name: Workflows
- name: Workspaces
- name: Insights
- name: Intelligent Document Processing
- name: Log Streaming
- name: Log Retention
- name: Account Audit Log Streaming
- name: Advanced On-Prem
- name: Static IP for On-Prem
- name: HIPAA
- name: Multi-Factor Authentication
- name: Role-Based Access Control
- name: SSO
- name: Regional Hosting (US, EU, APAC)
- name: Tray Academy
- name: Tray Community
- name: In-App Support
- name: Dedicated Slack Channel
finops:
- has_sources: true
  method: derived
  name: Tray.ai Finops
  primary_unit: subscription
  service_category: ''
  slug: tray-ai-finops
  template: false
graphqls:
- description: The Tray.ai Embedded API is a GraphQL-based API that allows partners and customers to present in-app embedded integration experiences. It provides programmatic access to manage users, solutions, solut
  name: Tray.ai GraphQL API
  slug: tray-ai-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tray-ai.png
json_schemas:
- name: Tray.ai Authentication
  property_count: 7
  slug: authentication
- name: Tray.ai Connector
  property_count: 5
  slug: connector
- name: Tray.ai Solution Instance
  property_count: 10
  slug: solution-instance
- name: Tray.ai Solution
  property_count: 6
  slug: solution
- name: Tray.ai Trigger Subscription
  property_count: 8
  slug: subscription
- name: BasePage_PublicOnPremAgentGroupHttpResponse
  property_count: 2
  slug: tray-ai-base-page-public-on-prem-agent-group-http-response
- name: BasePage_PublicOnPremAgentInstanceHttpResponse
  property_count: 2
  slug: tray-ai-base-page-public-on-prem-agent-instance-http-response
- name: NewPublicCreateOnPremAgentGroupHttpRequest
  property_count: 1
  slug: tray-ai-new-public-create-on-prem-agent-group-http-request
- name: PublicCreateOnPremAgentInstanceHttpRequest
  property_count: 1
  slug: tray-ai-public-create-on-prem-agent-instance-http-request
- name: PublicCreateOnPremAgentInstanceHttpResponse
  property_count: 4
  slug: tray-ai-public-create-on-prem-agent-instance-http-response
- name: PublicOnPremAgentGroupHttpResponse
  property_count: 3
  slug: tray-ai-public-on-prem-agent-group-http-response
- name: PublicOnPremAgentInstanceHttpResponse
  property_count: 6
  slug: tray-ai-public-on-prem-agent-instance-http-response
- name: PublicUpdateOnPremAgentInstanceHttpRequest
  property_count: 1
  slug: tray-ai-public-update-on-prem-agent-instance-http-request
- name: ShareWithEmailsRequest
  property_count: 1
  slug: tray-ai-share-with-emails-request
- name: ShareWithEmailsResponse
  property_count: 1
  slug: tray-ai-share-with-emails-response
- name: Tray.ai User
  property_count: 7
  slug: user
- name: Tray.ai Workspace
  property_count: 4
  slug: workspace
json_structures:
- name: Tray.ai Connector Structure
  property_count: 0
  slug: tray-ai-connector-structure
- name: Tray.ai Solution Instance Structure
  property_count: 0
  slug: tray-ai-solution-instance-structure
jsonld:
- class_count: 51
  name: Tray Ai Context
  property_count: 0
  slug: tray-ai-context
layout: provider
mcp_servers:
- description: Tray.ai runs a first-party, hosted remote MCP server. Two surfaces exist and they are different products. (1) Tray Headless MCP — a Tray-hosted server at https://api.tray.io/mcp (with EU and APAC regi
  name: Tray MCP Server (Tray Headless MCP / Agent Gateway)
  slug: tray-mcp-server-tray-headless-mcp-agent-gateway
modified: '2026-09-02'
name: Tray.ai
nav: Providers
network: true
overview: 'Tray.ai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Authentication API, Authentications API, Call Connector API, and 12 more. Tagged areas include Automation, Integration, iPaaS, AI Agents, and MCP.


  The Tray.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Tray.ai''s developer surface includes authentication, engineering blog, developer portal, code examples, tooling, documentation, API reference, and 74 more developer resources.'
plans:
- name: Tray.ai Plans Pricing
  plan_count: 5
  slug: tray-ai-plans-pricing
- name: Tray.ai Price Estimates
  plan_count: 0
  slug: tray-ai-price-estimates
random_paper: 15
rate_limits:
- limit_count: 7
  name: Tray.ai Rate Limits
  slug: tray-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tray.ai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tray-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Tray.ai API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: tray-ai-rules
scopes:
- name: Tray.ai Scopes
  scope_count: 3
  slug: tray-ai-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 86.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 82.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 86.89
  coverage:
    artifact_dirs: 53
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 45.5
    contract_quality: 76.5
    developer_ergonomics: 92.3
    discoverability: 81.7
    operational_transparency: 90.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 86.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 20.0
      total: 15
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tray-ai/tray-ai-2026-06-20T195639.png
security:
- kind: authentication
  name: Tray.ai Authentication
  slug: tray-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tray.ai Domain Security
  slug: tray-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tray.ai Vulnerability Disclosure
  slug: tray-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Tray.ai Trust Center
  slug: tray-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 5
skills:
- name: tray-ai-call-connector-for-an-end-user
  slug: tray-ai-call-connector-for-an-end-user
  url: https://artifacts.apis.io/tray-ai/skills/tray-ai-call-connector-for-an-end-user.md
- name: tray-ai-connect-an-agent-over-mcp
  slug: tray-ai-connect-an-agent-over-mcp
  url: https://artifacts.apis.io/tray-ai/skills/tray-ai-connect-an-agent-over-mcp.md
- name: tray-ai-embedded-end-user-onboarding
  slug: tray-ai-embedded-end-user-onboarding
  url: https://artifacts.apis.io/tray-ai/skills/tray-ai-embedded-end-user-onboarding.md
- name: tray-ai-promote-a-project-between-environments
  slug: tray-ai-promote-a-project-between-environments
  url: https://artifacts.apis.io/tray-ai/skills/tray-ai-promote-a-project-between-environments.md
- name: tray-ai-subscribe-to-trigger-events
  slug: tray-ai-subscribe-to-trigger-events
  url: https://artifacts.apis.io/tray-ai/skills/tray-ai-subscribe-to-trigger-events.md
slug: tray-ai
tags:
- Automation
- Integration
- iPaaS
- AI Agents
- MCP
- Orchestration
- Workflow Automation
- Connectors
- Agent Gateway
- Embedded Integration
- Enterprise Automation
use_cases:
- name: AI Agent Orchestration
- name: MCP Governance
- name: E-commerce
- name: Embedded integrations
- name: IT Onboarding
- name: Lead lifecycle
- name: Order-to-cash
website: https://tray.ai/
---
