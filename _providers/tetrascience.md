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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 7
  name: TetraScience Agentic Access
  operation_count: 246
  slug: tetrascience-agentic-access
  summary_line: 246 operations · 78 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Access Groups API from TetraScience — 6 operation(s) for access groups.
  name: TetraScience Access Groups API
  phrasing_intents:
  - id: deleteV1AccessGroupsById
    intent: Delete an access group
    question: How do I delete an access group?
  - id: getV1AccessGroupsById
    intent: Get an access group's details
    question: What are the rules and status of a specific access group?
  - id: putV1AccessGroupsById
    intent: Edit an access group
    question: How do I rename an access group or change its data access rules?
  - id: deleteV1AccessGroupsByIdUserByUserId
    intent: Remove a user from an access group
    question: How do I take a user out of an access group?
  - id: getV1AccessGroups
    intent: List an organization's access groups
    question: Which access groups exist in my organization?
  - id: postV1AccessGroups
    intent: Create an access group
    question: How do I create a new access group with data access rules?
  - id: getV1AccessGroupsUserById
    intent: List access groups a user belongs to
    question: Which access groups does a particular user belong to?
  - id: postV1AccessGroupsByIdUser
    intent: Add a user to an access group
    question: How do I add a user to an access group?
  phrasing_ops: 9
  slug: tetrascience-access-groups-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Agents API from TetraScience — 8 operation(s) for agents.
  name: TetraScience Agents API
  phrasing_intents:
  - id: agent-command-queue-enable
    intent: Enable or disable an agent's command queue
    question: How do I turn on the command queue for an agent?
  - id: agent-command-queue-get
    intent: Get an agent's command queue
    question: What commands are waiting in a File-Log agent's command queue?
  - id: agent-create
    intent: Create an agent
    question: How do I create a new agent that pulls files from a Data Hub?
  - id: agents-get
    intent: List agents
    question: Which agents are registered in my tenant?
  - id: agent-enable
    intent: Enable or disable an agent
    question: How do I turn an agent on or off?
  - id: agent-get-configuration-list
    intent: List past configurations of a File-Log agent
    question: What configurations has my File-Log agent had in the past?
  - id: agent-get-configuration
    intent: Get the latest File-Log agent configuration
    question: What are the latest cloud or local paths configured on my File-Log agent?
  - id: agent-post-configuration
    intent: Configure a File-Log Agent's paths
    question: Can I add new paths to a running File-Log Agent?
  phrasing_ops: 13
  slug: tetrascience-agents-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The ai-workflows API from TetraScience — 8 operation(s) for ai-workflows.
  name: TetraScience AI Workflows API
  phrasing_intents:
  - id: getAiWorkflowArtifactByNamespace
    intent: List AI workflows in a namespace
    question: Which AI workflows are published in a given namespace?
  - id: getAiWorkflowArtifactByNamespaceAndSlug
    intent: List AI workflows by namespace and slug
    question: What AI workflows match a particular slug in a namespace?
  - id: getAiWorkflowArtifactByNamespaceSlugAndFileSlug
    intent: Get a file from an AI workflow
    question: How do I download a specific file inside an AI workflow?
  - id: getAiWorkflowArtifactByNamespaceSlugAndVersion
    intent: Get one AI workflow by version
    question: What does a specific version of an AI workflow contain?
  - id: getAiWorkflowArtifactFileSlugs
    intent: List files in an AI workflow
    question: Which files are inside an AI workflow?
  - id: getAiWorkflowArtifactLabels
    intent: Get labels on an AI workflow
    question: What labels are attached to an AI workflow?
  - id: getAiWorkflowArtifacts
    intent: List all AI workflows
    question: Which AI workflows exist across the platform?
  - id: searchAiWorkflowArtifacts
    intent: Search AI workflows by keyword
    question: How do I find AI workflows by name or description?
  phrasing_ops: 8
  slug: tetrascience-ai-workflows-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Attributes API from TetraScience — 2 operation(s) for attributes.
  name: TetraScience Attributes API
  phrasing_intents:
  - id: DL-FI-add-labels
    intent: Add labels to a file
    question: How do I tag a file in the data lake for better organization?
  - id: DL-FI-delete-labels
    intent: Remove labels from a file
    question: How do I remove a label from a file?
  - id: DL-FI-dl-post-metadata-and-tags-of-a-file
    intent: Add metadata or tags to a file
    question: How do I add tags to a file in the data lake?
  - id: DL-FI-dl-retrieve-metadata-and-tags-of-a-file
    intent: Get a file's metadata and tags
    question: What metadata and tags does a file in the data lake have?
  - id: DL-FI-dl-update-metadata-and-tags-of-a-file
    intent: Replace a file's metadata and tags
    question: How do I overwrite the metadata and tags on a file?
  phrasing_ops: 5
  slug: tetrascience-attributes-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Audit Trail API from TetraScience — 1 operation(s) for audit trail.
  name: TetraScience Audit Trail API
  phrasing_intents:
  - id: getAuditTrail
    intent: Get audit trail entries
    question: Who changed a dataset or pipeline in my tenant?
  phrasing_ops: 1
  slug: tetrascience-audit-trail-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The clusters API from TetraScience — 2 operation(s) for clusters.
  name: TetraScience Clusters API
  phrasing_intents:
  - id: DL-FI-listDatabricksClusterPolicies
    intent: List Databricks cluster policies
    question: Which Databricks cluster policies are available on the platform?
  - id: DL-FI-listDatabricksClusters
    intent: List Databricks clusters
    question: What Databricks clusters exist in my pipeline?
  phrasing_ops: 2
  slug: tetrascience-clusters-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Commands API from TetraScience — 4 operation(s) for commands.
  name: TetraScience Commands API
  phrasing_intents:
  - id: ag-create-command
    intent: Create and send a command to an agent
    question: How do I send a command to an on-premises connector or agent?
  - id: ag-purge-queue
    intent: Purge all commands from a queue
    question: How do I clear every command waiting in an agent's queue?
  - id: ag-search-commands
    intent: Search on-premises commands
    question: Which commands sent to a particular agent failed?
  - id: get-command-history
    intent: Get a command's status history
    question: Who changed a command and when?
  - id: get-one-command
    intent: Get one command's details
    question: What action, payload and expiration does a specific command have?
  - id: list-command-actions
    intent: List distinct command actions
    question: What command actions can I send to on-premises agents?
  phrasing_ops: 6
  slug: tetrascience-commands-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Connectors API from TetraScience — 23 operation(s) for connectors.
  name: TetraScience Connectors API
  phrasing_intents:
  - id: ConnectorController_getAll
    intent: List data acquisition connectors
    question: Which data acquisition connectors are available to pull data into TetraScience?
  - id: ConnectorController_getById
    intent: Get a data acquisition connector
    question: How do I see the configuration of one data acquisition connector?
  - id: ConnectorController_getFileMetrics
    intent: Get a connector's file metrics
    question: What resource usage and file error rates does a data connector report?
  - id: ConnectorController_getFiles
    intent: List files reported by a connector
    question: Which files has a data acquisition connector reported, including failed ones?
  - id: ConnectorController_getFileStats
    intent: Get file statistics for a connector
    question: How many files has a data acquisition connector reported in each status?
  - id: getConnectorArtifactByNamespace
    intent: List connector artifacts in a namespace
    question: Which connector artifacts exist in a given namespace?
  - id: getConnectorArtifactByNamespaceAndSlug
    intent: List connector artifacts by namespace and slug
    question: What connector artifacts match a namespace and slug?
  - id: getConnectorArtifactByNamespaceSlugAndFileSlug
    intent: Get a connector artifact file
    question: How do I download a specific file from a connector artifact?
  phrasing_ops: 23
  slug: tetrascience-connectors-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Data Acquisition API from TetraScience — 6 operation(s) for data acquisition.
  name: TetraScience Data Acquisition API
  phrasing_intents:
  - id: agent-temp-aws-credentials
    intent: Get temporary AWS credentials for an agent
    question: How does an agent get temporary AWS credentials to upload files and write logs?
  - id: user-defined-integration-agent-configuration
    intent: Get S3 and CloudWatch settings for an agent
    question: What S3 bucket and CloudWatch log group settings does an agent need to upload files and logs?
  - id: user-defined-integration-agent-status-heart-beat
    intent: Send an agent heartbeat to the platform
    question: How often should an agent send heartbeats to the platform?
  - id: user-defined-integration-agent-status-setting-update
    intent: Start or stop an agent's data acquisition
    question: How do I tell the platform an agent has started or stopped?
  - id: user-defined-integration-agent-system-metric-upload
    intent: Upload system metrics from an agent
    question: How can an agent report CPU and memory metrics of itself and its host?
  - id: user-defined-integration-file-upload
    intent: Upload a file to TetraScience Cloud
    question: How do I upload a file to TetraScience Cloud through an agent?
  - id: user-defined-integration-log-upload
    intent: Upload logs from a user-defined agent
    question: How do I upload my own agent's log files to TetraScience Cloud?
  phrasing_ops: 7
  slug: tetrascience-data-acquisition-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Data App Providers API from TetraScience — 3 operation(s) for data app providers.
  name: TetraScience Data App Providers API
  phrasing_intents:
  - id: create-a-data-app-provider
    intent: Create a data app provider
    question: How do I register a new data app provider for my organization?
  - id: fetch-data-app-providers
    intent: List data app providers for an org
    question: Which data app providers are registered in my organization?
  - id: delete-a-data-app-provider
    intent: Delete a data app provider
    question: How do I remove a data app provider from the platform?
  - id: fetch-a-data-app-provider
    intent: Get a data app provider
    question: What type and secrets does a specific data app provider have?
  - id: update-a-data-app-provider
    intent: Update a data app provider
    question: How do I rename an existing data app provider?
  - id: fetch-data-app-provider-templates
    intent: List data app provider templates
    question: What provider templates can I use when creating a data app provider?
  phrasing_ops: 6
  slug: tetrascience-data-app-providers-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Data Apps API from TetraScience — 12 operation(s) for data apps.
  name: TetraScience Data Apps API
  phrasing_intents:
  - id: check-data-app-rules
    intent: Count data apps matching access rules
    question: How many data apps match my access control rules?
  - id: clear-embed-cookies
    intent: Clear data app embed cookies
    question: How do I clear the cookies stored for a data app in the embed?
  - id: delete-data-app-connector-key-value-by-key
    intent: Delete a data app connector key value
    question: How do I delete a saved key value from a data app connector?
  - id: fetch-data-app-connector-key-value-by-key
    intent: Get a data app connector key value
    question: How do I read a saved key value from a data app's connector?
  - id: download-container-logs
    intent: Download container logs for a data app
    question: How do I download the full container logs for a data app?
  - id: execute-dml-query
    intent: Run a DML query on a data app
    question: How do I run a DML query against an external or lakehouse schema through a data app?
  - id: fetch-all-data-apps
    intent: List installed data apps
    question: Which data apps are installed in my organization?
  - id: fetch-container-data-app
    intent: Get a container data app
    question: How do I look up a container data app by its connector or data app ID?
  phrasing_ops: 14
  slug: tetrascience-data-apps-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The databricks API from TetraScience — 2 operation(s) for databricks.
  name: TetraScience Databricks API
  phrasing_intents:
  - id: DL-FI-listDatabricksClusterPolicies
    intent: List Databricks cluster policies
    question: Which Databricks cluster policies does my platform have?
  - id: DL-FI-listDatabricksClusters
    intent: List Databricks clusters
    question: What Databricks clusters are running on my platform?
  phrasing_ops: 2
  slug: tetrascience-databricks-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Edit Subscriptions API from TetraScience — 4 operation(s) for edit subscriptions.
  name: TetraScience Edit Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Request a new external event subscription
    question: How do I get external events sent to an Amazon EventBridge bus?
  - id: deleteSubscription
    intent: Request deletion of an external event subscription
    question: How do I stop external events going to a bus?
  - id: getAllAvailableEventTypes
    intent: List external event types available to subscribe to
    question: Which external event types can I subscribe to?
  - id: updateSubscription
    intent: Request changes to an external event subscription
    question: How do I change which events a subscription listens to?
  phrasing_ops: 4
  slug: tetrascience-edit-subscriptions-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Embedded Data Apps API from TetraScience — 1 operation(s) for embedded data apps.
  name: TetraScience Embedded Data Apps API
  phrasing_intents:
  - id: create-or-delete-embedded-data-app
    intent: Install, update or uninstall Data Apps
    question: How do I install a Data App in my organization?
  - id: fetch-all-available-data-apps
    intent: Browse Data Apps available for installation
    question: Which Data Apps can I install in my organization?
  phrasing_ops: 2
  slug: tetrascience-embedded-data-apps-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Files API from TetraScience — 5 operation(s) for files.
  name: TetraScience Files API
  phrasing_intents:
  - id: DL-FI-dl-delete-a-file
    intent: Soft delete a file from the data lake
    question: How do I remove a file from the data lake but keep it recoverable?
  - id: DL-FI-dl-retrieve-a-file
    intent: Retrieve a file from the data lake
    question: How do I download a file from the data lake?
  - id: DL-FI-dl-upload-a-file
    intent: Upload a file to the data lake
    question: How do I upload a file to the data lake?
  - id: DL-FI-get-file-information
    intent: Get information about a file
    question: Where is a file stored and what integration created it?
  - id: DL-FI-get-file-versions
    intent: List a file's version history
    question: What changes have been made to a file over time?
  phrasing_ops: 5
  slug: tetrascience-files-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Hubs API from TetraScience — 2 operation(s) for hubs.
  name: TetraScience Hubs API
  phrasing_intents:
  - id: HubController_getAll
    intent: List data acquisition hubs
    question: Which data acquisition hubs exist in my TetraScience account?
  - id: HubController_getById
    intent: Get a data acquisition hub
    question: What are the details of one data acquisition hub?
  phrasing_ops: 2
  slug: tetrascience-hubs-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The IDS API from TetraScience — 8 operation(s) for ids.
  name: TetraScience IDS API
  phrasing_intents:
  - id: getIdsArtifactByNamespace
    intent: List IDS artifacts in a namespace
    question: Which IDS artifacts exist in a given namespace?
  - id: getIdsArtifactByNamespaceAndSlug
    intent: List IDS artifacts with a slug in a namespace
    question: What IDS artifacts share a slug within a namespace?
  - id: getIdsArtifactByNamespaceSlugAndFileSlug
    intent: Get the contents of an IDS file
    question: How do I download the file contents of an IDS artifact?
  - id: getIdsArtifactByNamespaceSlugAndVersion
    intent: Get one IDS artifact by namespace, slug and version
    question: What does a specific version of an IDS artifact contain?
  - id: getIdsArtifactLabels
    intent: List labels on an IDS artifact
    question: Which labels are attached to an IDS artifact?
  - id: getIdsArtifactRelationships
    intent: List artifacts related to an IDS
    question: What other artifacts is an IDS artifact related to?
  - id: getIdsArtifacts
    intent: List all IDS artifacts
    question: Which IDS artifacts exist across the platform?
  - id: searchIds
    intent: Search IDS artifacts by keyword
    question: How do I find IDS artifacts by a keyword?
  phrasing_ops: 8
  slug: tetrascience-ids-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The lakehouse API from TetraScience — 8 operation(s) for lakehouse.
  name: TetraScience Lakehouse API
  phrasing_intents:
  - id: getLakehouseArtifactByNamespaceAndSlug
    intent: List lakehouse artifacts by namespace and slug
    question: Which lakehouse artifacts exist under a given namespace and slug?
  - id: getLakehouseArtifactByNamespaceSlugAndFileSlug
    intent: Get a file's contents from a lakehouse
    question: How do I read the contents of a file inside a lakehouse?
  - id: getLakehouseArtifactByNamespaceSlugAndVersion
    intent: Get one lakehouse artifact by namespace, slug and version
    question: What does a specific lakehouse artifact contain at a given version?
  - id: getLakehouseArtifactFileSlugs
    intent: List file slugs in a lakehouse
    question: Which files are available in a lakehouse artifact?
  - id: getLakehouseArtifactLabels
    intent: Get labels on a lakehouse artifact
    question: What labels are attached to a lakehouse artifact?
  - id: getLakehouseArtifacts
    intent: List all lakehouse artifacts
    question: What lakehouse artifacts exist across the platform?
  - id: getLakehouseArtifactsByNamespace
    intent: List lakehouse artifacts in a namespace
    question: Which lakehouse artifacts belong to a namespace?
  - id: searchLakehouseArtifacts
    intent: Search lakehouse artifacts
    question: How do I search lakehouse artifacts by keyword?
  phrasing_ops: 8
  slug: tetrascience-lakehouse-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Linked Data Apps API from TetraScience — 2 operation(s) for linked data apps.
  name: TetraScience Linked Data Apps API
  phrasing_intents:
  - id: create-linked-data-app
    intent: Create a linked data app
    question: How do I add a new linked data app to my tenant?
  - id: delete-linked-data-app
    intent: Delete a linked data app
    question: How do I remove a linked data app from my tenant?
  - id: update-linked-data-app
    intent: Update a linked data app
    question: How do I change the URL of an existing linked data app?
  phrasing_ops: 3
  slug: tetrascience-linked-data-apps-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Login API from TetraScience — 7 operation(s) for login.
  name: TetraScience Login API
  phrasing_intents:
  - id: getLoginConfig
    intent: Get the global login configuration
    question: Is single sign-on enabled on the platform?
  - id: getLoginSso
    intent: Complete an SSO login with an authorization code
    question: How do I finish a single sign-on login with an authorization code?
  - id: getBySubdomainLoginConfig
    intent: Get a tenant's login config by subdomain
    question: What SSO settings does a specific tenant have?
  - id: getBySubdomainLoginSso
    intent: Complete SSO login for a tenant subdomain
    question: Can I finish an SSO login for a specific tenant?
  - id: postLoginForgotPasswordRequest
    intent: Send a password reset email
    question: How do I send a password reset email to a user?
  - id: postLogin
    intent: Log in a user with email and password
    question: How do I authenticate a user with their email and password?
  - id: putLoginUpdateExpired
    intent: Update an expired password
    question: How do I change a password that has already expired?
  phrasing_ops: 7
  slug: tetrascience-login-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Logs API from TetraScience — 1 operation(s) for logs.
  name: TetraScience Logs API
  phrasing_intents:
  - id: DL-FI-dl-get-queryActivityLog
    intent: Query Data Lake system logs
    question: Who changed files in our Data Lake recently?
  phrasing_ops: 1
  slug: tetrascience-logs-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Organizations API from TetraScience — 3 operation(s) for organizations.
  name: TetraScience Organizations API
  phrasing_intents:
  - id: deleteV1OrganizationsByOrganizationIdUsersByUserId
    intent: Remove a user from an organization
    question: How do I revoke a user's access to my organization?
  - id: DL-FI-postApiV1OrganizationsOrganizationidUsers
    intent: Add a user to an organization
    question: How do I invite a new user to my organization?
  - id: getV1OrganizationsByOrganizationIdUsers
    intent: List users in an organization
    question: Who are the users in my organization and what roles do they hold?
  - id: getV1OrganizationsByOrganizationId
    intent: Get an organization's details
    question: What are the settings and subdomain of my organization?
  - id: putV1OrganizationsByOrganizationId
    intent: Update an organization's settings
    question: How do I change my organization's name, logo or email domain?
  phrasing_ops: 5
  slug: tetrascience-organizations-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Pipelines API from TetraScience — 17 operation(s) for pipelines.
  name: TetraScience Pipelines API
  phrasing_intents:
  - id: DL-FI-createBulkProcessJob
    intent: Process files over a date range with a pipeline
    question: How do I run a pipeline over a date range for all files?
  - id: DL-FI-createPipeline
    intent: Create a new Experiment data pipeline
    question: How do I create a new data pipeline for my experiments?
  - id: DL-FI-getPipeline
    intent: Get a pipeline's details
    question: What does a particular pipeline contain?
  - id: DL-FI-getRevision
    intent: Get a pipeline's revision
    question: How do I see what a pipeline looked like at a specific revision?
  - id: DL-FI-getRevisions
    intent: List a pipeline's revision history
    question: What revisions exist for a pipeline?
  - id: DL-FI-importPipeline
    intent: Import a pipeline from a file
    question: How do I import a pipeline from a file?
  - id: DL-FI-listAllPipelineIds
    intent: List all pipeline IDs
    question: Which pipeline IDs exist in the platform?
  - id: DL-FI-listDatabricksClusterPolicies
    intent: List Databricks cluster policies
    question: What Databricks cluster policies are available?
  phrasing_ops: 17
  slug: tetrascience-pipelines-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Protocols API from TetraScience — 11 operation(s) for protocols.
  name: TetraScience Protocols API
  phrasing_intents:
  - id: getIdsArtifactFileSlugs
    intent: List file slugs of an IDS artifact
    question: Which files are attached to an IDS artifact?
  - id: getProtocolArtifactByNamespace
    intent: List protocols in a namespace
    question: What protocols exist in a given namespace?
  - id: getProtocolArtifactByNamespaceAndSlug
    intent: List protocols for a namespace and slug
    question: Which versions of a protocol slug exist in a namespace?
  - id: getProtocolArtifactByNamespaceSlugAndFileSlug
    intent: Get a protocol file's contents
    question: How do I read the contents of a file inside a protocol?
  - id: getProtocolArtifactByNamespaceSlugAndVersion
    intent: Get one protocol artifact
    question: What does a specific version of a protocol contain?
  - id: getProtocolArtifactFileSlugs
    intent: List file slugs of a protocol
    question: Which files are inside a protocol artifact?
  - id: getProtocolArtifactLabels
    intent: Get labels on a protocol
    question: What labels are attached to a protocol artifact?
  - id: getProtocolArtifactRelationships
    intent: Get artifacts a protocol depends on
    question: Which other artifacts does a protocol depend on?
  phrasing_ops: 11
  slug: tetrascience-protocols-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Requests API from TetraScience — 5 operation(s) for requests.
  name: TetraScience Requests API
  phrasing_intents:
  - id: createSubscription
    intent: Request a subscription to external events
    question: How do I get external events sent to an Amazon EventBridge bus?
  - id: deleteRequest
    intent: Delete an external event subscription request
    question: How do I cancel an external event subscription request?
  - id: getRequest
    intent: Get an external event subscription request
    question: What is the status of an external event subscription request?
  - id: deleteSubscription
    intent: Request deletion of a subscription
    question: How do I stop a subscription from sending events?
  - id: getRequests
    intent: List recent external event requests
    question: Which external event subscription requests have been made recently?
  - id: updateSubscription
    intent: Request changes to a subscription
    question: How do I change which event types a subscription listens for?
  phrasing_ops: 6
  slug: tetrascience-requests-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Roles API from TetraScience — 5 operation(s) for roles.
  name: TetraScience Roles API
  phrasing_intents:
  - id: deleteV1RolesByRoleId
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: getV1RolesByRoleId
    intent: Get a role by ID
    question: How do I look up a single role's scopes and SSO mappings?
  - id: putV1RolesByRoleId
    intent: Update a role's scopes and SSO mappings
    question: How do I change the policy scopes on an existing role?
  - id: getV1RolesPolicies
    intent: List the policies a role can have
    question: Which policy scopes are supported for roles?
  - id: getV1RolesByRoleIdUsers
    intent: List users with a role
    question: Who are the users assigned to a given role?
  - id: postV1RolesByRoleIdUsers
    intent: Add or remove users from a role
    question: How do I add a user to a role?
  - id: getV1Roles
    intent: List all roles in an organization
    question: What roles exist in my organization?
  - id: postV1Roles
    intent: Create a role
    question: How do I create a new role with specific scopes?
  phrasing_ops: 9
  slug: tetrascience-roles-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Schemas API from TetraScience — 9 operation(s) for schemas.
  name: TetraScience Schemas API
  phrasing_intents:
  - id: DL-FI-dl-list-schemas
    intent: List all IDS schemas in the organization
    question: How do I see every Intermediate Data Schema in my organization?
  - id: getSchemaArtifactByNamespace
    intent: List schema artifacts by namespace
    question: Which schema artifacts exist in a given namespace?
  - id: getSchemaArtifactByNamespaceAndSlug
    intent: List schema artifacts by namespace and slug
    question: What schema artifacts share a namespace and slug?
  - id: getSchemaArtifactByNamespaceSlugAndFileSlug
    intent: Get a file from a schema artifact
    question: How do I read the JSON schema file of a schema artifact?
  - id: getSchemaArtifactByNamespaceSlugAndVersion
    intent: Get one schema artifact by version
    question: How do I fetch a specific version of a schema artifact?
  - id: getSchemaArtifactFileSlugs
    intent: List the files available in a schema artifact
    question: Which files are included in a schema artifact?
  - id: getSchemaArtifactLabels
    intent: Get labels on a schema artifact
    question: What labels are attached to a schema artifact?
  - id: getSchemaArtifacts
    intent: List all schema artifacts
    question: How do I list every schema artifact across the organization?
  phrasing_ops: 9
  slug: tetrascience-schemas-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Search API from TetraScience — 2 operation(s) for search.
  name: TetraScience Search API
  phrasing_intents:
  - id: DL-FI-dl-search-files-via-elasticsearch-query
    intent: Search data lake files with an Elasticsearch query
    question: How do I run an advanced Elasticsearch query to find files in my data lake?
  - id: DL-FI-search-files-get
    intent: Search files (GET, deprecated)
    question: Can I still search files by metadata with the deprecated GET search?
  - id: DL-FI-search-files-post
    intent: Search files (POST, deprecated)
    question: Can I still search files by metadata with the deprecated POST search?
  phrasing_ops: 3
  slug: tetrascience-search-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Task Scripts API from TetraScience — 8 operation(s) for task scripts.
  name: TetraScience Task Scripts API
  phrasing_intents:
  - id: getTaskScriptArtifactByNamespace
    intent: List task scripts in a namespace
    question: Which task scripts are available in a given namespace?
  - id: getTaskScriptArtifactByNamespaceAndSlug
    intent: List task scripts by namespace and slug
    question: What task scripts exist under a namespace with a particular slug?
  - id: getTaskScriptArtifactByNamespaceSlugAndFileSlug
    intent: Get a file inside a task script
    question: How do I read the contents of one file inside a task script?
  - id: getTaskScriptArtifactByNamespaceSlugAndVersion
    intent: Get a single task script version
    question: What does one specific version of a task script contain?
  - id: getTaskScriptArtifactLabels
    intent: List labels on a task script
    question: Which labels are attached to a task script?
  - id: getTaskScriptArtifactRelationships
    intent: List artifacts a task script depends on
    question: Which other artifacts does a task script depend on?
  - id: getTaskScriptArtifacts
    intent: List all task scripts
    question: What task scripts exist across the platform?
  - id: searchTaskScripts
    intent: Search task scripts by keyword
    question: How do I find task scripts by name or description?
  phrasing_ops: 8
  slug: tetrascience-task-scripts-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Tenants API from TetraScience — 4 operation(s) for tenants.
  name: TetraScience Tenants API
  phrasing_intents:
  - id: getV1TenantsByTenantIdOrganizations
    intent: List organizations in a tenant
    question: Which organizations belong to a tenant?
  - id: getV1TenantsByTenantIdUsers
    intent: List users in a tenant
    question: Who are the users in a tenant?
  - id: getV1TenantsByTenantId
    intent: Get a tenant's information
    question: What are the details of a tenant?
  - id: putV1TenantsByTenantId
    intent: Update a tenant's settings
    question: How do I change a tenant's password expiry or idle timeout?
  - id: getV1Tenants
    intent: List tenants
    question: Which tenants exist in the platform?
  - id: postV1Tenants
    intent: Create a tenant
    question: How do I create a new tenant?
  phrasing_ops: 6
  slug: tetrascience-tenants-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The tetraflows API from TetraScience — 8 operation(s) for tetraflows.
  name: TetraScience Tetraflows API
  phrasing_intents:
  - id: getTetraflowArtifactByNamespaceAndSlug
    intent: List tetraflow artifacts by namespace and slug
    question: What tetraflow artifacts exist under a given namespace and slug?
  - id: getTetraflowArtifactByNamespaceSlugAndFileSlug
    intent: Get a file inside a tetraflow artifact
    question: How do I download a specific file from a tetraflow artifact?
  - id: getTetraflowArtifactByNamespaceSlugAndVersion
    intent: Get one tetraflow artifact by version
    question: What does a specific version of a tetraflow artifact contain?
  - id: getTetraflowArtifactFileSlugs
    intent: List file slugs in a tetraflow artifact
    question: Which files are included in a tetraflow artifact?
  - id: getTetraflowArtifactLabels
    intent: Get labels on a tetraflow artifact
    question: What labels are attached to a tetraflow artifact?
  - id: getTetraflowArtifacts
    intent: List all tetraflow artifacts
    question: What tetraflow artifacts exist across the platform?
  - id: getTetraflowArtifactsByNamespace
    intent: List tetraflow artifacts in a namespace
    question: Which tetraflow artifacts are in a particular namespace?
  - id: searchTetraflows
    intent: Search tetraflow artifacts
    question: How do I search tetraflow artifacts by keyword?
  phrasing_ops: 8
  slug: tetrascience-tetraflows-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The tetraspheres API from TetraScience — 8 operation(s) for tetraspheres.
  name: TetraScience Tetraspheres API
  phrasing_intents:
  - id: getTetrasphereArtifactByNamespace
    intent: List tetraspheres in a namespace
    question: Which tetrasphere artifacts exist in a given namespace?
  - id: getTetrasphereArtifactByNamespaceAndSlug
    intent: List tetraspheres in a namespace with a slug
    question: What tetraspheres exist under a namespace and slug?
  - id: getTetrasphereArtifactByNamespaceSlugAndFileSlug
    intent: Get a file inside a tetrasphere
    question: How do I download a specific file from a tetrasphere?
  - id: getTetrasphereArtifactByNamespaceSlugAndVersion
    intent: Get one tetrasphere by version
    question: What does a specific version of a tetrasphere artifact contain?
  - id: getTetrasphereArtifactFileSlugs
    intent: List file slugs in a tetrasphere
    question: Which files are inside a tetrasphere artifact?
  - id: getTetrasphereArtifactLabels
    intent: Get labels on a tetrasphere
    question: What labels are attached to a tetrasphere artifact?
  - id: getTetrasphereArtifacts
    intent: List all tetrasphere artifacts
    question: Which tetrasphere artifacts exist across the platform?
  - id: searchTetrasphereArtifacts
    intent: Search tetrasphere artifacts
    question: How do I find tetrasphere artifacts by keyword?
  phrasing_ops: 8
  slug: tetrascience-tetraspheres-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Users API from TetraScience — 10 operation(s) for users.
  name: TetraScience Users API
  phrasing_intents:
  - id: getV1UsersMe
    intent: Get the current user's details
    question: Which user am I logged in as on the TetraScience platform?
  - id: getV1UsersByUserIdRoles
    intent: List a user's roles
    question: What roles does a given user hold in the organization?
  - id: postV1UsersByUserIdRoles
    intent: Add roles to a user
    question: How do I add a new role to an existing user?
  - id: putV1UsersByUserIdRoles
    intent: Change a user's roles
    question: Can I change the roles assigned to a particular user?
  - id: getV1UsersByUserId
    intent: Get a user by ID
    question: How do I look up a user's profile by their ID?
  - id: putV1UsersByUserId
    intent: Update a user's name
    question: How do I change a user's first or last name?
  - id: postV1UsersMeOrganizations
    intent: Set my default organization
    question: How do I set the organization I'm signed in to by default?
  - id: postV1UsersByUserIdTokenRevoke
    intent: Revoke a user's API token
    question: How do I invalidate a user's API token?
  phrasing_ops: 13
  slug: tetrascience-users-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The View Subscriptions API from TetraScience — 2 operation(s) for view subscriptions.
  name: TetraScience View Subscriptions API
  phrasing_intents:
  - id: getSubscription
    intent: Get one external event subscription
    question: How do I look up a single external event subscription by ID?
  - id: getSubscriptions
    intent: List external event subscriptions
    question: Which external event subscriptions exist in my organization?
  phrasing_ops: 2
  slug: tetrascience-view-subscriptions-api
