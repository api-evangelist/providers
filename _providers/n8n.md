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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 3
  name: n8n Agentic Access
  operation_count: 107
  slug: n8n-agentic-access
  summary_line: 107 operations · 70 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about security audit
  name: N8n Audit API
  phrasing_intents:
  - id: generateAudit
    intent: Generate a security audit report
    question: Can I generate a security audit for my n8n instance?
  phrasing_ops: 1
  slug: n8n-audit-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about community packages
  name: N8n CommunityPackage API
  phrasing_intents:
  - id: listCommunityPackages
    intent: List installed community packages
    question: Which community packages are installed on my n8n instance?
  - id: installCommunityPackage
    intent: Install a community package
    question: How do I install a third-party community package?
  - id: uninstallCommunityPackage
    intent: Uninstall a community package
    question: How do I remove a community package I no longer use?
  - id: updateCommunityPackage
    intent: Update a community package
    question: Can I update an existing community package?
  phrasing_ops: 4
  slug: n8n-communitypackage-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about credentials
  name: N8n Credential API
  phrasing_intents:
  - id: createCredential
    intent: Create a credential for nodes
    question: How do I create a credential a node can use?
  - id: getCredentials
    intent: List credentials
    question: Which credentials are stored in my n8n instance?
  - id: deleteCredential
    intent: Delete a credential
    question: How do I delete a credential I no longer need?
  - id: getCredential
    intent: Get a credential
    question: How do I look up one credential by its ID?
  - id: updateCredential
    intent: Update a credential
    question: How do I change the name or type of an existing credential?
  - id: testCredential
    intent: Test a credential
    question: How do I check that a credential actually works?
  - id: getCredentialSchema
    intent: Get a credential type's schema
    question: What fields does a credential type expect?
  - id: transferCredential
    intent: Transfer a credential to another project
    question: How do I move a credential into a different project?
  phrasing_ops: 8
  slug: n8n-credential-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about data tables and their rows
  name: N8n DataTable API
  phrasing_intents:
  - id: listDataTables
    intent: List data tables
    question: What data tables exist in my n8n instance?
  - id: createDataTable
    intent: Create a data table
    question: How do I create a new data table for storing records?
  - id: getDataTable
    intent: Get a data table
    question: What are the settings of one data table?
  - id: deleteDataTable
    intent: Delete a data table
    question: How do I delete a data table I no longer use?
  - id: updateDataTable
    intent: Update a data table
    question: Can I rename an existing data table?
  - id: listDataTableRows
    intent: List rows in a data table
    question: What rows are in a given data table?
  - id: insertDataTableRows
    intent: Insert rows into a data table
    question: How do I add new rows to a data table?
  - id: updateDataTableRows
    intent: Update rows in a data table (POST)
    question: Can I update rows in a data table with a POST request?
  phrasing_ops: 17
  slug: n8n-datatable-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: API capability discovery
  name: N8n Discover API
  phrasing_intents:
  - id: discoverApi
    intent: Discover the n8n API capabilities
    question: What endpoints does the n8n public API expose?
  phrasing_ops: 1
  slug: n8n-discover-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about executions
  name: N8n Execution API
  phrasing_intents:
  - id: getExecutions
    intent: List workflow executions
    question: Which workflows ran in my instance last week?
  - id: getExecution
    intent: Get one workflow execution
    question: What happened in a specific workflow run?
  - id: deleteExecution
    intent: Delete a workflow execution
    question: Can I remove an old workflow run from the history?
  - id: retryExecution
    intent: Retry a failed workflow run
    question: How do I rerun a workflow that failed?
  - id: stopExecution
    intent: Stop a running workflow execution
    question: Can I halt a workflow that is still running?
  - id: stopExecutions
    intent: Stop several running workflows
    question: Can I stop multiple workflows at once?
  - id: updateExecutionTags
    intent: Update tags on an execution
    question: Can I add or change tags on a workflow run?
  phrasing_ops: 7
  slug: n8n-execution-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about folders
  name: N8n Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in a project
    question: Which folders exist in my n8n project?
  - id: createFolder
    intent: Create a folder in a project
    question: How do I create a new folder inside a project?
  - id: getFolder
    intent: Get a folder
    question: What are the details of one folder in a project?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder from a project?
  - id: updateFolder
    intent: Update a folder
    question: Can I rename a folder in a project?
  phrasing_ops: 5
  slug: n8n-folders-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about insights
  name: N8n Insights API
  phrasing_intents:
  - id: getInsightsSummary
    intent: Get an overview of n8n usage insights
    question: How much has my n8n instance been used overall?
  phrasing_ops: 1
  slug: n8n-insights-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about projects
  name: N8n Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProjects
    intent: List projects
    question: Which projects exist on my n8n instance?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: updateProject
    intent: Update a project
    question: Can I rename an existing project?
  - id: getProjectUsers
    intent: List users in a project
    question: Who are the users in a given project?
  - id: addProjectUsers
    intent: Add users to a project
    question: How do I invite new users to a project?
  - id: removeProjectUser
    intent: Remove a user from a project
    question: How do I take a user out of a project?
  - id: changeProjectUserRole
    intent: Change a user's role in a project
    question: Can I promote a user to admin in a project?
  phrasing_ops: 8
  slug: n8n-projects-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about tags
  name: N8n Tags API
  phrasing_intents:
  - id: createTag
    intent: Create a workflow tag
    question: How do I create a new tag for my workflows?
  - id: getTags
    intent: List all workflow tags
    question: What tags are used to organize my workflows?
  - id: getTag
    intent: Get a workflow tag
    question: What is the definition of a specific tag?
  - id: deleteTag
    intent: Delete a workflow tag
    question: How do I remove a tag I no longer use?
  - id: updateTag
    intent: Update a workflow tag
    question: How do I rename an existing tag?
  phrasing_ops: 5
  slug: n8n-tags-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about users
  name: N8n User API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Who are the users in my n8n instance?
  - id: createUsers
    intent: Create multiple users
    question: How do I add several new users to n8n at once?
  - id: getUser
    intent: Get a user
    question: How do I look up a user by email or ID?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my instance?
  - id: changeUserRole
    intent: Change a user's global role
    question: How do I promote or demote a user globally?
  phrasing_ops: 5
  slug: n8n-user-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about variables
  name: N8n Variables API
  phrasing_intents:
  - id: createVariable
    intent: Create a workflow variable
    question: How do I store a value as a variable for workflows?
  - id: getVariables
    intent: List workflow variables
    question: Which variables are stored in n8n?
  - id: deleteVariable
    intent: Delete a workflow variable
    question: How do I remove a variable?
  - id: updateVariable
    intent: Update a workflow variable
    question: How do I change an existing variable's value?
  phrasing_ops: 4
  slug: n8n-variables-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about workflows
  name: N8n Workflow API
  phrasing_intents:
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a workflow with the n8n REST API?
  - id: getWorkflows
    intent: List workflows
    question: Which workflows are active in my n8n instance?
  - id: getWorkflow
    intent: Get a workflow
    question: How do I fetch the definition of one workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I permanently remove a workflow?
  - id: updateWorkflow
    intent: Update a workflow
    question: How do I change the settings of an existing workflow?
  - id: getWorkflowVersion
    intent: Get a workflow version
    question: How do I view an older version of a workflow?
  - id: activateWorkflow
    intent: Activate a workflow
    question: How do I turn an inactive workflow back on?
  - id: deactivateWorkflow
    intent: Deactivate a workflow
    question: How do I pause a workflow without deleting it?
  phrasing_ops: 13
  slug: n8n-workflow-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about evaluation test runs
  name: n8n Evaluation API
  phrasing_intents:
  - id: getWorkflowsByIdTestRuns
    intent: List a workflow's evaluation test runs
    question: What test runs have been run against my workflow?
  - id: postWorkflowsByIdTestRuns
    intent: Start an evaluation test run
    question: How do I kick off an evaluation of my workflow?
  - id: getWorkflowsByIdTestRunsByRunId
    intent: Get a workflow's test run result
    question: Did my workflow pass its evaluation test run?
  - id: postWorkflowsByIdTestRunsByRunIdCancel
    intent: Cancel a running test run
    question: Can I stop an evaluation test run that is still running?
  - id: getWorkflowsByIdTestRunsByRunIdTestCases
    intent: List a test run's per-case results
    question: Which individual test cases passed or failed in my evaluation run?
  phrasing_ops: 5
  slug: n8n-evaluation-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about log streaming destinations
  name: n8n Log Streaming API
  phrasing_intents:
  - id: getSettingsLogStreamingEventTypes
    intent: List event types available for log streaming
    question: Which event types can I stream to a log destination?
  - id: getSettingsLogStreamingDestinations
    intent: List configured log streaming destinations
    question: Which log streaming destinations are configured?
  - id: postSettingsLogStreamingDestinations
    intent: Create a log streaming destination
    question: How do I send streamed logs to a new destination?
  - id: postSettingsLogStreamingDestinationsByIdTest
    intent: Test a log streaming destination
    question: How do I verify a log streaming destination is reachable?
  - id: getSettingsLogStreamingDestinationsById
    intent: Get a log streaming destination
    question: How do I view one log streaming destination?
  - id: putSettingsLogStreamingDestinationsById
    intent: Update a log streaming destination
    question: How do I change an existing log streaming destination?
  - id: deleteSettingsLogStreamingDestinationsById
    intent: Delete a log streaming destination
    question: How do I stop streaming logs to a destination?
  phrasing_ops: 7
  slug: n8n-logstreaming-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Beta — breaking changes may still occur without major version bump.
  name: n8n N8n Package API
  phrasing_intents:
  - id: postN8nPackagesExport
    intent: Export workflows, folders or projects as a package
    question: How do I bundle my workflows and folders into a single n8n package?
  - id: postN8nPackagesImport
    intent: Import an n8n package into a project
    question: How do I import a .n8np package into a project?
  phrasing_ops: 2
  slug: n8n-n8npackage-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about LDAP settings
  name: n8n Settings Ldap API
  phrasing_intents:
  - id: getSettingsLdap
    intent: Get the LDAP configuration
    question: What LDAP settings are configured for n8n?
  - id: putSettingsLdap
    intent: Configure LDAP login
    question: How do I connect n8n to an LDAP directory for user logins?
  - id: getSettingsLdapSync
    intent: List LDAP synchronization history
    question: When did LDAP last sync?
  - id: postSettingsLdapSync
    intent: Trigger an LDAP sync
    question: How do I force n8n to sync with LDAP now?
  phrasing_ops: 4
  slug: n8n-settingsldap-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about OpenTelemetry settings
  name: n8n Settings Otel API
  phrasing_intents:
  - id: getSettingsOtel
    intent: Get the OpenTelemetry configuration
    question: What OpenTelemetry tracing settings are currently configured?
  - id: putSettingsOtel
    intent: Set the OpenTelemetry configuration
    question: How do I turn on OpenTelemetry tracing and point it at my collector?
  - id: postSettingsOtelTestTrace
    intent: Test a connection to an OTLP collector
    question: Can I check that my OTLP collector accepts traces before saving the configuration?
  phrasing_ops: 3
  slug: n8n-settingsotel-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about OIDC SSO settings
  name: n8n Settings SSO Oidc API
  phrasing_intents:
  - id: getSettingsSsoOidc
    intent: Get the OIDC single sign-on configuration
    question: What OIDC discovery endpoint and client ID is configured for single sign-on?
  - id: putSettingsSsoOidc
    intent: Set the OIDC single sign-on configuration
    question: How do I enable single sign-on with an identity provider's OIDC endpoint?
  phrasing_ops: 2
  slug: n8n-settingsssooidc-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about SAML SSO settings
  name: n8n Settings SSO Saml API
  phrasing_intents:
  - id: getSettingsSsoSaml
    intent: Get the SAML SSO configuration
    question: What SAML settings are configured for single sign-on?
  - id: putSettingsSsoSaml
    intent: Set the SAML SSO configuration
    question: How do I turn on SAML single sign-on for my n8n instance?
  phrasing_ops: 2
  slug: n8n-settingsssosaml-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about the instance security policy settings
  name: n8n security policy API
  phrasing_intents:
  - id: getSettingsSecurityPolicy
    intent: Get the instance security policy
    question: What personal space publishing and sharing settings does my instance have?
  - id: putSettingsSecurityPolicy
    intent: Set the instance security policy
    question: How do I turn off personal space publishing for everyone?
  phrasing_ops: 2
  slug: n8n-security-policy-api
