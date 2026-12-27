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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 3
  name: Appmixer Agentic Access
  operation_count: 134
  slug: appmixer-agentic-access
  summary_line: 134 operations · 72 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Connected third-party account management
  name: Appmixer Accounts API
  phrasing_intents:
  - id: getAccountsByComponentType
    intent: List accounts for a component type
    question: Which accounts have I authenticated for a given component type?
  - id: getAccounts
    intent: List all authenticated accounts
    question: What accounts have I connected across all services?
  - id: createAccount
    intent: Create an account for a service
    question: How do I create an account for a service without a user login?
  - id: updateAccount
    intent: Rename an account
    question: Can I change the display name of an account?
  - id: deleteAccount
    intent: Remove an account
    question: How do I revoke an account and stop all flows using it?
  - id: testAccount
    intent: Test an account's credentials
    question: Are the tokens on my account still valid?
  - id: getAccountFlows
    intent: List flows using an account
    question: Which flows use a particular account?
  - id: shareAccount
    intent: Share an account with a template
    question: How do I let template users use my account for a component?
  phrasing_ops: 14
  slug: appmixer-accounts-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Applications and connectors management
  name: Appmixer Apps API
  phrasing_intents:
  - id: getApps
    intent: List the apps available to me
    question: Which modules and services are available to my user account?
  - id: getBundles
    intent: List installed connector bundle versions
    question: Which connector versions are deployed in my tenant?
  - id: getAppComponents
    intent: Get the components of one app
    question: What components make up a particular module or service?
  - id: getComponents
    intent: List all available components
    question: What components can I use, including custom ones?
  - id: publishComponent
    intent: Publish a component, module or service
    question: How do I upload a new component or module as a zip?
  - id: downloadComponent
    intent: Download a component's source files
    question: How do I download the source files of a component as a zip?
  - id: deleteComponent
    intent: Delete a component, module or service
    question: How do I delete a component or module I no longer need?
  - id: getComponentUploadStatus
    intent: Check a component upload's progress
    question: Is my component upload still in progress?
  phrasing_ops: 9
  slug: appmixer-apps-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: User authentication and token management
  name: Appmixer Authentication API
  phrasing_intents:
  - id: signInUser
    intent: Sign a user in and get an access token
    question: How do I get an access token for a user by email and password?
  - id: createUser
    intent: Create a user account
    question: How do I create a new user account?
  - id: getCurrentUser
    intent: Get the user my access token belongs to
    question: Which user does my current access token belong to?
  phrasing_ops: 3
  slug: appmixer-authentication-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: File management
  name: Appmixer Files API
  phrasing_intents:
  - id: getFiles
    intent: List my files
    question: Which files have I uploaded to Appmixer?
  - id: uploadFile
    intent: Upload a file
    question: How do I upload a file to Appmixer?
  - id: deleteFiles
    intent: Delete all my files
    question: How do I delete every file I own?
  - id: getFilesCount
    intent: Count my files
    question: How many files do I have?
  - id: getFileMetadata
    intent: Get a file's metadata
    question: What is the name and size of a file?
  - id: deleteFile
    intent: Delete one file
    question: How do I remove a single file?
  phrasing_ops: 6
  slug: appmixer-files-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Workflow flow management
  name: Appmixer Flows API
  phrasing_intents:
  - id: getFlows
    intent: List my flows
    question: Which flows do I have access to in Appmixer?
  - id: createFlow
    intent: Create a flow
    question: How do I create a new flow from scratch?
  - id: getFlowsCount
    intent: Count my flows
    question: How many flows do I have?
  - id: getFlow
    intent: Get a flow
    question: What components and settings does a specific flow have?
  - id: updateFlow
    intent: Update a flow
    question: How do I edit an existing flow?
  - id: deleteFlow
    intent: Delete a flow
    question: How do I delete a flow I no longer need?
  - id: cloneFlow
    intent: Clone a flow
    question: How do I make a copy of a flow?
  - id: publishFlowDraft
    intent: Publish a draft
    question: How do I publish a draft so it changes the original flow?
  phrasing_ops: 25
  slug: appmixer-flows-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Analytics and insights
  name: Appmixer Insights API
  phrasing_intents:
  - id: getLogs
    intent: Search flow logs
    question: How do I see the input and output messages a flow ran with?
  - id: getLogsAggregations
    intent: Aggregate flow logs
    question: Can I group flow logs by component or by message size?
  - id: getLogDetail
    intent: Get a flow log record
    question: How do I see the actual data a flow message carried?
  - id: getTelemetry
    intent: Get my usage statistics
    question: How many messages have I used this month?
  - id: getTelemetryMessages
    intent: Get message usage for other users
    question: How many messages have other users sent?
  - id: getFlowTelemetry
    intent: Get a flow's usage statistics
    question: How many messages has a flow processed?
  phrasing_ops: 6
  slug: appmixer-insights-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: ACLs control access to connectors (components) by users or groups of users, and access to any other Appmixer functionality by limiting the API routes users can use (API/UI).
  name: Appmixer ACL API
  phrasing_intents:
  - id: getAclTypes
    intent: List the two ACL types
    question: What are the two types of access control lists?
  - id: getAclRules
    intent: List ACL rules for components or routes
    question: Which rules apply to a given ACL type?
  - id: updateAclRules
    intent: Replace ACL rules for components or routes
    question: How do I overwrite all component ACL rules?
  - id: getAclResources
    intent: List valid resource values for an ACL type
    question: What resource values are valid for an ACL rule?
  - id: getAclActions
    intent: List valid action values for an ACL type
    question: Which action values can an ACL rule use?
  - id: getAclResourceAttributes
    intent: List valid attribute values for an ACL resource
    question: What attribute values can an ACL rule on a resource have?
  phrasing_ops: 6
  slug: appmixer-acl-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: The audit log records who changed what in your Appmixer tenant, and when. Failed attempts are recorded too. Only users with the `admin` scope can read it. **Attribution to your own users.** If your ap
  name: Appmixer Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who changed a flow in Appmixer last week?
  phrasing_ops: 1
  slug: appmixer-audit-logs-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Automation Hub configuration and shareable link management. Settings configure the hub's appearance, behavior and access controls (admin only). Shareable links enable public access to the Automation H
  name: Appmixer Automation Hub API
  phrasing_intents:
  - id: getAutomationHubSettings
    intent: Get Automation Hub settings
    question: What are the current settings of the Automation Hub?
  - id: updateAutomationHubSettings
    intent: Update Automation Hub settings
    question: How do I change the Automation Hub settings?
  - id: deleteAutomationHubSettings
    intent: Reset Automation Hub settings to defaults
    question: How do I wipe all Automation Hub settings and start over?
  - id: requestAutomationHubLogin
    intent: Request an email login link for the hub
    question: How do I get an activation link to the Automation Hub by email?
  - id: activateAutomationHubLink
    intent: Activate an Automation Hub login link
    question: How do I activate my Automation Hub login link?
  - id: refreshAutomationHubLink
    intent: Request a new login link for an expired session
    question: How do I get a new activation link after my token expired?
  phrasing_ops: 6
  slug: appmixer-automation-hub-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: System configuration stored in the database. These endpoints are only accessible to users with the `admin` scope.
  name: Appmixer Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the Appmixer configuration
    question: How do I read the stored configuration values?
  - id: setConfig
    intent: Set a configuration value
    question: How do I store a custom configuration value?
  - id: deleteConfig
    intent: Remove a configuration entry
    question: How do I delete a stored configuration entry?
  phrasing_ops: 3
  slug: appmixer-config-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Global configuration for your connectors. Values stored for a service are injected into the `context.config` object (alias `context.auth`) of every component of that service, and into the `context` of
  name: Appmixer Connector Configuration API
  phrasing_intents:
  - id: getServiceConfigs
    intent: List stored service configurations
    question: Which service configurations are stored in Appmixer?
  - id: createServiceConfig
    intent: Create a service configuration
    question: How do I store a configuration for a service?
  - id: getServiceConfig
    intent: Get a service configuration
    question: What configuration is stored for a given service?
  - id: updateServiceConfig
    intent: Replace a service configuration
    question: How do I overwrite the stored configuration for a service?
  - id: deleteServiceConfig
    intent: Delete a service configuration
    question: How do I remove the stored configuration for a service?
  phrasing_ops: 5
  slug: appmixer-connector-configuration-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Categories organize integration templates in the Automation Hub marketplace. Categories are global resources; all authenticated users can read them, only admins can create, update or delete them. Cate
  name: Appmixer Integration Categories API
  phrasing_intents:
  - id: getCategories
    intent: List integration categories
    question: What integration categories are available?
  - id: createCategory
    intent: Create an integration category
    question: How do I create a new category for integration templates?
  - id: getCategory
    intent: Get an integration category
    question: What are the details of one category?
  - id: updateCategory
    intent: Update an integration category
    question: Can I rename an existing category?
  - id: deleteCategory
    intent: Delete an integration category
    question: What happens to templates that reference a category I delete?
  phrasing_ops: 5
  slug: appmixer-integration-categories-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Modifiers are data transformation functions that can be used to transform data variables inside your flows. You can customize the list of modifiers or even define your own functions.
  name: Appmixer Modifiers API
  phrasing_intents:
  - id: getModifiers
    intent: List the available modifiers
    question: What modifiers come built into Appmixer?
  - id: updateModifiers
    intent: Edit the modifiers and categories
    question: How do I change the modifiers and their categories?
  - id: deleteModifiers
    intent: Delete all modifiers
    question: How do I remove every modifier?
  - id: testModifier
    intent: Test a helper function
    question: Can I test a helper function with arguments before using it?
  phrasing_ops: 4
  slug: appmixer-modifiers-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: 'Public files are files that are available at the root location of your Appmixer tenant API endpoint. For example, uploading `verify.html` makes the file available at `API_URL/verify.html`. All Public '
  name: Appmixer Public Files API
  phrasing_intents:
  - id: getPublicFiles
    intent: List public files
    question: Which files are available at the public files endpoint?
  - id: uploadPublicFile
    intent: Upload a public file
    question: How do I make a file available at the root of my tenant API URL?
  - id: deletePublicFile
    intent: Remove a public file
    question: How do I delete a public file?
  phrasing_ops: 3
  slug: appmixer-public-files-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: When a message processing fails, even after a certain number of retries, Appmixer stops processing the message and archives it. You can fetch, delete, and even retry those messages programmatically.
  name: Appmixer Unprocessed Messages API
  phrasing_intents:
  - id: getUnprocessedMessages
    intent: List unprocessed messages
    question: Which messages are waiting to be processed in my flows?
  - id: getUnprocessedMessage
    intent: Get an unprocessed message
    question: What is inside a specific unprocessed message?
  - id: deleteUnprocessedMessage
    intent: Delete an unprocessed message
    question: How do I remove an unprocessed message?
  - id: retryUnprocessedMessage
    intent: Retry an unprocessed message
    question: How do I re-queue a message that failed?
  phrasing_ops: 4
  slug: appmixer-unprocessed-messages-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Sign in, create and manage users, and change or reset passwords.
  name: Appmixer User API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all users in my Appmixer tenant?
  - id: getUsersCount
    intent: Count users
    question: How many users exist in my tenant?
  - id: getUser
    intent: Get a user
    question: How do I look up one user's details by ID?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's email or username?
  - id: deleteUser
    intent: Delete a user
    question: How do I permanently delete a user and all their data?
  - id: getUserDeleteStatus
    intent: Check a user deletion's progress
    question: Has the deletion of a user I started finished?
  - id: changeUserPassword
    intent: Change my own password
    question: How do I change the password of the user I'm signed in as?
  - id: resetUserPassword
    intent: Set a user's password
    question: How do I set a new password for a user who forgot theirs?
  phrasing_ops: 10
  slug: appmixer-user-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: User Groups (also known as Workspaces) let teams collaborate by sharing resources such as flows, data stores and files. Group resources are owned by the group rather than by individual users, while au
  name: Appmixer User Groups API
  phrasing_intents:
  - id: getUserGroupsOfUser
    intent: List the groups a user belongs to
    question: Which user groups does a particular user belong to?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getUserGroups
    intent: List all user groups
    question: What user groups exist in the tenant?
  - id: getUserGroup
    intent: Get a user group's details
    question: Who are the members of a specific user group?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I rename a user group?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: addUserGroupMembers
    intent: Add users to a user group
    question: How do I add several users to a group at once?
  - id: getUserGroupMembers
    intent: List members of a user group
    question: Who belongs to a given user group?
  phrasing_ops: 12
  slug: appmixer-user-groups-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Variables are placeholders that can be used in component config or inputs. They are replaced either at runtime by data coming from components connected back in the chain (dynamic variables) or by real
  name: Appmixer Variables API
  phrasing_intents:
  - id: getFlowVariables
    intent: Get a flow's variables
    question: What variables are defined in a flow?
  phrasing_ops: 1
  slug: appmixer-variables-api
