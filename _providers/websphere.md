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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 8
  name: IBM WebSphere Agentic Access
  operation_count: 154
  slug: websphere-agentic-access
  summary_line: 154 operations · 67 acting · 8 human-in-the-loop
api_count: 7
apis:
- description: Java Management Extensions (JMX) API for programmatic management and monitoring of WebSphere Application Server. Provides MBean access for server configuration, performance monitoring, and resource ma
  name: WebSphere Application Server JMX API
  slug: websphere-jmx-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Authentication and authorization
  name: IBM WebSphere Authentication API
  phrasing_intents:
  - id: login
    intent: Log in and get an LTPA token
    question: How do I authenticate against the MQ REST API and get an LTPA token?
  - id: logout
    intent: Log out and invalidate the LTPA token
    question: How do I log out of the MQ REST API and invalidate my LTPA token?
  phrasing_ops: 2
  slug: websphere-authentication-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Jakarta Batch job management
  name: IBM WebSphere Batch API
  phrasing_intents:
  - id: listBatchJobInstances
    intent: List batch job instances
    question: Which batch jobs have run on my Liberty server?
  - id: getBatchJobInstance
    intent: Get a batch job instance
    question: What are the details of a specific batch job instance?
  - id: listBatchJobExecutions
    intent: List executions of a job instance
    question: What executions have run under a batch job instance?
  - id: getBatchJobExecution
    intent: Get a batch job execution
    question: What happened in a specific batch job execution?
  - id: stopBatchJobExecution
    intent: Stop a running batch job execution
    question: How do I stop a batch job that is still running?
  - id: restartBatchJobExecution
    intent: Restart a failed or stopped batch job execution
    question: Can I restart a batch job execution that failed?
  phrasing_ops: 6
  slug: websphere-batch-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Channel administration
  name: IBM WebSphere Channels API
  phrasing_intents:
  - id: listChannels
    intent: List channels on a queue manager
    question: Which channels are defined on my queue manager?
  - id: createChannel
    intent: Create a channel on a queue manager
    question: How do I create a new receiver channel on a queue manager?
  - id: getChannel
    intent: Get a channel's details
    question: What are the details of a specific channel?
  - id: deleteChannel
    intent: Delete a channel from a queue manager
    question: How do I remove a channel from a queue manager?
  - id: startChannel
    intent: Start a channel on a queue manager
    question: How do I start a receiver channel on a queue manager?
  - id: stopChannel
    intent: Stop a channel on a queue manager
    question: How do I stop a channel on a queue manager?
  phrasing_ops: 6
  slug: websphere-channels-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Compliance and configuration drift detection
  name: IBM WebSphere Compliance API
  phrasing_intents:
  - id: listComplianceReports
    intent: List compliance reports
    question: Which compliance reports have been run against my WebSphere environments?
  - id: getComplianceReport
    intent: Get a compliance report
    question: What does a specific compliance report contain?
  phrasing_ops: 2
  slug: websphere-compliance-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Server configuration API
  name: IBM WebSphere Config API
  phrasing_intents:
  - id: getServerConfig
    intent: Get the Open Liberty server configuration
    question: What does the current Open Liberty server configuration look like?
  - id: getConfigElement
    intent: Get one configuration element type
    question: How do I read a single configuration element type like http, server or cluster?
  phrasing_ops: 2
  slug: websphere-config-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Collective controller operations
  name: IBM WebSphere Controller API
  phrasing_intents:
  - id: getControllerInfo
    intent: Get information about the collective controller
    question: What version and status is the Liberty collective controller running?
  phrasing_ops: 1
  slug: websphere-controller-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Liberty feature management
  name: IBM WebSphere Features API
  phrasing_intents:
  - id: listFeatures
    intent: List installed Liberty features
    question: Which Liberty features are installed on my server?
  - id: getFeature
    intent: Get details of a Liberty feature
    question: What does a specific Liberty feature include?
  phrasing_ops: 2
  slug: websphere-features-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Fix management and automated patching
  name: IBM WebSphere Fixes API
  phrasing_intents:
  - id: listFixes
    intent: List available fixes and patches
    question: Which security patches are available for my WebSphere servers?
  - id: getFix
    intent: Get details of a fix
    question: What does a specific fix cover and which servers does it apply to?
  - id: applyFix
    intent: Apply a fix to managed servers
    question: How do I apply a security patch to my managed servers?
  phrasing_ops: 3
  slug: websphere-fixes-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Host management
  name: IBM WebSphere Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List hosts in the collective
    question: Which hosts are registered in my Liberty collective?
  - id: getHost
    intent: Get details of one host
    question: What details are available for a specific host in the collective?
  phrasing_ops: 2
  slug: websphere-hosts-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Log access and configuration
  name: IBM WebSphere Logging API
  phrasing_intents:
  - id: getLogConfig
    intent: Get the server's logging configuration
    question: What log levels and trace settings is the Liberty server currently using?
  - id: updateLogConfig
    intent: Change the server's logging configuration
    question: How do I change the log file size limit on a Liberty server?
  - id: getLogMessages
    intent: Read recent log messages from the server
    question: What recent error messages has the Liberty server logged?
  phrasing_ops: 3
  slug: websphere-logging-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: JMX MBean operations and attribute access
  name: IBM WebSphere MBeans API
  phrasing_intents:
  - id: listMBeans
    intent: List MBeans registered in the server
    question: Which MBeans are registered in the Liberty server?
  - id: getMBeanInfo
    intent: Get metadata for an MBean
    question: What attributes, operations and notifications does a given MBean have?
  - id: getMBeanAttributes
    intent: Get all attributes of an MBean
    question: What are the current values of all readable attributes on an MBean?
  - id: getMBeanAttribute
    intent: Get one attribute value of an MBean
    question: What is the current value of a single attribute on an MBean?
  - id: setMBeanAttribute
    intent: Set an attribute value on an MBean
    question: How do I change a writable attribute on an MBean?
  - id: invokeMBeanOperation
    intent: Invoke an operation on an MBean
    question: How do I invoke an action on an MBean?
  phrasing_ops: 6
  slug: websphere-mbeans-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Collective member management
  name: IBM WebSphere Members API
  phrasing_intents:
  - id: listMembers
    intent: List servers in a Liberty collective
    question: Which Liberty servers are members of my collective?
  - id: getMember
    intent: Get details of a Liberty collective member
    question: What is the status of a particular Liberty server in my collective?
  - id: startMember
    intent: Start a stopped Liberty collective member
    question: How do I start a Liberty server that is stopped?
  - id: stopMember
    intent: Stop a running Liberty collective member
    question: How do I stop a Liberty server in my collective?
  - id: transferFiles
    intent: Send files to a Liberty collective member
    question: How do I push a configuration file to one Liberty server?
  phrasing_ops: 5
  slug: websphere-members-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Message operations - send and receive
  name: IBM WebSphere Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message to a queue
    question: How do I send a message to a queue on a queue manager?
  - id: browseMessages
    intent: Browse messages on a queue
    question: Can I peek at messages on a queue without removing them?
  - id: receiveMessage
    intent: Receive a message from a queue
    question: How do I read and remove a message from a queue?
  - id: publishMessage
    intent: Publish a message to a topic
    question: How do I publish a message to a topic string?
  phrasing_ops: 4
  slug: websphere-messages-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: MicroProfile Metrics API
  name: IBM WebSphere Metrics API
  phrasing_intents:
  - id: getAllMetrics
    intent: Get all metrics in Prometheus or JSON
    question: Can I get every metric the server exposes in one response?
  - id: getBaseMetrics
    intent: Get MicroProfile base metrics
    question: What base metrics does the MicroProfile Metrics spec define?
  - id: getVendorMetrics
    intent: Get Liberty vendor metrics
    question: Which metrics are specific to the Liberty server?
  - id: getApplicationMetrics
    intent: Get application-defined custom metrics
    question: Where can I read the custom metrics my application defines?
  phrasing_ops: 4
  slug: websphere-metrics-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Node management operations
  name: IBM WebSphere Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List nodes in the cell
    question: Which nodes are registered in my WebSphere cell?
  - id: getNode
    intent: Get details of one node
    question: What is the status of a specific node?
  - id: syncNode
    intent: Synchronize a node's configuration
    question: How do I push the latest configuration to a node?
  phrasing_ops: 3
  slug: websphere-nodes-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Queue manager administration
  name: IBM WebSphere Queue Manager API
  phrasing_intents:
  - id: listQueueManagers
    intent: List queue managers
    question: Which queue managers does the REST API see?
  - id: getQueueManager
    intent: Get a queue manager's details
    question: How do I see the details of one queue manager?
  phrasing_ops: 2
  slug: websphere-queue-manager-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Queue administration and management
  name: IBM WebSphere Queues API
  phrasing_intents:
  - id: listQueues
    intent: List queues on a queue manager
    question: Which queues exist on my queue manager?
  - id: createQueue
    intent: Create a queue on a queue manager
    question: How do I create a local queue on a queue manager?
  - id: getQueue
    intent: Get a queue's details
    question: What are the attributes of a specific queue?
  - id: updateQueue
    intent: Update a queue's attributes
    question: How do I change the maximum message length of an existing queue?
  - id: deleteQueue
    intent: Delete a queue
    question: How do I delete a queue from a queue manager?
  phrasing_ops: 5
  slug: websphere-queues-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Shared configuration repository management
  name: IBM WebSphere Repositories API
  phrasing_intents:
  - id: listSharedConfigs
    intent: List shared configurations in the collective
    question: Which shared configurations are stored in the Liberty collective repository?
  - id: createSharedConfig
    intent: Create a shared configuration
    question: How do I add a shared configuration to the Liberty collective?
  phrasing_ops: 2
  slug: websphere-repositories-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Resource management including data sources and JMS
  name: IBM WebSphere Resources API
  phrasing_intents:
  - id: listDataSources
    intent: List JDBC data sources
    question: Which JDBC data sources are configured on the server?
  - id: getDataSource
    intent: Get a data source's configuration
    question: How do I see the connection settings of one data source?
  - id: testDataSourceConnection
    intent: Test a data source's connection
    question: How do I check that a data source can actually connect?
  phrasing_ops: 3
  slug: websphere-resources-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Scaling policy and auto-scaling management
  name: IBM WebSphere Scaling API
  phrasing_intents:
  - id: listScalingPolicies
    intent: List auto-scaling policies
    question: Which auto-scaling policies are configured for my Liberty clusters?
  - id: createScalingPolicy
    intent: Create an auto-scaling policy
    question: How do I automatically scale a Liberty cluster up and down?
  - id: getScalingPolicy
    intent: Get an auto-scaling policy
    question: What triggers and cooldown does a specific scaling policy use?
  - id: updateScalingPolicy
    intent: Update an auto-scaling policy
    question: Can I change the min and max members of an existing scaling policy?
  - id: deleteScalingPolicy
    intent: Delete an auto-scaling policy
    question: How do I remove an auto-scaling policy?
  phrasing_ops: 5
  slug: websphere-scaling-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Security configuration and management
  name: IBM WebSphere Security API
  phrasing_intents:
  - id: listUsers
    intent: List users in the security registry
    question: Who are the users in the WebSphere security registry?
  - id: listRoles
    intent: List administrative security roles
    question: What administrative roles exist in the security registry?
  phrasing_ops: 2
  slug: websphere-security-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Server runtime management
  name: IBM WebSphere Server API
  phrasing_intents:
  - id: getServerInfo
    intent: Get Liberty server runtime information
    question: What is the current runtime status of my Liberty server?
  - id: createServerDump
    intent: Create a server dump for diagnostics
    question: How do I capture a server dump for troubleshooting?
  - id: createJavaDump
    intent: Create a Java core dump for threads
    question: Can I get a Java core dump to analyze thread hangs?
  phrasing_ops: 3
  slug: websphere-server-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Subscription management
  name: IBM WebSphere Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions on a queue manager
    question: Which subscriptions exist on my queue manager?
  - id: getSubscription
    intent: Get a subscription's details
    question: What are the details of one subscription?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I remove a subscription from a queue manager?
  phrasing_ops: 3
  slug: websphere-subscriptions-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Topic administration for publish/subscribe
  name: IBM WebSphere Topics API
  phrasing_intents:
  - id: listTopics
    intent: List administrative topics on a queue manager
    question: Which administrative topic objects exist on my queue manager?
  - id: createTopic
    intent: Create an administrative topic object
    question: How do I create a new administrative topic object?
  - id: getTopic
    intent: Get details of an administrative topic object
    question: What are the details of one administrative topic object?
  - id: deleteTopic
    intent: Delete an administrative topic object
    question: How do I delete an administrative topic object?
  phrasing_ops: 4
  slug: websphere-topics-api
