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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Cribl Agentic Access
  operation_count: 133
  slug: cribl-agentic-access
  summary_line: 133 operations · 67 acting
api_count: 6
apis:
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage API credentials used for OAuth 2.0 client credentials authentication. Credentials consist of a client ID and client secret used to obtain bearer tokens for API access.
  name: Cribl API Credentials API
  phrasing_intents:
  - id: listApiCredentials
    intent: List API credentials for an organization
    question: Which API credentials have been issued to my Cribl Cloud organization?
  - id: createApiCredential
    intent: Create an API credential
    question: How do I generate a new client credential for an organization?
  - id: getApiCredential
    intent: Get an API credential
    question: What metadata is stored for a single API credential?
  - id: updateApiCredential
    intent: Update an API credential
    question: Can I change the description or permissions of an existing API credential?
  - id: deleteApiCredential
    intent: Delete an API credential
    question: What happens to apps that use a credential I delete?
  phrasing_ops: 5
  slug: cribl-api-credentials-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Obtain and manage authentication tokens for API access.
  name: Cribl Authentication API
  phrasing_intents:
  - id: login
    intent: Log in and get a bearer token
    question: How do I authenticate with username and password to get a bearer token?
  phrasing_ops: 1
  slug: cribl-authentication-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage scheduled and on-demand data collection jobs from REST APIs, databases, scripts, and other sources.
  name: Cribl Collectors API
  phrasing_intents:
  - id: listCollectors
    intent: List all data collectors
    question: Which REST, database and script collectors are configured?
  - id: createCollector
    intent: Create a data collector
    question: How do I set up a new REST or database collector?
  - id: getCollector
    intent: Get a data collector
    question: What type and schedule does a collector have?
  - id: updateCollector
    intent: Update a data collector
    question: Can I change the schedule of an existing collector?
  - id: deleteCollector
    intent: Delete a data collector
    question: How do I remove a collector I no longer need?
  phrasing_ops: 5
  slug: cribl-collectors-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Configure and manage database connections used by collectors and lookup functions.
  name: Cribl Database Connections API
  phrasing_intents:
  - id: listDatabaseConnections
    intent: List database connections
    question: Which databases are collectors and lookups connected to?
  - id: createDatabaseConnection
    intent: Create a database connection
    question: How do I connect a new database for lookups?
  - id: getDatabaseConnection
    intent: Get a database connection
    question: What driver and connection string does a database connection use?
  - id: updateDatabaseConnection
    intent: Update a database connection
    question: Can I change the connection string of an existing database connection?
  - id: deleteDatabaseConnection
    intent: Delete a database connection
    question: How do I remove a database connection?
  phrasing_ops: 5
  slug: cribl-database-connections-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage Cribl Lake datasets that define storage buckets for observability and security data in open formats.
  name: Cribl Datasets API
  phrasing_intents:
  - id: listLakeDatasets
    intent: List Cribl Lake datasets
    question: Which Cribl Lake datasets exist for storing observability data?
  - id: createLakeDataset
    intent: Create a Cribl Lake dataset
    question: How do I create a Lake dataset for my observability data?
  - id: getLakeDataset
    intent: Get a Cribl Lake dataset
    question: What retention policy and storage metadata does one Lake dataset have?
  - id: updateLakeDataset
    intent: Update a Cribl Lake dataset
    question: Can I change the retention period of an existing Lake dataset?
  - id: deleteLakeDataset
    intent: Delete a Cribl Lake dataset
    question: How do I permanently delete a Lake dataset and its data?
  - id: listSearchDatasets
    intent: List search datasets
    question: Which data sources are available for querying in Cribl Search?
  - id: createSearchDataset
    intent: Create a search dataset
    question: How do I add a Splunk index as a search dataset?
  - id: getSearchDataset
    intent: Get a search dataset
    question: What configuration does one search dataset have?
  phrasing_ops: 10
  slug: cribl-datasets-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage data output destinations where processed events are sent, including Splunk, S3, Elasticsearch, and webhook endpoints.
  name: Cribl Destinations API
  phrasing_intents:
  - id: listDestinations
    intent: List all data output destinations
    question: Which data output destinations are configured in my Cribl deployment?
  - id: createDestination
    intent: Create a data output destination
    question: How do I send parsed logs to Splunk or S3 from Cribl?
  - id: getDestination
    intent: Get a data output destination
    question: How do I see the configuration of one destination?
  - id: updateDestination
    intent: Update a data output destination
    question: How do I change the host or port of an existing destination?
  - id: deleteDestination
    intent: Delete a data output destination
    question: How do I remove a data destination I no longer use?
  - id: getDestinationStatus
    intent: Get a destination's operational status
    question: Is my data destination sending traffic right now?
  - id: listStreamDestinations
    intent: List destinations in a worker group
    question: Which destinations are configured in a specific worker group?
  - id: createStreamDestination
    intent: Create a destination in a worker group
    question: How do I create a destination within a worker group context?
  phrasing_ops: 8
  slug: cribl-destinations-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage data output destinations for edge nodes including forwarding to Stream workers, cloud storage, and analytics platforms.
  name: Cribl Edge Destinations API
  phrasing_intents:
  - id: listEdgeDestinations
    intent: List edge destinations in a fleet
    question: Which data output destinations are configured for my edge fleet?
  - id: createEdgeDestination
    intent: Create an edge destination
    question: How do I forward processed edge data to a Splunk endpoint?
  phrasing_ops: 2
  slug: cribl-edge-destinations-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage edge fleets that organize groups of edge nodes deployed on endpoints for local data collection and processing.
  name: Cribl Edge Fleets API
  phrasing_intents:
  - id: listEdgeFleets
    intent: List edge fleets
    question: Which fleets of edge nodes are configured in my deployment?
  - id: createEdgeFleet
    intent: Create an edge fleet
    question: How do I group edge nodes into a fleet?
  - id: getEdgeFleet
    intent: Get an edge fleet
    question: What is the status and node count of one edge fleet?
  - id: updateEdgeFleet
    intent: Update an edge fleet
    question: How do I rename an existing edge fleet?
  - id: deleteEdgeFleet
    intent: Delete an edge fleet
    question: What happens to edge nodes when I delete their fleet?
  - id: deployEdgeFleet
    intent: Deploy to an edge fleet
    question: How do I push the latest configuration to all nodes in a fleet?
  phrasing_ops: 6
  slug: cribl-edge-fleets-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Monitor and manage individual edge nodes deployed on endpoints including their status, version, and resource utilization.
  name: Cribl Edge Nodes API
  phrasing_intents:
  - id: listEdgeNodes
    intent: List all edge nodes
    question: Which edge nodes are connected to my Cribl master?
  - id: getEdgeNode
    intent: Get an edge node's status and details
    question: What OS and version is a specific edge node running?
  - id: restartEdgeNode
    intent: Restart an edge node agent
    question: How do I restart an edge node agent on an endpoint?
  phrasing_ops: 3
  slug: cribl-edge-nodes-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage processing pipelines running on edge nodes for local data transformation and filtering before forwarding.
  name: Cribl Edge Pipelines API
  phrasing_intents:
  - id: listEdgePipelines
    intent: List edge pipelines in a fleet
    question: Which processing pipelines are configured for my edge fleet?
  - id: createEdgePipeline
    intent: Create an edge pipeline in a fleet
    question: How do I add a new processing pipeline to an edge fleet?
  phrasing_ops: 2
  slug: cribl-edge-pipelines-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage routes on edge nodes for directing collected data to appropriate pipelines and destinations.
  name: Cribl Edge Routes API
  phrasing_intents:
  - id: listEdgeRoutes
    intent: List edge routes in a fleet
    question: Which routes are configured to filter and direct data on my edge endpoints?
  - id: createEdgeRoute
    intent: Create an edge route in a fleet
    question: How do I create a new route to filter events on my edge endpoints?
  phrasing_ops: 2
  slug: cribl-edge-routes-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage data input sources on edge nodes including file monitors, Windows Event Log, system metrics, AppScope, and other local collection methods.
  name: Cribl Edge Sources API
  phrasing_intents:
  - id: listEdgeSources
    intent: List edge sources in a fleet
    question: Which file monitors, Windows Event Log and system metrics sources are configured in my edge fleet?
  - id: createEdgeSource
    intent: Create an edge source in a fleet
    question: How do I add a file monitor or Windows Event Log source to an edge fleet?
  phrasing_ops: 2
  slug: cribl-edge-sources-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Retrieve available processing functions that can be used within pipelines for data transformation.
  name: Cribl Functions API
  phrasing_intents:
  - id: listFunctions
    intent: List processing functions
    question: Which processing functions can I use in my data pipelines?
  - id: getFunction
    intent: Get a processing function
    question: How do I see the configuration schema of one function?
  phrasing_ops: 2
  slug: cribl-functions-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage Worker Groups and Edge Fleets, which organize and deploy configurations to sets of worker nodes or edge agents.
  name: Cribl Groups API
  phrasing_intents:
  - id: listGroups
    intent: List worker groups and fleets
    question: Which worker groups and edge fleets are configured in my Cribl instance?
  - id: createGroup
    intent: Create a worker group or fleet
    question: How do I create a new worker group to organize my workers?
  - id: getGroup
    intent: Get a worker group or fleet
    question: What configuration and status does a specific worker group have?
  - id: updateGroup
    intent: Update a worker group or fleet
    question: Can I change the configuration of an existing worker group?
  - id: deleteGroup
    intent: Delete a worker group or fleet
    question: How do I delete a worker group I no longer use?
  - id: deployGroup
    intent: Deploy configuration to a group
    question: How do I push the current configuration to all workers in a group?
  phrasing_ops: 6
  slug: cribl-groups-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Check the health and availability of the Cribl Cloud management plane services.
  name: Cribl Health API
  phrasing_intents:
  - id: getManagementHealth
    intent: Check the management plane health
    question: Is the Cribl Cloud management plane up and running?
  phrasing_ops: 1
  slug: cribl-health-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Monitor and manage running and completed collection and processing jobs.
  name: Cribl Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List collection and processing jobs
    question: Which collection and processing jobs are running or completed?
  - id: getJob
    intent: Get a job's status and results
    question: How far along is a specific job and did it finish successfully?
  phrasing_ops: 2
  slug: cribl-jobs-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage Cribl Lake datasets for storing and organizing observability data in open formats.
  name: Cribl Lake Datasets API
  phrasing_intents:
  - id: listLakeDatasets
    intent: List Cribl Lake datasets
    question: Which Lake datasets are configured for storing observability data?
  - id: createLakeDataset
    intent: Create a Lake dataset
    question: How do I create a new Lake dataset for storing logs in a format like Parquet?
  - id: getLakeDataset
    intent: Get a Lake dataset
    question: What format and retention does a specific Lake dataset use?
  - id: deleteLakeDataset
    intent: Delete a Lake dataset
    question: How do I delete a Lake dataset I no longer need?
  phrasing_ops: 4
  slug: cribl-lake-datasets-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage lookup files and tables used for data enrichment in pipelines.
  name: Cribl Lookups API
  phrasing_intents:
  - id: listLookups
    intent: List lookup files and tables
    question: Which lookup files and tables are configured for data enrichment?
  - id: getLookup
    intent: Get a lookup file or table
    question: How do I see the configuration of one lookup table?
  phrasing_ops: 2
  slug: cribl-lookups-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Monitor and manage individual worker nodes and edge nodes within groups and fleets.
  name: Cribl Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List worker and edge nodes
    question: Which worker and edge nodes are connected to my Cribl Cloud deployment?
  - id: getNode
    intent: Get a worker or edge node
    question: How do I check the status of one worker or edge node?
  - id: restartNode
    intent: Restart a worker or edge node
    question: How do I restart an edge node that is misbehaving?
  - id: getNodeCount
    intent: Count connected nodes
    question: How many worker and edge nodes are connected?
  phrasing_ops: 4
  slug: cribl-nodes-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Configure notification rules and targets for alerting on data flow anomalies and system events.
  name: Cribl Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List notification rules and targets
    question: Which notification rules are configured for alerting on data flow anomalies?
  phrasing_ops: 1
  slug: cribl-notifications-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Install, manage, and distribute reusable configuration packs containing pipelines, routes, and other resources.
  name: Cribl Packs API
  phrasing_intents:
  - id: listPacks
    intent: List installed configuration packs
    question: Which configuration packs are installed on my Cribl instance?
  - id: installPack
    intent: Install a configuration pack
    question: How do I install a new configuration pack from a URL?
  - id: getPack
    intent: Get a configuration pack
    question: What does a specific configuration pack contain?
  - id: updatePack
    intent: Update a configuration pack
    question: How do I change the version of an existing pack?
  - id: deletePack
    intent: Uninstall a configuration pack
    question: How do I uninstall a configuration pack?
  phrasing_ops: 5
  slug: cribl-packs-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage processing pipelines that contain ordered sequences of functions for transforming, filtering, and enriching events.
  name: Cribl Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List all processing pipelines
    question: Which processing pipelines are configured in my Cribl instance?
  - id: createPipeline
    intent: Create a processing pipeline
    question: How do I create a new pipeline for transforming data?
  - id: getPipeline
    intent: Get a processing pipeline
    question: What functions and settings does a specific pipeline have?
  - id: updatePipeline
    intent: Update a processing pipeline
    question: Can I change the functions or settings of an existing pipeline?
  - id: deletePipeline
    intent: Delete a processing pipeline
    question: How do I delete a pipeline I no longer use?
  - id: listStreamPipelines
    intent: List pipelines in a worker group
    question: Which pipelines are configured in a specific worker group?
  - id: createStreamPipeline
    intent: Create a Stream processing pipeline
    question: How do I create a real-time processing pipeline on a worker group?
  - id: getStreamPipeline
    intent: Get a Stream pipeline in a worker group
    question: What does a specific Stream pipeline in a worker group contain?
  phrasing_ops: 10
  slug: cribl-pipelines-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Configure data retention policies that control how long data is stored in Lake datasets before automatic cleanup.
  name: Cribl Retention API
  phrasing_intents:
  - id: getLakeDatasetRetention
    intent: Get a Lake dataset's retention policy
    question: How long is data kept before cleanup for a Lake dataset?
  - id: updateLakeDatasetRetention
    intent: Change a Lake dataset's retention policy
    question: How do I change how long a Lake dataset keeps data?
  phrasing_ops: 2
  slug: cribl-retention-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage routes that filter and direct incoming data across pipelines and destinations using filter expressions.
  name: Cribl Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List all data routing rules
    question: Which routes are configured to filter and direct incoming data?
  - id: createRoute
    intent: Create a data routing rule
    question: How do I send matching events to a specific pipeline and destination?
  - id: getRoute
    intent: Get a route's configuration
    question: What filter and destination does a specific route use?
  - id: updateRoute
    intent: Update a route's filter or pipeline
    question: How do I change the filter on an existing route?
  - id: deleteRoute
    intent: Delete a route
    question: How do I remove a route I no longer need?
  - id: listStreamRoutes
    intent: List routes in a worker group
    question: Which routes are configured in a particular worker group?
  - id: createStreamRoute
    intent: Create a route in a worker group
    question: How do I add a route to one worker group?
  phrasing_ops: 7
  slug: cribl-routes-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Create and manage saved search queries for reuse and sharing across teams and workflows.
  name: Cribl Saved Searches API
  phrasing_intents:
  - id: listSavedSearches
    intent: List saved search queries
    question: Which saved searches do I have in Cribl Search?
  - id: createSavedSearch
    intent: Save a search query
    question: How do I save a search so I can reuse it later?
  - id: getSavedSearch
    intent: Get a saved search
    question: What query and time range does a saved search use?
  - id: updateSavedSearch
    intent: Update a saved search
    question: Can I change the query of a saved search?
  - id: deleteSavedSearch
    intent: Delete a saved search
    question: How do I remove a saved search I no longer need?
  phrasing_ops: 5
  slug: cribl-saved-searches-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Execute and manage search queries across live and stored observability data with support for federated search across multiple data sources.
  name: Cribl Search Jobs API
  phrasing_intents:
  - id: listSearchJobs
    intent: List running and completed search jobs
    question: Which search jobs are running or have finished in Cribl Search?
  - id: createSearchJob
    intent: Run a new search query
    question: How do I run a new search query against my logs and metrics?
  - id: getSearchJob
    intent: Check a search job's status
    question: Has my search job finished yet, and how far along is it?
  - id: cancelSearchJob
    intent: Cancel a running search job
    question: How do I stop a search job that is taking too long?
  - id: getSearchJobResults
    intent: Get the results of a completed search
    question: Where do I fetch the events a completed search job found?
  phrasing_ops: 5
  slug: cribl-search-jobs-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Configure notification rules that trigger alerts based on search results using webhook and other notification targets.
  name: Cribl Search Notifications API
  phrasing_intents:
  - id: listSearchNotifications
    intent: List search notification rules
    question: Which search notification rules are configured to alert on data patterns?
  phrasing_ops: 1
  slug: cribl-search-notifications-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage data input sources that collect events from various systems including Syslog, HTTP, Kafka, Splunk, and other protocols.
  name: Cribl Sources API
  phrasing_intents:
  - id: listSources
    intent: List all data input sources
    question: Which data input sources are configured in my Cribl instance?
  - id: createSource
    intent: Create a data input source
    question: How do I add a new syslog or HTTP source?
  - id: getSource
    intent: Get a data input source
    question: What type and status does a specific source have?
  - id: updateSource
    intent: Update a data input source
    question: Can I change the pipeline a source sends to?
  - id: deleteSource
    intent: Delete a data input source
    question: How do I remove a source I no longer collect from?
  - id: listStreamSources
    intent: List sources in a worker group
    question: Which sources are configured in a particular worker group?
  - id: createStreamSource
    intent: Create a source in a worker group
    question: How do I add a source to a specific worker group?
  phrasing_ops: 7
  slug: cribl-sources-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Access system-level settings including Git configuration, licensing, and global preferences.
  name: Cribl System API
  phrasing_intents:
  - id: getGitSettings
    intent: Get Git integration settings
    question: Which Git repository and branch are my configuration settings synced to?
  - id: updateGitSettings
    intent: Update Git integration settings
    question: How do I connect my Cribl Cloud deployment to a Git repository for config versioning?
  phrasing_ops: 2
  slug: cribl-system-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage configuration versions, commits, and deployment history.
  name: Cribl Versioning API
  phrasing_intents:
  - id: commitVersion
    intent: Commit the current configuration as a new version
    question: How do I save my current configuration changes as a new version?
  phrasing_ops: 1
  slug: cribl-versioning-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage Stream worker groups that organize worker nodes and deploy shared pipeline configurations across clusters.
  name: Cribl Worker Groups API
  phrasing_intents:
  - id: listWorkerGroups
    intent: List Stream worker groups
    question: Which worker groups are configured for my Stream deployment?
  - id: createWorkerGroup
    intent: Create a Stream worker group
    question: How do I group worker nodes together for configuration deployment?
  - id: deployWorkerGroup
    intent: Deploy a worker group's configuration
    question: How do I push the current configuration to all worker nodes in a worker group?
  phrasing_ops: 3
  slug: cribl-worker-groups-api
