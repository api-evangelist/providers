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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 1
  name: Teradata Agentic Access
  operation_count: 170
  slug: teradata-agentic-access
  summary_line: 170 operations · 93 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The API Info API from Teradata — 1 operation(s) for api info.
  name: Teradata API Info API
  phrasing_intents:
  - id: getApiInfo
    intent: Get the API version and status
    question: Which version of the QueryGrid API am I connected to?
  phrasing_ops: 1
  slug: teradata-api-info-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Configuration API from Teradata — 8 operation(s) for configuration.
  name: Teradata Configuration API
  phrasing_intents:
  - id: listDataCenters
    intent: List QueryGrid data centers
    question: Which data centers are configured in QueryGrid?
  - id: createDataCenter
    intent: Create a QueryGrid data center
    question: How do I add a new data center to QueryGrid?
  - id: listSystems
    intent: List QueryGrid systems
    question: Which systems are registered in QueryGrid?
  - id: createSystem
    intent: Register a system in QueryGrid
    question: How do I register a new system in QueryGrid?
  - id: listBridges
    intent: List QueryGrid bridges
    question: Which bridges connect systems in QueryGrid?
  - id: createBridge
    intent: Create a bridge between QueryGrid systems
    question: How do I create a bridge between two systems?
  - id: listConnectors
    intent: List QueryGrid connectors
    question: Which connectors are configured for system integration?
  - id: createConnector
    intent: Create a connector for QueryGrid integration
    question: How do I create a connector for a system?
  phrasing_ops: 16
  slug: teradata-configuration-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Issues API from Teradata — 1 operation(s) for issues.
  name: Teradata Issues API
  phrasing_intents:
  - id: listIssues
    intent: List QueryGrid issues
    question: What issues are currently open across my QueryGrid environment?
  - id: createOrUpdateIssue
    intent: Create or update a QueryGrid issue
    question: How do I log a new issue in QueryGrid Manager?
  - id: deleteIssuesById
    intent: Delete a QueryGrid issue
    question: How do I clear an old issue from QueryGrid Manager?
  - id: getIssuesById
    intent: Get a QueryGrid issue by id
    question: What does a specific QueryGrid issue say?
  phrasing_ops: 4
  slug: teradata-issues-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Managers API from Teradata — 1 operation(s) for managers.
  name: Teradata Managers API
  phrasing_intents:
  - id: listManagers
    intent: List QueryGrid managers
    question: Which QueryGrid manager instances are registered?
  - id: deleteManagersById
    intent: Delete a QueryGrid manager
    question: Can I remove a manager instance by ID?
  - id: getManagersById
    intent: Get a QueryGrid manager
    question: How do I look up one manager by its ID?
  phrasing_ops: 3
  slug: teradata-managers-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Nodes API from Teradata — 1 operation(s) for nodes.
  name: Teradata Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List nodes in a QueryGrid system
    question: Which nodes are up in my QueryGrid cluster?
  - id: deleteNodes
    intent: Bulk delete nodes
    question: How do I remove several nodes from a cluster at once?
  - id: deleteNodeById
    intent: Delete a node by ID
    question: How do I remove a single node from a cluster?
  - id: getNodeById
    intent: Get a node by ID
    question: What are the details of a specific node?
  - id: getLastWatchDogHeartbeat
    intent: Get a node's watchdog heartbeat
    question: When did a node last report in to the watchdog?
  phrasing_ops: 5
  slug: teradata-nodes-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Operations API from Teradata — 3 operation(s) for operations.
  name: Teradata Operations API
  phrasing_intents:
  - id: runDiagnosticCheck
    intent: Run a diagnostic check on systems
    question: Can I run a diagnostic check on a specific system?
  - id: autoInstallNodes
    intent: Automatically install software on nodes
    question: Can I auto-install a software version on nodes?
  - id: importSystem
    intent: Import a system configuration from another environment
    question: Can I import a system configuration from another QueryGrid environment?
  phrasing_ops: 3
  slug: teradata-operations-api
- baseURL: https://vantage.teradata.com/api/query/v1
  baseurl_source: contract
  description: The Queries API from Teradata — 2 operation(s) for queries.
  name: Teradata Queries API
  phrasing_intents:
  - id: executeQuery
    intent: Execute a SQL query on Vantage
    question: How do I run a SQL query against a Vantage system?
  - id: listQueries
    intent: List queries across connected systems
    question: Which queries have I submitted across my connected systems?
  - id: getQueryStatus
    intent: Get a submitted query's status and results
    question: Has my submitted query finished, and what did it return?
  - id: cancelQuery
    intent: Cancel a running query
    question: How do I stop a query that is still running?
  - id: getQueriesById
    intent: Get a query summary by id
    question: What is the summary of a specific query I submitted?
  - id: getQueriesByIdDetails
    intent: Get detailed results of a query
    question: Can I see the detailed results of a query I already ran?
  phrasing_ops: 6
  slug: teradata-queries-api
