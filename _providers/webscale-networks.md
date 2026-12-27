---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Accounts API from Webscale Networks — 2 operation(s) for accounts.
  name: Webscale Networks Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts can I see in Webscale?
  - id: postAccounts
    intent: Create an account
    question: How do I create a new account?
  - id: getAccountsById
    intent: Get an account
    question: How do I read one account's details?
  - id: patchAccountsById
    intent: Update an account
    question: How do I rename an existing account?
  - id: deleteAccountsById
    intent: Delete an account
    question: How do I delete an account?
  phrasing_ops: 5
  slug: webscale-networks-accounts-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Address sets API from Webscale Networks — 5 operation(s) for address sets.
  name: Webscale Networks Address sets API
  phrasing_intents:
  - id: getAddressSets
    intent: List address sets
    question: Which IP address sets exist on my account?
  - id: postAddressSets
    intent: Create an address set
    question: How do I group a list of IP addresses into a named address set?
  - id: getAddressSetsById
    intent: Get an address set
    question: What entries does a particular address set contain?
  - id: patchAddressSetsById
    intent: Update an address set
    question: Can I change the entries in an existing address set?
  - id: deleteAddressSetsById
    intent: Delete an address set
    question: How do I remove an address set I no longer use?
  - id: getAddressSetsByIdAddresses
    intent: List addresses in an address set
    question: Which IP addresses are in a given address set?
  - id: getAddressSetsMetrics
    intent: Get metrics for address sets
    question: How many addresses are in each of my address sets?
  - id: getAddressSetsByIdMetrics
    intent: Read metrics for an address set
    question: How many IPs are in an address set right now?
  phrasing_ops: 8
  slug: webscale-networks-address-sets-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Application test API from Webscale Networks — 1 operation(s) for application test.
  name: Webscale Networks Application test API
  phrasing_intents:
  - id: deleteTestsById
    intent: Delete a test configuration
    question: How do I remove a test configuration I no longer need?
  phrasing_ops: 1
  slug: webscale-networks-application-test-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: An application configures the Webscale service for a group of related websites.
  name: Webscale Networks Applications API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications have I deployed?
  - id: postApplications
    intent: Create an application
    question: How do I deploy a new application?
  - id: getApplicationsById
    intent: Get an application
    question: How do I look up one application's settings?
  - id: patchApplicationsById
    intent: Update an application
    question: Can I change an application's name, hosts and CDN settings?
  - id: deleteApplicationsById
    intent: Delete an application
    question: How do I remove an application?
  - id: getApplicationsMetrics
    intent: Get metrics for all applications
    question: How are all my applications performing overall?
  - id: getApplicationsByIdMetrics
    intent: Get an application's metrics
    question: How do I see request and session metrics for one application?
  - id: getApplicationsByAppIdWebcontrols
    intent: List an application's web controls
    question: What web controls are configured on an application?
  phrasing_ops: 9
  slug: webscale-networks-applications-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Builders API from Webscale Networks — 2 operation(s) for builders.
  name: Webscale Networks Builders API
  phrasing_intents:
  - id: getBuilders
    intent: List builders
    question: Which builders have I set up for my repositories?
  - id: postBuilders
    intent: Create a builder
    question: How do I build a Docker image from a repository branch automatically?
  - id: getBuildersById
    intent: Get a builder
    question: What configuration does one of my builders have?
  - id: patchBuildersById
    intent: Update a builder
    question: Can I change which branches a builder watches?
  - id: deleteBuildersById
    intent: Delete a builder
    question: How do I remove a builder I no longer use?
  phrasing_ops: 5
  slug: webscale-networks-builders-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Clusters API from Webscale Networks — 4 operation(s) for clusters.
  name: Webscale Networks Clusters API
  phrasing_intents:
  - id: getClusters
    intent: List clusters
    question: Which clusters do I have access to?
  - id: postClusters
    intent: Create a cluster
    question: How do I spin up a new cluster?
  - id: getClustersById
    intent: Get a cluster
    question: What is the configuration of one cluster?
  - id: patchClustersById
    intent: Update a cluster
    question: Can I change a cluster's size or labels?
  - id: deleteClustersById
    intent: Delete a cluster
    question: How do I tear down a cluster?
  - id: getClustersByIdMetrics
    intent: Read a cluster's metrics
    question: How is a single cluster performing right now?
  - id: getClustersMetrics
    intent: Read metrics across all clusters
    question: Can I compare performance across all my clusters?
  phrasing_ops: 7
  slug: webscale-networks-clusters-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Environments API from Webscale Networks — 4 operation(s) for environments.
  name: Webscale Networks Environments API
  phrasing_intents:
  - id: getEnvironments
    intent: List environments
    question: What environments are defined in my Webscale account?
  - id: postEnvironments
    intent: Create an environment
    question: How do I create a new environment for stacks to live in?
  - id: getEnvironmentsById
    intent: Get an environment
    question: What is the definition of a specific environment?
  - id: patchEnvironmentsById
    intent: Update an environment
    question: Can I rename an existing environment?
  - id: deleteEnvironmentsById
    intent: Delete an environment
    question: How do I delete an environment?
  - id: getStacks
    intent: List stacks
    question: Which stacks do I have access to?
  - id: postStacks
    intent: Create a stack
    question: How do I create a new stack in an environment?
  - id: getStacksById
    intent: Get a stack
    question: What are the details of one stack?
  phrasing_ops: 10
  slug: webscale-networks-environments-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Files API from Webscale Networks — 8 operation(s) for files.
  name: Webscale Networks Files API
  phrasing_intents:
  - id: getFiles
    intent: List all files
    question: Which files does my account have stored?
  - id: postFiles
    intent: Upload a file
    question: How do I upload a new file?
  - id: getFilesById
    intent: Get a file
    question: What are the details of one file?
  - id: patchFilesById
    intent: Update a file's properties or content
    question: Can I change a file's name or description?
  - id: deleteFilesById
    intent: Delete a file
    question: How do I delete a file?
  - id: getFilesByIdContents
    intent: Get a file's contents
    question: What is the current content of a file?
  - id: getFilesByIdContentsByPath
    intent: Get a file's content at a path
    question: How do I read the contents of a file inside a package?
  - id: getFilesByIdDetails
    intent: Get a file's details
    question: What metadata is stored on a file?
  phrasing_ops: 11
  slug: webscale-networks-files-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Groups API from Webscale Networks — 4 operation(s) for groups.
  name: Webscale Networks Groups API
  phrasing_intents:
  - id: getAccountsByIdGroupInvitations
    intent: List group invitations for an account
    question: Which group invitations have been sent to users on my account?
  - id: postAccountsByIdGroupInvitations
    intent: Invite a user to a group
    question: How do I invite a user to a group with a single invite?
  - id: getAccountsByIdGroupInvitationsByInvitationId
    intent: Get a group invitation
    question: What are the details of one group invitation?
  - id: patchAccountsByIdGroupInvitationsByInvitationId
    intent: Reinvite or change a group invitation
    question: Can I resend a group invitation to the same user?
  - id: deleteAccountsByIdGroupInvitationsByInvitationId
    intent: Revoke a group invitation
    question: How do I revoke a user's group invitation?
  - id: getAccountsByIdGroups
    intent: List groups in an account
    question: What groups exist in my account?
  - id: postAccountsByIdGroups
    intent: Create a group
    question: How do I create a group with several roles?
  - id: getAccountsByIdGroupsByGroupId
    intent: Get a group
    question: What roles does a particular group grant?
  phrasing_ops: 10
  slug: webscale-networks-groups-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Labelers API from Webscale Networks — 1 operation(s) for labelers.
  name: Webscale Networks Labelers API
  phrasing_intents:
  - id: deleteLabelersById
    intent: Delete a labeler
    question: How do I remove a labeler I no longer use?
  phrasing_ops: 1
  slug: webscale-networks-labelers-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Log schemas API from Webscale Networks — 1 operation(s) for log schemas.
  name: Webscale Networks Log schemas API
  phrasing_intents:
  - id: getLogSchemas
    intent: List log schemas available to the account
    question: Which log schemas can my account use for logs?
  phrasing_ops: 1
  slug: webscale-networks-log-schemas-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Logs API from Webscale Networks — 4 operation(s) for logs.
  name: Webscale Networks Logs API
  phrasing_intents:
  - id: getApplicationsByIdLogs
    intent: Read an application's logs
    question: How do I read the logs for one of my applications?
  - id: postApplicationsByIdLogs
    intent: Submit custom logs to an application
    question: How do I send my own custom logs into an application?
  - id: getArchivedLogs
    intent: List archived logs status
    question: Which archived logs are ready to download?
  - id: getArchivedLogsByRef
    intent: Download archived logs
    question: How do I download archived logs for a time range?
  - id: deleteArchivedLogsByRef
    intent: Delete archived logs
    question: How do I delete archived logs for a time period?
  - id: getTasksByIdLogs
    intent: Read a task's logs
    question: How do I read the logs recorded for a task?
  phrasing_ops: 6
  slug: webscale-networks-logs-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Metrics API from Webscale Networks — 8 operation(s) for metrics.
  name: Webscale Networks Metrics API
  phrasing_intents:
  - id: getAddressSetsMetrics
    intent: Get metrics for all address sets
    question: How do I get metrics for every address set in my account?
  - id: getAddressSetsByIdMetrics
    intent: Get metrics for an address set
    question: How do I get the metrics for a single address set?
  - id: getApplicationsMetrics
    intent: Get metrics for all applications
    question: How do I get metrics for every application in my account?
  - id: getApplicationsByIdMetrics
    intent: Get metrics for one application
    question: How do I get metrics for a single application?
  - id: getClustersByIdMetrics
    intent: Get metrics for one cluster
    question: How do I get metrics for a single cluster?
  - id: getClustersMetrics
    intent: Get metrics for all clusters
    question: How do I get metrics for every cluster in my account?
  - id: getMetricPrototypes
    intent: List custom metric prototypes
    question: What custom metric prototypes have I defined?
  - id: postMetricPrototypes
    intent: Create a custom metric prototype
    question: How do I define a custom metric that counts log lines?
  phrasing_ops: 10
  slug: webscale-networks-metrics-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Monitors API from Webscale Networks — 3 operation(s) for monitors.
  name: Webscale Networks Monitors API
  phrasing_intents:
  - id: getMonitors
    intent: List monitors
    question: Which monitors are set up on my account?
  - id: postMonitors
    intent: Create a monitor
    question: How do I create a new monitor?
  - id: getMonitorsById
    intent: Read a monitor
    question: What are the settings of one monitor?
  - id: patchMonitorsById
    intent: Update a monitor
    question: Can I change a monitor's message or notify URLs?
  - id: deleteMonitorsById
    intent: Delete a monitor
    question: How do I delete a monitor?
  - id: deleteResourcesById
    intent: Delete a resource
    question: How do I delete a resource?
  phrasing_ops: 6
  slug: webscale-networks-monitors-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Reports API from Webscale Networks — 1 operation(s) for reports.
  name: Webscale Networks Reports API
  phrasing_intents:
  - id: getReportsByReportIdSectionsBySectionId
    intent: Read one section of a test report
    question: How do I read a single section of a multi-section test report?
  phrasing_ops: 1
  slug: webscale-networks-reports-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Roles API from Webscale Networks — 4 operation(s) for roles.
  name: Webscale Networks Roles API
  phrasing_intents:
  - id: getAccountsByIdRoles
    intent: List the roles in an account
    question: Which roles are defined in my account?
  - id: postAccountsByIdRoles
    intent: Create a role in an account
    question: How do I create a new role with a set of permissions?
  - id: getAccountsByIdRolesByRoleId
    intent: Get a role in an account
    question: What permissions does a specific role grant?
  - id: patchAccountsByIdRolesByRoleId
    intent: Update a role in an account
    question: Can I change the permissions of an existing role?
  - id: deleteAccountsByIdRolesByRoleId
    intent: Delete a role from an account
    question: How do I remove a role I no longer need?
  - id: getAccountsByIdInvitations
    intent: List invitations in an account
    question: Who has been invited to my account and what state are their invitations in?
  - id: postAccountsByIdInvitations
    intent: Invite a user to an account
    question: How do I invite a colleague to my account with a role?
  - id: getAccountsByIdInvitationsByInvitationId
    intent: Get an invitation in an account
    question: Has a particular invitation been accepted or declined?
  phrasing_ops: 10
  slug: webscale-networks-roles-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Secrets API from Webscale Networks — 2 operation(s) for secrets.
  name: Webscale Networks Secrets API
  phrasing_intents:
  - id: getSecrets
    intent: List my secrets
    question: Which secrets have I stored in Webscale?
  - id: postSecrets
    intent: Create a secret
    question: How do I store a new secret?
  - id: getSecretsById
    intent: Read a secret's metadata
    question: What metadata is stored for one of my secrets?
  - id: deleteSecretsById
    intent: Delete a secret
    question: How do I delete a secret?
  phrasing_ops: 4
  slug: webscale-networks-secrets-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Servers API from Webscale Networks — 3 operation(s) for servers.
  name: Webscale Networks Servers API
  phrasing_intents:
  - id: getServers
    intent: List servers
    question: Which servers are registered in Webscale?
  - id: deleteServersById
    intent: Delete a server
    question: How do I remove a server I no longer use?
  - id: postServersByIdMetrics
    intent: Record server metrics
    question: How does a server report its metrics?
  phrasing_ops: 3
  slug: webscale-networks-servers-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Service users API from Webscale Networks — 2 operation(s) for service users.
  name: Webscale Networks Service users API
  phrasing_intents:
  - id: getAccountsByIdServiceUsers
    intent: List service users for an account
    question: Which service users have access to an account's APIs?
  - id: postAccountsByIdServiceUsers
    intent: Create a service user
    question: How do I grant a new user access to an account APIs?
  - id: getAccountsByAccountIdServiceUsersById
    intent: Read a service user
    question: What are the details of one service user?
  - id: patchAccountsByAccountIdServiceUsersById
    intent: Update a service user
    question: Can I rename an existing service user?
  - id: deleteAccountsByAccountIdServiceUsersById
    intent: Delete a service user
    question: How do I revoke a user's API access by deleting their service user?
  phrasing_ops: 5
  slug: webscale-networks-service-users-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The SSH Hosts API from Webscale Networks — 3 operation(s) for ssh hosts.
  name: Webscale Networks SSH Hosts API
  phrasing_intents:
  - id: getSshHosts
    intent: List SSH hosts
    question: Which SSH hosts have I registered?
  - id: postSshHosts
    intent: Register an SSH host
    question: How do I register a new SSH host?
  - id: getSshHostsById
    intent: Get an SSH host
    question: What are the host keys of a registered SSH host?
  - id: patchSshHostsById
    intent: Update an SSH host
    question: Can I change the host keys of an existing SSH host?
  - id: deleteSshHostsById
    intent: Delete an SSH host
    question: How do I remove an SSH host?
  - id: getSshHostsByIdLogs
    intent: Read SSH host logs
    question: Where can I see the SSH login logs for a host?
  phrasing_ops: 6
  slug: webscale-networks-ssh-hosts-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The SSH Public Keys API from Webscale Networks — 2 operation(s) for ssh public keys.
  name: Webscale Networks SSH Public Keys API
  phrasing_intents:
  - id: getUsersByIdSshPublicKeys
    intent: List a user's SSH public keys
    question: Which SSH public keys are stored for my user account?
  - id: postUsersByIdSshPublicKeys
    intent: Add an SSH public key
    question: How do I add a new SSH public key to my account?
  - id: getUsersByIdSshPublicKeysByKeyId
    intent: Get one SSH public key
    question: What does a single SSH public key on my account contain?
  - id: patchUsersByIdSshPublicKeysByKeyId
    intent: Update an SSH public key
    question: Can I rename an existing SSH public key?
  - id: deleteUsersByIdSshPublicKeysByKeyId
    intent: Delete an SSH public key
    question: How do I remove an SSH public key from my account?
  phrasing_ops: 5
  slug: webscale-networks-ssh-public-keys-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Tasks API from Webscale Networks — 3 operation(s) for tasks.
  name: Webscale Networks Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List my tasks
    question: What tasks have I created?
  - id: postTasks
    intent: Create a long-running task
    question: How do I create a task that may take a while to complete?
  - id: getTasksById
    intent: Get a task
    question: How do I check the status of one task?
  - id: getTasksByIdLogs
    intent: Read a task's logs
    question: Where can I see the logs recorded for a task?
  phrasing_ops: 4
  slug: webscale-networks-tasks-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Templates API from Webscale Networks — 2 operation(s) for templates.
  name: Webscale Networks Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List templates
    question: What templates are available to me?
  - id: postTemplates
    intent: Create a template
    question: How do I save a reusable template?
  - id: getTemplatesById
    intent: Read a template
    question: What content does a specific template hold?
  - id: patchTemplatesById
    intent: Update a template
    question: Can I change the content of an existing template?
  - id: deleteTemplatesById
    intent: Delete a template
    question: How do I remove a template I no longer use?
  phrasing_ops: 5
  slug: webscale-networks-templates-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The URL maps API from Webscale Networks — 2 operation(s) for url maps.
  name: Webscale Networks URL maps API
  phrasing_intents:
  - id: getUrlMaps
    intent: List URL maps
    question: Which URL maps are configured for my account?
  - id: postUrlMaps
    intent: Create a URL map
    question: How do I create a new URL map to route traffic to my backends?
  - id: getUrlMapsById
    intent: Get a URL map
    question: What are the entries of a specific URL map?
  - id: patchUrlMapsById
    intent: Update a URL map
    question: Can I change the entries of an existing URL map?
  - id: deleteUrlMapsById
    intent: Delete a URL map
    question: How do I delete a URL map I no longer use?
  phrasing_ops: 5
  slug: webscale-networks-url-maps-api