- baseURL: https://localhost:9443/ibm/api
  baseurl_source: declared
  description: Security vulnerability tracking and remediation
  name: IBM WebSphere Vulnerabilities API
  phrasing_intents:
  - id: listVulnerabilities
    intent: List security vulnerabilities across servers
    question: Which security vulnerabilities affect my managed WebSphere servers?
  - id: getVulnerability
    intent: Get details of one vulnerability
    question: What are the details of a specific vulnerability?
  - id: resolveVulnerability
    intent: Apply a fix to resolve a vulnerability
    question: How do I resolve a security vulnerability by applying a fix?
  phrasing_ops: 3
  slug: websphere-vulnerabilities-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Application deployment and lifecycle management
  name: IBM WebSphere Applications API
  phrasing_intents:
  - id: listApplications
    intent: List deployed applications
    question: Which applications are deployed on my Liberty server?
  - id: deployApplication
    intent: Deploy a new application
    question: How do I deploy a WAR file to Liberty?
  - id: getApplication
    intent: Get a deployed application's details
    question: What is the status and context root of a deployed application?
  - id: updateApplication
    intent: Update a deployed application's configuration
    question: How do I change the context root of an existing application?
  - id: uninstallApplication
    intent: Uninstall an application
    question: How do I remove an application from Liberty?
  - id: startApplication
    intent: Start an application
    question: How do I start a stopped application?
  - id: stopApplication
    intent: Stop an application
    question: How do I stop a running application?
  - id: restartApplication
    intent: Restart an application
    question: How do I restart an application after a configuration change?
  phrasing_ops: 8
  slug: websphere-applications-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Cluster management operations
  name: IBM WebSphere Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List clusters in the cell
    question: Which clusters exist in my WebSphere cell?
  - id: createCluster
    intent: Create a cluster
    question: How do I create a new cluster in the collective?
  - id: getCluster
    intent: Get a cluster's details
    question: What are the details of a specific cluster?
  - id: deleteCluster
    intent: Delete a cluster
    question: How do I remove a cluster from the collective?
  - id: startCluster
    intent: Start a cluster
    question: How do I start all members of a cluster?
  - id: stopCluster
    intent: Stop a cluster
    question: How do I stop all members of a cluster?
  - id: listClusterMembers
    intent: List a cluster's members
    question: Which members belong to a cluster?
  - id: addClusterMember
    intent: Add a member to a cluster
    question: How do I add an existing server to a cluster?
  phrasing_ops: 9
  slug: websphere-clusters-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Server configuration management
  name: IBM WebSphere Configuration API
  phrasing_intents:
  - id: getApiExplorer
    intent: Open the API Explorer
    question: Where can I browse the available REST endpoints?
  - id: listConfigResources
    intent: List configuration resource types
    question: Which configuration resource types can I manage?
  - id: updateServerConfig
    intent: Update server configuration
    question: How do I change the server description or feature manager?
  - id: getConfigResources
    intent: List configuration resources of a type
    question: What configuration resources exist of a given type?
  - id: createConfigResource
    intent: Create a configuration resource
    question: How do I add a new application or data source configuration?
  - id: getConfigResource
    intent: Get a configuration resource
    question: What are the attributes of a specific application resource?
  - id: updateConfigResource
    intent: Update a configuration resource
    question: How do I change the attributes of an existing application?
  - id: deleteConfigResource
    intent: Delete a configuration resource
    question: How do I remove an application from the configuration?
  phrasing_ops: 13
  slug: websphere-configuration-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: File upload and download operations
  name: IBM WebSphere File Transfer API
  phrasing_intents:
  - id: downloadFile
    intent: Download a file from the Liberty server
    question: How do I download a file from the Liberty server file system?
  - id: uploadFile
    intent: Upload a file to the Liberty server
    question: How do I upload a file to the Liberty server file system?
  - id: deleteFile
    intent: Delete a file from the Liberty server
    question: How do I delete a file from the Liberty server file system?
  - id: uploadFile
    intent: Upload a file to a Liberty server path
    question: What do I need to send to store a new file on a Liberty server?
  - id: downloadFile
    intent: Download a file from a Liberty server
    question: What do I need to provide to retrieve a file's contents from a Liberty server?
  - id: deleteFile
    intent: Delete a file from a Liberty server
    question: What happens when I delete a file from a Liberty server's file system?
  phrasing_ops: 6
  slug: websphere-file-transfer-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: MicroProfile Health Check API
  name: IBM WebSphere Health API
  phrasing_intents:
  - id: getOverallHealth
    intent: Get the overall health of the server
    question: Is the server healthy overall, including readiness and liveness?
  - id: getServerHealth
    intent: Get health for a managed server
    question: How is a specific managed server doing?
  - id: getReadiness
    intent: Check if the server is ready to accept traffic
    question: Is the server ready to start accepting requests?
  - id: getLiveness
    intent: Check if the server is alive and running
    question: Is the server process still alive?
  - id: getStarted
    intent: Check if the server has finished startup
    question: Has the server completed its startup phase?
  phrasing_ops: 5
  slug: websphere-health-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Performance monitoring and health checks
  name: IBM WebSphere Monitoring API
  phrasing_intents:
  - id: getPerformanceData
    intent: Get performance monitoring data
    question: How do I pull performance monitoring data for a WebSphere server?
  - id: getHealthStatus
    intent: Get the server health status
    question: Is my WebSphere server healthy right now?
  - id: getMetrics
    intent: Get MicroProfile metrics
    question: How do I fetch MicroProfile metrics from a WebSphere server?
  phrasing_ops: 3
  slug: websphere-monitoring-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Alert and notification management
  name: IBM WebSphere Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List notifications and alerts
    question: What notifications and alerts have been generated on my Liberty server?
  - id: createNotificationSubscription
    intent: Subscribe to MBean notifications
    question: How do I get notified when an MBean publishes a change?
  - id: markNotificationRead
    intent: Mark a notification as read
    question: How do I mark a notification as read?
  - id: getNotifications
    intent: Get pending notifications for a subscription
    question: What pending notifications are waiting for a subscription?
  - id: deleteNotificationSubscription
    intent: Unsubscribe from notifications
    question: How do I stop receiving notifications from a subscription?
  phrasing_ops: 5
  slug: websphere-notifications-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: MicroProfile OpenAPI documentation endpoints
  name: IBM WebSphere Open API
  phrasing_intents:
  - id: getOpenApiDocument
    intent: Get the OpenAPI document of deployed REST endpoints
    question: Where can I get the OpenAPI document describing every deployed REST endpoint?
  - id: getOpenApiUi
    intent: Open the Swagger UI for deployed REST endpoints
    question: How do I open the Swagger UI to explore and test the deployed REST endpoints?
  phrasing_ops: 2
  slug: websphere-open-api-api
- baseURL: service:jmx:rmi:///jndi/rmi://localhost:2809/jmxrmi
  baseurl_source: declared
  description: Server configuration and management
  name: IBM WebSphere Servers API
  phrasing_intents:
  - id: listServers
    intent: List servers in the cell
    question: Which servers are registered in my WebSphere cell?
  - id: registerServer
    intent: Register a server for management
    question: How do I register a new server so WebSphere Automation can monitor it?
  - id: getServer
    intent: Get details of a server
    question: What are the details of a specific server by name?
  - id: startServer
    intent: Start an application server
    question: How do I start an application server that is stopped?
  - id: stopServer
    intent: Stop an application server
    question: How do I stop an application server?
  - id: getManagedServer
    intent: Get details of a managed server
    question: What are the details of a managed server by its ID?
  - id: deregisterServer
    intent: Deregister a server from management
    question: How do I remove a server from WebSphere Automation management?
  phrasing_ops: 7
  slug: websphere-servers-api