- baseURL: https://vantage.teradata.com/api/query/v1
  baseurl_source: contract
  description: The Sessions API from Teradata — 2 operation(s) for sessions.
  name: Teradata Sessions API
  phrasing_intents:
  - id: createSession
    intent: Open a query session on Vantage
    question: How do I start a new query session on a Vantage system?
  - id: getSession
    intent: Get a query session's details
    question: What are the details of a query session I opened?
  - id: deleteSession
    intent: Close a query session
    question: How do I close a query session when I'm done?
  phrasing_ops: 3
  slug: teradata-sessions-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Software API from Teradata — 1 operation(s) for software.
  name: Teradata Software API
  phrasing_intents:
  - id: listSoftware
    intent: List software packages and JDBC drivers
    question: Which software packages and JDBC drivers are available to upload?
  - id: postSoftware
    intent: Upload a software package
    question: How do I upload a new software package to QueryGrid Manager?
  - id: getSoftwareJdbcDriver
    intent: List all JDBC driver software
    question: What JDBC driver software packages have been uploaded?
  - id: postSoftwareJdbcDriver
    intent: Upload a JDBC driver
    question: How do I upload a JDBC driver file for QueryGrid Manager?
  - id: getSoftwareJdbcDriverByJdbcDriverName
    intent: Get a JDBC driver by name
    question: How do I look up a JDBC driver by its name?
  - id: deleteSoftwareJdbcDriverById
    intent: Delete a JDBC driver by ID
    question: How do I remove a JDBC driver software package?
  - id: deleteSoftwareById
    intent: Delete a software package by ID
    question: How do I remove a software package?
  - id: getSoftwareById
    intent: Get a software package by ID
    question: How do I look up a software package by its ID?
  phrasing_ops: 10
  slug: teradata-software-api