- baseURL_template: '{tenantApiUrl}'
  baseurl_source: spec_template
  description: Access Data Stores (built-in key-value store).
  name: Appmixer Datastores API
  phrasing_intents:
  - id: getDataStores
    intent: List my key-value stores
    question: Which key-value stores do I have access to?
  - id: createDataStore
    intent: Create a key-value store
    question: How do I create a new store to hold key-value pairs?
  - id: getDataStore
    intent: Get a store's name
    question: What is the name of a particular store?
  - id: renameDataStore
    intent: Rename a key-value store
    question: How do I rename an existing store?
  - id: deleteDataStore
    intent: Delete a key-value store
    question: How do I delete a store and all its records?
  - id: getDataStoreItems
    intent: Search a store's records
    question: How do I search the records in a store?
  - id: deleteDataStoreItems
    intent: Delete items from one or more stores
    question: How do I delete records from a store?
  - id: getDataStoreItemsCount
    intent: Count records in a store
    question: How many records are in a store?
  phrasing_ops: 11
  slug: appmixer-datastores-api
arazzos:
- description: Sign a user in, confirm the session, and list their flows.
  name: Appmixer Authenticate and List Flows
  slug: appmixer-authenticate-and-list-flows-workflow
- description: Read an existing flow's definition and create a copy of it under a new name.
  name: Appmixer Clone an Existing Flow
  slug: appmixer-clone-flow-workflow