- baseURL: https://app.n8n.cloud/api/v1
  baseurl_source: declared
  description: Operations about source control
  name: n8n Source Control API
  phrasing_intents:
  - id: sourceControlPull
    intent: Pull changes from the remote repository
    question: How do I pull the latest changes from my remote Git repository into n8n?
  phrasing_ops: 1
  slug: n8n-source-control-api
artifact_total: 67
collections:
- collection_type: open
  name: n8n Public Audit API
  slug: open-n8n-audit-api
- collection_type: open
  name: n8n Public Audit CommunityPackage API
  slug: open-n8n-communitypackage-api
- collection_type: open
  name: n8n Public Audit Credential API
  slug: open-n8n-credential-api
- collection_type: open
  name: n8n Public Audit DataTable API
  slug: open-n8n-datatable-api
- collection_type: open
  name: n8n Public Audit Discover API
  slug: open-n8n-discover-api
- collection_type: open
  name: n8n Public Audit Execution API
  slug: open-n8n-execution-api
- collection_type: open
  name: n8n Public Audit Folders API
  slug: open-n8n-folders-api
- collection_type: open
  name: n8n Public Audit Insights API
  slug: open-n8n-insights-api
- collection_type: open
  name: n8n Public Audit Projects API
  slug: open-n8n-projects-api