- baseURL: https://api.tetrascience.com
  baseurl_source: declared
  description: The Workflows API from TetraScience — 5 operation(s) for workflows.
  name: TetraScience Workflows API
  phrasing_intents:
  - id: DL-FI-get-single-workflow
    intent: Get a data pipeline workflow
    question: How do I see the details of one data pipeline workflow?
  - id: DL-FI-pipeline-search-workflows
    intent: Search workflows by pipeline
    question: How do I find the workflows of one pipeline?
  - id: DL-FI-search-workflows-draft
    intent: Search workflows in the draft search
    question: How do I search workflows through the draft search endpoint?
  - id: DL-FI-search-workflows
    intent: Search workflows (legacy endpoint)
    question: How do I use the deprecated workflows search endpoint?
  - id: DL-FI-status-by-pipeline
    intent: Get pipeline status
    question: What is the status of each pipeline?
  phrasing_ops: 5
  slug: tetrascience-workflows-api
artifact_total: 116
collections:
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups API
  slug: postman-tetrascience-access-groups-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Agents API
  slug: postman-tetrascience-agents-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups ai-workflows API
  slug: postman-tetrascience-ai-workflows-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Attributes API
  slug: postman-tetrascience-attributes-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Audit Trail API
  slug: postman-tetrascience-audit-trail-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups clusters API
  slug: postman-tetrascience-clusters-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Commands API
  slug: postman-tetrascience-commands-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Connectors API
  slug: postman-tetrascience-connectors-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Data Acquisition API
  slug: postman-tetrascience-data-acquisition-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Data App Providers API
  slug: postman-tetrascience-data-app-providers-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Data Apps API
  slug: postman-tetrascience-data-apps-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups databricks API
  slug: postman-tetrascience-databricks-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Edit Subscriptions API
  slug: postman-tetrascience-edit-subscriptions-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Embedded Data Apps API
  slug: postman-tetrascience-embedded-data-apps-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Files API
  slug: postman-tetrascience-files-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Hubs API
  slug: postman-tetrascience-hubs-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups IDS API
  slug: postman-tetrascience-ids-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups lakehouse API
  slug: postman-tetrascience-lakehouse-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Linked Data Apps API
  slug: postman-tetrascience-linked-data-apps-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Login API
  slug: postman-tetrascience-login-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Logs API
  slug: postman-tetrascience-logs-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Organizations API
  slug: postman-tetrascience-organizations-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Pipelines API
  slug: postman-tetrascience-pipelines-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Protocols API
  slug: postman-tetrascience-protocols-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Requests API
  slug: postman-tetrascience-requests-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Roles API
  slug: postman-tetrascience-roles-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Schemas API
  slug: postman-tetrascience-schemas-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Search API
  slug: postman-tetrascience-search-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Task Scripts API
  slug: postman-tetrascience-task-scripts-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Tenants API
  slug: postman-tetrascience-tenants-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups tetraflows API
  slug: postman-tetrascience-tetraflows-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups tetraspheres API
  slug: postman-tetrascience-tetraspheres-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Users API
  slug: postman-tetrascience-users-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups View Subscriptions API
  slug: postman-tetrascience-view-subscriptions-api