- description: Create a new flow, confirm it persisted, and start it running.
  name: Appmixer Create and Start a Flow
  slug: appmixer-create-and-start-flow-workflow
- description: Check a connected account's validity and delete it when its credentials have expired.
  name: Appmixer Disconnect an Invalid Account
  slug: appmixer-disconnect-invalid-account-workflow
- description: Create a user, authenticate to obtain a token, then create a flow for them.
  name: Appmixer Onboard a User and Create Their First Flow
  slug: appmixer-onboard-user-and-create-flow-workflow
- description: List unprocessed messages and put the first one back into the engine.
  name: Appmixer Replay an Unprocessed Message
  slug: appmixer-reprocess-unprocessed-message-workflow
- description: Stop a flow, start it again, and pull its recent execution logs.
  name: Appmixer Restart a Flow and Inspect Its Logs
  slug: appmixer-restart-flow-and-inspect-logs-workflow
- description: Read a flow, stop it if it is running, then delete it.
  name: Appmixer Decommission a Flow
  slug: appmixer-stop-and-delete-flow-workflow
- description: Read a flow, then stop it before updating if it is running, otherwise update directly.
  name: Appmixer Update a Flow Safely by Stage
  slug: appmixer-update-running-flow-workflow
artifact_total: 515
collections:
- collection_type: postman
  name: Appmixer API
  slug: postman-appmixer-api