- baseURL: https://api.cribl.cloud
  baseurl_source: declared
  description: Manage Cribl Cloud workspaces which are unique VPC containers each isolating an instance of the Cribl Product Suite including Stream, Edge, Search, and Lake.
  name: Cribl Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces exist in my Cribl Cloud organization?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I provision a new isolated VPC workspace for my organization?
  - id: getWorkspace
    intent: Get a workspace's configuration
    question: What is the status of a specific workspace?
  - id: updateWorkspace
    intent: Update a workspace's name or description
    question: Can I rename an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace and its resources
    question: How do I remove a workspace and everything in it?
  phrasing_ops: 5
  slug: cribl-workspaces-api
artifact_total: 125
collections:
- collection_type: open
  name: Cribl As Code API Credentials API
  slug: open-cribl-api-credentials-api
- collection_type: open
  name: Cribl As Code API
  slug: open-cribl-as-code-api
- collection_type: open
  name: Cribl As Code API Credentials Authentication API
  slug: open-cribl-authentication-api
- collection_type: open
  name: Cribl Cloud API
  slug: open-cribl-cloud-api
- collection_type: open
  name: Cribl As Code API Credentials Collectors API
  slug: open-cribl-collectors-api
- collection_type: open
  name: Cribl As Code API Credentials Database Connections API
  slug: open-cribl-database-connections-api