arazzos:
- description: Deploy an application archive, confirm it installed, and start it.
  name: WebSphere Deploy and Start Application
  slug: websphere-application-deploy-workflow
- description: Find a cluster, stop all its members, and start them again.
  name: WebSphere Cluster Controlled Restart
  slug: websphere-cluster-restart-workflow
- description: Find stopped collective members, inspect one, and start it.
  name: Liberty Collective Member Recovery
  slug: websphere-collective-member-recovery-workflow
- description: Find a JDBC data source, read its configuration, and test its connection.
  name: WebSphere Data Source Connectivity Check
  slug: websphere-datasource-connectivity-check-workflow
- description: Restart a Liberty application, capture a server dump, and verify health.
  name: Liberty Application Restart with Diagnostics
  slug: websphere-liberty-app-restart-diagnostic-workflow
- description: Read the Liberty server configuration, update it, and confirm the server runtime.
  name: Liberty Server Configuration Update
  slug: websphere-liberty-config-update-workflow
- description: Authenticate, confirm the target queue, send a message, and verify queue depth increased.
  name: IBM MQ Send Message and Verify Depth
  slug: websphere-mq-send-and-verify-workflow
- description: Find an application server, stop it, and start it again to apply pending changes.
  name: WebSphere Server Controlled Restart
  slug: websphere-server-restart-workflow
- description: Find an open critical vulnerability, inspect it, and apply a fix.
  name: WebSphere Automation Vulnerability Remediation
  slug: websphere-vulnerability-remediation-workflow
artifact_total: 520
collections:
- collection_type: postman
  name: Open Liberty APIs
  slug: postman-open-liberty-apis
- collection_type: postman
  name: WebSphere Application Server Admin REST API
  slug: postman-websphere-admin-rest-api
- collection_type: postman
  name: WebSphere Automation REST API
  slug: postman-websphere-automation-rest-api
- collection_type: postman
  name: WebSphere Liberty Admin REST API
  slug: postman-websphere-liberty-admin-rest-api
- collection_type: postman
  name: WebSphere Liberty Collective Controller REST API
  slug: postman-websphere-liberty-collective-controller-rest-api
- collection_type: postman
  name: WebSphere Liberty REST Connector API
  slug: postman-websphere-liberty-rest-connector-api
- collection_type: postman
  name: IBM MQ REST API
  slug: postman-websphere-mq-rest-api
- collection_type: open
  name: Open Liberty APIs
  slug: open-open-liberty-apis
- collection_type: open
  name: WebSphere Application Server Admin REST API
  slug: open-websphere-admin-rest-api
- collection_type: open
  name: Open Liberty APIs Applications API
  slug: open-websphere-applications-api
- collection_type: open
  name: Open Liberty APIs Applications Authentication API
  slug: open-websphere-authentication-api
- collection_type: open
  name: WebSphere Automation REST API
  slug: open-websphere-automation-rest-api
- collection_type: open
  name: Open Liberty APIs Applications Batch API
  slug: open-websphere-batch-api
- collection_type: open
  name: Open Liberty APIs Applications Channels API
  slug: open-websphere-channels-api
- collection_type: open
  name: Open Liberty APIs Applications Clusters API
  slug: open-websphere-clusters-api
- collection_type: open
  name: Open Liberty APIs Applications Compliance API
  slug: open-websphere-compliance-api
- collection_type: open
  name: Open Liberty APIs Applications Config API
  slug: open-websphere-config-api
- collection_type: open
  name: Open Liberty APIs Applications Configuration API
  slug: open-websphere-configuration-api
- collection_type: open
  name: Open Liberty APIs Applications Controller API
  slug: open-websphere-controller-api
- collection_type: open
  name: Open Liberty APIs Applications Features API
  slug: open-websphere-features-api
- collection_type: open
  name: Open Liberty APIs Applications File Transfer API
  slug: open-websphere-file-transfer-api
- collection_type: open
  name: Open Liberty APIs Applications Fixes API
  slug: open-websphere-fixes-api
- collection_type: open
  name: Open Liberty APIs Applications Health API
  slug: open-websphere-health-api
- collection_type: open
  name: Open Liberty APIs Applications Hosts API
  slug: open-websphere-hosts-api
- collection_type: open
  name: WebSphere Liberty Admin REST API
  slug: open-websphere-liberty-admin-rest-api
- collection_type: open
  name: WebSphere Liberty Collective Controller REST API
  slug: open-websphere-liberty-collective-controller-rest-api
- collection_type: open
  name: WebSphere Liberty REST Connector API
  slug: open-websphere-liberty-rest-connector-api
- collection_type: open
  name: Open Liberty APIs Applications Logging API
  slug: open-websphere-logging-api
- collection_type: open
  name: Open Liberty APIs Applications MBeans API
  slug: open-websphere-mbeans-api
- collection_type: open
  name: Open Liberty APIs Applications Members API
  slug: open-websphere-members-api
- collection_type: open
  name: Open Liberty APIs Applications Messages API
  slug: open-websphere-messages-api
- collection_type: open
  name: Open Liberty APIs Applications Metrics API
  slug: open-websphere-metrics-api
- collection_type: open
  name: Open Liberty APIs Applications Monitoring API
  slug: open-websphere-monitoring-api
- collection_type: open
  name: IBM MQ REST API
  slug: open-websphere-mq-rest-api
- collection_type: open
  name: Open Liberty APIs Applications Nodes API
  slug: open-websphere-nodes-api
- collection_type: open
  name: Open Liberty APIs Applications Notifications API
  slug: open-websphere-notifications-api
- collection_type: open
  name: Open Liberty APIs Applications OpenAPI API
  slug: open-websphere-openapi-api
- collection_type: open
  name: Open Liberty APIs Applications Queue Manager API
  slug: open-websphere-queue-manager-api
- collection_type: open
  name: Open Liberty APIs Applications Queues API
  slug: open-websphere-queues-api
- collection_type: open
  name: Open Liberty APIs Applications Repositories API
  slug: open-websphere-repositories-api
- collection_type: open
  name: Open Liberty APIs Applications Resources API
  slug: open-websphere-resources-api
- collection_type: open
  name: Open Liberty APIs Applications Scaling API
  slug: open-websphere-scaling-api
- collection_type: open
  name: Open Liberty APIs Applications Security API
  slug: open-websphere-security-api
- collection_type: open
  name: Open Liberty APIs Applications Server API
  slug: open-websphere-server-api
- collection_type: open
  name: Open Liberty APIs Applications Servers API
  slug: open-websphere-servers-api
- collection_type: open
  name: Open Liberty APIs Applications Subscriptions API
  slug: open-websphere-subscriptions-api
- collection_type: open
  name: Open Liberty APIs Applications Topics API
  slug: open-websphere-topics-api
- collection_type: open
  name: Open Liberty APIs Applications Vulnerabilities API
  slug: open-websphere-vulnerabilities-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/
- group: design
  href: https://artifacts.apis.io/websphere/rules/websphere-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/websphere-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/websphere/rules/websphere-rules.yml
  title: ''
  type: Spectral
  url: rules/websphere-rules.yml
- group: design
  href: https://artifacts.apis.io/websphere/rules/websphere-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/websphere-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-mq-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-mq-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-liberty-rest-connector-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-liberty-rest-connector-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-liberty-collective-controller-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-liberty-collective-controller-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-liberty-admin-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-liberty-admin-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-automation-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-automation-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/websphere-admin-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/websphere-admin-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/json-ld/open-libertys-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-libertys-context.jsonld
- group: design
  href: https://artifacts.apis.io/websphere/vocabulary/websphere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/websphere-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/websphere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/websphere/data-model/websphere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/websphere-data-model.yml
- group: auth
  href: https://artifacts.apis.io/websphere/security/websphere-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/websphere-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/websphere/errors/websphere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/websphere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/websphere/conformance/websphere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/websphere-conformance.yml
- group: other
  href: https://artifacts.apis.io/websphere/overlays/websphere-applications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/websphere-applications-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/websphere/llms/websphere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/websphere-llms.txt
- group: auth
  href: https://artifacts.apis.io/websphere/well-known/websphere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/websphere-security.txt
- group: agent
  href: https://artifacts.apis.io/websphere/well-known/websphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/websphere-well-known.yml
- group: other
  href: https://artifacts.apis.io/websphere/hosts/websphere-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/websphere-hosts.yml
- group: other
  href: https://artifacts.apis.io/websphere/vendors/websphere-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/websphere-vendors.yml
- group: build
  href: https://artifacts.apis.io/websphere/packages/websphere-packages.yml
  title: ''
  type: Packages
  url: packages/websphere-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.ibm.com/account/reg/us-en/signup?formid=urx-52753&cm_sp=ibmdev-_-developer-_-trial
- group: operate
  href: https://artifacts.apis.io/websphere/rate-limits/websphere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/websphere-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/websphere/finops/websphere-finops.yml
  title: ''
  type: FinOps
  url: finops/websphere-finops.yml
- group: commercial
  href: https://artifacts.apis.io/websphere/plans/websphere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/websphere-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/websphere-application-server