- collection_type: postman
  name: TetraScience Data and AI Cloud Access Groups Workflows API
  slug: postman-tetrascience-workflows-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups API
  slug: open-tetrascience-access-groups-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Agents API
  slug: open-tetrascience-agents-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups ai-workflows API
  slug: open-tetrascience-ai-workflows-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Attributes API
  slug: open-tetrascience-attributes-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Audit Trail API
  slug: open-tetrascience-audit-trail-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups clusters API
  slug: open-tetrascience-clusters-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Commands API
  slug: open-tetrascience-commands-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Connectors API
  slug: open-tetrascience-connectors-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Data Acquisition API
  slug: open-tetrascience-data-acquisition-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Data App Providers API
  slug: open-tetrascience-data-app-providers-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Data Apps API
  slug: open-tetrascience-data-apps-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups databricks API
  slug: open-tetrascience-databricks-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Edit Subscriptions API
  slug: open-tetrascience-edit-subscriptions-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Embedded Data Apps API
  slug: open-tetrascience-embedded-data-apps-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Files API
  slug: open-tetrascience-files-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Hubs API
  slug: open-tetrascience-hubs-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups IDS API
  slug: open-tetrascience-ids-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups lakehouse API
  slug: open-tetrascience-lakehouse-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Linked Data Apps API
  slug: open-tetrascience-linked-data-apps-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Login API
  slug: open-tetrascience-login-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Logs API
  slug: open-tetrascience-logs-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Organizations API
  slug: open-tetrascience-organizations-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Pipelines API
  slug: open-tetrascience-pipelines-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Protocols API
  slug: open-tetrascience-protocols-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Requests API
  slug: open-tetrascience-requests-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Roles API
  slug: open-tetrascience-roles-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Schemas API
  slug: open-tetrascience-schemas-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Search API
  slug: open-tetrascience-search-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Task Scripts API
  slug: open-tetrascience-task-scripts-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Tenants API
  slug: open-tetrascience-tenants-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups tetraflows API
  slug: open-tetrascience-tetraflows-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups tetraspheres API
  slug: open-tetrascience-tetraspheres-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Users API
  slug: open-tetrascience-users-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups View Subscriptions API
  slug: open-tetrascience-view-subscriptions-api