- baseURL: https://vantage.teradata.com/api/query/v1
  baseurl_source: contract
  description: The Systems API from Teradata — 1 operation(s) for systems.
  name: Teradata Systems API
  phrasing_intents:
  - id: listQuerySystems
    intent: List Vantage systems for queries
    question: Which Vantage systems can I run queries against?
  phrasing_ops: 1
  slug: teradata-systems-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: The Users API from Teradata — 1 operation(s) for users.
  name: Teradata Users API
  phrasing_intents:
  - id: listUsers
    intent: List QueryGrid users and roles
    question: Which users exist in QueryGrid and what roles do they have?
  - id: postUsers
    intent: Create a QueryGrid user
    question: How do I create a new user account in QueryGrid?
  - id: deleteUsersByUsername
    intent: Delete a QueryGrid user
    question: How do I delete a QueryGrid user account?
  - id: getUsersByUsername
    intent: Get a QueryGrid user
    question: What role mappings does a specific QueryGrid user have?
  - id: putUsersByUsername
    intent: Update a QueryGrid user
    question: How do I change a QueryGrid user's password?
  phrasing_ops: 5
  slug: teradata-users-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage bridges used for routing QueryGrid communication between systems without direct connectivity
  name: Teradata Config - Bridges API
  phrasing_intents:
  - id: getConfigBridges
    intent: List QueryGrid bridges
    question: Which QueryGrid bridges are configured in my QueryGrid Manager?
  - id: postConfigBridges
    intent: Create a QueryGrid bridge
    question: How do I create a new QueryGrid bridge to connect two systems?
  - id: deleteConfigBridgesById
    intent: Delete a QueryGrid bridge
    question: How do I remove a QueryGrid bridge I no longer need?
  - id: getConfigBridgesById
    intent: Get a QueryGrid bridge
    question: What system and nodes does a specific QueryGrid bridge use?
  - id: putConfigBridgesById
    intent: Update a QueryGrid bridge
    question: How do I rename an existing QueryGrid bridge?
  phrasing_ops: 5
  slug: teradata-config-bridges-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage communication policies that define how data is transferred between systems
  name: Teradata Config - Communication Policies API
  phrasing_intents:
  - id: getConfigCommPolicies
    intent: List communication policies
    question: What communication policies are configured for QueryGrid?
  - id: postConfigCommPolicies
    intent: Create a communication policy
    question: How do I create a new communication policy for QueryGrid?
  - id: deleteConfigCommPoliciesById
    intent: Delete a communication policy
    question: How do I delete a communication policy?
  - id: getConfigCommPoliciesById
    intent: Get a communication policy
    question: What settings does a particular communication policy have?
  - id: patchConfigCommPoliciesById
    intent: Rename or redescribe a communication policy
    question: Can I rename a communication policy without touching its settings?
  - id: getConfigCommPoliciesByIdActive
    intent: Get the active communication policy version
    question: Which version of a communication policy is currently active?
  - id: patchConfigCommPoliciesByIdActive
    intent: Activate a pending or previous policy version
    question: How do I activate a pending communication policy version?
  - id: putConfigCommPoliciesByIdActive
    intent: Set the active communication policy version
    question: How do I activate a pending or previous policy version?
  phrasing_ops: 13
  slug: teradata-config-communication-policies-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage connectors that connect data sources to the QueryGrid Fabric
  name: Teradata Config - Connectors API
  phrasing_intents:
  - id: getConfigConnectors
    intent: List all QueryGrid connectors
    question: Which QueryGrid connectors are configured?
  - id: postConfigConnectors
    intent: Create a QueryGrid connector
    question: How do I add a new connector to QueryGrid?
  - id: deleteConfigConnectorsById
    intent: Delete a QueryGrid connector
    question: How do I remove a connector I no longer use?
  - id: getConfigConnectorsById
    intent: Get a QueryGrid connector
    question: What software and version does a specific connector use?
  - id: patchConfigConnectorsById
    intent: Rename or redescribe a connector
    question: Can I rename a connector without recreating it?
  - id: getConfigConnectorsByIdActive
    intent: Get a connector's active version
    question: Which version of a connector is currently active?
  - id: patchConfigConnectorsByIdActive
    intent: Activate a pending or previous connector version
    question: How do I promote a pending connector version to active?
  - id: putConfigConnectorsByIdActive
    intent: Activate a connector version
    question: How do I activate a new connector version?
  phrasing_ops: 14
  slug: teradata-config-connectors-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage data centers (a.k.a regions) where QueryGrid software is deployed
  name: Teradata Config - Data Centers API
  phrasing_intents:
  - id: getConfigDatacenters
    intent: List QueryGrid data centers
    question: Which data centers are configured in QueryGrid?
  - id: postConfigDatacenters
    intent: Create a QueryGrid data center
    question: How do I add a new data center to QueryGrid?
  - id: deleteConfigDatacentersById
    intent: Delete a QueryGrid data center
    question: How do I remove a data center from QueryGrid?
  - id: getConfigDatacentersById
    intent: Get a QueryGrid data center
    question: What are the details of one data center?
  - id: putConfigDatacentersById
    intent: Update a QueryGrid data center
    question: How do I rename an existing data center?
  phrasing_ops: 5
  slug: teradata-config-data-centers-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage fabrics responsible for QueryGrid inter-node communication
  name: Teradata Config - Fabrics API
  phrasing_intents:
  - id: getConfigFabrics
    intent: List QueryGrid fabrics
    question: Which QueryGrid fabrics are configured?
  - id: postConfigFabrics
    intent: Create a QueryGrid fabric
    question: How do I create a new QueryGrid fabric?
  - id: deleteConfigFabricsById
    intent: Delete a QueryGrid fabric
    question: How do I delete a QueryGrid fabric?
  - id: getConfigFabricsById
    intent: Get a QueryGrid fabric
    question: What are the details of one QueryGrid fabric?
  - id: patchConfigFabricsById
    intent: Rename or redescribe a fabric
    question: Can I rename an existing QueryGrid fabric?
  - id: getConfigFabricsByIdActive
    intent: Get a fabric's active version
    question: What is the active version of a QueryGrid fabric?
  - id: patchConfigFabricsByIdActive
    intent: Activate a pending or previous fabric version
    question: Can I activate a pending fabric version without replacing it?
  - id: putConfigFabricsByIdActive
    intent: Activate a fabric version as active
    question: How do I activate a pending or previous fabric version?
  phrasing_ops: 13
  slug: teradata-config-fabrics-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage links that enable connectivity between connectors
  name: Teradata Config - Links API
  phrasing_intents:
  - id: getConfigLinks
    intent: List QueryGrid fabric links
    question: Which QueryGrid fabric links are configured?
  - id: postConfigLinks
    intent: Create a QueryGrid fabric link
    question: How do I create a new fabric link between QueryGrid fabrics?
  - id: deleteConfigLinksById
    intent: Delete a QueryGrid fabric link
    question: How do I delete a QueryGrid fabric link?
  - id: getConfigLinksById
    intent: Get a QueryGrid fabric link
    question: What are the settings of one QueryGrid fabric link?
  - id: patchConfigLinksById
    intent: Rename or redescribe a QueryGrid link
    question: Can I change just the name or description of a QueryGrid link?
  - id: getConfigLinksByIdActive
    intent: Get the active version of a link
    question: What is the active configuration of a QueryGrid link?
  - id: patchConfigLinksByIdActive
    intent: Activate a pending or previous link version
    question: Can I activate a pending or previous link version without replacing it?
  - id: putConfigLinksByIdActive
    intent: Activate a pending or previous link version
    question: How do I activate a pending or previous version of a QueryGrid link?
  phrasing_ops: 13
  slug: teradata-config-links-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage network rules that determine the network interfaces to use for communications
  name: Teradata Config - Networks API
  phrasing_intents:
  - id: getConfigNetworks
    intent: List QueryGrid network configurations
    question: Which QueryGrid networks are configured for my QueryGrid Manager?
  - id: postConfigNetworks
    intent: Create a QueryGrid network configuration
    question: How do I create a new network configuration for QueryGrid?
  - id: deleteConfigNetworksById
    intent: Delete a QueryGrid network configuration
    question: How do I delete a QueryGrid network configuration?
  - id: getConfigNetworksById
    intent: Get a QueryGrid network configuration
    question: What are the details of one QueryGrid network configuration?
  - id: patchConfigNetworksById
    intent: Rename or redescribe a QueryGrid network
    question: Can I rename an existing QueryGrid network configuration?
  - id: getConfigNetworksByIdActive
    intent: Get the active version of a network
    question: What is the active version of a QueryGrid network configuration?
  - id: patchConfigNetworksByIdActive
    intent: Activate a pending or previous network version
    question: How do I activate a pending network version?
  - id: putConfigNetworksByIdActive
    intent: Replace the active network version
    question: How do I replace the active version of a QueryGrid network?
  phrasing_ops: 13
  slug: teradata-config-networks-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage virtual IPs associated with nodes
  name: Teradata Config - Node Virtual IPs API
  phrasing_intents:
  - id: getConfigNodeVirtualIps
    intent: List node virtual IP configurations
    question: Which virtual IP addresses are configured for my QueryGrid nodes?
  - id: deleteConfigNodeVirtualIpsById
    intent: Delete a node virtual IP configuration
    question: Can I remove a virtual IP configuration from a node?
  - id: getConfigNodeVirtualIpsById
    intent: Get one node virtual IP configuration
    question: What virtual IPs are assigned to a specific node?
  - id: putConfigNodeVirtualIpsById
    intent: Set a node's virtual IP addresses
    question: How do I assign virtual IP addresses to a QueryGrid node?
  phrasing_ops: 4
  slug: teradata-config-node-virtual-ips-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Manage the systems or platforms associated with QueryGrid connectors
  name: Teradata Config - Systems API
  phrasing_intents:
  - id: getConfigSystems
    intent: List QueryGrid systems
    question: Which QueryGrid systems are configured?
  - id: postConfigSystems
    intent: Create a QueryGrid system
    question: How do I add a new Hadoop cluster as a QueryGrid system?
  - id: deleteConfigSystemsById
    intent: Delete a QueryGrid system
    question: How do I remove a QueryGrid system?
  - id: getConfigSystemsById
    intent: Get a QueryGrid system
    question: What software version and proxy settings does one system have?
  - id: putConfigSystemsById
    intent: Update a QueryGrid system
    question: How do I change the software version of an existing QueryGrid system?
  phrasing_ops: 5
  slug: teradata-config-systems-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Map initiator user and roles to target user and roles
  name: Teradata Config - User/Role Mappings API
  phrasing_intents:
  - id: getConfigUserMappings
    intent: List user mappings
    question: Which local-to-remote user mappings are configured for QueryGrid?
  - id: postConfigUserMappings
    intent: Create a user mapping
    question: How do I map local users to remote users for QueryGrid?
  - id: deleteConfigUserMappingsById
    intent: Delete a user mapping
    question: How do I remove a user mapping?
  - id: getConfigUserMappingsById
    intent: Get a user mapping
    question: What local and remote users does a user mapping map?
  - id: putConfigUserMappingsById
    intent: Update a user mapping
    question: How do I change the user mapping of an existing user mapping?
  phrasing_ops: 5
  slug: teradata-config-user-role-mappings-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Register a new data source to QueryGrid Manager
  name: Teradata Operations - Add Data Source API
  phrasing_intents:
  - id: postOperationsDatasource
    intent: Create a QueryGrid data source
    question: How do I add a new Hadoop or Teradata system to QueryGrid?
  phrasing_ops: 1
  slug: teradata-operations-add-data-source-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Bulk delete nodes or issues
  name: Teradata Operations - Bulk Delete API
  phrasing_intents:
  - id: postOperationsBulkDelete
    intent: Bulk delete QueryGrid configuration objects
    question: How do I delete several QueryGrid configuration objects at once?
  phrasing_ops: 1
  slug: teradata-operations-bulk-delete-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Create a foreign server for a given link
  name: Teradata Operations - Create Foreign Server API
  phrasing_intents:
  - id: postCreateForeignServer
    intent: Create a foreign server for a link
    question: How do I create a foreign server for a QueryGrid link?
  - id: getConnectorCFSDiagnosticCheckById
    intent: Check a foreign server creation diagnostic
    question: Did the foreign server creation diagnostic pass?
  phrasing_ops: 2
  slug: teradata-operations-create-foreign-server-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Generate node registration zip file for a given datasource
  name: Teradata Operations - Data Source Registration File API
  phrasing_intents:
  - id: getOperationsDatasourceRegistration
    intent: Generate a node registration zip for a data source
    question: How do I generate a zip file for registering a new data source node?
  phrasing_ops: 1
  slug: teradata-operations-data-source-registration-file-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Start and monitor diagnostic check and connector install operations
  name: Teradata Operations - Diagnostic Checks / Connector Install API
  phrasing_intents:
  - id: postDiagnosticCheck
    intent: Run a connector install or diagnostic check
    question: How do I install a QueryGrid connector through the manager?
  - id: deleteDiagnosticCheckById
    intent: Abort a connector install or bandwidth check
    question: Can I stop a bandwidth diagnostic check?
  - id: getDiagnosticCheckById
    intent: Check a connector install or diagnostic check
    question: Has my connector install finished?
  phrasing_ops: 3
  slug: teradata-operations-diagnostic-checks-connector-install-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Disable system alerts for a specific system and issue type
  name: Teradata Operations - Disable System Alerts API
  phrasing_intents:
  - id: postDisableSystemAlerts
    intent: Disable system alerts for an issue type
    question: How do I stop system alerts for a specific problem type?
  phrasing_ops: 1
  slug: teradata-operations-disable-system-alerts-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Import a system from a different QueryGrid Manager cluster
  name: Teradata Operations - Import System API
  phrasing_intents:
  - id: postImportSystem
    intent: Import a remote QueryGrid Manager system
    question: How do I import a remote QueryGrid Manager cluster into my cluster?
  - id: getImportSystemDiagnosticCheckById
    intent: Check ADD_CLUSTER issues for an import
    question: What ADD_CLUSTER diagnostic issues were found when importing a cluster?
  phrasing_ops: 2
  slug: teradata-operations-import-system-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Automate install and registration of nodes with QueryGrid Manager
  name: Teradata Operations - Nodes Auto Install API
  phrasing_intents:
  - id: postNodeAutoInstall
    intent: Install QueryGrid nodes automatically
    question: How do I install QueryGrid nodes on new hosts automatically?
  - id: deleteNodeAutoInstallById
    intent: Abort an auto-install operation
    question: How do I stop an automatic node installation that is still running?
  - id: postNodeAutoInstallById
    intent: Check an auto-install operation's status
    question: Has my automatic node installation finished?
  phrasing_ops: 3
  slug: teradata-operations-nodes-auto-install-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Download config file needed for manual install and registration of nodes with QueryGrid Manager
  name: Teradata Operations - Nodes Manual Install API
  phrasing_intents:
  - id: postNodeManualInstall
    intent: Install the QueryGrid node package manually
    question: How do I install the QueryGrid node package on a host manually?
  phrasing_ops: 1
  slug: teradata-operations-nodes-manual-install-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Generate private link template file for a given cloud platform
  name: Teradata Operations - Private Link Template API
  phrasing_intents:
  - id: getOperationsPrivatelinkTemplate
    intent: Generate a private link template file
    question: How do I generate a private link template file for my cloud platform?
  phrasing_ops: 1
  slug: teradata-operations-private-link-template-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Register current system nodes to remote lake system
  name: Teradata Operations - Register Remote Lake System API
  phrasing_intents:
  - id: postRegisterRemoteLakeSystem
    intent: Register nodes to a remote lake system
    question: How do I register my current system nodes to a remote lake system?
  phrasing_ops: 1
  slug: teradata-operations-register-remote-lake-system-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Estimate memory needed for QueryGrid operations
  name: Teradata Operations - Shared Memory Estimator API
  phrasing_intents:
  - id: postSharedMemoryEstimator
    intent: Estimate shared memory needed for QueryGrid
    question: How much shared memory does QueryGrid need for my connector concurrency?
  phrasing_ops: 1
  slug: teradata-operations-shared-memory-estimator-api