- group: other
  href: https://artifacts.apis.io/websphere/capabilities/websphere-capability-edges.yml
  title: IBM WebSphere Business Capability Map
  type: X-CapabilityMap
  url: capabilities/websphere-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/websphere/agentic-access/websphere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/websphere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/websphere/security/websphere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/websphere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/websphere/security/websphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/websphere-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/websphere/authentication/websphere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/websphere-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ibm-websphere/overview
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-application-deploy-workflow.yml
  title: WebSphere Deploy and Start Application
  type: Arazzo
  url: arazzo/websphere-application-deploy-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-cluster-restart-workflow.yml
  title: WebSphere Cluster Controlled Restart
  type: Arazzo
  url: arazzo/websphere-cluster-restart-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-collective-member-recovery-workflow.yml
  title: Liberty Collective Member Recovery
  type: Arazzo
  url: arazzo/websphere-collective-member-recovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-datasource-connectivity-check-workflow.yml
  title: WebSphere Data Source Connectivity Check
  type: Arazzo
  url: arazzo/websphere-datasource-connectivity-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-liberty-app-restart-diagnostic-workflow.yml
  title: Liberty Application Restart with Diagnostics
  type: Arazzo
  url: arazzo/websphere-liberty-app-restart-diagnostic-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-liberty-config-update-workflow.yml
  title: Liberty Server Configuration Update
  type: Arazzo
  url: arazzo/websphere-liberty-config-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-mq-send-and-verify-workflow.yml
  title: IBM MQ Send Message and Verify Depth
  type: Arazzo
  url: arazzo/websphere-mq-send-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-server-restart-workflow.yml
  title: WebSphere Server Controlled Restart
  type: Arazzo
  url: arazzo/websphere-server-restart-workflow.yml
- group: design
  href: https://artifacts.apis.io/websphere/arazzo/websphere-vulnerability-remediation-workflow.yml
  title: WebSphere Automation Vulnerability Remediation
  type: Arazzo
  url: arazzo/websphere-vulnerability-remediation-workflow.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/mysupport
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/was
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/support/pages/websphere-liberty-developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ibm.com/support/pages/recommended-updates-websphere-application-server
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/websphere-hybrid-edition/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/us-en/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://cloud.ibm.com/status
- group: company
  title: ''
  type: Blog
  url: https://openliberty.io/blog/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/websphere
- group: start
  title: ''
  type: Signup
  url: https://cloud.ibm.com/registration
- group: start
  title: ''
  type: Console
  url: https://www.ibm.com/products/liberty
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WASdev
- group: build
  title: ''
  type: SDKs
  url: https://github.com/WASdev/sample.batch.bonuspayout
- group: commercial
  href: https://artifacts.apis.io/websphere/terms/websphere-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/websphere-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/websphere/privacy/websphere-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/websphere-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/websphere/eligibility/websphere-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/websphere-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/websphere/ai-preferences/websphere-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/websphere-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/websphere/data-license/websphere-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/websphere-data-license.yml
created: '2024-01-15'
description: IBM WebSphere is a family of enterprise software products that provide middleware and application server capabilities for building, deploying, and managing enterprise applications.
examples:
- key_count: 11
  name: Open Libertys Batch Job Execution Example
  slug: open-libertys-batch-job-execution-example
- key_count: 9
  name: Open Libertys Batch Job Instance Example
  slug: open-libertys-batch-job-instance-example
- key_count: 2
  name: Open Libertys Error Example
  slug: open-libertys-error-example
- key_count: 2
  name: Open Libertys Health Check Response Example
  slug: open-libertys-health-check-response-example
- key_count: 0
  name: Open Libertys Metrics Response Example
  slug: open-libertys-metrics-response-example
- key_count: 3
  name: Open Libertys Server Config Example
  slug: open-libertys-server-config-example
- key_count: 6
  name: IBM WebSphere Addclustermember Example
  slug: websphere-addclustermember-example
- key_count: 6
  name: IBM WebSphere Admin Rest Application Example
  slug: websphere-admin-rest-application-example
- key_count: 3
  name: IBM WebSphere Admin Rest Application Status Example
  slug: websphere-admin-rest-application-status-example
- key_count: 4
  name: IBM WebSphere Admin Rest Cluster Example
  slug: websphere-admin-rest-cluster-example
- key_count: 5
  name: IBM WebSphere Admin Rest Cluster Status Example
  slug: websphere-admin-rest-cluster-status-example
- key_count: 5
  name: IBM WebSphere Admin Rest Config Resource Example
  slug: websphere-admin-rest-config-resource-example
- key_count: 6
  name: IBM WebSphere Admin Rest Data Source Example
  slug: websphere-admin-rest-data-source-example
- key_count: 3
  name: IBM WebSphere Admin Rest Error Example
  slug: websphere-admin-rest-error-example
- key_count: 4
  name: IBM WebSphere Admin Rest Health Status Example
  slug: websphere-admin-rest-health-status-example
- key_count: 5
  name: IBM WebSphere Admin Rest Node Example
  slug: websphere-admin-rest-node-example
- key_count: 3
  name: IBM WebSphere Admin Rest Performance Data Example
  slug: websphere-admin-rest-performance-data-example
- key_count: 3
  name: IBM WebSphere Admin Rest Resource Type Example
  slug: websphere-admin-rest-resource-type-example
- key_count: 4
  name: IBM WebSphere Admin Rest Security Role Example
  slug: websphere-admin-rest-security-role-example
- key_count: 7
  name: IBM WebSphere Admin Rest Server Example
  slug: websphere-admin-rest-server-example
- key_count: 3
  name: IBM WebSphere Admin Rest Server Status Example
  slug: websphere-admin-rest-server-status-example
- key_count: 4
  name: IBM WebSphere Admin Rest User Example
  slug: websphere-admin-rest-user-example
- key_count: 6
  name: IBM WebSphere Applyfix Example
  slug: websphere-applyfix-example
- key_count: 5
  name: IBM WebSphere Automation Rest Compliance Report Example
  slug: websphere-automation-rest-compliance-report-example
- key_count: 2
  name: IBM WebSphere Automation Rest Error Example
  slug: websphere-automation-rest-error-example
- key_count: 9
  name: IBM WebSphere Automation Rest Fix Example
  slug: websphere-automation-rest-fix-example
- key_count: 11
  name: IBM WebSphere Automation Rest Managed Server Example
  slug: websphere-automation-rest-managed-server-example
- key_count: 8
  name: IBM WebSphere Automation Rest Notification Example
  slug: websphere-automation-rest-notification-example
- key_count: 7
  name: IBM WebSphere Automation Rest Overall Health Example
  slug: websphere-automation-rest-overall-health-example
- key_count: 9
  name: IBM WebSphere Automation Rest Server Health Example
  slug: websphere-automation-rest-server-health-example
- key_count: 10
  name: IBM WebSphere Automation Rest Vulnerability Example
  slug: websphere-automation-rest-vulnerability-example
- key_count: 6
  name: IBM WebSphere Browsemessages Example
  slug: websphere-browsemessages-example
- key_count: 6
  name: IBM WebSphere Createchannel Example
  slug: websphere-createchannel-example
- key_count: 6
  name: IBM WebSphere Createcluster Example
  slug: websphere-createcluster-example
- key_count: 6
  name: IBM WebSphere Createconfigelement Example
  slug: websphere-createconfigelement-example
- key_count: 6
  name: IBM WebSphere Createconfigresource Example
  slug: websphere-createconfigresource-example
- key_count: 6
  name: IBM WebSphere Createjavadump Example
  slug: websphere-createjavadump-example
- key_count: 6
  name: IBM WebSphere Createnotificationsubscription Example
  slug: websphere-createnotificationsubscription-example
- key_count: 6
  name: IBM WebSphere Createqueue Example
  slug: websphere-createqueue-example
- key_count: 6
  name: IBM WebSphere Createscalingpolicy Example
  slug: websphere-createscalingpolicy-example
- key_count: 6
  name: IBM WebSphere Createserverdump Example
  slug: websphere-createserverdump-example
- key_count: 6
  name: IBM WebSphere Createsharedconfig Example
  slug: websphere-createsharedconfig-example
- key_count: 6
  name: IBM WebSphere Createtopic Example
  slug: websphere-createtopic-example
- key_count: 6
  name: IBM WebSphere Deployapplication Example
  slug: websphere-deployapplication-example
- key_count: 6
  name: IBM WebSphere Downloadfile Example
  slug: websphere-downloadfile-example
- key_count: 6
  name: IBM WebSphere Getallmetrics Example
  slug: websphere-getallmetrics-example
- key_count: 6
  name: IBM WebSphere Getapiexplorer Example
  slug: websphere-getapiexplorer-example
- key_count: 6
  name: IBM WebSphere Getapplication Example
  slug: websphere-getapplication-example
- key_count: 6
  name: IBM WebSphere Getapplicationmetrics Example
  slug: websphere-getapplicationmetrics-example
- key_count: 6
  name: IBM WebSphere Getbasemetrics Example
  slug: websphere-getbasemetrics-example
- key_count: 6
  name: IBM WebSphere Getbatchjobexecution Example
  slug: websphere-getbatchjobexecution-example
- key_count: 6
  name: IBM WebSphere Getbatchjobinstance Example
  slug: websphere-getbatchjobinstance-example
- key_count: 6
  name: IBM WebSphere Getchannel Example
  slug: websphere-getchannel-example
- key_count: 6
  name: IBM WebSphere Getcluster Example
  slug: websphere-getcluster-example
- key_count: 6
  name: IBM WebSphere Getcompliancereport Example
  slug: websphere-getcompliancereport-example
- key_count: 6
  name: IBM WebSphere Getconfigelement Example
  slug: websphere-getconfigelement-example
- key_count: 6
  name: IBM WebSphere Getconfigelementbyid Example
  slug: websphere-getconfigelementbyid-example
- key_count: 6
  name: IBM WebSphere Getconfigresource Example
  slug: websphere-getconfigresource-example
- key_count: 6
  name: IBM WebSphere Getconfigresources Example
  slug: websphere-getconfigresources-example
- key_count: 6
  name: IBM WebSphere Getcontrollerinfo Example
  slug: websphere-getcontrollerinfo-example
- key_count: 6
  name: IBM WebSphere Getdatasource Example
  slug: websphere-getdatasource-example
- key_count: 6
  name: IBM WebSphere Getfeature Example
  slug: websphere-getfeature-example
- key_count: 6
  name: IBM WebSphere Getfix Example
  slug: websphere-getfix-example