- baseURL: https://api.webscale.com/v2
  baseurl_source: declared
  description: The Users API from Webscale Networks — 13 operation(s) for users.
  name: Webscale Networks Users API
  phrasing_intents:
  - id: getUsers
    intent: List all users in the account
    question: Which users are in my Webscale account?
  - id: getUsersById
    intent: Get one user
    question: How do I look up a single user by ID?
  - id: patchUsersById
    intent: Update a user's profile
    question: How do I change a user's phone number or preferences?
  - id: getUsersByIdAccessKeys
    intent: List a user's access keys
    question: What access keys does a user have?
  - id: postUsersByIdAccessKeys
    intent: Create an access key for a user
    question: How do I issue a new bearer token for a user?
  - id: deleteUsersByUserIdAccessKeysById
    intent: Revoke a user's access key
    question: How do I revoke an access key a user no longer needs?
  - id: getUsersByIdAuthorization
    intent: Read a user's authorization
    question: What authorization does a user currently have?
  - id: postUsersByIdAuthorization
    intent: Authorize a user against another account
    question: How do I give a user access to an account they aren't in?
  phrasing_ops: 20
  slug: webscale-networks-users-api
artifact_total: 37
asyncapis:
- description: ''
  name: Webscale Networks Webhooks
  slug: webscale-networks-webhooks