- baseURL: https://querygrid.teradata.com/api/v1
  baseurl_source: declared
  description: Generate support archive for a Manager, System, Node, Query, or Bandwidth Tests issues
  name: Teradata Support Archive API
  phrasing_intents:
  - id: getSupportArchiveManager
    intent: Generate a QueryGrid Manager support archive
    question: How do I create a support archive with QueryGrid Manager logs?
  - id: getSupportArchiveQuery
    intent: Generate a query support archive
    question: How do I get support information for a specific query?
  - id: getSupportArchiveConfig
    intent: Generate a config support archive
    question: How do I collect the QueryGrid Manager configuration?
  - id: getSupportArchiveNode
    intent: Generate a node support archive
    question: How do I collect node logs for troubleshooting?
  - id: getSupportArchiveDiagnosticCheck
    intent: Generate a diagnostic check support archive
    question: How do I get support information for a diagnostic check?
  phrasing_ops: 5
  slug: teradata-support-archive-api
arazzos:
- description: Pick a software version, trigger an automated node install, then verify the nodes.
  name: Teradata Auto-Install Node Software
  slug: teradata-auto-install-node-software-workflow
- description: Create a data fabric, attach a network, and apply a communication policy.
  name: Teradata Build a Data Fabric
  slug: teradata-build-data-fabric-workflow