- key_count: 6
  name: IBM WebSphere Gethealth Example
  slug: websphere-gethealth-example
- key_count: 6
  name: IBM WebSphere Gethealthstatus Example
  slug: websphere-gethealthstatus-example
- key_count: 6
  name: IBM WebSphere Gethost Example
  slug: websphere-gethost-example
- key_count: 6
  name: IBM WebSphere Getliveness Example
  slug: websphere-getliveness-example
- key_count: 6
  name: IBM WebSphere Getlogconfig Example
  slug: websphere-getlogconfig-example
- key_count: 6
  name: IBM WebSphere Getlogmessages Example
  slug: websphere-getlogmessages-example
- key_count: 6
  name: IBM WebSphere Getmanagedserver Example
  slug: websphere-getmanagedserver-example
- key_count: 6
  name: IBM WebSphere Getmbeanattribute Example
  slug: websphere-getmbeanattribute-example
- key_count: 6
  name: IBM WebSphere Getmbeanattributes Example
  slug: websphere-getmbeanattributes-example
- key_count: 6
  name: IBM WebSphere Getmbeaninfo Example
  slug: websphere-getmbeaninfo-example
- key_count: 6
  name: IBM WebSphere Getmember Example
  slug: websphere-getmember-example
- key_count: 6
  name: IBM WebSphere Getmetrics Example
  slug: websphere-getmetrics-example
- key_count: 6
  name: IBM WebSphere Getnode Example
  slug: websphere-getnode-example
- key_count: 6
  name: IBM WebSphere Getnotifications Example
  slug: websphere-getnotifications-example
- key_count: 6
  name: IBM WebSphere Getopenapidocument Example
  slug: websphere-getopenapidocument-example
- key_count: 6
  name: IBM WebSphere Getopenapiui Example
  slug: websphere-getopenapiui-example
- key_count: 6
  name: IBM WebSphere Getoverallhealth Example
  slug: websphere-getoverallhealth-example
- key_count: 6
  name: IBM WebSphere Getperformancedata Example
  slug: websphere-getperformancedata-example
- key_count: 6
  name: IBM WebSphere Getqueue Example
  slug: websphere-getqueue-example
- key_count: 6
  name: IBM WebSphere Getqueuemanager Example
  slug: websphere-getqueuemanager-example
- key_count: 6
  name: IBM WebSphere Getreadiness Example
  slug: websphere-getreadiness-example
- key_count: 6
  name: IBM WebSphere Getscalingpolicy Example
  slug: websphere-getscalingpolicy-example
- key_count: 6
  name: IBM WebSphere Getserver Example
  slug: websphere-getserver-example
- key_count: 6
  name: IBM WebSphere Getserverconfig Example
  slug: websphere-getserverconfig-example
- key_count: 6
  name: IBM WebSphere Getserverhealth Example
  slug: websphere-getserverhealth-example
- key_count: 6
  name: IBM WebSphere Getserverinfo Example
  slug: websphere-getserverinfo-example
- key_count: 6
  name: IBM WebSphere Getstarted Example
  slug: websphere-getstarted-example
- key_count: 6
  name: IBM WebSphere Getsubscription Example
  slug: websphere-getsubscription-example
- key_count: 6
  name: IBM WebSphere Gettopic Example
  slug: websphere-gettopic-example
- key_count: 6
  name: IBM WebSphere Getvendormetrics Example
  slug: websphere-getvendormetrics-example
- key_count: 6
  name: IBM WebSphere Getvulnerability Example
  slug: websphere-getvulnerability-example
- key_count: 6
  name: IBM WebSphere Invokembeanoperation Example
  slug: websphere-invokembeanoperation-example
- key_count: 2
  name: IBM WebSphere Liberty Admin Rest Config Element Example
  slug: websphere-liberty-admin-rest-config-element-example
- key_count: 3
  name: IBM WebSphere Liberty Admin Rest Error Example
  slug: websphere-liberty-admin-rest-error-example
- key_count: 6
  name: IBM WebSphere Liberty Admin Rest Feature Example
  slug: websphere-liberty-admin-rest-feature-example
- key_count: 2
  name: IBM WebSphere Liberty Admin Rest Health Check Example
  slug: websphere-liberty-admin-rest-health-check-example
- key_count: 6
  name: IBM WebSphere Liberty Admin Rest Liberty Application Example
  slug: websphere-liberty-admin-rest-liberty-application-example
- key_count: 3
  name: IBM WebSphere Liberty Admin Rest Liberty Application Status Example
  slug: websphere-liberty-admin-rest-liberty-application-status-example
- key_count: 9
  name: IBM WebSphere Liberty Admin Rest Liberty Server Example
  slug: websphere-liberty-admin-rest-liberty-server-example
- key_count: 6
  name: IBM WebSphere Liberty Admin Rest Log Message Example
  slug: websphere-liberty-admin-rest-log-message-example
- key_count: 7
  name: IBM WebSphere Liberty Admin Rest Logging Config Example
  slug: websphere-liberty-admin-rest-logging-config-example
- key_count: 2
  name: IBM WebSphere Liberty Admin Rest Metrics Example
  slug: websphere-liberty-admin-rest-metrics-example
- key_count: 4
  name: IBM WebSphere Liberty Admin Rest Server Config Example
  slug: websphere-liberty-admin-rest-server-config-example
- key_count: 4
  name: IBM WebSphere Liberty Collective Controller Rest Cluster Status Example
  slug: websphere-liberty-collective-controller-rest-cluster-status-example
- key_count: 5
  name: IBM WebSphere Liberty Collective Controller Rest Collective Cluster Example
  slug: websphere-liberty-collective-controller-rest-collective-cluster-example
- key_count: 8
  name: IBM WebSphere Liberty Collective Controller Rest Collective Member Example
  slug: websphere-liberty-collective-controller-rest-collective-member-example
- key_count: 7
  name: IBM WebSphere Liberty Collective Controller Rest Controller Info Example
  slug: websphere-liberty-collective-controller-rest-controller-info-example
- key_count: 2
  name: IBM WebSphere Liberty Collective Controller Rest Error Example
  slug: websphere-liberty-collective-controller-rest-error-example
- key_count: 5
  name: IBM WebSphere Liberty Collective Controller Rest Host Example
  slug: websphere-liberty-collective-controller-rest-host-example
- key_count: 3
  name: IBM WebSphere Liberty Collective Controller Rest Member Status Example
  slug: websphere-liberty-collective-controller-rest-member-status-example
- key_count: 8
  name: IBM WebSphere Liberty Collective Controller Rest Scaling Policy Example
  slug: websphere-liberty-collective-controller-rest-scaling-policy-example
- key_count: 4
  name: IBM WebSphere Liberty Collective Controller Rest Shared Config Example
  slug: websphere-liberty-collective-controller-rest-shared-config-example
- key_count: 3
  name: IBM WebSphere Liberty Rest Connector Attribute Value Example
  slug: websphere-liberty-rest-connector-attribute-value-example
- key_count: 2
  name: IBM WebSphere Liberty Rest Connector Error Example
  slug: websphere-liberty-rest-connector-error-example
- key_count: 6
  name: IBM WebSphere Liberty Rest Connector M Bean Detail Example
  slug: websphere-liberty-rest-connector-m-bean-detail-example
- key_count: 4
  name: IBM WebSphere Liberty Rest Connector M Bean Info Example
  slug: websphere-liberty-rest-connector-m-bean-info-example
- key_count: 6
  name: IBM WebSphere Liberty Rest Connector Notification Example
  slug: websphere-liberty-rest-connector-notification-example
- key_count: 4
  name: IBM WebSphere Liberty Rest Connector Notification Subscription Example
  slug: websphere-liberty-rest-connector-notification-subscription-example
- key_count: 6
  name: IBM WebSphere Listapplications Example
  slug: websphere-listapplications-example
- key_count: 6
  name: IBM WebSphere Listbatchjobexecutions Example
  slug: websphere-listbatchjobexecutions-example
- key_count: 6
  name: IBM WebSphere Listbatchjobinstances Example
  slug: websphere-listbatchjobinstances-example
- key_count: 6
  name: IBM WebSphere Listchannels Example
  slug: websphere-listchannels-example
- key_count: 6
  name: IBM WebSphere Listclustermembers Example
  slug: websphere-listclustermembers-example
- key_count: 6
  name: IBM WebSphere Listclusters Example
  slug: websphere-listclusters-example
- key_count: 6
  name: IBM WebSphere Listcompliancereports Example
  slug: websphere-listcompliancereports-example
- key_count: 6
  name: IBM WebSphere Listconfigresources Example
  slug: websphere-listconfigresources-example
- key_count: 6
  name: IBM WebSphere Listdatasources Example
  slug: websphere-listdatasources-example
- key_count: 6
  name: IBM WebSphere Listfeatures Example
  slug: websphere-listfeatures-example
- key_count: 6
  name: IBM WebSphere Listfixes Example
  slug: websphere-listfixes-example
- key_count: 6
  name: IBM WebSphere Listhosts Example
  slug: websphere-listhosts-example
- key_count: 6
  name: IBM WebSphere Listmanagedservers Example
  slug: websphere-listmanagedservers-example
- key_count: 6
  name: IBM WebSphere Listmbeans Example
  slug: websphere-listmbeans-example
- key_count: 6
  name: IBM WebSphere Listmembers Example
  slug: websphere-listmembers-example
- key_count: 6
  name: IBM WebSphere Listnodes Example
  slug: websphere-listnodes-example
- key_count: 6
  name: IBM WebSphere Listnotifications Example
  slug: websphere-listnotifications-example
- key_count: 6
  name: IBM WebSphere Listnotificationsubscriptions Example
  slug: websphere-listnotificationsubscriptions-example
- key_count: 6
  name: IBM WebSphere Listqueuemanagers Example
  slug: websphere-listqueuemanagers-example
- key_count: 6
  name: IBM WebSphere Listqueues Example
  slug: websphere-listqueues-example
- key_count: 6
  name: IBM WebSphere Listroles Example
  slug: websphere-listroles-example