common:
- group: other
  href: https://artifacts.apis.io/webscale-networks/capabilities/webscale-networks-capability-edges.yml
  title: Webscale Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/webscale-networks-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/webscale-networks/overlays/webscale-networks-webscale-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webscale-networks-webscale-apis-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/webscale-networks/security/webscale-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webscale-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webscale.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://control.webscale.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webscale.com/
- group: docs
  title: ''
  type: APIReference
  url: https://control.webscale.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webscale.com/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.webscale.com/support-managed-services/
- group: company
  title: ''
  type: Blog
  url: https://www.webscale.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webscale-networks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webscale.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://control.webscale.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webscale.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webscale.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.magemojo.com/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.webscale.com/sla/
- group: auth
  href: https://artifacts.apis.io/webscale-networks/security/webscale-networks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webscale-networks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webscale-networks/conformance/webscale-networks-conformance.yml
  title: ''
  type: Compliance
  url: conformance/webscale-networks-conformance.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/conformance/webscale-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webscale-networks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/webscale-networks/authentication/webscale-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webscale-networks-authentication.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/conventions/webscale-networks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webscale-networks-conventions.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/lifecycle/webscale-networks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webscale-networks-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/webscale-networks/changelog/webscale-networks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webscale-networks-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/webscale-networks/plans/webscale-networks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webscale-networks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/webscale-networks/rate-limits/webscale-networks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webscale-networks-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/webscale-networks/packages/webscale-networks-packages.yml
  title: ''
  type: Packages
  url: packages/webscale-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/webscale-networks/packages/webscale-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/webscale-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/webscale-networks/cli/webscale-networks-cli.yml
  title: ''
  type: CLI
  url: cli/webscale-networks-cli.yml