- collection_type: open
  name: Appmixer Accounts API
  slug: open-appmixer-accounts-api
- collection_type: open
  name: Appmixer API
  slug: open-appmixer-api
- collection_type: open
  name: Appmixer Accounts Apps API
  slug: open-appmixer-apps-api
- collection_type: open
  name: Appmixer Accounts Authentication API
  slug: open-appmixer-authentication-api
- collection_type: open
  name: Appmixer Accounts Data Stores API
  slug: open-appmixer-data-stores-api
- collection_type: open
  name: Appmixer Accounts Files API
  slug: open-appmixer-files-api
- collection_type: open
  name: Appmixer Accounts Flows API
  slug: open-appmixer-flows-api
- collection_type: open
  name: Appmixer Accounts Insights API
  slug: open-appmixer-insights-api
- collection_type: open
  name: Appmixer Accounts Logs API
  slug: open-appmixer-logs-api
- collection_type: open
  name: Appmixer Accounts Messages API
  slug: open-appmixer-messages-api
- collection_type: open
  name: Appmixer Accounts People Tasks API
  slug: open-appmixer-people-tasks-api
- collection_type: open
  name: Appmixer Accounts System API
  slug: open-appmixer-system-api
- collection_type: open
  name: Appmixer Accounts Users API
  slug: open-appmixer-users-api
common:
- group: design
  href: https://artifacts.apis.io/appmixer/rules/appmixer-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/appmixer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appmixer/rules/appmixer-rules.yml
  title: ''
  type: Spectral
  url: rules/appmixer-rules.yml
- group: design
  href: https://artifacts.apis.io/appmixer/rules/appmixer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/appmixer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appmixer/vocabulary/appmixer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appmixer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appmixer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appmixer/data-model/appmixer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appmixer-data-model.yml
- group: design
  href: https://artifacts.apis.io/appmixer/errors/appmixer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appmixer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appmixer/conformance/appmixer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appmixer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appmixer/mcp/appmixer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appmixer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appmixer/well-known/appmixer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appmixer-well-known.yml
- group: other
  href: https://artifacts.apis.io/appmixer/hosts/appmixer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appmixer-hosts.yml
- group: other
  href: https://artifacts.apis.io/appmixer/vendors/appmixer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appmixer-vendors.yml
- group: build
  href: https://artifacts.apis.io/appmixer/packages/appmixer-packages.yml
  title: ''
  type: Packages
  url: packages/appmixer-packages.yml