- collection_type: open
  name: TetraScience Data and AI Cloud Access Groups Workflows API
  slug: open-tetrascience-workflows-api
- collection_type: open
  name: TetraScience Data and AI Cloud API
  slug: open-tetrascience
common:
- group: other
  href: https://artifacts.apis.io/tetrascience/capabilities/tetrascience-capability-edges.yml
  title: TetraScience Business Capability Map
  type: CapabilityMap
  url: capabilities/tetrascience-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tetrascience/overview
- group: agent
  href: https://artifacts.apis.io/tetrascience/agentic-access/tetrascience-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tetrascience-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tetrascience/security/tetrascience-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tetrascience-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tetrascience/security/tetrascience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tetrascience-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tetrascience/authentication/tetrascience-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tetrascience-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tetrascience.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tetrascience.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tetrascience.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tetrascience.com/docs/tetra-data-platform
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.tetrascience.com/docs/agent-release-notes
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.tetrascience.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tetrascience.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tetrascience.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tetrascience
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tetrascience/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tetrascience.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tetrascience.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://developers.tetrascience.com/docs/support-request
- group: other
  title: ''
  type: KnowledgeBase
  url: https://developers.tetrascience.com/docs/access-the-tetrascience-knowledge-base
- group: auth
  title: ''
  type: Compliance
  url: https://developers.tetrascience.com/docs/tetrascience-gxp-offerings