- group: agent
  href: https://artifacts.apis.io/webscale-networks/llms/webscale-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webscale-networks-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.webscale.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/webscale-networks/mcp/webscale-networks-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/webscale-networks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webscale-networks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/asyncapi/webscale-networks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webscale-networks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/data-model/webscale-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webscale-networks-data-model.yml
- group: design
  href: https://artifacts.apis.io/webscale-networks/errors/webscale-networks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webscale-networks-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/webscale-networks/terms/webscale-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webscale-networks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webscale-networks/privacy/webscale-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webscale-networks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webscale-networks/eligibility/webscale-networks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webscale-networks-eligibility.yml
created: '2026-09-04'
description: Webscale Networks is a commerce infrastructure and application delivery company that runs managed AWS cloud hosting, CDN, WAF and edge traffic control for Adobe Commerce, Magento, Shopware, WooCommerce and headless storefronts, layered with an agentic AI product line (Agentic Commerce OS) covering a customer data platform, AI segmentation and an AI shopping assistant. It absorbed edge-computing company Section.io in 2023 and the MageMojo/Stratus hosting business, and exposes the whole platform through the Webscale APIs — a RESTful v2 control-plane API covering applications, web controls, clusters, environments, servers, monitors, logs, metrics, files, secrets, tasks, SSH hosts, accounts, users, roles and access keys — documented with a public OpenAPI 3.0.3 description served from its own control console.
finops:
- has_sources: true
  method: derived
  name: Webscale Networks Finops
  primary_unit: subscription
  service_category: ''
  slug: webscale-networks-finops
  template: false