- collection_type: open
  name: n8n Public Audit SourceControl API
  slug: open-n8n-sourcecontrol-api
- collection_type: open
  name: n8n Public Audit Tags API
  slug: open-n8n-tags-api
- collection_type: open
  name: n8n Public Audit User API
  slug: open-n8n-user-api
- collection_type: open
  name: n8n Public Audit Variables API
  slug: open-n8n-variables-api
- collection_type: open
  name: n8n Public Audit Workflow API
  slug: open-n8n-workflow-api
- collection_type: open
  name: n8n Public API
  slug: open-n8n
common:
- group: commercial
  href: https://artifacts.apis.io/n8n/finops/n8n-finops.yml
  title: ''
  type: FinOps
  url: finops/n8n-finops.yml
- group: other
  href: https://artifacts.apis.io/n8n/capabilities/n8n-capability-edges.yml
  title: n8n Business Capability Map
  type: CapabilityMap
  url: capabilities/n8n-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://n8n.io
- group: agent
  href: https://artifacts.apis.io/n8n/agentic-access/n8n-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/n8n-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/n8n/security/n8n-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/n8n-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/n8n/security/n8n-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/n8n-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/n8n/security/n8n-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n8n-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/n8n/authentication/n8n-authentication.yml
  title: ''
  type: Authentication
  url: authentication/n8n-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/n8n