- key_count: 6
  name: IBM WebSphere Listscalingpolicies Example
  slug: websphere-listscalingpolicies-example
- key_count: 6
  name: IBM WebSphere Listservers Example
  slug: websphere-listservers-example
- key_count: 6
  name: IBM WebSphere Listsharedconfigs Example
  slug: websphere-listsharedconfigs-example
- key_count: 6
  name: IBM WebSphere Listsubscriptions Example
  slug: websphere-listsubscriptions-example
- key_count: 6
  name: IBM WebSphere Listtopics Example
  slug: websphere-listtopics-example
- key_count: 6
  name: IBM WebSphere Listusers Example
  slug: websphere-listusers-example
- key_count: 6
  name: IBM WebSphere Listvulnerabilities Example
  slug: websphere-listvulnerabilities-example
- key_count: 6
  name: IBM WebSphere Login Example
  slug: websphere-login-example
- key_count: 5
  name: IBM WebSphere Mq Rest Channel Create Example
  slug: websphere-mq-rest-channel-create-example
- key_count: 6
  name: IBM WebSphere Mq Rest Channel Example
  slug: websphere-mq-rest-channel-example
- key_count: 1
  name: IBM WebSphere Mq Rest Error Example
  slug: websphere-mq-rest-error-example
- key_count: 9
  name: IBM WebSphere Mq Rest Message Example
  slug: websphere-mq-rest-message-example
- key_count: 6
  name: IBM WebSphere Mq Rest Queue Create Example
  slug: websphere-mq-rest-queue-create-example
- key_count: 11
  name: IBM WebSphere Mq Rest Queue Example
  slug: websphere-mq-rest-queue-example
- key_count: 8
  name: IBM WebSphere Mq Rest Queue Manager Example
  slug: websphere-mq-rest-queue-manager-example
- key_count: 5
  name: IBM WebSphere Mq Rest Queue Update Example
  slug: websphere-mq-rest-queue-update-example
- key_count: 6
  name: IBM WebSphere Mq Rest Subscription Example
  slug: websphere-mq-rest-subscription-example
- key_count: 4
  name: IBM WebSphere Mq Rest Topic Create Example
  slug: websphere-mq-rest-topic-create-example
- key_count: 7
  name: IBM WebSphere Mq Rest Topic Example
  slug: websphere-mq-rest-topic-example
- key_count: 6
  name: IBM WebSphere Publishmessage Example
  slug: websphere-publishmessage-example
- key_count: 6
  name: IBM WebSphere Receivemessage Example
  slug: websphere-receivemessage-example
- key_count: 6
  name: IBM WebSphere Registerserver Example
  slug: websphere-registerserver-example
- key_count: 6
  name: IBM WebSphere Resolvevulnerability Example
  slug: websphere-resolvevulnerability-example
- key_count: 6
  name: IBM WebSphere Restartapplication Example
  slug: websphere-restartapplication-example
- key_count: 6
  name: IBM WebSphere Restartbatchjobexecution Example
  slug: websphere-restartbatchjobexecution-example
- key_count: 6
  name: IBM WebSphere Sendmessage Example
  slug: websphere-sendmessage-example
- key_count: 6
  name: IBM WebSphere Setmbeanattribute Example
  slug: websphere-setmbeanattribute-example
- key_count: 6
  name: IBM WebSphere Startapplication Example
  slug: websphere-startapplication-example
- key_count: 6
  name: IBM WebSphere Startcluster Example
  slug: websphere-startcluster-example
- key_count: 6
  name: IBM WebSphere Startmember Example
  slug: websphere-startmember-example
- key_count: 6
  name: IBM WebSphere Startserver Example
  slug: websphere-startserver-example
- key_count: 6
  name: IBM WebSphere Stopapplication Example
  slug: websphere-stopapplication-example
- key_count: 6
  name: IBM WebSphere Stopbatchjobexecution Example
  slug: websphere-stopbatchjobexecution-example
- key_count: 6
  name: IBM WebSphere Stopcluster Example
  slug: websphere-stopcluster-example
- key_count: 6
  name: IBM WebSphere Stopmember Example
  slug: websphere-stopmember-example
- key_count: 6
  name: IBM WebSphere Stopserver Example
  slug: websphere-stopserver-example
- key_count: 6
  name: IBM WebSphere Syncnode Example
  slug: websphere-syncnode-example
- key_count: 6
  name: IBM WebSphere Testdatasourceconnection Example
  slug: websphere-testdatasourceconnection-example
- key_count: 6
  name: IBM WebSphere Transferfiles Example
  slug: websphere-transferfiles-example
- key_count: 6
  name: IBM WebSphere Updateapplication Example
  slug: websphere-updateapplication-example
- key_count: 6
  name: IBM WebSphere Updateconfigelement Example
  slug: websphere-updateconfigelement-example
- key_count: 6
  name: IBM WebSphere Updateconfigresource Example
  slug: websphere-updateconfigresource-example
- key_count: 6
  name: IBM WebSphere Updatelogconfig Example
  slug: websphere-updatelogconfig-example
- key_count: 6
  name: IBM WebSphere Updatequeue Example
  slug: websphere-updatequeue-example
- key_count: 6
  name: IBM WebSphere Updatescalingpolicy Example
  slug: websphere-updatescalingpolicy-example
- key_count: 6
  name: IBM WebSphere Updateserverconfig Example
  slug: websphere-updateserverconfig-example
- key_count: 6
  name: IBM WebSphere Uploadfile Example
  slug: websphere-uploadfile-example
features:
- Enterprise Java Application Hosting
- Cloud-Native Deployment with Liberty
- Centralized Server Management
- Auto-Scaling and Clustering
- JMX Remote Administration
- IBM MQ Integration
- Automated Vulnerability Patching
- Jakarta EE and MicroProfile Support
finops:
- has_sources: true
  method: derived
  name: IBM WebSphere Finops
  primary_unit: subscription
  service_category: ''
  slug: websphere-finops
  template: false
image: https://www.ibm.com/brand/experience-guides/developer/b1db1ae501d522a1a4b49613fe07c9f4/01_8-bar-positive.svg
integrations:
- IBM MQ
- IBM Cloud
- OpenShift Container Platform
- Jenkins CI/CD
- IBM Db2
- Oracle Database
- LDAP / Active Directory
- Prometheus and Grafana
json_schemas:
- name: WebSphere Application
  property_count: 19
  slug: application
- name: WebSphere Cluster
  property_count: 18
  slug: cluster
- name: IBM MQ Message Queue
  property_count: 25
  slug: message-queue
- name: BatchJobExecution
  property_count: 11
  slug: open-libertys-batch-job-execution
- name: BatchJobInstance
  property_count: 9
  slug: open-libertys-batch-job-instance
- name: Error
  property_count: 2
  slug: open-libertys-error
- name: HealthCheckResponse
  property_count: 2
  slug: open-libertys-health-check-response
- name: MetricsResponse
  property_count: 0
  slug: open-libertys-metrics-response
- name: ServerConfig
  property_count: 3
  slug: open-libertys-server-config
- name: WebSphere Server
  property_count: 25
  slug: server
- name: Application
  property_count: 6
  slug: websphere-admin-rest-application
- name: ApplicationStatus
  property_count: 3
  slug: websphere-admin-rest-application-status
- name: Cluster
  property_count: 4
  slug: websphere-admin-rest-cluster
- name: ClusterStatus
  property_count: 5
  slug: websphere-admin-rest-cluster-status
- name: ConfigResource
  property_count: 5
  slug: websphere-admin-rest-config-resource
- name: DataSource
  property_count: 6
  slug: websphere-admin-rest-data-source
- name: Error
  property_count: 3
  slug: websphere-admin-rest-error
- name: HealthStatus
  property_count: 4
  slug: websphere-admin-rest-health-status
- name: Node
  property_count: 5
  slug: websphere-admin-rest-node
- name: PerformanceData
  property_count: 3
  slug: websphere-admin-rest-performance-data
- name: ResourceType
  property_count: 3
  slug: websphere-admin-rest-resource-type
- name: SecurityRole
  property_count: 4
  slug: websphere-admin-rest-security-role
- name: Server
  property_count: 7
  slug: websphere-admin-rest-server
- name: ServerStatus
  property_count: 3
  slug: websphere-admin-rest-server-status
- name: User
  property_count: 4
  slug: websphere-admin-rest-user
- name: Application
  property_count: 6
  slug: websphere-application
- name: ApplicationStatus
  property_count: 3
  slug: websphere-applicationstatus
- name: AttributeValue
  property_count: 3
  slug: websphere-attributevalue
- name: ComplianceReport
  property_count: 5
  slug: websphere-automation-rest-compliance-report
- name: Error
  property_count: 2
  slug: websphere-automation-rest-error
- name: Fix
  property_count: 9
  slug: websphere-automation-rest-fix
- name: ManagedServer
  property_count: 11
  slug: websphere-automation-rest-managed-server
- name: Notification
  property_count: 8
  slug: websphere-automation-rest-notification
- name: OverallHealth
  property_count: 7
  slug: websphere-automation-rest-overall-health
- name: ServerHealth
  property_count: 9
  slug: websphere-automation-rest-server-health
- name: Vulnerability
  property_count: 10
  slug: websphere-automation-rest-vulnerability
- name: BatchJobExecution
  property_count: 11
  slug: websphere-batchjobexecution
- name: BatchJobInstance
  property_count: 9
  slug: websphere-batchjobinstance
- name: Channel
  property_count: 6
  slug: websphere-channel
- name: ChannelCreate
  property_count: 5
  slug: websphere-channelcreate
- name: Cluster
  property_count: 4
  slug: websphere-cluster
- name: ClusterStatus
  property_count: 5
  slug: websphere-clusterstatus
- name: CollectiveCluster
  property_count: 5
  slug: websphere-collectivecluster
- name: CollectiveMember
  property_count: 8
  slug: websphere-collectivemember
- name: ComplianceReport
  property_count: 5
  slug: websphere-compliancereport