- description: Submit a query, check whether it is still running, and cancel it if so.
  name: Teradata Cancel a Running Query
  slug: teradata-cancel-running-query-workflow
- description: Import a system from a remote QueryGrid manager, confirm it landed, and diagnose its connectivity.
  name: Teradata Import and Verify a Remote System
  slug: teradata-import-and-verify-system-workflow
- description: Submit a SQL query, poll its status until it completes, then branch on success or failure.
  name: Teradata Submit Query and Poll for Results
  slug: teradata-poll-query-results-workflow
- description: Register a system, create a connector for it, then link it into a fabric.
  name: Teradata Provision a Cross-System Link
  slug: teradata-provision-cross-system-link-workflow
- description: Create a data center, register a system inside it, then bridge it to an existing system.
  name: Teradata Register a System in a New Data Center
  slug: teradata-register-system-in-datacenter-workflow
- description: Confirm the manager API is running, list open issues, and branch to inspect managers when issues exist.
  name: Teradata Review QueryGrid Environment Health
  slug: teradata-review-environment-health-workflow
- description: List configured systems, run a connectivity diagnostic, then branch on the result.
  name: Teradata Run a Connectivity Diagnostic
  slug: teradata-run-connectivity-diagnostic-workflow
- description: Pick an available Vantage system, open a session, run a SQL query, and close the session.
  name: Teradata Run Query in a Session
  slug: teradata-run-query-session-workflow
- description: Create a query session, verify it is active, then close it.
  name: Teradata Session Lifecycle
  slug: teradata-session-lifecycle-workflow
artifact_total: 142
collections:
- collection_type: postman
  name: Teradata Query Service API
  slug: postman-teradata-query-service-api
- collection_type: postman
  name: Teradata QueryGrid Manager API
  slug: postman-teradata-querygrid-manager-api
- collection_type: open
  name: Teradata Query Service API Info API
  slug: open-teradata-api-info-api