- group: start
  title: ''
  type: Portal
  url: https://n8n.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.n8n.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.n8n.io/try-it-out/quickstart/
- group: start
  title: ''
  type: Login
  url: https://app.n8n.cloud/login
- group: start
  title: ''
  type: Signup
  url: https://app.n8n.cloud/magic-link
- group: commercial
  title: ''
  type: Pricing
  url: https://n8n.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.n8n.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.n8n.io/changelog/release-notes
- group: operate
  title: ''
  type: Community
  url: https://community.n8n.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/n8n-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://n8n.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://n8n.io/legal/
- group: auth
  title: ''
  type: Security
  url: https://n8n.io/legal/security/
- group: build
  title: ''
  type: Integrations
  url: https://n8n.io/integrations
- group: agent
  href: https://artifacts.apis.io/n8n/mcp/n8n-mcp.yml
  title: MCP Server
  type: MCPServer
  url: mcp/n8n-mcp.yml
- group: agent
  href: https://artifacts.apis.io/n8n/well-known/n8n-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/n8n-well-known.yml
- group: auth
  href: https://artifacts.apis.io/n8n/well-known/n8n-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/n8n-security.txt
- group: build
  href: https://artifacts.apis.io/n8n/mcp/n8n-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/n8n-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/n8n/llms/n8n-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n8n-llms.txt
- group: agent
  href: https://artifacts.apis.io/n8n/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/n8n/packages/n8n-packages.yml
  title: ''
  type: Packages
  url: packages/n8n-packages.yml
- group: build
  href: https://artifacts.apis.io/n8n/packages/n8n-packages.yml
  title: ''
  type: SDKs
  url: packages/n8n-packages.yml
- group: design
  href: https://artifacts.apis.io/n8n/conformance/n8n-conformance.yml
  title: ''
  type: Conformance
  url: conformance/n8n-conformance.yml
- group: design
  href: https://artifacts.apis.io/n8n/errors/n8n-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/n8n-problem-types.yml
- group: design
  href: https://artifacts.apis.io/n8n/lifecycle/n8n-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/n8n-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.n8n.cloud/
- group: auth
  href: https://artifacts.apis.io/n8n/scopes/n8n-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/n8n-scopes.yml
- group: design
  href: https://artifacts.apis.io/n8n/conventions/n8n-conventions.yml
  title: ''
  type: Conventions
  url: conventions/n8n-conventions.yml
- group: operate
  href: https://artifacts.apis.io/n8n/changelog/n8n-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/n8n-changelog.yml