- group: other
  href: https://artifacts.apis.io/appmixer/capabilities/appmixer-capability-edges.yml
  title: Appmixer Business Capability Map
  type: CapabilityMap
  url: capabilities/appmixer-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/appmixer/plans/appmixer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appmixer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appmixer/rate-limits/appmixer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appmixer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appmixer/finops/appmixer-finops.yml
  title: ''
  type: FinOps
  url: finops/appmixer-finops.yml
- group: agent
  href: https://artifacts.apis.io/appmixer/agentic-access/appmixer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appmixer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appmixer/security/appmixer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appmixer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appmixer/authentication/appmixer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appmixer-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appmixer/overview
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-authenticate-and-list-flows-workflow.yml
  title: Appmixer Authenticate and List Flows
  type: Arazzo
  url: arazzo/appmixer-authenticate-and-list-flows-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-clone-flow-workflow.yml
  title: Appmixer Clone an Existing Flow
  type: Arazzo
  url: arazzo/appmixer-clone-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-create-and-start-flow-workflow.yml
  title: Appmixer Create and Start a Flow
  type: Arazzo
  url: arazzo/appmixer-create-and-start-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-disconnect-invalid-account-workflow.yml
  title: Appmixer Disconnect an Invalid Account
  type: Arazzo
  url: arazzo/appmixer-disconnect-invalid-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-onboard-user-and-create-flow-workflow.yml
  title: Appmixer Onboard a User and Create Their First Flow
  type: Arazzo
  url: arazzo/appmixer-onboard-user-and-create-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-stop-and-delete-flow-workflow.yml
  title: Appmixer Decommission a Flow
  type: Arazzo
  url: arazzo/appmixer-stop-and-delete-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/appmixer/arazzo/appmixer-update-running-flow-workflow.yml
  title: Appmixer Update a Flow Safely by Stage
  type: Arazzo
  url: arazzo/appmixer-update-running-flow-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appmixer-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appmixer
- group: company
  title: 'Appmixer: Low-Code Platform to Ship AI-Powered Automation'
  type: Website
  url: ''
- group: company
  title: 'Appmixer: Low-Code Platform to Ship AI-Powered Automation'
  type: Website
  url: https://www.appmixer.com/
- group: docs
  title: Introduction | Appmixer Docs Site
  type: Documentation
  url: https://docs.appmixer.com/
- group: auth
  title: Authentication | Appmixer Docs Site
  type: Authentication
  url: https://docs.appmixer.com/api/authentication
- group: start
  title: Get Started | Appmixer Docs Site
  type: GettingStarted
  url: https://docs.appmixer.com/kb
- group: operate
  title: Changelog | Appmixer Docs Site
  type: ChangeLog
  url: https://docs.appmixer.com/changelog
- group: build
  title: Embed into Your Application | Appmixer Docs Site
  type: SDKs
  url: https://docs.appmixer.com/6.0/6.1/getting-started/embed
- group: build
  title: Getting Started | Appmixer Docs Site
  type: CLI
  url: https://docs.appmixer.com/appmixer-cli/appmixer-cli
- group: company
  title: 'Blog: All About the Future of SaaS Integrations'
  type: Blog
  url: https://www.appmixer.com/blog
- group: other
  title: 'PM Talks by Appmixer: Discussions With Product Management Heroes'
  type: Podcast
  url: https://www.appmixer.com/podcast
- group: other
  title: 'Ebooks: Resources to Help You Succeed with Integrations'
  type: eBooks
  url: https://www.appmixer.com/e-books
- group: other
  title: 'Customer Stories: Get Inspired by Companies Like Yours'
  type: Customers
  url: https://www.appmixer.com/customer-stories
- group: commercial
  title: 'Pricing: Hosted & Self-Hosted Plans'
  type: Pricing
  url: https://www.appmixer.com/pricing
- group: auth
  title: Integration Platform for Cybersecurity Companies
  type: Security
  url: https://www.appmixer.com/solutions-pages/cybersecurity
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.appmixer.com/privacy-policy
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://www.appmixer.com/terms-and-conditions
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.appmixer.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/appmixer/terms/appmixer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appmixer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appmixer/privacy/appmixer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appmixer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appmixer/eligibility/appmixer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appmixer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/appmixer/data-license/appmixer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appmixer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appmixer-ai/appmixer-skills
coverage:
  checked: '2026-12-07'
  detail: Documentation is served via Gitbook with JavaScript rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.appmixer.com/getting-started/api
  reason: js-rendered-docs
  state: unreadable