- name: ConfigElement
  property_count: 2
  slug: websphere-configelement
- name: ConfigResource
  property_count: 5
  slug: websphere-configresource
- name: ControllerInfo
  property_count: 7
  slug: websphere-controllerinfo
- name: DataSource
  property_count: 6
  slug: websphere-datasource
- name: Error
  property_count: 2
  slug: websphere-error
- name: Feature
  property_count: 6
  slug: websphere-feature
- name: Fix
  property_count: 9
  slug: websphere-fix
- name: HealthCheck
  property_count: 2
  slug: websphere-healthcheck
- name: HealthCheckResponse
  property_count: 2
  slug: websphere-healthcheckresponse
- name: HealthStatus
  property_count: 4
  slug: websphere-healthstatus
- name: Host
  property_count: 5
  slug: websphere-host
- name: ConfigElement
  property_count: 2
  slug: websphere-liberty-admin-rest-config-element
- name: Error
  property_count: 3
  slug: websphere-liberty-admin-rest-error
- name: Feature
  property_count: 6
  slug: websphere-liberty-admin-rest-feature
- name: HealthCheck
  property_count: 2
  slug: websphere-liberty-admin-rest-health-check
- name: LibertyApplication
  property_count: 6
  slug: websphere-liberty-admin-rest-liberty-application
- name: LibertyApplicationStatus
  property_count: 3
  slug: websphere-liberty-admin-rest-liberty-application-status
- name: LibertyServer
  property_count: 9
  slug: websphere-liberty-admin-rest-liberty-server
- name: LogMessage
  property_count: 6
  slug: websphere-liberty-admin-rest-log-message
- name: LoggingConfig
  property_count: 7
  slug: websphere-liberty-admin-rest-logging-config
- name: Metrics
  property_count: 2
  slug: websphere-liberty-admin-rest-metrics
- name: ServerConfig
  property_count: 4
  slug: websphere-liberty-admin-rest-server-config
- name: ClusterStatus
  property_count: 4
  slug: websphere-liberty-collective-controller-rest-cluster-status
- name: CollectiveCluster
  property_count: 5
  slug: websphere-liberty-collective-controller-rest-collective-cluster
- name: CollectiveMember
  property_count: 8
  slug: websphere-liberty-collective-controller-rest-collective-member
- name: ControllerInfo
  property_count: 7
  slug: websphere-liberty-collective-controller-rest-controller-info
- name: Error
  property_count: 2
  slug: websphere-liberty-collective-controller-rest-error
- name: Host
  property_count: 5
  slug: websphere-liberty-collective-controller-rest-host
- name: MemberStatus
  property_count: 3
  slug: websphere-liberty-collective-controller-rest-member-status
- name: ScalingPolicy
  property_count: 8
  slug: websphere-liberty-collective-controller-rest-scaling-policy
- name: SharedConfig
  property_count: 4
  slug: websphere-liberty-collective-controller-rest-shared-config
- name: AttributeValue
  property_count: 3
  slug: websphere-liberty-rest-connector-attribute-value
- name: Error
  property_count: 2
  slug: websphere-liberty-rest-connector-error
- name: MBeanDetail
  property_count: 6
  slug: websphere-liberty-rest-connector-m-bean-detail
- name: MBeanInfo
  property_count: 4
  slug: websphere-liberty-rest-connector-m-bean-info
- name: Notification
  property_count: 6
  slug: websphere-liberty-rest-connector-notification
- name: NotificationSubscription
  property_count: 4
  slug: websphere-liberty-rest-connector-notification-subscription
- name: LibertyApplication
  property_count: 6
  slug: websphere-libertyapplication
- name: LibertyApplicationStatus
  property_count: 3
  slug: websphere-libertyapplicationstatus
- name: LibertyServer
  property_count: 9
  slug: websphere-libertyserver
- name: LoggingConfig
  property_count: 7
  slug: websphere-loggingconfig
- name: LogMessage
  property_count: 6
  slug: websphere-logmessage
- name: ManagedServer
  property_count: 11
  slug: websphere-managedserver
- name: MBeanDetail
  property_count: 6
  slug: websphere-mbeandetail
- name: MBeanInfo
  property_count: 4
  slug: websphere-mbeaninfo
- name: MemberStatus
  property_count: 3
  slug: websphere-memberstatus
- name: Message
  property_count: 9
  slug: websphere-message
- name: Metrics
  property_count: 2
  slug: websphere-metrics
- name: MetricsResponse
  property_count: 0
  slug: websphere-metricsresponse
- name: ChannelCreate
  property_count: 5
  slug: websphere-mq-rest-channel-create
- name: Channel
  property_count: 6
  slug: websphere-mq-rest-channel
- name: Error
  property_count: 1
  slug: websphere-mq-rest-error
- name: Message
  property_count: 9
  slug: websphere-mq-rest-message
- name: QueueCreate
  property_count: 6
  slug: websphere-mq-rest-queue-create
- name: QueueManager
  property_count: 8
  slug: websphere-mq-rest-queue-manager
- name: Queue
  property_count: 11
  slug: websphere-mq-rest-queue
- name: QueueUpdate
  property_count: 5
  slug: websphere-mq-rest-queue-update
- name: Subscription
  property_count: 6
  slug: websphere-mq-rest-subscription
- name: TopicCreate
  property_count: 4
  slug: websphere-mq-rest-topic-create
- name: Topic
  property_count: 7
  slug: websphere-mq-rest-topic
- name: Node
  property_count: 5
  slug: websphere-node
- name: Notification
  property_count: 8
  slug: websphere-notification
- name: NotificationSubscription
  property_count: 4
  slug: websphere-notificationsubscription
- name: OverallHealth
  property_count: 7
  slug: websphere-overallhealth
- name: PerformanceData
  property_count: 3
  slug: websphere-performancedata
- name: Queue
  property_count: 11
  slug: websphere-queue
- name: QueueCreate
  property_count: 6
  slug: websphere-queuecreate
- name: QueueManager
  property_count: 8
  slug: websphere-queuemanager
- name: QueueUpdate
  property_count: 5
  slug: websphere-queueupdate
- name: ResourceType
  property_count: 3
  slug: websphere-resourcetype
- name: ScalingPolicy
  property_count: 8
  slug: websphere-scalingpolicy
- name: SecurityRole
  property_count: 4
  slug: websphere-securityrole
- name: Server
  property_count: 7
  slug: websphere-server
- name: ServerConfig
  property_count: 3
  slug: websphere-serverconfig
- name: ServerHealth
  property_count: 9
  slug: websphere-serverhealth
- name: ServerStatus
  property_count: 3
  slug: websphere-serverstatus
- name: SharedConfig
  property_count: 4
  slug: websphere-sharedconfig
- name: Subscription
  property_count: 6
  slug: websphere-subscription
- name: Topic
  property_count: 7
  slug: websphere-topic
- name: TopicCreate
  property_count: 4
  slug: websphere-topiccreate
- name: User
  property_count: 4
  slug: websphere-user
- name: Vulnerability
  property_count: 10
  slug: websphere-vulnerability
json_structures:
- name: Open Libertys Batch Job Execution Structure
  property_count: 11
  slug: open-libertys-batch-job-execution-structure
- name: Open Libertys Batch Job Instance Structure
  property_count: 9
  slug: open-libertys-batch-job-instance-structure
- name: Open Libertys Error Structure
  property_count: 2
  slug: open-libertys-error-structure
- name: Open Libertys Health Check Response Structure
  property_count: 2
  slug: open-libertys-health-check-response-structure
- name: Open Libertys Metrics Response Structure
  property_count: 0
  slug: open-libertys-metrics-response-structure
- name: Open Libertys Server Config Structure
  property_count: 3
  slug: open-libertys-server-config-structure
- name: IBM WebSphere Admin Rest Application Status Structure
  property_count: 3
  slug: websphere-admin-rest-application-status-structure
- name: IBM WebSphere Admin Rest Application Structure
  property_count: 6
  slug: websphere-admin-rest-application-structure
- name: IBM WebSphere Admin Rest Cluster Status Structure
  property_count: 5
  slug: websphere-admin-rest-cluster-status-structure
- name: IBM WebSphere Admin Rest Cluster Structure
  property_count: 4
  slug: websphere-admin-rest-cluster-structure
- name: IBM WebSphere Admin Rest Config Resource Structure
  property_count: 5
  slug: websphere-admin-rest-config-resource-structure
- name: IBM WebSphere Admin Rest Data Source Structure
  property_count: 6
  slug: websphere-admin-rest-data-source-structure
- name: IBM WebSphere Admin Rest Error Structure
  property_count: 3
  slug: websphere-admin-rest-error-structure
- name: IBM WebSphere Admin Rest Health Status Structure
  property_count: 4
  slug: websphere-admin-rest-health-status-structure
- name: IBM WebSphere Admin Rest Node Structure
  property_count: 5
  slug: websphere-admin-rest-node-structure
- name: IBM WebSphere Admin Rest Performance Data Structure
  property_count: 3
  slug: websphere-admin-rest-performance-data-structure
- name: IBM WebSphere Admin Rest Resource Type Structure
  property_count: 3
  slug: websphere-admin-rest-resource-type-structure
- name: IBM WebSphere Admin Rest Security Role Structure
  property_count: 4
  slug: websphere-admin-rest-security-role-structure
- name: IBM WebSphere Admin Rest Server Status Structure
  property_count: 3
  slug: websphere-admin-rest-server-status-structure
- name: IBM WebSphere Admin Rest Server Structure
  property_count: 7
  slug: websphere-admin-rest-server-structure
- name: IBM WebSphere Admin Rest User Structure
  property_count: 4
  slug: websphere-admin-rest-user-structure
- name: IBM WebSphere Automation Rest Compliance Report Structure
  property_count: 5
  slug: websphere-automation-rest-compliance-report-structure
- name: IBM WebSphere Automation Rest Error Structure
  property_count: 2
  slug: websphere-automation-rest-error-structure