- group: commercial
  href: https://artifacts.apis.io/tetrascience/plans/tetrascience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tetrascience-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tetrascience/rate-limits/tetrascience-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tetrascience-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tetrascience/finops/tetrascience-finops.yml
  title: ''
  type: FinOps
  url: finops/tetrascience-finops.yml
- group: other
  href: https://artifacts.apis.io/tetrascience/compliance/tetrascience-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tetrascience-compliance.yml
created: '2026-05-21'
description: TetraScience is the scientific data and AI platform company behind the Tetra Scientific Data and AI Cloud — purpose-built infrastructure that liberates, replatforms, and engineers raw lab data from instruments, informatics systems, and partner organizations into FAIR, AI-native Tetra Data. The platform combines lab data automation (agents and integrations for hundreds of instruments and applications), a vendor- agnostic data lake, an Intermediate Data Schema (IDS) layer, pipelines for data engineering, GxP-aligned compliance, and the Tetra AI Layer with Tetra Sciborgs (scientific AI agents) to accelerate discovery, development, manufacturing, and quality outcomes for pharma, biotech, CROs, and CDMOs.
finops:
- has_sources: false
  method: generated
  name: TetraScience Finops
  primary_unit: ''
  service_category: Scientific Data Platform
  slug: tetrascience-finops
  template: true