- collection_type: open
  name: Cribl As Code API Credentials Datasets API
  slug: open-cribl-datasets-api
- collection_type: open
  name: Cribl As Code API Credentials Destinations API
  slug: open-cribl-destinations-api
- collection_type: open
  name: Cribl Edge API
  slug: open-cribl-edge-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Destinations API
  slug: open-cribl-edge-destinations-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Fleets API
  slug: open-cribl-edge-fleets-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Nodes API
  slug: open-cribl-edge-nodes-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Pipelines API
  slug: open-cribl-edge-pipelines-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Routes API
  slug: open-cribl-edge-routes-api
- collection_type: open
  name: Cribl As Code API Credentials Edge Sources API
  slug: open-cribl-edge-sources-api
- collection_type: open
  name: Cribl As Code API Credentials Functions API
  slug: open-cribl-functions-api
- collection_type: open
  name: Cribl As Code API Credentials Groups API
  slug: open-cribl-groups-api
- collection_type: open
  name: Cribl As Code API Credentials Health API
  slug: open-cribl-health-api
- collection_type: open
  name: Cribl As Code API Credentials Jobs API
  slug: open-cribl-jobs-api
- collection_type: open
  name: Cribl Lake API
  slug: open-cribl-lake-api
- collection_type: open
  name: Cribl As Code API Credentials Lake Datasets API
  slug: open-cribl-lake-datasets-api