- group: build
  href: https://artifacts.apis.io/n8n/cli/n8n-cli.yml
  title: ''
  type: CLI
  url: cli/n8n-cli.yml
- group: design
  href: https://artifacts.apis.io/n8n/components/n8n-components.yml
  title: ''
  type: Components
  url: components/n8n-components.yml
- group: design
  href: https://artifacts.apis.io/n8n/data-model/n8n-data-model.yml
  title: ''
  type: DataModel
  url: data-model/n8n-data-model.yml
- group: start
  href: https://artifacts.apis.io/n8n/sandbox/n8n-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/n8n-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/n8n/plans/n8n-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/n8n-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/n8n/rate-limits/n8n-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/n8n-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/n8n/overlays/n8n-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/n8n-public-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/n8n/security/n8n-trust-center.yml
  title: ''
  type: Compliance
  url: security/n8n-trust-center.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.n8n.io/connect/n8n-api/api-reference
- group: other
  href: https://artifacts.apis.io/n8n/privacy/n8n-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/n8n-privacy-policy.yml
created: '2025-06-06'
description: n8n is a fair-code workflow automation and iPaaS platform with AI-agent tooling. It exposes an instance-scoped REST API (public OpenAPI 3.0 contract), MCP server/client capabilities via built-in nodes, and an llms.txt documentation index.
features:
- 'Starter €20/mo: 2,500 executions, unlimited users, 1 project'
- 'Pro €50/mo: 10K executions, 3 projects, admin roles, 7-day insights'
- 'Business €667/mo: 40K executions, SSO/SAML/LDAP, git, self-hosted'
- 'Enterprise custom: unlimited projects, 200+ concurrent, 365-day insights'
- 'REST API: 60 req/min/workspace'
- Webhook trigger and concurrent execution scale with tier
- 1,200+ pre-built integrations
- Visual node-based workflow editor
- Code nodes (JavaScript, Python via Pyodide)
- AI Workflow Builder for natural-language workflow creation
- AI Agent nodes (LangChain integration)
- Self-hosted Community Edition (free)
- Self-hosted Enterprise Edition (paid Business+)
- Webhooks (in/out), schedule triggers, manual triggers
- Multi-environment (dev/stage/prod) on Business+
- Git-based version control on Business+
finops:
- has_sources: true
  method: derived
  name: n8n Finops
  primary_unit: workflow executions
  service_category: ''
  slug: n8n-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/n8n.png
json_structures:
- name: n8n Structure
  property_count: 0
  slug: n8n-structure
layout: provider
mcp_servers:
- description: 'n8n ships an official instance-level MCP server built into every n8n instance (Cloud and self-hosted, minimum n8n 2.2.0). MCP clients connect over streamable HTTP to build, edit, publish, and execute '
  name: MCP Server
  slug: mcp-server
modified: '2026-09-03'
name: n8n
nav: Providers
network: true
overview: 'n8n publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Audit API, CommunityPackage API, Credential API, and 19 more. Tagged areas include Agents, Artificial Intelligence, Integration, Workflows, and Automation.


  The n8n catalog on APIs.io includes 1 Spectral governance ruleset.


  n8n''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 41 more developer resources.'
plans:
- name: n8n Plans Pricing
  plan_count: 5
  slug: n8n-plans-pricing
- name: n8n Price Estimates
  plan_count: 0
  slug: n8n-price-estimates
random_paper: 36
rate_limits:
- limit_count: 3
  name: n8n Rate Limits
  slug: n8n-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: n8n API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 9
  slug: n8n-rules
scopes:
- name: n8n Scopes
  scope_count: 67
  slug: n8n-scopes
  summary_line: 67 scopes
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.28
  coverage:
    artifact_dirs: 43
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 54.3
    developer_ergonomics: 86.0
    discoverability: 68.3
    operational_transparency: 50.0
  previous_composite: 69.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/n8n/n8n-2026-06-20T185922.png
security:
- kind: authentication
  name: n8n Authentication
  slug: n8n-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: n8n Domain Security
  slug: n8n-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: n8n Vulnerability Disclosure
  slug: n8n-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: n8n Trust Center
  slug: n8n-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: using-n8n-skills-official
  slug: n8n-using-n8n-skills-official
  url: https://artifacts.apis.io/n8n/skills/n8n-using-n8n-skills-official.md
slug: n8n
tags:
- Agents
- Artificial Intelligence
- Integration
- Workflows
- Automation
- Low-Code
- Workflow Automation
website: https://n8n.io
---