image: https://files.readme.io/d32e87b276cac7db2775f5d68767afa34d2d5ab987ee1f3a4e02ab250c3f2448-small-tetrascience_logo_logo_color.png
jsonld:
- class_count: 32
  name: Tetrascience Context
  property_count: 24
  slug: tetrascience-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.tetrascience.com over HTTP; 6 tools listed.
  name: TetraScience MCP Server
  slug: tetrascience
modified: '2026-05-21'
name: TetraScience
nav: Providers
network: true
overview: 'TetraScience publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Access Groups API, Agents API, AI Workflows API, and 32 more. Tagged areas include Scientific Data, Life Sciences, Pharma, Biotechnology, and Lab Data.


  The TetraScience catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TetraScience''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, engineering blog, support, and 18 more developer resources.'
plans:
- name: TetraScience Plans Pricing
  plan_count: 3
  slug: tetrascience-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: TetraScience Rate Limits
  slug: tetrascience-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 82
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: TetraScience API Rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 6
  slug: tetrascience-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 68.4
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tetrascience/tetrascience-2026-06-20T195201.png
security:
- kind: authentication
  name: TetraScience Authentication
  slug: tetrascience-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TetraScience Domain Security
  slug: tetrascience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TetraScience Trust Center
  slug: tetrascience-trust-center
  summary_line: SOC 2, ISO 27001
slug: tetrascience
tags:
- Scientific Data
- Life Sciences
- Pharma
- Biotechnology
- Lab Data
- Lab Automation
- Data Platform
- Data Engineering
- AI Platform
- Scientific AI
- FAIR Data
- GxP Compliance
- Chromatography
- Spectroscopy
- Cloud Data Lake
- Pipelines
- Agents
- IDS
- Research Data
website: https://www.tetrascience.com/
---