- collection_type: open
  name: Cribl As Code API Credentials Lookups API
  slug: open-cribl-lookups-api
- collection_type: open
  name: Cribl As Code API Credentials Nodes API
  slug: open-cribl-nodes-api
- collection_type: open
  name: Cribl As Code API Credentials Notifications API
  slug: open-cribl-notifications-api
- collection_type: open
  name: Cribl As Code API Credentials Packs API
  slug: open-cribl-packs-api
- collection_type: open
  name: Cribl As Code API Credentials Pipelines API
  slug: open-cribl-pipelines-api
- collection_type: open
  name: Cribl As Code API Credentials Retention API
  slug: open-cribl-retention-api
- collection_type: open
  name: Cribl As Code API Credentials Routes API
  slug: open-cribl-routes-api
- collection_type: open
  name: Cribl As Code API Credentials Saved Searches API
  slug: open-cribl-saved-searches-api
- collection_type: open
  name: Cribl Search API
  slug: open-cribl-search-api
- collection_type: open
  name: Cribl As Code API Credentials Search Jobs API
  slug: open-cribl-search-jobs-api
- collection_type: open
  name: Cribl As Code API Credentials Search Notifications API
  slug: open-cribl-search-notifications-api
- collection_type: open
  name: Cribl As Code API Credentials Sources API
  slug: open-cribl-sources-api