- name: IBM WebSphere Automation Rest Fix Structure
  property_count: 9
  slug: websphere-automation-rest-fix-structure
- name: IBM WebSphere Automation Rest Managed Server Structure
  property_count: 11
  slug: websphere-automation-rest-managed-server-structure
- name: IBM WebSphere Automation Rest Notification Structure
  property_count: 8
  slug: websphere-automation-rest-notification-structure
- name: IBM WebSphere Automation Rest Overall Health Structure
  property_count: 7
  slug: websphere-automation-rest-overall-health-structure
- name: IBM WebSphere Automation Rest Server Health Structure
  property_count: 9
  slug: websphere-automation-rest-server-health-structure
- name: IBM WebSphere Automation Rest Vulnerability Structure
  property_count: 10
  slug: websphere-automation-rest-vulnerability-structure
- name: IBM WebSphere Liberty Admin Rest Config Element Structure
  property_count: 2
  slug: websphere-liberty-admin-rest-config-element-structure
- name: IBM WebSphere Liberty Admin Rest Error Structure
  property_count: 3
  slug: websphere-liberty-admin-rest-error-structure
- name: IBM WebSphere Liberty Admin Rest Feature Structure
  property_count: 6
  slug: websphere-liberty-admin-rest-feature-structure
- name: IBM WebSphere Liberty Admin Rest Health Check Structure
  property_count: 2
  slug: websphere-liberty-admin-rest-health-check-structure
- name: IBM WebSphere Liberty Admin Rest Liberty Application Status Structure
  property_count: 3
  slug: websphere-liberty-admin-rest-liberty-application-status-structure
- name: IBM WebSphere Liberty Admin Rest Liberty Application Structure
  property_count: 6
  slug: websphere-liberty-admin-rest-liberty-application-structure
- name: IBM WebSphere Liberty Admin Rest Liberty Server Structure
  property_count: 9
  slug: websphere-liberty-admin-rest-liberty-server-structure
- name: IBM WebSphere Liberty Admin Rest Log Message Structure
  property_count: 6
  slug: websphere-liberty-admin-rest-log-message-structure
- name: IBM WebSphere Liberty Admin Rest Logging Config Structure
  property_count: 7
  slug: websphere-liberty-admin-rest-logging-config-structure
- name: IBM WebSphere Liberty Admin Rest Metrics Structure
  property_count: 2
  slug: websphere-liberty-admin-rest-metrics-structure
- name: IBM WebSphere Liberty Admin Rest Server Config Structure
  property_count: 4
  slug: websphere-liberty-admin-rest-server-config-structure
- name: IBM WebSphere Liberty Collective Controller Rest Cluster Status Structure
  property_count: 4
  slug: websphere-liberty-collective-controller-rest-cluster-status-structure
- name: IBM WebSphere Liberty Collective Controller Rest Collective Cluster Structure
  property_count: 5
  slug: websphere-liberty-collective-controller-rest-collective-cluster-structure
- name: IBM WebSphere Liberty Collective Controller Rest Collective Member Structure
  property_count: 8
  slug: websphere-liberty-collective-controller-rest-collective-member-structure
- name: IBM WebSphere Liberty Collective Controller Rest Controller Info Structure
  property_count: 7
  slug: websphere-liberty-collective-controller-rest-controller-info-structure
- name: IBM WebSphere Liberty Collective Controller Rest Error Structure
  property_count: 2
  slug: websphere-liberty-collective-controller-rest-error-structure
- name: IBM WebSphere Liberty Collective Controller Rest Host Structure
  property_count: 5
  slug: websphere-liberty-collective-controller-rest-host-structure
- name: IBM WebSphere Liberty Collective Controller Rest Member Status Structure
  property_count: 3
  slug: websphere-liberty-collective-controller-rest-member-status-structure
- name: IBM WebSphere Liberty Collective Controller Rest Scaling Policy Structure
  property_count: 8
  slug: websphere-liberty-collective-controller-rest-scaling-policy-structure
- name: IBM WebSphere Liberty Collective Controller Rest Shared Config Structure
  property_count: 4
  slug: websphere-liberty-collective-controller-rest-shared-config-structure
- name: IBM WebSphere Liberty Rest Connector Attribute Value Structure
  property_count: 3
  slug: websphere-liberty-rest-connector-attribute-value-structure
- name: IBM WebSphere Liberty Rest Connector Error Structure
  property_count: 2
  slug: websphere-liberty-rest-connector-error-structure
- name: IBM WebSphere Liberty Rest Connector M Bean Detail Structure
  property_count: 6
  slug: websphere-liberty-rest-connector-m-bean-detail-structure
- name: IBM WebSphere Liberty Rest Connector M Bean Info Structure
  property_count: 4
  slug: websphere-liberty-rest-connector-m-bean-info-structure
- name: IBM WebSphere Liberty Rest Connector Notification Structure
  property_count: 6
  slug: websphere-liberty-rest-connector-notification-structure
- name: IBM WebSphere Liberty Rest Connector Notification Subscription Structure
  property_count: 4
  slug: websphere-liberty-rest-connector-notification-subscription-structure
- name: IBM WebSphere Mq Rest Channel Create Structure
  property_count: 5
  slug: websphere-mq-rest-channel-create-structure
- name: IBM WebSphere Mq Rest Channel Structure
  property_count: 6
  slug: websphere-mq-rest-channel-structure
- name: IBM WebSphere Mq Rest Error Structure
  property_count: 1
  slug: websphere-mq-rest-error-structure
- name: IBM WebSphere Mq Rest Message Structure
  property_count: 9
  slug: websphere-mq-rest-message-structure
- name: IBM WebSphere Mq Rest Queue Create Structure
  property_count: 6
  slug: websphere-mq-rest-queue-create-structure
- name: IBM WebSphere Mq Rest Queue Manager Structure
  property_count: 8
  slug: websphere-mq-rest-queue-manager-structure
- name: IBM WebSphere Mq Rest Queue Structure
  property_count: 11
  slug: websphere-mq-rest-queue-structure
- name: IBM WebSphere Mq Rest Queue Update Structure
  property_count: 5
  slug: websphere-mq-rest-queue-update-structure
- name: IBM WebSphere Mq Rest Subscription Structure
  property_count: 6
  slug: websphere-mq-rest-subscription-structure
- name: IBM WebSphere Mq Rest Topic Create Structure
  property_count: 4
  slug: websphere-mq-rest-topic-create-structure
- name: IBM WebSphere Mq Rest Topic Structure
  property_count: 7
  slug: websphere-mq-rest-topic-structure
- name: IBM WebSphere Structure
  property_count: 0
  slug: websphere-structure
jsonld:
- class_count: 3
  name: context Context
  property_count: 11
  slug: context
- class_count: 0
  name: Open Libertys Context
  property_count: 0
  slug: open-libertys-context
- class_count: 0
  name: Websphere Admin Rest Context
  property_count: 0
  slug: websphere-admin-rest-context
- class_count: 0
  name: Websphere Automation Rest Context
  property_count: 0
  slug: websphere-automation-rest-context
- class_count: 59
  name: Websphere Context
  property_count: 172
  slug: websphere-context
- class_count: 0
  name: Websphere Liberty Admin Rest Context
  property_count: 0
  slug: websphere-liberty-admin-rest-context
- class_count: 0
  name: Websphere Liberty Collective Controller Rest Context
  property_count: 0
  slug: websphere-liberty-collective-controller-rest-context
- class_count: 0
  name: Websphere Liberty Rest Connector Context
  property_count: 0
  slug: websphere-liberty-rest-connector-context
- class_count: 0
  name: Websphere Mq Rest Context
  property_count: 0
  slug: websphere-mq-rest-context
layout: provider
modified: '2026-05-19'
name: IBM WebSphere
nav: Providers
network: true
overview: 'IBM WebSphere publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Authentication API, Batch API, Channels API, and 32 more. Tagged areas include Application Server, Cloud-Native, Enterprise Java, J2EE, and Microservices.


  The IBM WebSphere catalog on APIs.io includes 9 JSON-LD contexts and 3 Spectral governance rulesets.


  IBM WebSphere''s developer surface includes signup flow, authentication, support, documentation, getting-started guide, changelog, pricing, and 57 more developer resources.'
plans:
- name: IBM WebSphere Plans Pricing
  plan_count: 1
  slug: websphere-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: IBM WebSphere Rate Limits
  slug: websphere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IBM WebSphere — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: websphere-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: IBM WebSphere API Rules
  rule_count: 71
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 18
  slug: websphere-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: IBM WebSphere API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: websphere-spectral-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.0
    catalog_earned_first_party: 8.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.9
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 72.3
    developer_ergonomics: 72.7
    discoverability: 71.4
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/websphere/websphere-2026-06-20T201348.png
security:
- kind: authentication
  name: IBM WebSphere Authentication
  slug: websphere-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: IBM WebSphere Domain Security
  slug: websphere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IBM WebSphere Vulnerability Disclosure
  slug: websphere-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: websphere-data-source-connection-test
  slug: websphere-data-source-connection-test
  url: https://artifacts.apis.io/websphere/skills/websphere-data-source-connection-test.md
- name: websphere-manage-channels
  slug: websphere-manage-channels
  url: https://artifacts.apis.io/websphere/skills/websphere-manage-channels.md
- name: websphere-notifications-read
  slug: websphere-notifications-read
  url: https://artifacts.apis.io/websphere/skills/websphere-notifications-read.md
- name: websphere-send-and-receive-message
  slug: websphere-send-and-receive-message
  url: https://artifacts.apis.io/websphere/skills/websphere-send-and-receive-message.md
slug: websphere
tags:
- Application Server
- Cloud-Native
- Enterprise Java
- J2EE
- Microservices
- Middleware
use_cases:
- Enterprise Application Hosting and Deployment
- Microservices Architecture with Liberty
- Message-Driven Integration with IBM MQ
- Automated Compliance and Security Patching
- Batch Processing and Job Management
- Centralized Multi-Server Administration
website: https://www.ibm.com/products/websphere-application-server
---