created: '2025-06-06T00:00:00.000Z'
description: Let your users build powerful agentic workflowsno code, fully white-labeled, and embedded right in your web app.
examples:
- key_count: 4
  name: Account Example
  slug: account-example
- key_count: 4
  name: Data Store Example
  slug: data-store-example
- key_count: 5
  name: File Example
  slug: file-example
- key_count: 4
  name: Flow Example
  slug: flow-example
- key_count: 5
  name: People Task Example
  slug: people-task-example
- key_count: 4
  name: User Example
  slug: user-example
finops:
- has_sources: true
  method: derived
  name: Appmixer Finops
  primary_unit: subscription
  service_category: ''
  slug: appmixer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appmixer.png
integrations:
- name: 123FormBuilder
- name: AWS CloudWatch
- name: AWS Cloudfront
- name: AWS CodeDeploy
- name: AWS CodePipeline
- name: AWS Cognito
- name: AWS Comprehend
- name: AWS Glue
- name: AWS Kinesis
- name: AWS Lambda
- name: AWS Redshift
- name: AWS SQS
- name: AWS SageMaker
- name: AWeber
- name: Absorb
- name: Acoustic Campaign
- name: Act-On
- name: ActiveCampaign
- name: Acuity Scheduling
- name: AdRoll
- name: Adaptive Insights
- name: Adobe Experience Manager
- name: Aeries
- name: Affinity
- name: Agile CRM
- name: Ahrefs
- name: Aircall
- name: Airtable
- name: Alexa Top Sites
- name: Algolia
- name: Alteryx
- name: Amazon Athena
- name: Amazon Marketplace
- name: Amazon S3
- name: Amazon SNS
- name: Amplitude
- name: Anaplan
- name: Anthropic
- name: Apify
- name: AppNeta
- name: Appcues
- name: Appdirect ISV
- name: ArcGis
- name: Asana
- name: Atlassian Confluence
- name: Attentive Mobile
- name: Autopilot
- name: Azure Cognitive Services
- name: Azure DevOps
- name: BambooHR
- name: Base
- name: Basecamp
- name: Benchmark
- name: Bevy
- name: BigCommerce
- name: Bing Ads
- name: Bizzabo
- name: Blackboard
- name: Blueshift
- name: Boostr
- name: Box
- name: Braintree
- name: Brandfolder
- name: Braze
- name: BriteVerify
- name: Buffer
- name: Bugsnag
- name: Bynder
- name: Calendly
- name: Campaign Monitor
- name: Canvas
- name: ChannelAdvisor
- name: ChargeBee
- name: Chargeback
- name: Chargify
- name: ChartMogul
- name: ChatGPT
- name: Cisco Webex
- name: Claude
- name: Clearbit
- name: CleverReach
- name: ClickUp
- name: Close
- name: Coda
- name: ConnectWise
- name: Constant Contact
- name: Conversica
- name: ConvertKit
- name: Copper
- name: Coupa
- name: Criteo
- name: Crossbeam
- name: Cue
- name: Customer.io
- name: Cvent
- name: Databricks
- name: Datadog
- name: Datanyze
- name: DeepAI
- name: Demandbase
- name: DiscoverOrg
- name: DocRaptor
- name: Docebo
- name: DocuSign
- name: Domo
- name: Drift
- name: Dropbox
- name: ETermin
- name: Easypromos
- name: Ellucian Ethos
- name: Eloqua
- name: Emarsys
- name: Emma
- name: EventGeek
- name: Eventbrite
- name: Everhour
- name: Evernote
- name: Exchange rates
- name: Expensify
- name: ExponentHR
- name: FTP Client
- name: Facebook
- name: Fakturoid
- name: Fastpath
- name: Filemaker Pro
- name: Firebase
- name: FirstRain
- name: Fixer
- name: Float
- name: Formstack
- name: Free Forex
- name: FreshService
- name: Freshdesk
- name: Freshsales
- name: Front
- name: Frontify
- name: Fulcrum
- name: Full Contact
- name: FullStory
- name: Gainsight
- name: GetResponse
- name: Getty
- name: Giphy
- name: GitHub
- name: Gmail
- name: GoSquared
- name: GoToMeeting
- name: GoToWebinar
- name: Gong.io
- name: Google Ad Manager
- name: Google Ads
- name: Google Analytics
- name: Google BigQuery
- name: Google Calendar
- name: Google Contacts
- name: Google Drive
- name: Google Gemini
- name: Google Maps
- name: Google Search Console
- name: Google Sheets
- name: Google Slides
- name: Google Tasks
- name: Google Vision
- name: Grafana
- name: Greenbits
- name: Greenhouse
- name: Groove
- name: Groq
- name: HackerOne
- name: Harvest
- name: Hatchbuck
- name: Heap
- name: HelloSign
- name: Help Scout
- name: Highrise
- name: Hive
- name: Hootsuite
- name: Hubspot
- name: Huddle
- name: Hunter
- name: IBM DB2
- name: IBM MQ
- name: IBM Watson TTS
- name: Infusionsoft
- name: Insightly
- name: Instagram
- name: Instapage
- name: Intercom
- name: Ironclad
- name: Iterable
- name: Jasper
- name: Jenkins
- name: Jira
- name: Jive
- name: Jotform
- name: Jumio
- name: JumpCloud
- name: Kafka
- name: Kanban Tool
- name: Kapost
- name: Kazoo HR
- name: Keatext
- name: Keen
- name: Keen IO
- name: Kenshoo
- name: Kibo
- name: Kickbox
- name: Klaviyo
- name: Kochava
- name: Koncert
- name: Kudos
- name: Lattice
- name: LaunchDarkly
- name: Leadspicker
- name: LeafLink
- name: Lever
- name: Levity
- name: Lexoffice
- name: Linkedin
- name: Lithium
- name: LivePerson
- name: LiveRamp
- name: Lodash
- name: LogicMonitor
- name: Looker
- name: Mad Mimi
- name: Magento 2
- name: Mailchimp
- name: MailerLite
- name: Mailjet
- name: Mall
- name: ManagerPlus
- name: Mandrill
- name: Marketo
- name: Mattermark
- name: Merk
- name: MessageBird
- name: Microsoft Calendar
- name: Microsoft Copilot
- name: Microsoft Dynamics 365
- name: Microsoft Excel
- name: Microsoft Intune
- name: Microsoft OneDrive
- name: Microsoft Outlook
- name: Microsoft Power BI
- name: Microsoft SQL Server
- name: Microsoft Sharepoint
- name: Microsoft Teams
- name: Microsoft Text Translate
- name: Mindbody
- name: Miro
- name: Mixpanel
- name: Mode
- name: Monday
- name: MongoDB
- name: MongoDB Cloud
- name: Monkey Learn
- name: MySQL
- name: Namely
- name: Naxai
- name: New Relic
- name: NewsAPI
- name: NewsCred
- name: Nexmo
- name: Next >>
- name: Notion
- name: Noyo
- name: Okta
- name: Ollama
- name: Ometria
- name: OneLogin
- name: OneSignal
- name: Ontraport
- name: Ooma
- name: Opal
- name: OpsGenie
- name: Optimizely
- name: OptimoRoute
- name: Oracle Bronto
- name: Oracle Responsys
- name: Ordway
- name: Outreach
- name: Oxford Dictionaries
- name: PageUp
- name: PagerDuty
- name: Panaya
- name: PandaDoc
- name: Parakeet
- name: PayPal
- name: Paylocity
- name: Paymo
- name: Pendo
- name: Perplexity AI
- name: PersistIQ
- name: Personio
- name: PestRoutes
- name: Pigment
- name: Pipedrive
- name: Pipeliner
- name: PlanSource
- name: Plivo
- name: PortaBilling
- name: PortaOne
- name: PostgreSQL
- name: Postmates
- name: PowerSchool
- name: ProdPad
- name: Productboard
- name: Promoter.io
- name: Pymetrics
- name: Qualtrics
- name: Quickbase
- name: Quickbooks
- name: Raynet
- name: Recurly
- name: Redmine
- name: Rejoiner
- name: Reltio
- name: Remarkety
- name: Retention Rocket
- name: Rev.io
- name: Rho
- name: RingCentral
- name: RingRing
- name: Ringover
- name: SAP SuccessFactors
- name: SEDNA
- name: STAT
- name: Sage 300
- name: SageOne
- name: Sailthru
- name: SalesRabbit
- name: Salesforce
- name: Salesforce Marketing Cloud
- name: Salesforce Pardot
- name: SalesforceIQ
- name: Salesloft
- name: Samsara
- name: Sapling
- name: Schoology
- name: Screenshot API
- name: SearchBlox
- name: Segment
- name: Semrush
- name: SendGrid
- name: SendPulse
- name: SendinBlue
- name: Sendoso
- name: ServiceNow
- name: ServiceTitan
- name: Shopify
- name: Showpad
- name: Shutterstock
- name: Sitecore
- name: Slack
- name: SmartrMail
- name: Smartsheet
- name: Snapchat
- name: Snowflake
- name: Sparkcentral by Hootsuite
- name: Splash
- name: Square
- name: Strava
- name: Streak
- name: Stripe
- name: SugarCRM
- name: Surefire
- name: SurveySparrow
- name: Swoogo
- name: Synthesio
- name: Talkdesk
- name: Teamwork
- name: Terminus
- name: Thinkific
- name: Toggl
- name: Totango
- name: Trello
- name: Twilio
- name: Twitter
- name: Typeform
- name: Uberflip
- name: Udemy for Business
- name: UltiPro
- name: Unbounce
- name: Urban Airship
- name: User
- name: UserVoice
- name: VAT Comply
- name: VWO
- name: Vbrick
- name: Veeva
- name: Velocify
- name: VerifyEmail
- name: VerticalResponse
- name: Verve
- name: Vibes
- name: VideoAsk
- name: Virtuous CRM
- name: Virustotal
- name: Vision Critical
- name: Vonage
- name: Voys
- name: Walmart Marketplace
- name: Weather Underground
- name: Webflow
- name: WhatCounts
- name: WordPress
- name: Workable
- name: WorkflowMAX
- name: Workfront
- name: Workplace by Facebook
- name: Workstack
- name: Wrike
- name: Wufoo
- name: Wunderlist
- name: Xero
- name: Xpressdocs
- name: Xtremepush
- name: Xverify
- name: Yammer
- name: Yext
- name: Yodiz
- name: Yotpo
- name: Youtube
- name: Zaius
- name: Zendesk
- name: Zendesk Chat
- name: Zendesk Sunshine
- name: Zenefits
- name: ZeroBounce
- name: Zoho Books
- name: Zoho CRM
- name: Zoho Creator
- name: Zoom
- name: ZoomInfo
- name: Zuora
- name: dotdigital
- name: iContact
- name: iOffice
json_schemas:
- name: Appmixer Account
  property_count: 5
  slug: account