- collection_type: open
  name: Cribl Stream API
  slug: open-cribl-stream-api
- collection_type: open
  name: Cribl As Code API Credentials System API
  slug: open-cribl-system-api
- collection_type: open
  name: Cribl As Code API Credentials Versioning API
  slug: open-cribl-versioning-api
- collection_type: open
  name: Cribl As Code API Credentials Worker Groups API
  slug: open-cribl-worker-groups-api
- collection_type: open
  name: Cribl As Code API Credentials Workspaces API
  slug: open-cribl-workspaces-api
common:
- group: operate
  href: https://artifacts.apis.io/cribl/rate-limits/cribl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cribl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cribl/finops/cribl-finops.yml
  title: ''
  type: FinOps
  url: finops/cribl-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cribl.io/pricing/plan/
- group: commercial
  href: https://artifacts.apis.io/cribl/plans/cribl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cribl-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cribl/capabilities/cribl-capability-edges.yml
  title: Cribl Business Capability Map
  type: CapabilityMap
  url: capabilities/cribl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cribl/agentic-access/cribl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cribl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cribl/security/cribl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cribl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cribl/security/cribl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cribl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cribl/authentication/cribl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cribl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cribl/scopes/cribl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cribl-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/criblio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cribl
- group: design
  href: https://artifacts.apis.io/cribl/json-ld/cribl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cribl-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cribl/json-schema/cribl-pipeline-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cribl-pipeline-schema.json