- collection_type: open
  name: Teradata Query Service API Info Configuration API
  slug: open-teradata-configuration-api
- collection_type: open
  name: Teradata Query Service API Info Issues API
  slug: open-teradata-issues-api
- collection_type: open
  name: Teradata Query Service API Info Managers API
  slug: open-teradata-managers-api
- collection_type: open
  name: Teradata Query Service API Info Nodes API
  slug: open-teradata-nodes-api
- collection_type: open
  name: Teradata Query Service API Info Operations API
  slug: open-teradata-operations-api
- collection_type: open
  name: Teradata Query Service API Info Queries API
  slug: open-teradata-queries-api
- collection_type: open
  name: Teradata Query Service API Info Sessions API
  slug: open-teradata-sessions-api
- collection_type: open
  name: Teradata Query Service API Info Software API
  slug: open-teradata-software-api
- collection_type: open
  name: Teradata Query Service API Info Systems API
  slug: open-teradata-systems-api
- collection_type: open
  name: Teradata Query Service API Info Users API
  slug: open-teradata-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/teradata/plans/teradata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teradata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teradata/rate-limits/teradata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teradata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teradata/finops/teradata-finops.yml
  title: ''
  type: FinOps
  url: finops/teradata-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.teradata.com/
- group: agent
  href: https://artifacts.apis.io/teradata/agentic-access/teradata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teradata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teradata/security/teradata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teradata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teradata/authentication/teradata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teradata-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/teradata/overview
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-auto-install-node-software-workflow.yml
  title: Teradata Auto-Install Node Software
  type: Arazzo
  url: arazzo/teradata-auto-install-node-software-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-build-data-fabric-workflow.yml
  title: Teradata Build a Data Fabric
  type: Arazzo
  url: arazzo/teradata-build-data-fabric-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-cancel-running-query-workflow.yml
  title: Teradata Cancel a Running Query
  type: Arazzo
  url: arazzo/teradata-cancel-running-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-import-and-verify-system-workflow.yml
  title: Teradata Import and Verify a Remote System
  type: Arazzo
  url: arazzo/teradata-import-and-verify-system-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-poll-query-results-workflow.yml
  title: Teradata Submit Query and Poll for Results
  type: Arazzo
  url: arazzo/teradata-poll-query-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-provision-cross-system-link-workflow.yml
  title: Teradata Provision a Cross-System Link
  type: Arazzo
  url: arazzo/teradata-provision-cross-system-link-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-register-system-in-datacenter-workflow.yml
  title: Teradata Register a System in a New Data Center
  type: Arazzo
  url: arazzo/teradata-register-system-in-datacenter-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-review-environment-health-workflow.yml
  title: Teradata Review QueryGrid Environment Health
  type: Arazzo
  url: arazzo/teradata-review-environment-health-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-run-connectivity-diagnostic-workflow.yml
  title: Teradata Run a Connectivity Diagnostic
  type: Arazzo
  url: arazzo/teradata-run-connectivity-diagnostic-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-run-query-session-workflow.yml
  title: Teradata Run Query in a Session
  type: Arazzo
  url: arazzo/teradata-run-query-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/teradata/arazzo/teradata-session-lifecycle-workflow.yml
  title: Teradata Session Lifecycle
  type: Arazzo
  url: arazzo/teradata-session-lifecycle-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teradata
- group: start
  title: ''
  type: Portal
  url: https://developer.teradata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teradata.com
- group: start
  title: ''
  type: GettingStarted
  url: https://quickstarts.teradata.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Teradata
- group: operate
  title: ''
  type: Support
  url: https://support.teradata.com
- group: company
  title: ''
  type: Blog
  url: https://www.teradata.com/blog
- group: learn
  title: ''
  type: Training
  url: https://www.teradata.com/University
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teradata.com/Legal/Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teradata.com/Legal/Privacy
- group: build
  title: Python SQL Driver
  type: SDKs
  url: https://pypi.org/project/teradatasql/
- group: build
  title: Node.js SQL Driver
  type: SDKs
  url: https://www.npmjs.com/package/teradatasql
- group: build
  title: R SQL Driver
  type: SDKs
  url: https://github.com/Teradata/r-driver
- group: build
  title: Rust API
  type: SDKs
  url: https://github.com/Teradata/teradatarustapi
- group: build
  title: Go SQL Driver
  type: SDKs
  url: https://github.com/Teradata/gosql-driver
- group: build
  title: JDBC Driver
  type: SDKs
  url: https://github.com/Teradata/jdbc-driver
- group: build
  title: VS Code SQL Extension
  type: CLI
  url: https://github.com/Teradata/teradata-vscode-sql-extension
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/Teradata/teradata-mcp-server
- group: build
  title: QueryGrid MCP Server
  type: Tools
  url: https://github.com/Teradata/teradata-qg-mcp-server
- group: design
  href: https://artifacts.apis.io/teradata/rules/teradata-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/teradata-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/teradata/vocabulary/teradata-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/teradata-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.teradata.com/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Teradata/teradata-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.teradata.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/teradata/terms/teradata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teradata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teradata/privacy/teradata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teradata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teradata/eligibility/teradata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teradata-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/teradata/data-license/teradata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/teradata-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teradata/teradata-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teradata/ai-native-data-products