- name: DataStoreItemRef
  property_count: 2
  slug: appmixer-data-store-item-ref
- name: DataStoreItem
  property_count: 7
  slug: appmixer-data-store-item
- name: DataStoreName
  property_count: 1
  slug: appmixer-data-store-name
- name: DataStore
  property_count: 3
  slug: appmixer-data-store
- name: Appmixer Data Store
  property_count: 2
  slug: data-store
- name: Appmixer File
  property_count: 5
  slug: file
- name: Appmixer Flow
  property_count: 8
  slug: flow
- name: Appmixer People Task
  property_count: 5
  slug: people-task
- name: Appmixer User
  property_count: 5
  slug: user
json_structures:
- name: Account Structure
  property_count: 5
  slug: account-structure
- name: Data Store Structure
  property_count: 2
  slug: data-store-structure
- name: File Structure
  property_count: 5
  slug: file-structure
- name: Flow Structure
  property_count: 8
  slug: flow-structure
- name: People Task Structure
  property_count: 5
  slug: people-task-structure
- name: User Structure
  property_count: 5
  slug: user-structure
jsonld:
- class_count: 2
  name: Appmixer Context
  property_count: 18
  slug: appmixer-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.appmixer.com over HTTP; 4 tools listed.
  name: Appmixer MCP Server
  slug: appmixer