- group: docs
  href: https://artifacts.apis.io/cribl/json-schema/cribl-route-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cribl-route-schema.json
- group: docs
  href: https://artifacts.apis.io/cribl/json-schema/cribl-source-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cribl-source-schema.json
- group: docs
  href: https://artifacts.apis.io/cribl/json-schema/cribl-destination-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cribl-destination-schema.json
- group: docs
  href: https://artifacts.apis.io/cribl/json-schema/cribl-worker-group-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cribl-worker-group-schema.json
- group: company
  title: ''
  type: Website
  url: https://cribl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cribl.io/
- group: start
  title: ''
  type: Portal
  url: https://docs.cribl.io/
- group: start
  title: ''
  type: Login
  url: https://login.cribl.cloud/
- group: company
  title: ''
  type: Blog
  url: https://cribl.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cribl.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cribl.io/terms-of-service/
- group: build
  title: ''
  type: Integrations
  url: https://cribl.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cribl.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cribl/terms/cribl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cribl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cribl/privacy/cribl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cribl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cribl/eligibility/cribl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cribl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cribl/data-license/cribl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cribl-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/criblio/ultra-jira-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/criblio/ultra-mcp-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/criblio/ultra-bitbucket-mcp
created: '2025-03-05'
description: Cribl is an observability pipeline company providing a suite of products for collecting, processing, routing, searching, and storing telemetry data at scale. Cribl's developer platform offers REST APIs across Stream, Edge, Search, Lake, and the As Code product line, exposing programmatic control over data pipelines, edge agents, federated search jobs, lake datasets, and infrastructure-as-code configuration management. The Cribl Cloud API acts as a centrally managed control plane across all deployments and authenticates with OAuth 2.0 client credentials.
finops:
- has_sources: true
  method: derived
  name: Cribl Finops
  primary_unit: ''
  service_category: ''
  slug: cribl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cribl.png