created: '2026-04-18'
description: Teradata provides enterprise analytics and data management solutions. The Teradata VantageCloud platform delivers connected multi-cloud data analytics with capabilities for data warehousing, advanced analytics, and machine learning at scale. Teradata offers REST APIs for managing QueryGrid data fabric connections, running SQL queries, and administering platform resources.
examples:
- key_count: 5
  name: Query Service Api Query Result Example
  slug: query-service-api-query-result-example
- key_count: 5
  name: Query Service Api Session Example
  slug: query-service-api-session-example
- key_count: 5
  name: Querygrid Manager Api Issue Example
  slug: querygrid-manager-api-issue-example
- key_count: 6
  name: Querygrid Manager Api Node Example
  slug: querygrid-manager-api-node-example
- key_count: 6
  name: Querygrid Manager Api System Example
  slug: querygrid-manager-api-system-example
features:
- description: Cloud-native analytics platform available on AWS, Azure, and Google Cloud.
  name: VantageCloud
- description: Advanced analytics engine with machine learning, graph analytics, and AI capabilities built into Vantage.
  name: ClearScape Analytics
- description: Data fabric for multi-system analytics enabling queries across Teradata, Hadoop, Spark, and cloud object storage.
  name: QueryGrid
- description: Model lifecycle management for deploying, monitoring, and governing machine learning models.
  name: ModelOps
- description: On-demand AI and ML engine for exploratory analytics without infrastructure management.
  name: AI Unlimited
- description: Support for Apache Iceberg and open table formats for lakehouse analytics.
  name: Open Table Formats
finops:
- has_sources: false
  method: generated
  name: Teradata Finops
  primary_unit: request
  service_category: API
  slug: teradata-finops
  template: true
image: /assets/icons/teradata.png
integrations:
- description: dbt adapter for Teradata Vantage enabling data transformations using dbt workflows.
  name: dbt
- description: Airflow provider for orchestrating Teradata data pipeline workflows.
  name: Apache Airflow
- description: Dagster integration for Teradata data orchestration and observability.
  name: Dagster
- description: Airbyte connector for ELT data pipelines to and from Teradata.
  name: Airbyte
- description: Fivetran destination connector for automated data loading into Teradata.
  name: Fivetran
- description: MuleSoft connector for integrating Teradata with enterprise application networks.
  name: MuleSoft
- description: Dataiku plugin for running analytics within the Teradata Vantage environment.
  name: Dataiku
- description: LangChain integration for using Teradata as a vector store and data source in AI applications.
  name: LangChain
- description: Teradata support for Apache Iceberg open table format for lakehouse analytics.
  name: Apache Iceberg
json_schemas:
- name: QueryResult
  property_count: 6
  slug: query-service-api-query-result
- name: Session
  property_count: 5
  slug: query-service-api-session
- name: ApiInfo
  property_count: 3
  slug: querygrid-manager-api-api-info
- name: Bridge
  property_count: 5
  slug: querygrid-manager-api-bridge
- name: Connector
  property_count: 5
  slug: querygrid-manager-api-connector
- name: DataCenter
  property_count: 4
  slug: querygrid-manager-api-data-center
- name: Issue
  property_count: 5
  slug: querygrid-manager-api-issue
- name: Node
  property_count: 6
  slug: querygrid-manager-api-node
- name: System
  property_count: 6
  slug: querygrid-manager-api-system
- name: AutoInstallRequest
  property_count: 2
  slug: teradata-auto-install-request
- name: AutoInstallResponse
  property_count: 3
  slug: teradata-auto-install-response
- name: Bridge
  property_count: 5
  slug: teradata-bridge
- name: CommPolicy
  property_count: 5
  slug: teradata-comm-policy
- name: Connector
  property_count: 5
  slug: teradata-connector
- name: DiagnosticCheckRequest
  property_count: 3
  slug: teradata-diagnostic-check-request
- name: DiagnosticCheckResponse
  property_count: 3
  slug: teradata-diagnostic-check-response
- name: Fabric
  property_count: 4
  slug: teradata-fabric
- name: ImportSystemRequest
  property_count: 2
  slug: teradata-import-system-request
- name: ImportSystemResponse
  property_count: 3
  slug: teradata-import-system-response
- name: Issue
  property_count: 5
  slug: teradata-issue
- name: Link
  property_count: 6
  slug: teradata-link
- name: Manager
  property_count: 5
  slug: teradata-manager
- name: Node
  property_count: 6
  slug: teradata-node
- name: post-datasource
  property_count: 29
  slug: teradata-post-datasource
- name: post-link
  property_count: 19
  slug: teradata-post-link
- name: query-details
  property_count: 0
  slug: teradata-query-details
- name: QueryRequest
  property_count: 4
  slug: teradata-query-request
- name: QueryResult
  property_count: 6
  slug: teradata-query-result
- name: query-summary
  property_count: 0
  slug: teradata-query-summary
- name: QuerySystem
  property_count: 4
  slug: teradata-query-system
- name: SessionRequest
  property_count: 3
  slug: teradata-session-request
- name: Session
  property_count: 5
  slug: teradata-session
- name: Software
  property_count: 3
  slug: teradata-software
- name: system
  property_count: 23
  slug: teradata-system
- name: User
  property_count: 2
  slug: teradata-user