modified: '2026-05-19'
name: Appmixer
nav: Providers
network: true
overview: 'Appmixer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounts API, Apps API, Authentication API, and 16 more. Tagged areas include AI Agents, Automation, Embedded iPaaS, Integration, and Low-Code.


  The Appmixer catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Appmixer''s developer surface includes authentication, documentation, getting-started guide, changelog, CLI, engineering blog, pricing, and 44 more developer resources.'
plans:
- name: Appmixer Plans Pricing
  plan_count: 5
  slug: appmixer-plans-pricing
- name: Appmixer Price Estimates
  plan_count: 0
  slug: appmixer-price-estimates
random_paper: 30
rate_limits:
- limit_count: 5
  name: Appmixer Rate Limits
  slug: appmixer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Appmixer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appmixer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Appmixer API Rules
  rule_count: 71
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 16
  slug: appmixer-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Appmixer API Rules
  rule_count: 24
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 16
  slug: appmixer-spectral-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.72
  coverage:
    artifact_dirs: 44
    catalog_earned: 71.0
    catalog_earned_first_party: 12.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 86.9
    developer_ergonomics: 58.6
    discoverability: 58.3
    operational_transparency: 35.7
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/appmixer/appmixer-2026-06-20T172329.png
security:
- kind: authentication
  name: Appmixer Authentication
  slug: appmixer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Appmixer Domain Security
  slug: appmixer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appmixer
tags:
- AI Agents
- Automation
- Embedded iPaaS
- Integration
- Low-Code
- Workflows
---