json_schemas:
- name: ApiCredential
  property_count: 6
  slug: cribl-apicredential
- name: ApiCredentialCreate
  property_count: 1
  slug: cribl-apicredentialcreate
- name: ApiCredentialUpdate
  property_count: 1
  slug: cribl-apicredentialupdate
- name: ApiCredentialWithSecret
  property_count: 6
  slug: cribl-apicredentialwithsecret
- name: Collector
  property_count: 5
  slug: cribl-collector
- name: DatabaseConnection
  property_count: 4
  slug: cribl-databaseconnection
- name: Cribl Destination
  property_count: 12
  slug: cribl-destination
- name: DestinationStatus
  property_count: 4
  slug: cribl-destinationstatus
- name: EdgeDestination
  property_count: 6
  slug: cribl-edgedestination
- name: EdgeFleet
  property_count: 7
  slug: cribl-edgefleet
- name: EdgeNode
  property_count: 9
  slug: cribl-edgenode
- name: EdgePipeline
  property_count: 2
  slug: cribl-edgepipeline
- name: EdgeRoute
  property_count: 8
  slug: cribl-edgeroute
- name: EdgeSource
  property_count: 6
  slug: cribl-edgesource
- name: Function
  property_count: 4
  slug: cribl-function
- name: GitSettings
  property_count: 5
  slug: cribl-gitsettings