- name: watchdog-heartbeat
  property_count: 15
  slug: teradata-watchdog-heartbeat
json_structures:
- name: Query Service Api Query Result Structure
  property_count: 6
  slug: query-service-api-query-result-structure
- name: Query Service Api Session Structure
  property_count: 5
  slug: query-service-api-session-structure
- name: Querygrid Manager Api Issue Structure
  property_count: 5
  slug: querygrid-manager-api-issue-structure
- name: Querygrid Manager Api Node Structure
  property_count: 6
  slug: querygrid-manager-api-node-structure
- name: Querygrid Manager Api System Structure
  property_count: 6
  slug: querygrid-manager-api-system-structure
jsonld:
- class_count: 120
  name: Teradata Context
  property_count: 282
  slug: teradata-context
- class_count: 4
  name: Teradata Query Service Api Context
  property_count: 13
  slug: teradata-query-service-api-context
- class_count: 15
  name: Teradata Querygrid Manager Api Context
  property_count: 23
  slug: teradata-querygrid-manager-api-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Teradata
nav: Providers
network: true
overview: 'Teradata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including API Info API, Configuration API, Issues API, and 31 more. Tagged areas include Analytics, Cloud, Data Management, Data Warehousing, and Database.


  The Teradata catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Teradata''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, engineering blog, training material, and 42 more developer resources.'
plans:
- name: Teradata Plans Pricing
  plan_count: 3
  slug: teradata-plans-pricing
press:
- date: ''
  title: Teradata Named a Leader in Data Fabric Platforms, Q4 2025 Analyst Evaluation
  url: https://www.teradata.com/press-releases/2026/leader-in-data-fabric-platforms
- date: ''
  title: Teradata Named a Leader in Nucleus Research 2026 DSML Platform Technology Value Matrix
  url: https://www.teradata.com/press-releases/2026/leader-in-nucleus-research-2026
- date: ''
  title: Teradata to Present at Upcoming Investor Conferences
  url: https://www.teradata.com/press-releases/2025/teradata-investor-conference
- date: ''
  title: Teradata Enables AI Agents to Autonomously Process Text, Images, and Audio at Enterprise Scale
  url: https://www.teradata.com/press-releases/2026/teradata-enables-ai-agents
- date: ''
  title: Teradata Announces 2025 Fourth Quarter and Full-Year Earnings Release Date
  url: https://www.teradata.com/press-releases/2026/teradata-announces-2025-fourth-quarter-and-full-year-earnings-release-date
- date: ''
  title: Teradata AI Services Deliver Production-Ready Agentic Use Cases that Drive Measurable Business Impact
  url: https://www.teradata.com/press-releases/2025/teradata-ai-services-deliver-production-ready-agentic-use-cases
- date: ''
  title: Teradata Delivers Autonomous Knowledge and Data Sovereignty Without Compromise
  url: https://www.teradata.com/press-releases/2026/autonomous-knowledge-and-data-sovereignty
- date: ''
  title: Teradata Accelerates AI Innovation with More than 150 Enterprise AI Engagements in 2025
  url: https://www.teradata.com/press-releases/2026/teradata-accelerates-150-enterprise-ai-engage
random_paper: 38
rate_limits:
- limit_count: 5
  name: Teradata Rate Limits
  slug: teradata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Teradata — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: teradata-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Teradata API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: teradata-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Teradata API Rules
  rule_count: 32
  severity_counts:
    error: 13
    hint: 0
    info: 4
    warn: 15
  slug: teradata-spectral-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.0
  coverage:
    artifact_dirs: 44
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 57.8
    developer_ergonomics: 75.0
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 11.1
      derived: 6
      marker_coverage: 16.7
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/teradata/teradata-2026-06-20T195123.png
security:
- kind: authentication
  name: Teradata Authentication
  slug: teradata-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Teradata Domain Security
  slug: teradata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Teradata Vulnerability Disclosure
  slug: teradata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: teradata-import-system
  slug: teradata-import-system
  url: https://artifacts.apis.io/teradata/skills/teradata-import-system.md
- name: teradata-issues-manage
  slug: teradata-issues-manage
  url: https://artifacts.apis.io/teradata/skills/teradata-issues-manage.md
- name: teradata-run-query
  slug: teradata-run-query
  url: https://artifacts.apis.io/teradata/skills/teradata-run-query.md
- name: teradata-session-lifecycle
  slug: teradata-session-lifecycle
  url: https://artifacts.apis.io/teradata/skills/teradata-session-lifecycle.md
slug: teradata
tags:
- Analytics
- Cloud
- Data Management
- Data Warehousing
- Database
- Enterprise
- Machine Learning
- SQL
- Fortune 1000
use_cases:
- description: Centralized data warehousing with petabyte-scale analytics for enterprise reporting and BI.
  name: Enterprise Data Warehousing
- description: In-database machine learning, statistical analysis, and predictive modeling at scale.
  name: Advanced Analytics
- description: Connected analytics across AWS, Azure, and Google Cloud with data fabric integration.
  name: Multi-Cloud Analytics
- description: End-to-end machine learning model lifecycle management with ModelOps.
  name: AI and ML Operations
- description: Real-time data ingestion and analytics with QueryGrid cross-system query federation.
  name: Real-Time Data Integration
website: https://www.teradata.com/
---