image: https://www.webscale.com/wp-content/uploads/2025/05/ws-logo.svg
layout: provider
modified: '2026-09-04'
name: Webscale Networks
nav: Providers
network: true
overview: 'Webscale Networks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, Address sets API, Application test API, and 22 more. Tagged areas include E-Commerce, Cloud Hosting, CDN, Application Delivery, and Web Application Firewall.


  The Webscale Networks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Webscale Networks'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 32 more developer resources.'
plans:
- name: Webscale Networks Plans Pricing
  plan_count: 3
  slug: webscale-networks-plans-pricing
- name: Webscale Networks Price Estimates
  plan_count: 0
  slug: webscale-networks-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Webscale Networks Rate Limits
  slug: webscale-networks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Webscale Networks API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 12
  slug: webscale-networks-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.29
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 62.1
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 66.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/webscale-networks/webscale-networks-2026-10-11T194627.png
security:
- kind: authentication
  name: Webscale Networks Authentication
  slug: webscale-networks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Webscale Networks Domain Security
  slug: webscale-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Webscale Networks Vulnerability Disclosure
  slug: webscale-networks-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Webscale Networks Trust Center
  slug: webscale-networks-trust-center
  summary_line: SOC 2 Type 2
skill_count: 2
skills:
- name: webscale-deploy-a-web-application
  slug: webscale-networks-deploy-a-web-application
  url: https://artifacts.apis.io/webscale-networks/skills/webscale-networks-deploy-a-web-application.md
- name: webscale-manage-edge-access-control
  slug: webscale-networks-manage-edge-access-control
  url: https://artifacts.apis.io/webscale-networks/skills/webscale-networks-manage-edge-access-control.md
slug: webscale-networks
tags:
- E-Commerce
- Cloud Hosting
- CDN
- Application Delivery
- Web Application Firewall
- Edge Computing
- Managed Hosting
- Infrastructure
- Magento
- Adobe Commerce
- Observability
website: https://www.webscale.com/
---