- name: Group
  property_count: 7
  slug: cribl-group
- name: HealthStatus
  property_count: 3
  slug: cribl-healthstatus
- name: Job
  property_count: 6
  slug: cribl-job
- name: LakeDataset
  property_count: 5
  slug: cribl-lakedataset
- name: Lookup
  property_count: 4
  slug: cribl-lookup
- name: Node
  property_count: 8
  slug: cribl-node
- name: Notification
  property_count: 4
  slug: cribl-notification
- name: Pack
  property_count: 6
  slug: cribl-pack
- name: Cribl Pipeline
  property_count: 2
  slug: cribl-pipeline
- name: PipelineFunction
  property_count: 5
  slug: cribl-pipelinefunction
- name: RetentionPolicy
  property_count: 3
  slug: cribl-retentionpolicy
- name: Cribl Route
  property_count: 10
  slug: cribl-route
- name: SavedSearch
  property_count: 8
  slug: cribl-savedsearch
- name: SearchDataset
  property_count: 5
  slug: cribl-searchdataset
- name: SearchJob
  property_count: 9
  slug: cribl-searchjob
- name: SearchJobRequest
  property_count: 5
  slug: cribl-searchjobrequest
- name: Cribl Source
  property_count: 14
  slug: cribl-source
- name: Cribl Worker Group
  property_count: 9
  slug: cribl-worker-group
- name: WorkerGroup
  property_count: 6
  slug: cribl-workergroup
- name: Workspace
  property_count: 9
  slug: cribl-workspace
- name: WorkspaceCreate
  property_count: 3
  slug: cribl-workspacecreate
- name: WorkspaceUpdate
  property_count: 2
  slug: cribl-workspaceupdate
json_structures:
- name: Cribl Structure
  property_count: 0
  slug: cribl-structure
jsonld:
- class_count: 0
  name: Cribl Context
  property_count: 11
  slug: cribl-context
layout: provider
modified: '2026-05-19'
name: Cribl
nav: Providers
network: true
overview: 'Cribl publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including API Credentials API, Authentication API, Collectors API, and 29 more. Tagged areas include Configuration, Data Lake, Data Pipeline, Data Routing, and Edge Computing.


  The Cribl catalog on APIs.io includes 1 JSON-LD context and 7 Spectral governance rulesets.


  Cribl''s developer surface includes pricing, authentication, documentation, developer portal, engineering blog, and 29 more developer resources.'
plans:
- name: Cribl Plans Pricing
  plan_count: 3
  slug: cribl-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Cribl Rate Limits
  slug: cribl-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cribl — as code api rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: cribl-as-code-api-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cribl — cloud api rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: cribl-cloud-api-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cribl — edge api rules
  rule_count: 5
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 0
  slug: cribl-edge-api-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cribl — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cribl-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cribl — lake api rules
  rule_count: 5
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 0
  slug: cribl-lake-api-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cribl — search api rules
  rule_count: 5
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 0
  slug: cribl-search-api-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cribl — stream api rules
  rule_count: 5
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 0
  slug: cribl-stream-api-rules
scopes:
- name: Cribl Scopes
  scope_count: 6
  slug: cribl-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.5
    catalog_earned_first_party: 12.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 13.6
    contract_quality: 65.9
    developer_ergonomics: 38.8
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cribl/cribl-2026-06-20T175228.png
security:
- kind: authentication
  name: Cribl Authentication
  slug: cribl-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cribl Domain Security
  slug: cribl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cribl Vulnerability Disclosure
  slug: cribl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cribl
tags:
- Configuration
- Data Lake
- Data Pipeline
- Data Routing
- Edge Computing
- Infrastructure as Code
- Observability
- Search
- Security Data
- Stream Processing
- Telemetry
website: https://cribl.io/
---
