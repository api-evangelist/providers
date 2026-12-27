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
    error_semantics: false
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
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 256
  human_in_the_loop: 10
  name: Scaleway Agentic Access
  operation_count: 419
  slug: scaleway-agentic-access
  summary_line: 419 operations · 256 acting · 10 human-in-the-loop
api_count: 10
apis:
- description: Scaleway Generative APIs provide access to AI language models and generative AI services hosted on Scaleway's European cloud infrastructure. Compatible with the OpenAI API format for easy integration.
  name: Scaleway Generative APIs
  slug: scaleway-generative-apis
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Network Access Control Lists (ACLs) allow you to manage inbound network traffic by setting up ACL rules
  name: Scaleway Access Control List API
  phrasing_intents:
  - id: DeleteACLRule
    intent: Delete a Kubernetes cluster ACL rule
    question: How do I remove a single Kubernetes ACL rule from a cluster?
  - id: ListClusterACLRules
    intent: List a Kubernetes cluster's ACL rules
    question: Which Kubernetes ACL rules are applied to my cluster?
  - id: AddClusterACLRules
    intent: Add ACL rules to a Kubernetes cluster
    question: How do I add new ACL rules to a Kubernetes cluster without touching the existing ones?
  - id: SetClusterACLRules
    intent: Replace a Kubernetes cluster's ACL rules
    question: How do I overwrite all ACL rules on a Kubernetes cluster?
  phrasing_ops: 4
  slug: scaleway-access-control-list-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Alert Subscribers object. It represents a subscription to alerts about Scaleway incidents impacting a given Load Balancer. Use this endpoint to create subscribers (email addresses or webhooks), su
  name: Scaleway Alert Subscribers API
  phrasing_intents:
  - id: SubscribeToLb
    intent: Subscribe a subscriber to load balancer alerts
    question: How do I get a load balancer subscriber notified when the load balancer goes down?
  - id: UnsubscribeFromLb
    intent: Unsubscribe a subscriber from load balancer alerts
    question: Can I stop a load balancer subscriber from getting alerts without deleting the subscriber?
  - id: DeleteSubscriber
    intent: Delete a load balancer subscriber
    question: Can I permanently remove a load balancer subscriber?
  - id: ListSubscriber
    intent: List load balancer subscribers
    question: Which subscribers receive load balancer alerts in my project?
  - id: CreateSubscriber
    intent: Create a load balancer subscriber
    question: How do I create a subscriber who gets load balancer alerts by email?
  - id: GetSubscriber
    intent: Get a load balancer subscriber
    question: What email or webhook configuration does a load balancer subscriber have?
  - id: UpdateSubscriber
    intent: Update a load balancer subscriber
    question: Can I change the email address a load balancer subscriber gets alerts to?
  phrasing_ops: 7
  slug: scaleway-alert-subscribers-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: An API key is a unique identifier, used to authenticate requests made to the Scaleway API. An API key consists of an access key and a secret key. The access key is like a unique ID or username, and no
  name: Scaleway API Keys API
  phrasing_intents:
  - id: ListAPIKeys
    intent: List API keys
    question: Which API keys have been issued in my organization?
  - id: CreateAPIKey
    intent: Create an API key
    question: How do I generate a new API key for a user?
  - id: GetAPIKey
    intent: Get an API key
    question: What user or application does a given API key belong to?
  - id: UpdateAPIKey
    intent: Update an API key
    question: Can I change the default project an API key uses?
  - id: DeleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: scaleway-api-keys-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'An application (also known as an IAM application) is a non-human user in a Scaleway Organization. IAM applications may be used when you want to create an API key that is not linked to a user, to give '
  name: Scaleway Applications API
  phrasing_intents:
  - id: ListApplications
    intent: List IAM applications in an organization
    question: Which IAM applications exist in my organization?
  - id: CreateApplication
    intent: Create an IAM application
    question: How do I create a new IAM application for my organization?
  - id: GetApplication
    intent: Get an IAM application
    question: What are the details of a specific IAM application?
  - id: UpdateApplication
    intent: Update an IAM application
    question: Can I rename an existing IAM application?
  - id: DeleteApplication
    intent: Delete an IAM application
    question: What happens to an application's API keys when I delete it?
  phrasing_ops: 5
  slug: scaleway-applications-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer backend object. It represents a set of backend servers that the frontend forwards requests to using the specified configuration (port, protocol, proxy protocol etc). You can create m
  name: Scaleway Backends API
  phrasing_intents:
  - id: GetBackend
    intent: Get a Load Balancer backend's configuration
    question: What protocol, port and forwarding algorithm does a Load Balancer backend use?
  - id: UpdateBackend
    intent: Update a Load Balancer backend's configuration
    question: How do I change the port a Load Balancer backend forwards to?
  - id: DeleteBackend
    intent: Remove a backend from a load balancer
    question: Can I take a backend out of my load balancer configuration?
  - id: UpdateHealthCheck
    intent: Update a Load Balancer backend's health check
    question: How do I change how often a Load Balancer backend checks its servers?
  - id: AddBackendServers
    intent: Add servers to a Load Balancer backend
    question: How do I add more servers to a Load Balancer backend?
  - id: SetBackendServers
    intent: Replace a Load Balancer backend's servers
    question: How do I replace all the servers behind a Load Balancer backend?
  - id: RemoveBackendServers
    intent: Remove servers from a Load Balancer backend
    question: How do I take some servers out of a Load Balancer backend?
  - id: ListBackendStats
    intent: List backend server statistics
    question: Which backend servers are up or down right now?
  phrasing_ops: 10
  slug: scaleway-backends-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A database backup is a dated export of a Database Instance stored on an offsite backend located in a different region than your database, by default. Once a backup is created, it can be used to restor
  name: Scaleway Backups API
  phrasing_intents:
  - id: ListDatabaseBackups
    intent: List database backups in a region
    question: Which backups exist for my database instance?
  - id: CreateDatabaseBackup
    intent: Create a backup of a database
    question: How do I back up a database instance?
  - id: GetDatabaseBackup
    intent: Get a database backup
    question: What size and expiration does a backup have?
  - id: UpdateDatabaseBackup
    intent: Rename or expire a backup
    question: Can I rename a backup or change its expiration?
  - id: DeleteDatabaseBackup
    intent: Delete a database backup
    question: Can I permanently delete a backup?
  - id: ExportDatabaseBackup
    intent: Export a database backup
    question: How do I download a backup to restore it locally?
  - id: RestoreDatabaseBackup
    intent: Restore a backup to a database instance
    question: How do I restore a backup into a database instance?
  phrasing_ops: 7
  slug: scaleway-backups-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: This section allows you to manage the blocklist of your emails.
  name: Scaleway Blocklist API
  phrasing_intents:
  - id: ListBlocklists
    intent: List blocklists
    question: Which email addresses are on a domain's blocklist?
  - id: BulkCreateBlocklists
    intent: Add several emails to a blocklist
    question: How do I block a batch of email addresses?
  - id: DeleteBlocklist
    intent: Delete a blocklist
    question: How do I remove a blocklist?
  phrasing_ops: 3
  slug: scaleway-blocklist-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer certificate object. It represents an SSL/TLS certificate for your Load Balancer which can be used by a frontend to establish secure, encrypted connections for incoming traffic. Use t
  name: Scaleway Certificate API
  phrasing_intents:
  - id: GetCertificate
    intent: Get a load balancer SSL certificate
    question: What domains and type does a load balancer certificate cover?
  - id: UpdateCertificate
    intent: Rename a load balancer certificate
    question: Can I rename an SSL certificate on a load balancer?
  - id: DeleteCertificate
    intent: Delete an SSL/TLS certificate
    question: Can I delete an SSL certificate from my load balancer?
  - id: ListCertificates
    intent: List certificates on a load balancer
    question: Which SSL certificates are attached to a load balancer?
  - id: CreateCertificate
    intent: Create a load balancer SSL certificate
    question: Can I generate a Let's Encrypt certificate for a load balancer?
  phrasing_ops: 5
  slug: scaleway-certificate-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: All cluster types available in a specified region A cluster type represents the different commercial types of clusters offered by Scaleway.
  name: Scaleway Cluster types API
  phrasing_intents:
  - id: ListClusterTypes
    intent: List Kubernetes cluster types
    question: Which Kubernetes cluster types are available in a region?
  phrasing_ops: 1
  slug: scaleway-cluster-types-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A cluster is a fully managed Kubernetes cluster It is composed of different pools, each pool containing the same kind of nodes.
  name: Scaleway Clusters API
  phrasing_intents:
  - id: ListClusters
    intent: List Kubernetes clusters in a region
    question: Which Kubernetes clusters exist in a region?
  - id: CreateCluster
    intent: Create a Kubernetes cluster
    question: How do I create a new managed Kubernetes cluster?
  - id: GetCluster
    intent: Get a Kubernetes cluster
    question: What is the status and configuration of one Kubernetes cluster?
  - id: UpdateCluster
    intent: Update a Kubernetes cluster's settings
    question: Can I rename a Kubernetes cluster or change its tags?
  - id: DeleteCluster
    intent: Delete a Kubernetes cluster
    question: How do I tear down a Kubernetes cluster?
  - id: ListClusterAvailableTypes
    intent: List cluster types a cluster can switch to
    question: Which cluster types can I migrate my cluster to?
  - id: ListClusterAvailableVersions
    intent: List Kubernetes versions a cluster can upgrade to
    question: Which Kubernetes versions can I upgrade my cluster to?
  - id: GetClusterKubeConfig
    intent: Download a cluster's kubeconfig
    question: How do I get a kubeconfig file to use kubectl with my cluster?
  phrasing_ops: 11
  slug: scaleway-clusters-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A container is a web application, packaged as an OCI image, that runs inside Scaleway infrastructure and scales automatically. A container can be composed of multiple instances, depending on the scali
  name: Scaleway Containers API
  phrasing_intents:
  - id: GetServiceInfo
    intent: Get serverless container service info for a region
    question: What does the serverless containers service offer in a given region?
  - id: ListContainers
    intent: List serverless containers in a namespace
    question: Which serverless containers do I have access to in a namespace?
  - id: CreateContainer
    intent: Create a serverless container
    question: How do I deploy a container image as a serverless workload?
  - id: GetContainer
    intent: Get a serverless container
    question: What image and limits does a specific container use?
  - id: UpdateContainer
    intent: Update a serverless container
    question: Can I change a container's image or CPU limit after it's created?
  - id: DeleteContainer
    intent: Delete a serverless container
    question: Does deleting a container also remove its linked cron jobs and tokens?
  - id: RedeployContainer
    intent: Redeploy a serverless container
    question: How do I force a container to use the latest image version from the registry?
  phrasing_ops: 7
  slug: scaleway-containers-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Crons allow you to schedule the execution of functions
  name: Scaleway Crons API
  phrasing_intents:
  - id: ListCrons
    intent: List cron jobs on a function
    question: Which cron jobs are running on my serverless function?
  - id: CreateCron
    intent: Schedule a cron on a function
    question: How do I run a serverless function on a schedule?
  - id: GetCron
    intent: Get a cron job
    question: What schedule does a specific cron job use?
  - id: UpdateCron
    intent: Update a cron job
    question: Can I change the schedule of an existing cron?
  - id: DeleteCron
    intent: Delete a cron job
    question: How do I stop a scheduled cron job?
  phrasing_ops: 5
  slug: scaleway-crons-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'A Database Instance is made up of one or multiple dedicated compute nodes running a single database engine. Two node settings are available: **High-Availability (HA)**, with a main node and one replic'
  name: Scaleway Database Instances API
  phrasing_intents:
  - id: ListInstances
    intent: List managed database instances
    question: Which managed PostgreSQL and MySQL databases exist in a region?
  - id: CreateInstance
    intent: Create a managed database instance
    question: How do I spin up a managed PostgreSQL or MySQL database?
  - id: GetInstance
    intent: Get a managed database instance
    question: What is the status, IP and port of a managed database instance?
  - id: UpdateInstance
    intent: Update a managed database instance
    question: Can I change the backup schedule frequency of a database instance?
  - id: DeleteInstance
    intent: Delete a managed database instance
    question: Can I permanently delete a managed PostgreSQL or MySQL database and its data?
  - id: ApplyInstanceMaintenance
    intent: Apply pending maintenance to a database instance
    question: How do I trigger pending maintenance tasks on a managed database instance?
  - id: GetInstanceCertificate
    intent: Get the TLS certificate of a database instance
    question: Where do I get the TLS certificate for a managed database instance?
  - id: CloneInstance
    intent: Clone a managed database instance
    question: How do I create a copy of a managed database instance?
  phrasing_ops: 17
  slug: scaleway-database-instances-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Databases can be used to store and manage sets of structured information, or data. The interaction between the user and a database is done using a Database Engine, which provides a structured query la
  name: Scaleway Databases API
  phrasing_intents:
  - id: ListDatabases
    intent: List databases in a database instance
    question: Which databases exist in my managed database instance?
  - id: CreateDatabase
    intent: Create a database in a database instance
    question: How do I create a new database inside a managed database instance?
  - id: DeleteDatabase
    intent: Delete a database from a database instance
    question: How do I drop a database from my managed database instance?
  phrasing_ops: 3
  slug: scaleway-databases-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A container is provided with an automatically generated domain through which it is accessible. Alternatively, custom domains can be assigned to containers in order to facilitate their use.
  name: Scaleway Domains API
  phrasing_intents:
  - id: ListDomains
    intent: List custom containers domains
    question: Which custom domains are attached to my container in a given region?
  - id: CreateDomain
    intent: Assign a custom domain to a container
    question: How do I point a custom domain at my container?
  - id: GetDomain
    intent: Get a container custom domain
    question: What hostname and tags does a container custom domain have?
  - id: UpdateDomain
    intent: Update tags on a container custom domain
    question: Can I change the tags on a container custom domain?
  - id: DeleteDomain
    intent: Remove a container custom domain
    question: How do I stop a container from using a custom domain?
  - id: getFunctionsV1beta1RegionsByRegionDomains
    intent: List domain bindings for a function
    question: Which domains are bound to a specific function?
  - id: postFunctionsV1beta1RegionsByRegionDomains
    intent: Bind a domain to a function
    question: How do I point a domain at a serverless function?
  - id: getFunctionsV1beta1RegionsByRegionDomainsByDomainId
    intent: Get a function domain binding
    question: What hostname does a function domain binding use?
  phrasing_ops: 16
  slug: scaleway-domains-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: This section lists your emails and shows you how to manage them.
  name: Scaleway Emails API
  phrasing_intents:
  - id: ListEmails
    intent: List transactional emails
    question: Which emails did my project send in a region?
  - id: CreateEmail
    intent: Send a transactional email
    question: How do I send a transactional email from a checked domain?
  - id: GetEmail
    intent: Get a transactional email
    question: What are the details of one transactional email?
  - id: CancelEmail
    intent: Cancel an unsent transactional email
    question: Can I stop a transactional email from being sent?
  phrasing_ops: 4
  slug: scaleway-emails-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A point of connection to a Database Instance. The endpoint is associated with an IPv4 address and a port. It contains the information about whether the endpoint is read-write or not. The endpoints alw
  name: Scaleway Endpoints API
  phrasing_intents:
  - id: GetEndpoint
    intent: Get a database instance endpoint
    question: What IP and port does my database instance endpoint use?
  - id: DeleteEndpoint
    intent: Delete a database instance endpoint
    question: How do I remove a database endpoint I no longer use?
  - id: MigrateEndpoint
    intent: Move an endpoint to another instance
    question: How do I point an existing endpoint at a different database instance?
  - id: CreateEndpoint
    intent: Create an endpoint for a database instance
    question: How do I create a new endpoint for a database instance?
  phrasing_ops: 4
  slug: scaleway-endpoints-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A database engine is the software component that stores and retrieves your data from a database. Currently PostgreSQL 11, 12, 13 and 14 are available. MySQL is available in version 8.
  name: Scaleway Engines API
  phrasing_intents:
  - id: ListDatabaseEngines
    intent: List available database engines
    question: Which PostgreSQL and MySQL versions can I choose for a managed database?
  phrasing_ops: 1
  slug: scaleway-engines-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer frontend object. It listens on a configured port and forward requests to one or several backends. You can create multiple frontends for any given Load Balancer, each listening on a d
  name: Scaleway Frontends API
  phrasing_intents:
  - id: GetFrontend
    intent: Get a load balancer frontend
    question: What backend and port is a given load balancer frontend attached to?
  - id: UpdateFrontend
    intent: Update a load balancer frontend
    question: How do I change the port a load balancer frontend listens on?
  - id: DeleteFrontend
    intent: Delete a load balancer frontend
    question: Can I delete a load balancer frontend I no longer need?
  - id: ListFrontends
    intent: List frontends of a load balancer
    question: Which frontends does a load balancer have?
  - id: CreateFrontend
    intent: Create a frontend on a load balancer
    question: How do I add a new frontend to a load balancer?
  phrasing_ops: 5
  slug: scaleway-frontends-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A function defines a procedure on how to change one element into another. The function remains static, while the variables that pass through it can vary.
  name: Scaleway Functions API
  phrasing_intents:
  - id: ListFunctions
    intent: List serverless functions
    question: Which serverless functions do I have deployed?
  - id: CreateFunction
    intent: Create a serverless function
    question: How do I deploy a new serverless function in a region?
  - id: GetFunction
    intent: Get a serverless function
    question: What runtime and timeout does one of my functions have?
  - id: UpdateFunction
    intent: Update a serverless function
    question: How do I change the runtime or memory limit of an existing function?
  - id: DeleteFunction
    intent: Delete a serverless function
    question: How do I delete a serverless function I no longer need?
  - id: DeployFunction
    intent: Deploy a serverless function
    question: How do I deploy a function after changing its code?
  - id: GetFunctionDownloadURL
    intent: Get a download URL for a function
    question: Where can I download the deployed code of a function?
  - id: GetFunctionUploadURL
    intent: Get an upload URL for a function
    question: How do I upload new code to a function?
  phrasing_ops: 9
  slug: scaleway-functions-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A group (also known as an IAM group) is a grouping of [users](https://www.scaleway.com/en/docs/iam/concepts/#user) and/or [applications](https://www.scaleway.com/en/docs/iam/concepts/#application). Cr
  name: Scaleway Groups API
  phrasing_intents:
  - id: ListGroups
    intent: List IAM groups
    question: Which IAM groups exist in my organization?
  - id: CreateGroup
    intent: Create an IAM group
    question: How do I create a new group for my users?
  - id: GetGroup
    intent: Get an IAM group
    question: What users and applications belong to a group?
  - id: UpdateGroup
    intent: Update an IAM group
    question: Can I rename an existing group?
  - id: DeleteGroup
    intent: Delete an IAM group
    question: How do I delete an IAM group so my users lose its permissions?
  - id: AddGroupMember
    intent: Add one user or application to a group
    question: How do I add a single user to a group?
  - id: AddGroupMembers
    intent: Add several users and applications to a group
    question: Can I bulk add users and applications to a group?
  - id: SetGroupMembers
    intent: Replace a group's users and applications
    question: How do I overwrite every user and application in a group?
  phrasing_ops: 9
  slug: scaleway-groups-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Iam API from Scaleway — 8 operation(s) for iam.
  name: Scaleway Iam API
  phrasing_intents:
  - id: CheckPermissions
    intent: Check what permissions a user has
    question: Which permissions does a given user have in my organization?
  - id: GetOrganization
    intent: Get an organization's IAM information
    question: What IAM settings does my organization have?
  - id: SetOrganizationAlias
    intent: Set an organization's alias
    question: Can I set an alias on my organization?
  - id: UpdateOrganizationLoginMethods
    intent: Set an organization's allowed login methods
    question: Can I disable password login for my organization?
  - id: GetUserConnections
    intent: List a user's connections
    question: Which connections does a user have?
  - id: InitiateUserConnection
    intent: Start a connection request for a user
    question: How do I invite a user to connect to my organization?
  - id: JoinUserConnection
    intent: Accept a connection request
    question: How do I accept a pending connection request?
  - id: RemoveUserConnection
    intent: Remove a user from a connection
    question: Can I remove a user from my organization's connection?
  phrasing_ops: 8
  slug: scaleway-iam-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Images are backups of your Instances. One image will contain all the volumes of your Instance and can be used to restore your Instance and its data. You can also use it to create a series of Instances
  name: Scaleway Images API
  phrasing_intents:
  - id: ListImages
    intent: List Instance images
    question: Which OS images are available to launch instances from?
  - id: CreateImage
    intent: Create an Instance image from a snapshot
    question: How do I turn a snapshot into a reusable Instance image?
  - id: SetImage
    intent: Replace an image's properties
    question: How do I overwrite every property of an image at once?
  - id: GetImage
    intent: Get an Instance image
    question: What are the details of a specific Instance image?
  - id: UpdateImage
    intent: Update an image's properties
    question: How do I change just the name or tags of an image?
  - id: DeleteImage
    intent: Delete an Instance image
    question: How do I delete an image I no longer need?
  phrasing_ops: 6
  slug: scaleway-images-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Instance API from Scaleway — 2 operation(s) for instance.
  name: Scaleway Instance API
  phrasing_intents:
  - id: CheckBlockMigrationOrganizationQuotas
    intent: Check block migration quotas for an organization
    question: Can I check whether my organization has enough block migration quotas?
  - id: GetDashboard
    intent: Get the instance dashboard for a zone
    question: What does the instance dashboard show for a zone?
  phrasing_ops: 2
  slug: scaleway-instance-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Advanced Database Instance settings allow you to tune the behavior of your database engines to better fit your needs. Available settings depend on the database engine and its version. Note that some s
  name: Scaleway Instance Settings API
  phrasing_intents:
  - id: AddInstanceSettings
    intent: Add an advanced setting to a database instance
    question: How do I add a new advanced setting to a managed database instance?
  - id: SetInstanceSettings
    intent: Update a database instance's advanced settings
    question: How do I change the advanced settings of a managed database instance?
  - id: DeleteInstanceSettings
    intent: Delete advanced settings from a database instance
    question: How do I remove an advanced setting from a managed database instance?
  phrasing_ops: 3
  slug: scaleway-instance-settings-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: All Instance types available in a specified zone. Each type contains all the features of the Instance (CPU, RAM, Storage) as well as their associated pricing.
  name: Scaleway Instance Types API
  phrasing_intents:
  - id: ListServersTypes
    intent: List available instance types
    question: Which server instance types can I order in a given zone?
  - id: GetServerTypesAvailability
    intent: Check instance type availability
    question: Are the instance types I want actually available to order?
  phrasing_ops: 2
  slug: scaleway-instance-types-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'Instances are computing units providing resources to run your applications on. Scaleway offers various Instance types including **Virtual Instances** and **dedicated GPU Instances**. **Note: Instances'
  name: Scaleway Instances API
  phrasing_intents:
  - id: ListServers
    intent: List virtual machines in a zone
    question: Which virtual machines are running in my fr-par-1 zone?
  - id: CreateServer
    intent: Create a virtual machine
    question: How do I launch a new virtual machine in a zone?
  - id: GetServer
    intent: Get an instance's details
    question: What are the details of a specific virtual machine?
  - id: UpdateServer
    intent: Update an instance's name, tags or boot type
    question: Can I rename an existing virtual machine?
  - id: DeleteServer
    intent: Delete a virtual machine
    question: How do I delete a virtual machine?
  - id: ListServerActions
    intent: List actions available on an instance
    question: What actions can I perform on an instance right now?
  - id: ServerAction
    intent: Perform an action on an instance
    question: How do I power on a stopped virtual machine?
  - id: AttachServerFileSystem
    intent: Attach a filesystem volume to an instance
    question: How do I attach a filesystem volume to a virtual machine?
  phrasing_ops: 12
  slug: scaleway-instances-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer IP address object. It represents a flexible IP address which can be attached to a Load Balancer. Use this endpoint to create, list, get, update and delete your Load Balancer IP addre
  name: Scaleway IP addresses API
  phrasing_intents:
  - id: ListIPs
    intent: List Load Balancer flexible IP addresses
    question: Which Load Balancer flexible IPs does my account hold?
  - id: CreateIp
    intent: Create a Load Balancer flexible IP address
    question: Can I get a fixed flexible IP for a future Load Balancer in my project?
  - id: GetIp
    intent: Get a Load Balancer flexible IP
    question: What are the details of a Load Balancer flexible IP?
  - id: UpdateIp
    intent: Update a Load Balancer flexible IP
    question: How do I change the reverse DNS name of a Load Balancer flexible IP?
  - id: ReleaseIp
    intent: Delete a Load Balancer flexible IP
    question: How do I release a Load Balancer flexible IP I no longer need?
  phrasing_ops: 5
  slug: scaleway-ip-addresses-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The main Load Balancer object. A Scaleway Load Balancer is a representation of a fully-managed, highly-available Instance configured to direct traffic across multiple servers. Use the Load Balancer en
  name: Scaleway Load Balancer API
  phrasing_intents:
  - id: ListLbs
    intent: List load balancers in a zone
    question: Which load balancers exist in a given zone?
  - id: CreateLb
    intent: Create a load balancer
    question: How do I create a load balancer in a zone?
  - id: GetLb
    intent: Get a load balancer's details
    question: What is the status and IP of a load balancer?
  - id: UpdateLb
    intent: Update a load balancer's name and description
    question: How do I rename a load balancer?
  - id: DeleteLb
    intent: Delete a load balancer
    question: How do I permanently delete a load balancer?
  - id: MigrateLb
    intent: Migrate a load balancer to another type
    question: How do I scale a load balancer up or down in bandwidth?
  phrasing_ops: 6
  slug: scaleway-load-balancer-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer offer type object. It represents the different commercial types of Load Balancer offered by Scaleway, each with different specifications and pricing. Use this endpoint to list all Lo
  name: Scaleway Load Balancer Types API
  phrasing_intents:
  - id: ListLbTypes
    intent: List load balancer types
    question: What kinds of load balancers can I order?
  phrasing_ops: 1
  slug: scaleway-load-balancer-types-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Logs provide a record of all events and errors that take place during the lifecycle of your IAM resources (IAM users, applications, groups, API keys, and policies). Logs represent a source of visibili
  name: Scaleway Logs API
  phrasing_intents:
  - id: ListLogs
    intent: List IAM audit log entries
    question: Who changed what in my organization's IAM settings?
  - id: GetLog
    intent: Get one IAM log entry
    question: What exactly happened in a specific IAM log entry?
  phrasing_ops: 2
  slug: scaleway-logs-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A namespace is a logical concept that allows you to group your containers. Containers in the same namespace can share environment variables, defined only once, at the namespace level.
  name: Scaleway Namespaces API
  phrasing_intents:
  - id: ListNamespaces
    intent: List container namespaces in a region
    question: Which container namespaces can I access in a region?
  - id: CreateNamespace
    intent: Create a container namespace
    question: How do I create a container namespace in a project?
  - id: GetNamespace
    intent: Get a container namespace
    question: What are the details of a container namespace?
  - id: UpdateNamespace
    intent: Update a container namespace
    question: Can I change the environment variables on an existing container namespace?
  - id: DeleteNamespace
    intent: Delete a container namespace
    question: How do I delete a container namespace?
  - id: getFunctionsV1beta1RegionsByRegionNamespaces
    intent: List functions namespaces in a region
    question: Which serverless function namespaces exist in a region?
  - id: postFunctionsV1beta1RegionsByRegionNamespaces
    intent: Create a function namespace
    question: How do I create a serverless function namespace?
  - id: getFunctionsV1beta1RegionsByRegionNamespacesByNamespaceId
    intent: Get a function namespace
    question: What are the details of a serverless function namespace?
  phrasing_ops: 10
  slug: scaleway-namespaces-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'A Network **A**ccess **C**ontrol **L**ist (ACL) is a set of stateless, IP-based rules used to filter packets between Private Networks in a VPC. Each VPC can have a maximum of two Network ACLs: one for'
  name: Scaleway Network ACLs API
  phrasing_intents:
  - id: GetAcl
    intent: List a VPC's ACL rules
    question: What inbound and outbound rules are set on my VPC?
  - id: SetAcl
    intent: Set a VPC's ACL rules
    question: How do I change the inbound and outbound rules on a VPC?
  phrasing_ops: 2
  slug: scaleway-network-acls-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A node (short for worker node) is an abstraction for a Scaleway Instance A node is always part of a pool. Each of them has the Kubernetes software automatically installed and configured by Scaleway.
  name: Scaleway Nodes API
  phrasing_intents:
  - id: ListNodes
    intent: List nodes in a Kubernetes cluster
    question: Which nodes are running in my Kubernetes cluster?
  - id: GetNode
    intent: Get a Kubernetes node
    question: What is the status and capacity of a specific node?
  - id: DeleteNode
    intent: Delete a node from a cluster
    question: How do I remove a node from my cluster?
  - id: RebootNode
    intent: Reboot a node in a cluster
    question: Can I reboot a node without deleting it?
  - id: CreateExternalNode
    intent: Register an external node in a pool
    question: How do I add an external node to a node pool?
  phrasing_ops: 5
  slug: scaleway-nodes-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'Two node type ranges are available: * **General Purpose:** production-grade nodes designed for scalable database infrastructures. * **Development:** sandbox environments and reliable performance for d'
  name: Scaleway NodeTypes API
  phrasing_intents:
  - id: ListNodeTypes
    intent: List database node types
    question: Which database node types are available in a region?
  phrasing_ops: 1
  slug: scaleway-nodetypes-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: This section allows you to manage and get get subscribed information about your project email offer.
  name: Scaleway Offers API
  phrasing_intents:
  - id: ListOfferSubscriptions
    intent: List transactional email offers I'm subscribed to
    question: Which transactional email offers am I subscribed to in a region?
  - id: UpdateOfferSubscription
    intent: Update a transactional email offer
    question: Can I change the name of an offer a project is subscribed to?
  - id: ListOffers
    intent: List free transactional email offers
    question: What free transactional email offers can I subscribe to?
  - id: ListPools
    intent: List sending pools for transactional email
    question: What sending pools exist for transactional email in a region?
  phrasing_ops: 4
  slug: scaleway-offers-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Permission sets are the main components of [IAM rules](https://www.scaleway.com/en/docs/iam/concepts/#rule). They consist of sets of one or multiple [permissions](https://www.scaleway.com/en/docs/iam/
  name: Scaleway Permission sets API
  phrasing_intents:
  - id: ListPermissionSets
    intent: List permission sets for an organization
    question: Which permission sets are available to my organization?
  phrasing_ops: 1
  slug: scaleway-permission-sets-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Placement groups allow the user to express a preference regarding the physical position of a group of Instances. The feature lets the user choose to either group Instances on the same physical hardwar
  name: Scaleway Placement Groups API
  phrasing_intents:
  - id: ListPlacementGroups
    intent: List placement groups in an availability zone
    question: Which placement groups exist in a given availability zone?
  - id: CreatePlacementGroup
    intent: Create a placement group
    question: How do I group several instances together for low latency?
  - id: GetPlacementGroup
    intent: Get a placement group
    question: What policy mode and type does a placement group have?
  - id: SetPlacementGroup
    intent: Replace a placement group's settings
    question: Can I overwrite every setting of a placement group at once?
  - id: UpdatePlacementGroup
    intent: Change a placement group's settings
    question: Can I change just the name or tags of a placement group?
  - id: DeletePlacementGroup
    intent: Delete a placement group
    question: How do I remove a placement group I no longer use?
  - id: GetPlacementGroupServers
    intent: List instances in a placement group
    question: Which instances belong to a placement group?
  - id: SetPlacementGroupServers
    intent: Replace all instances in a placement group
    question: Can I replace every instance in a placement group with a new set?
  phrasing_ops: 9
  slug: scaleway-placement-groups-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Policies control user rights, by defining one or more rules to apply to the attached principals (users, groups or applications). A policy rule has two parts:\ permission set and scope. For each policy
  name: Scaleway Policies API
  phrasing_intents:
  - id: ListPolicies
    intent: List IAM policies in an organization
    question: Which IAM policies exist in my organization?
  - id: CreatePolicy
    intent: Create an IAM policy
    question: How do I create a new IAM policy for a user or group?
  - id: GetPolicy
    intent: Get an IAM policy
    question: What rules and scopes does a given policy grant?
  - id: UpdatePolicy
    intent: Update an IAM policy
    question: Can I rename an existing policy or change its description?
  - id: DeletePolicy
    intent: Delete an IAM policy
    question: What happens to a user's permissions when I delete their policy?
  - id: ClonePolicy
    intent: Clone an IAM policy
    question: Can I duplicate an existing policy with a new name?
  phrasing_ops: 6
  slug: scaleway-policies-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A pool is a set of identical nodes A pool has a name, a size (its desired number of nodes), node number limits (min, max), and a Scaleway Instance type. Changing those limits increases/decreases the s
  name: Scaleway Pools API
  phrasing_intents:
  - id: ListPools
    intent: List pools in a Kubernetes cluster
    question: Which node pools exist in my Kubernetes cluster?
  - id: CreatePool
    intent: Create a node pool in a cluster
    question: How do I add a new node pool to my Kubernetes cluster?
  - id: GetPool
    intent: Get a Kubernetes pool
    question: What node type and status does a specific pool have?
  - id: UpdatePool
    intent: Resize or reconfigure a pool
    question: Can I change a pool's desired size or autoscaling settings?
  - id: DeletePool
    intent: Delete a Kubernetes pool
    question: What happens to a pool's nodes when I delete it?
  - id: SetPoolLabels
    intent: Apply labels to a pool's nodes
    question: Can I label all nodes of a pool with a list of labels?
  - id: SetPoolStartupTaints
    intent: Set startup taints on a pool
    question: Can I taint new nodes of a pool at creation but not reconcile them?
  - id: SetPoolTaints
    intent: Set taints on a pool's nodes
    question: How do I taint all nodes of a pool so Scaleway reconciles them?
  phrasing_ops: 9
  slug: scaleway-pools-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'The Private Network object. It represents Scaleway Private Networks which can be attached to/detached from a Load Balancer. Use this endpoint to list the Private Networks attached to a Load Balancer, '
  name: Scaleway Private Networks API
  phrasing_intents:
  - id: AttachPrivateNetwork
    intent: Attach a load balancer to a private network
    question: How do I put a load balancer on a private network?
  - id: DetachPrivateNetwork
    intent: Detach a load balancer from a private network
    question: How do I take a load balancer off a private network?
  - id: ListLbPrivateNetworks
    intent: List private networks attached to a load balancer
    question: Which private networks is my load balancer attached to?
  - id: ListPrivateNetworks
    intent: List private networks in a region
    question: What private networks exist in my region?
  - id: CreatePrivateNetwork
    intent: Create a private network
    question: How do I create a private network for my resources?
  - id: GetPrivateNetwork
    intent: Get a private network
    question: What are the details of a private network?
  - id: UpdatePrivateNetwork
    intent: Update a private network
    question: Can I rename a private network or change its tags?
  - id: DeletePrivateNetwork
    intent: Delete a private network
    question: How do I delete a private network?
  phrasing_ops: 9
  slug: scaleway-private-networks-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A Private NIC is the network interface that connects an Instance to a Private Network. An Instance can have multiple private NICs at the same time, but each NIC must belong to a different Private Netw
  name: Scaleway Private NICs API
  phrasing_intents:
  - id: ListPrivateNICs
    intent: List private network interfaces on an instance
    question: Which private NICs are attached to my instance?
  - id: CreatePrivateNIC
    intent: Attach an instance to a private network
    question: How do I connect an instance to a private network?
  - id: GetPrivateNIC
    intent: Get a private NIC on an instance
    question: What IP and MAC does a specific private NIC have?
  - id: UpdatePrivateNIC
    intent: Rename or retag a private NIC
    question: Can I change the tags on a private NIC?
  - id: DeletePrivateNIC
    intent: Detach a private NIC from an instance
    question: How do I detach a private NIC from an instance?
  phrasing_ops: 5
  slug: scaleway-private-nics-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Privileges are permissions that can be granted to database users. You can manage user permissions either via the console, the Scaleway APIs or SQL. Managed Database for PostgreSQL and MySQL provides a
  name: Scaleway Privileges API
  phrasing_intents:
  - id: ListPrivileges
    intent: List a user's database privileges
    question: What privileges does a user have on my database instance?
  - id: SetPrivilege
    intent: Set a user's database privileges
    question: How do I give a user read or read/write access to a database?
  phrasing_ops: 2
  slug: scaleway-privileges-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Project consumption allow you to see your project consumption.
  name: Scaleway Project Consumption API
  phrasing_intents:
  - id: GetProjectConsumption
    intent: Get transactional email consumption
    question: How many transactional emails has my project used?
  phrasing_ops: 1
  slug: scaleway-project-consumption-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Project settings allow you to manage the configuration of your projects.
  name: Scaleway Project Settings API
  phrasing_intents:
  - id: GetProjectSettings
    intent: Get transactional email project settings
    question: What are the current settings of my transactional email project?
  - id: UpdateProjectSettings
    intent: Update transactional email project settings
    question: How do I change the periodic report settings of a transactional email project?
  phrasing_ops: 2
  slug: scaleway-project-settings-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Every Scaleway Organization detains a certain number of resource quotas, which are limits on the number of Scaleway resources these Organizations can use.
  name: Scaleway Quotas API
  phrasing_intents:
  - id: ListQuota
    intent: List resource quotas for an organization
    question: What limits apply to each product and feature in my organization?
  - id: GetQuotum
    intent: Get one resource quota's limit
    question: What is the limit on a specific resource quota?
  phrasing_ops: 2
  slug: scaleway-quotas-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A Read Replica is a live copy of a Database Instance that behaves like an Instance, but that only allows read-only connections. The replica mirrors the data of the primary Database node and any change
  name: Scaleway Read Replicas API
  phrasing_intents:
  - id: CreateReadReplica
    intent: Create a read replica of a database instance
    question: How do I offload read traffic by creating a read replica of my database instance?
  - id: GetReadReplica
    intent: Get a read replica's status and endpoints
    question: Is my read replica up and what endpoints does it have?
  - id: DeleteReadReplica
    intent: Delete a read replica
    question: How do I tear down a read replica I no longer need?
  - id: CreateReadReplicaEndpoint
    intent: Add an endpoint to a read replica
    question: How do I give direct access to a read replica?
  - id: PromoteReadReplica
    intent: Promote a read replica to a database instance
    question: How do I make a read replica the primary database instance?
  - id: ResetReadReplica
    intent: Resync a read replica from the primary
    question: How do I fix a lagging read replica by resyncing it?
  phrasing_ops: 6
  slug: scaleway-read-replicas-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The Load Balancer route object. It represents a configuration on a particular frontend to direct traffic to a particular backend if certain conditions are fulfilled. Conditions must be based on SNI fo
  name: Scaleway Route API
  phrasing_intents:
  - id: ListRoutes
    intent: List load balancer routes
    question: Which routes are configured on my load balancer frontend?
  - id: CreateRoute
    intent: Create a load balancer route
    question: How do I send traffic matching a host header to a specific backend?
  - id: GetRoute
    intent: Get a load balancer route
    question: What backend and match condition does a specific route use?
  - id: UpdateRoute
    intent: Update a load balancer route
    question: How do I point an existing route at a different backend?
  - id: DeleteRoute
    intent: Delete a load balancer route
    question: Is deleting a load balancer route permanent?
  phrasing_ops: 5
  slug: scaleway-route-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Custom routes that will be pushed to your private networks resources.
  name: Scaleway Routes API
  phrasing_intents:
  - id: CreateRoute
    intent: Create a custom VPC route
    question: How do I add a custom route to a VPC in a region?
  - id: GetRoute
    intent: Get a VPC route
    question: What destination and next hop does a VPC route have?
  - id: UpdateRoute
    intent: Update a VPC route
    question: Can I change the destination of an existing VPC route?
  - id: DeleteRoute
    intent: Delete a VPC route
    question: How do I remove a custom route from a VPC?
  phrasing_ops: 4
  slug: scaleway-routes-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A rule (also known as an IAM rule) is the part of a [policy](https://www.scaleway.com/en/docs/iam/concepts/#policy) that defines the permissions of the policy's [principal](https://www.scaleway.com/en
  name: Scaleway Rules API
  phrasing_intents:
  - id: ListRules
    intent: List the rules of an IAM policy
    question: What rules are attached to a given IAM policy?
  - id: SetRules
    intent: Replace all rules of an IAM policy
    question: How do I overwrite every rule on an IAM policy?
  phrasing_ops: 2
  slug: scaleway-rules-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Scaleway supports Identity Federation to provide your teams with secure access to their accounts via Single Sign-On (SSO). Depending on your organization's requirements, you can use either built-in OA
  name: Scaleway SAML API
  phrasing_intents:
  - id: GetOrganizationSaml
    intent: Get an organization's SAML identity provider
    question: What SAML identity provider is configured for my organization?
  - id: EnableOrganizationSaml
    intent: Enable SAML single sign-on for an organization
    question: How do I turn on SAML single sign-on for my organization?
  - id: GetSamlCertificate
    intent: Get a SAML certificate
    question: What is the content of a SAML certificate?
  - id: DeleteSamlCertificate
    intent: Delete a SAML certificate
    question: How do I remove a SAML certificate?
  - id: UpdateSaml
    intent: Update an organization's SAML identity provider
    question: How do I change the entity ID or SSO URL of an organization's SAML provider?
  - id: DeleteSaml
    intent: Disable SAML for an organization
    question: How do I turn off SAML single sign-on for an organization?
  - id: ListSamlCertificates
    intent: List certificates of a SAML configuration
    question: Which certificates are attached to a SAML configuration?
  - id: AddSamlCertificate
    intent: Add a certificate to a SAML configuration
    question: How do I add a signing certificate to an organization's SAML configuration?
  phrasing_ops: 8
  slug: scaleway-saml-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Versions store the sensitive data contained in your secrets (API keys, passwords, or certificates)
  name: Scaleway Secret Versions API
  phrasing_intents:
  - id: AccessSecretVersionByPath
    intent: Read a secret version
    question: Can I get the current value of a stored secret by its path and name?
  - id: ListSecretVersions
    intent: List a secret's versions
    question: What versions exist for a given secret?
  - id: CreateSecretVersion
    intent: Create a new secret version
    question: How do I add a new version to an existing secret?
  - id: GetSecretVersion
    intent: Get a secret version's metadata
    question: What metadata is stored for a secret version?
  - id: UpdateSecretVersion
    intent: Update a secret version's metadata
    question: Can I change the description of an existing secret version?
  - id: DeleteSecretVersion
    intent: Delete a secret version permanently
    question: Is deleting a secret version permanent?
  - id: AccessSecretVersion
    intent: Read a secret version by ID
    question: How do I read the data of a secret version when I have its ID?
  - id: DisableSecretVersion
    intent: Disable a secret version
    question: How do I make a secret version inaccessible without deleting it?
  phrasing_ops: 9
  slug: scaleway-secret-versions-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Secrets are logical containers made up of zero or more immutable versions, that contain sensitive data
  name: Scaleway Secrets API
  phrasing_intents:
  - id: ListSecrets
    intent: List secrets in a region
    question: Which secrets are stored in my project's region?
  - id: CreateSecret
    intent: Create a secret
    question: How do I store an API key or password in Secret Manager?
  - id: GetSecret
    intent: Get a secret's metadata
    question: What are the name, tags and path of a secret?
  - id: UpdateSecret
    intent: Update a secret's metadata
    question: Can I rename a secret or change its tags?
  - id: DeleteSecret
    intent: Delete a secret
    question: How do I permanently delete a secret?
  - id: AddSecretOwner
    intent: Allow a product to use a secret
    question: How do I let a product read a secret?
  - id: ProtectSecret
    intent: Protect a secret from deletion
    question: How do I stop a secret from being deleted by mistake?
  - id: RestoreSecret
    intent: Restore a deleted secret
    question: Can I bring back a secret I deleted?
  phrasing_ops: 10
  slug: scaleway-secrets-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: 'A security group is a set of firewall rules on a set of Instances. Security groups enable you to create rules that either drop or allow incoming traffic from certain ports of your Instances. Security '
  name: Scaleway Security Groups API
  phrasing_intents:
  - id: ListSecurityGroups
    intent: List security groups
    question: Which security groups exist in my project?
  - id: CreateSecurityGroup
    intent: Create a security group
    question: How do I create a new security group for my instances?
  - id: SetSecurityGroup
    intent: Replace a security group's properties
    question: How do I overwrite every property of an existing security group?
  - id: GetSecurityGroup
    intent: Get a security group's details
    question: What are the details of one security group?
  - id: UpdateSecurityGroup
    intent: Update a security group's properties
    question: How do I change just the description of a security group?
  - id: DeleteSecurityGroup
    intent: Delete a security group
    question: How do I delete a security group I no longer use?
  - id: ListSecurityGroupRules
    intent: List the rules of a security group
    question: What rules are in a particular security group?
  - id: CreateSecurityGroupRule
    intent: Add a rule to a security group
    question: How do I allow SSH traffic into my instances from a range of IPs?
  phrasing_ops: 14
  slug: scaleway-security-groups-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Security settings are organization-wide configurations that apply to all users in an organization. These settings enforce restrictions on how users authenticate with Scaleway's services.
  name: Scaleway Security Settings API
  phrasing_intents:
  - id: GetOrganizationSecuritySettings
    intent: Get an organization's IAM security settings
    question: What password and MFA rules are enforced for my organization?
  - id: UpdateOrganizationSecuritySettings
    intent: Update an organization's IAM security settings
    question: How do I shorten the maximum session duration for my organization?
  phrasing_ops: 2
  slug: scaleway-security-settings-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A snapshot is a consistent, instantaneous copy of the Block Storage volume of your Database Instance at a certain point in time. They are designed to recover your data in case of failure or accidental
  name: Scaleway Snapshots API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Create a snapshot of a database instance
    question: How do I back up a database instance by taking a snapshot?
  - id: ListSnapshots
    intent: List database instance snapshots
    question: Which database snapshots exist in my region?
  - id: GetSnapshot
    intent: Get a database instance snapshot
    question: What size and expiration date does a database snapshot have?
  - id: UpdateSnapshot
    intent: Update a database instance snapshot
    question: Can I rename an existing database snapshot?
  - id: DeleteSnapshot
    intent: Delete a database instance snapshot
    question: How do I delete an old database snapshot?
  - id: CreateInstanceFromSnapshot
    intent: Restore a database instance from a snapshot
    question: How do I spin up a new database instance from an existing snapshot?
  - id: getInstanceV1ZonesByZoneSnapshots
    intent: List virtual machine snapshots in an availability zone
    question: Which VM snapshots exist in a given availability zone?
  - id: postInstanceV1ZonesByZoneSnapshots
    intent: Create a VM snapshot from a volume or QCOW2 file
    question: How do I create a VM snapshot from a volume?
  phrasing_ops: 13
  slug: scaleway-snapshots-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: An SSH Key (**S**ecure **Sh**ell Key) allows passwordless connection to an [Instance](https://www.scaleway.com/en/docs/instances/concepts/#instance). An SSH Key is [generated by creating an RSA key pa
  name: Scaleway SSH Keys API
  phrasing_intents:
  - id: ListSSHKeys
    intent: List SSH keys in a project
    question: Which SSH keys are registered on my project?
  - id: CreateSSHKey
    intent: Add an SSH key to a project
    question: How do I add a public SSH key so I can log in to my project?
  - id: GetSSHKey
    intent: Get an SSH key
    question: What public key and name does a given SSH key have?
  - id: UpdateSSHKey
    intent: Rename or disable an SSH key
    question: Can I disable an SSH key without deleting it?
  - id: DeleteSSHKey
    intent: Delete an SSH key
    question: How do I permanently remove an SSH key from a project?
  phrasing_ops: 5
  slug: scaleway-ssh-keys-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: This section gives you information about your emails' statuses.
  name: Scaleway Statistics API
  phrasing_intents:
  - id: GetStatistics
    intent: Get transactional email statuses
    question: How many transactional emails bounced or got delivered in a region?
  phrasing_ops: 1
  slug: scaleway-statistics-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Load balancer statistics (deprecated).
  name: Scaleway Stats API
  phrasing_intents:
  - id: GetLbStats
    intent: Get usage statistics for a load balancer
    question: How much traffic is my load balancer handling?
  phrasing_ops: 1
  slug: scaleway-stats-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: CIDR subnet management for your Private Networks.
  name: Scaleway Subnets API
  phrasing_intents:
  - id: AddSubnets
    intent: Add subnets to a private network
    question: How do I add new subnets to an existing private network?
  - id: DeleteSubnets
    intent: Delete subnets from a private network
    question: How do I remove subnets from a private network?
  - id: ListSubnets
    intent: List subnets in a region
    question: Which subnets exist in a region?
  phrasing_ops: 3
  slug: scaleway-subnets-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Tokens allow you to manage access control to your function.
  name: Scaleway Tokens API
  phrasing_intents:
  - id: ListTokens
    intent: List revocable function tokens
    question: Which revocable tokens exist for my Functions in a region?
  - id: CreateToken
    intent: Create a revocable function token
    question: How do I generate a new revocable token for a Functions function?
  - id: GetToken
    intent: Get a revocable function token
    question: What are the details of one revocable token?
  - id: DeleteToken
    intent: Revoke a revocable function token
    question: How do I revoke a token I no longer use?
  phrasing_ops: 4
  slug: scaleway-tokens-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A trigger is a way to invoke a container based on specific events, such as a periodic schedule or a message arriving in a queue. When the event occurs, the trigger invokes the container, passing relev
  name: Scaleway Triggers API
  phrasing_intents:
  - id: ListTriggers
    intent: List container triggers in a region
    question: Which container triggers exist in a region?
  - id: CreateTrigger
    intent: Create a container trigger
    question: How do I make a container fire a trigger on a cron schedule?
  - id: GetTrigger
    intent: Get a container trigger
    question: What cron or SQS config does a container trigger have?
  - id: UpdateTrigger
    intent: Update a container trigger
    question: Can I change the cron schedule of a container trigger?
  - id: DeleteTrigger
    intent: Delete a container trigger
    question: Is deleting a container trigger permanent?
  - id: getFunctionsV1beta1RegionsByRegionTriggers
    intent: List function triggers
    question: Which triggers exist for my functions in a given region?
  - id: postFunctionsV1beta1RegionsByRegionTriggers
    intent: Create a serverless function trigger
    question: How do I make a function fire on a message from an SQS queue?
  - id: getFunctionsV1beta1RegionsByRegionTriggersByTriggerId
    intent: Get a serverless function trigger
    question: What config does a serverless function trigger have?
  phrasing_ops: 10
  slug: scaleway-triggers-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: User data is a key/value store you can use to provide your instance with introspective data. As an example of use, Scaleway images contain the `scw-generate-ssh-keys` script, which generates the SSH s
  name: Scaleway User Data API
  phrasing_intents:
  - id: ListServerUserData
    intent: List user data keys on an instance
    question: Which user data keys are registered on my instance?
  - id: GetServerUserData
    intent: Get the content of an instance user data key
    question: What value is stored under a particular user data key on an instance?
  - id: SetServerUserData
    intent: Add or update an instance user data key
    question: How do I set a user data key on an instance?
  - id: DeleteServerUserData
    intent: Delete a user data key from an instance
    question: How do I remove a user data key from an instance?
  phrasing_ops: 4
  slug: scaleway-user-data-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Users are profiles to which you can attribute database-level permissions. They allow you to define permissions specific to each type of database usage. For example, users with an `admin` role can crea
  name: Scaleway Users API
  phrasing_intents:
  - id: ListUsers
    intent: List users of a database instance
    question: Who are the database users on my RDB instance?
  - id: CreateUser
    intent: Create a user on a database instance
    question: How do I add a new database user with a password?
  - id: UpdateUser
    intent: Update a database user's password or admin status
    question: Can I rotate the password of an existing database user?
  - id: DeleteUser
    intent: Delete a user from a database instance
    question: How do I remove a database user?
  - id: ListGracePeriods
    intent: List grace periods for a member
    question: What grace periods are set on a member?
  - id: getIamV1alpha1Users
    intent: List users of an organization
    question: Who are the members of my organization?
  - id: postIamV1alpha1Users
    intent: Create a user in an organization
    question: How do I add a new member to my organization?
  - id: GetUser
    intent: Get an organization user
    question: What are the details of a specific organization user?
  phrasing_ops: 17
  slug: scaleway-users-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A version is a vanilla Kubernetes version like `x.y.z` It comprises a major version `x`, a minor version `y`, and a patch version `z`. At the minimum, Kapsule (Scaleway's managed Kubernetes), will sup
  name: Scaleway Versions API
  phrasing_intents:
  - id: ListVersions
    intent: List available Kubernetes versions
    question: Which Kubernetes versions can I create a cluster with in a region?
  - id: GetVersion
    intent: Get details of a Kubernetes version
    question: What does a specific Kubernetes version include, like the API server version?
  phrasing_ops: 2
  slug: scaleway-versions-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: All volume types available in a specified zone. Each of these types will contains all the capabilities and constraints of the volume (min size, max size, snapshot).
  name: Scaleway Volume Types API
  phrasing_intents:
  - id: ListVolumesTypes
    intent: List volume types
    question: Which volume types can I attach to my instances in a given zone?
  phrasing_ops: 1
  slug: scaleway-volume-types-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A volume is where you store your data inside your Instance. It appears as a block device on Linux that you can use to create a filesystem and mount it. The Instance API only supports local (`l_ssd`) a
  name: Scaleway Volumes API
  phrasing_intents:
  - id: ApplyBlockMigration
    intent: Migrate a volume or snapshot to SBS
    question: How do I move a volume and its snapshots to Scaleway Block Storage?
  - id: PlanBlockMigration
    intent: Get a volume or snapshot's SBS migration plan
    question: What would be migrated if I moved a volume to Scaleway Block Storage?
  - id: ListVolumes
    intent: List volumes in an availability zone
    question: Which volumes exist in a given availability zone?
  - id: CreateVolume
    intent: Create a volume in an availability zone
    question: How do I create a new volume in a specific availability zone?
  - id: SetVolume
    intent: Replace all properties of a volume
    question: How do I overwrite every property of a volume at once?
  - id: GetVolume
    intent: Get a volume's details
    question: What are the details of a specific volume?
  - id: UpdateVolume
    intent: Rename or resize a volume
    question: Can I change just a volume's name or size?
  - id: DeleteVolume
    intent: Delete a volume
    question: How do I delete a volume I no longer need?
  phrasing_ops: 8
  slug: scaleway-volumes-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A VPC peering connector constitutes one side of a VPC peering connection. It represents an intent to peer with another VPC. Two matching, compatible VPC connectors create a VPC peering connection.
  name: Scaleway VPC Connectors API
  phrasing_intents:
  - id: ListVPCConnectors
    intent: List VPC connectors
    question: Which VPC connectors exist in a region?
  - id: CreateVPCConnector
    intent: Create a VPC connector
    question: How do I create a VPC connector between two VPCs?
  - id: GetVPCConnector
    intent: Get a VPC connector
    question: What are the details of one VPC connector?
  - id: UpdateVPCConnector
    intent: Update a VPC connector
    question: Can I rename a VPC connector?
  - id: DeleteVPCConnector
    intent: Delete a VPC connector
    question: How do I delete a VPC connector?
  - id: ListSubnetOverlaps
    intent: Check subnet overlaps for a VPC connector
    question: Do the subnets of my VPC connector and target VPC overlap?
  phrasing_ops: 6
  slug: scaleway-vpc-connectors-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Webhooks enable real-time communication and automation between systems by sending messages through all protocols supported by SNS, such as HTTP, HTTPS, and Serverless Functions, allowing for immediate
  name: Scaleway Webhooks API
  phrasing_intents:
  - id: ListWebhooks
    intent: List transactional email webhooks
    question: Which transactional email webhooks are set up for my domain?
  - id: CreateWebhook
    intent: Create a transactional email webhook
    question: How do I get transactional email events pushed to an SNS topic?
  - id: GetWebhook
    intent: Get a transactional email webhook
    question: What event types and SNS topic does a specific webhook use?
  - id: UpdateWebhook
    intent: Update a transactional email webhook
    question: Can I change which event types a webhook listens for?
  - id: DeleteWebhook
    intent: Delete a transactional email webhook
    question: Can I permanently remove a transactional email webhook?
  - id: ListWebhookEvents
    intent: List events triggered by a webhook
    question: Which events has a transactional email webhook actually fired?
  phrasing_ops: 6
  slug: scaleway-webhooks-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: Network Access Control Lists allow you to control incoming network traffic by setting up ACL rules.
  name: Scaleway AC Ls API
  phrasing_intents:
  - id: ListInstanceACLRules
    intent: List a database instance's ACL rules
    question: Which IP ranges are allowed to connect to my database instance?
  - id: AddInstanceACLRules
    intent: Add ACL rules to a database instance
    question: Can I append new access rules to a database instance without replacing the rest?
  - id: SetInstanceACLRules
    intent: Replace a database instance's ACL rules
    question: How do I overwrite all access rules on a database instance?
  - id: DeleteInstanceACLRules
    intent: Delete ACL rules from a database instance
    question: How do I revoke access for specific IPs on a database instance?
  - id: GetAcl
    intent: Get a load balancer ACL
    question: What action and match rule does a load balancer ACL use?
  - id: UpdateAcl
    intent: Update a load balancer ACL
    question: How do I change the action of an existing load balancer ACL?
  - id: DeleteAcl
    intent: Delete a load balancer ACL
    question: Is deleting a load balancer ACL permanent?
  - id: ListAcls
    intent: List a load balancer frontend's ACLs
    question: Which ACLs are attached to a load balancer frontend?
  phrasing_ops: 10
  slug: scaleway-acls-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A flexible IP address is an IP address which you hold independently of any Instance. You can attach it to any of your Instances and do live migration of the IP address between your Instances. Note tha
  name: Scaleway I Ps API
  phrasing_intents:
  - id: ListIps
    intent: List flexible IPs in a zone
    question: Which flexible IPs are reserved in my zone?
  - id: CreateIp
    intent: Reserve a flexible IP for an instance
    question: How do I reserve a flexible IP and attach it to an instance?
  - id: ReleaseIpToIpam
    intent: Release a reserved IP back to IPAM
    question: Can I detach a flexible IP from an instance but keep it reserved?
  - id: GetIp
    intent: Get a flexible IP
    question: What are the details of a specific flexible IP?
  - id: UpdateIp
    intent: Update a flexible IP
    question: Can I change the reverse DNS of a flexible IP?
  - id: DeleteIp
    intent: Delete a flexible IP
    question: How do I permanently delete a flexible IP?
  phrasing_ops: 6
  slug: scaleway-ips-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: The JWTs API from Scaleway — 2 operation(s) for jwts.
  name: Scaleway JW Ts API
  phrasing_intents:
  - id: ListJWTs
    intent: List JWTs for a user
    question: Which JSON Web Tokens have been issued to a user?
  - id: GetJWT
    intent: Get a JWT by its ID
    question: How do I look up one JWT by its ID?
  - id: DeleteJWT
    intent: Revoke a JWT
    question: How do I revoke a leaked JSON Web Token?
  phrasing_ops: 3
  slug: scaleway-jwts-api
- baseURL: https://api.scaleway.com
  baseurl_source: spec
  description: A Virtual Private Cloud (VPC) allows you to group your regional Private Networks together. Note that a Private Network can be a part of only one VPC.
  name: Scaleway VP Cs API
  phrasing_intents:
  - id: ListVPCs
    intent: List VPCs in a region
    question: Which VPCs exist in my region?
  - id: CreateVPC
    intent: Create a VPC
    question: How do I create a private cloud network in a region?
  - id: GetVPC
    intent: Get a VPC's details
    question: What are the details of one VPC?
  - id: UpdateVPC
    intent: Rename or retag a VPC
    question: Can I rename an existing VPC?
  - id: DeleteVPC
    intent: Delete a VPC
    question: How do I delete a VPC I no longer use?
  - id: EnableRouting
    intent: Enable routing on a VPC
    question: How do I turn on routing between private networks in a VPC?
  phrasing_ops: 6
  slug: scaleway-vpcs-api
artifact_total: 589
collections:
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List API
  slug: postman-scaleway-access-control-list-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List ACLs API
  slug: postman-scaleway-acls-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Alert Subscribers API
  slug: postman-scaleway-alert-subscribers-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List API Keys API
  slug: postman-scaleway-api-keys-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Applications API
  slug: postman-scaleway-applications-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Backends API
  slug: postman-scaleway-backends-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Backups API
  slug: postman-scaleway-backups-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Blocklist API
  slug: postman-scaleway-blocklist-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Certificate API
  slug: postman-scaleway-certificate-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Cluster types API
  slug: postman-scaleway-cluster-types-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Clusters API
  slug: postman-scaleway-clusters-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Containers API
  slug: postman-scaleway-containers-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Crons API
  slug: postman-scaleway-crons-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Database Instances API
  slug: postman-scaleway-database-instances-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Databases API
  slug: postman-scaleway-databases-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Domains API
  slug: postman-scaleway-domains-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Emails API
  slug: postman-scaleway-emails-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Endpoints API
  slug: postman-scaleway-endpoints-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Engines API
  slug: postman-scaleway-engines-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Frontends API
  slug: postman-scaleway-frontends-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Functions API
  slug: postman-scaleway-functions-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Groups API
  slug: postman-scaleway-groups-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Iam API
  slug: postman-scaleway-iam-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Images API
  slug: postman-scaleway-images-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance API
  slug: postman-scaleway-instance-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance Settings API
  slug: postman-scaleway-instance-settings-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance Types API
  slug: postman-scaleway-instance-types-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Instances API
  slug: postman-scaleway-instances-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List IP addresses API
  slug: postman-scaleway-ip-addresses-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List IPs API
  slug: postman-scaleway-ips-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List JWTs API
  slug: postman-scaleway-jwts-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Load Balancer API
  slug: postman-scaleway-load-balancer-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Load Balancer Types API
  slug: postman-scaleway-load-balancer-types-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Logs API
  slug: postman-scaleway-logs-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Namespaces API
  slug: postman-scaleway-namespaces-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Network ACLs API
  slug: postman-scaleway-network-acls-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Nodes API
  slug: postman-scaleway-nodes-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List NodeTypes API
  slug: postman-scaleway-nodetypes-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List offers API
  slug: postman-scaleway-offers-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Permission sets API
  slug: postman-scaleway-permission-sets-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Placement Groups API
  slug: postman-scaleway-placement-groups-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Policies API
  slug: postman-scaleway-policies-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Pools API
  slug: postman-scaleway-pools-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Private Networks API
  slug: postman-scaleway-private-networks-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Private NICs API
  slug: postman-scaleway-private-nics-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Privileges API
  slug: postman-scaleway-privileges-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Project Consumption API
  slug: postman-scaleway-project-consumption-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Project Settings API
  slug: postman-scaleway-project-settings-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Quotas API
  slug: postman-scaleway-quotas-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Read Replicas API
  slug: postman-scaleway-read-replicas-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Route API
  slug: postman-scaleway-route-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Routes API
  slug: postman-scaleway-routes-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Rules API
  slug: postman-scaleway-rules-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List SAML API
  slug: postman-scaleway-saml-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Secret Versions API
  slug: postman-scaleway-secret-versions-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Secrets API
  slug: postman-scaleway-secrets-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Security Groups API
  slug: postman-scaleway-security-groups-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Security Settings API
  slug: postman-scaleway-security-settings-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Snapshots API
  slug: postman-scaleway-snapshots-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List SSH Keys API
  slug: postman-scaleway-ssh-keys-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Statistics API
  slug: postman-scaleway-statistics-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Stats API
  slug: postman-scaleway-stats-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Subnets API
  slug: postman-scaleway-subnets-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Tokens API
  slug: postman-scaleway-tokens-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Triggers API
  slug: postman-scaleway-triggers-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List User Data API
  slug: postman-scaleway-user-data-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Users API
  slug: postman-scaleway-users-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Versions API
  slug: postman-scaleway-versions-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Volume Types API
  slug: postman-scaleway-volume-types-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Volumes API
  slug: postman-scaleway-volumes-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List VPC Connectors API
  slug: postman-scaleway-vpc-connectors-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List VPCs API
  slug: postman-scaleway-vpcs-api
- collection_type: postman
  name: Managed Database for PostgreSQL and MySQL Access Control List Webhooks API
  slug: postman-scaleway-webhooks-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List API
  slug: open-scaleway-access-control-list-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List ACLs API
  slug: open-scaleway-acls-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Alert Subscribers API
  slug: open-scaleway-alert-subscribers-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List API Keys API
  slug: open-scaleway-api-keys-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Applications API
  slug: open-scaleway-applications-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Backends API
  slug: open-scaleway-backends-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Backups API
  slug: open-scaleway-backups-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Blocklist API
  slug: open-scaleway-blocklist-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Certificate API
  slug: open-scaleway-certificate-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Cluster types API
  slug: open-scaleway-cluster-types-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Clusters API
  slug: open-scaleway-clusters-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Containers API
  slug: open-scaleway-containers-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Crons API
  slug: open-scaleway-crons-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Database Instances API
  slug: open-scaleway-database-instances-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL API
  slug: open-scaleway-database
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Databases API
  slug: open-scaleway-databases-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Domains API
  slug: open-scaleway-domains-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Emails API
  slug: open-scaleway-emails-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Endpoints API
  slug: open-scaleway-endpoints-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Engines API
  slug: open-scaleway-engines-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Frontends API
  slug: open-scaleway-frontends-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Functions API
  slug: open-scaleway-functions-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Groups API
  slug: open-scaleway-groups-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Iam API
  slug: open-scaleway-iam-api
- collection_type: open
  name: IAM API
  slug: open-scaleway-iam
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Images API
  slug: open-scaleway-images-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance API
  slug: open-scaleway-instance-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance Settings API
  slug: open-scaleway-instance-settings-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Instance Types API
  slug: open-scaleway-instance-types-api
- collection_type: open
  name: Instance API
  slug: open-scaleway-instance
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Instances API
  slug: open-scaleway-instances-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List IP addresses API
  slug: open-scaleway-ip-addresses-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List IPs API
  slug: open-scaleway-ips-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List JWTs API
  slug: open-scaleway-jwts-api
- collection_type: open
  name: Kubernetes API
  slug: open-scaleway-kubernetes
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Load Balancer API
  slug: open-scaleway-load-balancer-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Load Balancer Types API
  slug: open-scaleway-load-balancer-types-api
- collection_type: open
  name: Load Balancer API
  slug: open-scaleway-load-balancer
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Logs API
  slug: open-scaleway-logs-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Namespaces API
  slug: open-scaleway-namespaces-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Network ACLs API
  slug: open-scaleway-network-acls-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Nodes API
  slug: open-scaleway-nodes-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List NodeTypes API
  slug: open-scaleway-nodetypes-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List offers API
  slug: open-scaleway-offers-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Permission sets API
  slug: open-scaleway-permission-sets-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Placement Groups API
  slug: open-scaleway-placement-groups-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Policies API
  slug: open-scaleway-policies-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Pools API
  slug: open-scaleway-pools-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Private Networks API
  slug: open-scaleway-private-networks-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Private NICs API
  slug: open-scaleway-private-nics-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Privileges API
  slug: open-scaleway-privileges-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Project Consumption API
  slug: open-scaleway-project-consumption-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Project Settings API
  slug: open-scaleway-project-settings-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Quotas API
  slug: open-scaleway-quotas-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Read Replicas API
  slug: open-scaleway-read-replicas-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Route API
  slug: open-scaleway-route-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Routes API
  slug: open-scaleway-routes-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Rules API
  slug: open-scaleway-rules-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List SAML API
  slug: open-scaleway-saml-api
- collection_type: open
  name: Secret Manager API
  slug: open-scaleway-secret-manager
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Secret Versions API
  slug: open-scaleway-secret-versions-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Secrets API
  slug: open-scaleway-secrets-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Security Groups API
  slug: open-scaleway-security-groups-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Security Settings API
  slug: open-scaleway-security-settings-api
- collection_type: open
  name: Serverless Containers API
  slug: open-scaleway-serverless-containers
- collection_type: open
  name: Serverless Functions API
  slug: open-scaleway-serverless-functions
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Snapshots API
  slug: open-scaleway-snapshots-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List SSH Keys API
  slug: open-scaleway-ssh-keys-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Statistics API
  slug: open-scaleway-statistics-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Stats API
  slug: open-scaleway-stats-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Subnets API
  slug: open-scaleway-subnets-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Tokens API
  slug: open-scaleway-tokens-api
- collection_type: open
  name: Transactional Email API
  slug: open-scaleway-transactional-email
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Triggers API
  slug: open-scaleway-triggers-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List User Data API
  slug: open-scaleway-user-data-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Users API
  slug: open-scaleway-users-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Versions API
  slug: open-scaleway-versions-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Volume Types API
  slug: open-scaleway-volume-types-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Volumes API
  slug: open-scaleway-volumes-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List VPC Connectors API
  slug: open-scaleway-vpc-connectors-api
- collection_type: open
  name: VPC API
  slug: open-scaleway-vpc
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List VPCs API
  slug: open-scaleway-vpcs-api
- collection_type: open
  name: Managed Database for PostgreSQL and MySQL Access Control List Webhooks API
  slug: open-scaleway-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/scaleway/finops/scaleway-finops.yml
  title: ''
  type: FinOps
  url: finops/scaleway-finops.yml
- group: operate
  href: https://artifacts.apis.io/scaleway/rate-limits/scaleway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scaleway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scaleway/plans/scaleway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scaleway-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://scaleway.com
- group: other
  href: https://artifacts.apis.io/scaleway/capabilities/scaleway-capability-edges.yml
  title: Scaleway Business Capability Map
  type: CapabilityMap
  url: capabilities/scaleway-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/scaleway/overview
- group: agent
  href: https://artifacts.apis.io/scaleway/agentic-access/scaleway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scaleway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scaleway/security/scaleway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scaleway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scaleway/security/scaleway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scaleway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scaleway/security/scaleway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scaleway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scaleway/authentication/scaleway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scaleway-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scaleway
- group: start
  title: ''
  type: Portal
  url: https://www.scaleway.com/en/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.scaleway.com/en/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.scaleway.com/en/developers/api/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/scaleway
- group: build
  title: ''
  type: SDKs
  url: https://github.com/scaleway/scaleway-sdk-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/scaleway/scaleway-sdk-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/scaleway/scaleway-sdk-python
- group: build
  title: ''
  type: CLI
  url: https://github.com/scaleway/scaleway-cli
- group: other
  title: ''
  type: Terraform Provider
  url: https://github.com/scaleway/terraform-provider-scaleway
- group: build
  title: ''
  type: Postman
  url: https://www.scaleway.com/en/docs/tutorials/postman-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scaleway.com/en/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scaleway.com/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/vocabulary/scaleway-vocabulary.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/json-schema/scaleway-instance-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/json-schema/scaleway-cluster-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/json-schema/scaleway-secret-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/json-ld/scaleway-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/scaleway/refs/heads/main/rules/scaleway-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.scaleway.com/en/marketplace/
- group: company
  title: ''
  type: Blog
  url: https://www.scaleway.com/en/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scaleway/scaleway-skills
created: '2026-05-02'
description: Scaleway is a European cloud provider offering a full suite of compute, storage, networking, AI, and serverless infrastructure services. Scaleway provides a comprehensive REST API for programmatic management of all cloud resources including Instances, Kubernetes clusters (Kapsule and Kosmos), managed databases, load balancers, VPC networking, object storage, secret management, serverless containers, serverless functions, IAM, generative AI inference, and more. The Scaleway API uses X-Auth-Token header authentication and provides OpenAPI specifications for every product via the developer portal.
examples:
- key_count: 2
  name: Scaleway Instance Create Server Example
  slug: scaleway-instance-create-server-example
- key_count: 2
  name: Scaleway Instance List Servers Example
  slug: scaleway-instance-list-servers-example
- key_count: 2
  name: Scaleway Kubernetes List Clusters Example
  slug: scaleway-kubernetes-list-clusters-example
- key_count: 2
  name: Scaleway Secret Manager Create Secret Example
  slug: scaleway-secret-manager-create-secret-example
finops:
- has_sources: true
  method: derived
  name: Scaleway Finops
  primary_unit: server
  service_category: ''
  slug: scaleway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scaleway.png
json_schemas:
- name: Scaleway Kubernetes Cluster
  property_count: 15
  slug: scaleway-cluster
- name: google.protobuf.BoolValue
  property_count: 0
  slug: scaleway-googleprotobufboolvalue
- name: google.protobuf.Int32Value
  property_count: 0
  slug: scaleway-googleprotobufint32value
- name: google.protobuf.StringValue
  property_count: 0
  slug: scaleway-googleprotobufstringvalue
- name: google.protobuf.UInt32Value
  property_count: 0
  slug: scaleway-googleprotobufuint32value
- name: Scaleway Instance
  property_count: 17
  slug: scaleway-instance
- name: scaleway.containers.v1.Container
  property_count: 31
  slug: scaleway-scalewaycontainersv1container
- name: scaleway.containers.v1.Domain
  property_count: 8
  slug: scaleway-scalewaycontainersv1domain
- name: scaleway.containers.v1.ListContainersRequest.OrderBy
  property_count: 0
  slug: scaleway-scalewaycontainersv1listcontainersrequestorderby
- name: scaleway.containers.v1.ListContainersResponse
  property_count: 2
  slug: scaleway-scalewaycontainersv1listcontainersresponse
- name: scaleway.containers.v1.ListDomainsRequest.OrderBy
  property_count: 0
  slug: scaleway-scalewaycontainersv1listdomainsrequestorderby
- name: scaleway.containers.v1.ListDomainsResponse
  property_count: 2
  slug: scaleway-scalewaycontainersv1listdomainsresponse
- name: scaleway.containers.v1.ListNamespacesRequest.OrderBy
  property_count: 0
  slug: scaleway-scalewaycontainersv1listnamespacesrequestorderby
- name: scaleway.containers.v1.ListNamespacesResponse
  property_count: 2
  slug: scaleway-scalewaycontainersv1listnamespacesresponse
- name: scaleway.containers.v1.ListTriggersRequest.OrderBy
  property_count: 0
  slug: scaleway-scalewaycontainersv1listtriggersrequestorderby
- name: scaleway.containers.v1.ListTriggersResponse
  property_count: 2
  slug: scaleway-scalewaycontainersv1listtriggersresponse
- name: scaleway.containers.v1.Namespace
  property_count: 13
  slug: scaleway-scalewaycontainersv1namespace
- name: scaleway.containers.v1.Trigger
  property_count: 14
  slug: scaleway-scalewaycontainersv1trigger
- name: scaleway.functions.v1beta1.Cron
  property_count: 6
  slug: scaleway-scalewayfunctionsv1beta1cron
- name: scaleway.functions.v1beta1.Domain
  property_count: 6
  slug: scaleway-scalewayfunctionsv1beta1domain
- name: scaleway.functions.v1beta1.DownloadURL
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1downloadurl
- name: scaleway.functions.v1beta1.Function
  property_count: 27
  slug: scaleway-scalewayfunctionsv1beta1function
- name: scaleway.functions.v1beta1.ListCronsResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listcronsresponse
- name: scaleway.functions.v1beta1.ListDomainsResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listdomainsresponse
- name: scaleway.functions.v1beta1.ListFunctionRuntimesResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listfunctionruntimesresponse
- name: scaleway.functions.v1beta1.ListFunctionsResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listfunctionsresponse
- name: scaleway.functions.v1beta1.ListNamespacesResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listnamespacesresponse
- name: scaleway.functions.v1beta1.ListTokensResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listtokensresponse
- name: scaleway.functions.v1beta1.ListTriggersResponse
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1listtriggersresponse
- name: scaleway.functions.v1beta1.Namespace
  property_count: 16
  slug: scaleway-scalewayfunctionsv1beta1namespace
- name: scaleway.functions.v1beta1.Runtime
  property_count: 10
  slug: scaleway-scalewayfunctionsv1beta1runtime
- name: scaleway.functions.v1beta1.Runtime.Status
  property_count: 0
  slug: scaleway-scalewayfunctionsv1beta1runtimestatus
- name: scaleway.functions.v1beta1.Secret
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1secret
- name: scaleway.functions.v1beta1.SecretHashedValue
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1secrethashedvalue
- name: scaleway.functions.v1beta1.Token
  property_count: 8
  slug: scaleway-scalewayfunctionsv1beta1token
- name: scaleway.functions.v1beta1.Trigger
  property_count: 9
  slug: scaleway-scalewayfunctionsv1beta1trigger
- name: scaleway.functions.v1beta1.UploadURL
  property_count: 2
  slug: scaleway-scalewayfunctionsv1beta1uploadurl
- name: scaleway.iam.v1alpha1.APIKey
  property_count: 13
  slug: scaleway-scalewayiamv1alpha1apikey
- name: scaleway.iam.v1alpha1.Application
  property_count: 11
  slug: scaleway-scalewayiamv1alpha1application
- name: scaleway.iam.v1alpha1.CheckPermissionsRequest.Permission
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1checkpermissionsrequestpermission
- name: scaleway.iam.v1alpha1.CheckPermissionsResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1checkpermissionsresponse
- name: scaleway.iam.v1alpha1.CheckPermissionsResponse.Response
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1checkpermissionsresponseresponse
- name: scaleway.iam.v1alpha1.CheckPermissionsResponse.Response.Decision
  property_count: 0
  slug: scaleway-scalewayiamv1alpha1checkpermissionsresponseresponsedecision
- name: scaleway.iam.v1alpha1.Connection
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1connection
- name: scaleway.iam.v1alpha1.GetUserConnectionsResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1getuserconnectionsresponse
- name: scaleway.iam.v1alpha1.GracePeriod
  property_count: 3
  slug: scaleway-scalewayiamv1alpha1graceperiod
- name: scaleway.iam.v1alpha1.Group
  property_count: 12
  slug: scaleway-scalewayiamv1alpha1group
- name: scaleway.iam.v1alpha1.InitiateUserConnectionResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1initiateuserconnectionresponse
- name: scaleway.iam.v1alpha1.JWT
  property_count: 8
  slug: scaleway-scalewayiamv1alpha1jwt
- name: scaleway.iam.v1alpha1.ListAPIKeysResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listapikeysresponse
- name: scaleway.iam.v1alpha1.ListApplicationsResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listapplicationsresponse
- name: scaleway.iam.v1alpha1.ListGracePeriodsResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1listgraceperiodsresponse
- name: scaleway.iam.v1alpha1.ListGroupsResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listgroupsresponse
- name: scaleway.iam.v1alpha1.ListJWTsResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listjwtsresponse
- name: scaleway.iam.v1alpha1.ListLogsResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listlogsresponse
- name: scaleway.iam.v1alpha1.ListPermissionSetsResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listpermissionsetsresponse
- name: scaleway.iam.v1alpha1.ListPoliciesResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listpoliciesresponse
- name: scaleway.iam.v1alpha1.ListQuotaResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listquotaresponse
- name: scaleway.iam.v1alpha1.ListRulesResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listrulesresponse
- name: scaleway.iam.v1alpha1.ListSamlCertificatesResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1listsamlcertificatesresponse
- name: scaleway.iam.v1alpha1.ListSSHKeysResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listsshkeysresponse
- name: scaleway.iam.v1alpha1.ListUsersResponse
  property_count: 2
  slug: scaleway-scalewayiamv1alpha1listusersresponse
- name: scaleway.iam.v1alpha1.Log
  property_count: 9
  slug: scaleway-scalewayiamv1alpha1log
- name: scaleway.iam.v1alpha1.MFAOTP
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1mfaotp
- name: scaleway.iam.v1alpha1.Organization
  property_count: 7
  slug: scaleway-scalewayiamv1alpha1organization
- name: scaleway.iam.v1alpha1.OrganizationSecuritySettings
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1organizationsecuritysettings
- name: scaleway.iam.v1alpha1.PermissionSet
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1permissionset
- name: scaleway.iam.v1alpha1.Policy
  property_count: 17
  slug: scaleway-scalewayiamv1alpha1policy
- name: scaleway.iam.v1alpha1.Quotum
  property_count: 8
  slug: scaleway-scalewayiamv1alpha1quotum
- name: scaleway.iam.v1alpha1.Quotum.Limit
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1quotumlimit
- name: scaleway.iam.v1alpha1.Rule
  property_count: 7
  slug: scaleway-scalewayiamv1alpha1rule
- name: scaleway.iam.v1alpha1.RuleSpecs
  property_count: 4
  slug: scaleway-scalewayiamv1alpha1rulespecs
- name: scaleway.iam.v1alpha1.Saml
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1saml
- name: scaleway.iam.v1alpha1.SamlCertificate
  property_count: 5
  slug: scaleway-scalewayiamv1alpha1samlcertificate
- name: scaleway.iam.v1alpha1.SetRulesResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1setrulesresponse
- name: scaleway.iam.v1alpha1.SSHKey
  property_count: 9
  slug: scaleway-scalewayiamv1alpha1sshkey
- name: scaleway.iam.v1alpha1.User
  property_count: 19
  slug: scaleway-scalewayiamv1alpha1user
- name: scaleway.iam.v1alpha1.User.Type
  property_count: 0
  slug: scaleway-scalewayiamv1alpha1usertype
- name: scaleway.iam.v1alpha1.ValidateUserMFAOTPResponse
  property_count: 1
  slug: scaleway-scalewayiamv1alpha1validateusermfaotpresponse
- name: scaleway.instance.v1.Arch
  property_count: 0
  slug: scaleway-scalewayinstancev1arch
- name: scaleway.instance.v1.AttachServerFileSystemResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1attachserverfilesystemresponse
- name: scaleway.instance.v1.AttachServerVolumeRequest.VolumeType
  property_count: 0
  slug: scaleway-scalewayinstancev1attachservervolumerequestvolumetype
- name: scaleway.instance.v1.AttachServerVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1attachservervolumeresponse
- name: scaleway.instance.v1.Bootscript
  property_count: 12
  slug: scaleway-scalewayinstancev1bootscript
- name: scaleway.instance.v1.BootType
  property_count: 0
  slug: scaleway-scalewayinstancev1boottype
- name: scaleway.instance.v1.CreateImageResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createimageresponse
- name: scaleway.instance.v1.CreateIpResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createipresponse
- name: scaleway.instance.v1.CreatePlacementGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createplacementgroupresponse
- name: scaleway.instance.v1.CreatePrivateNICResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createprivatenicresponse
- name: scaleway.instance.v1.CreateSecurityGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createsecuritygroupresponse
- name: scaleway.instance.v1.CreateSecurityGroupRuleResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createsecuritygroupruleresponse
- name: scaleway.instance.v1.CreateServerResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createserverresponse
- name: scaleway.instance.v1.CreateSnapshotResponse
  property_count: 2
  slug: scaleway-scalewayinstancev1createsnapshotresponse
- name: scaleway.instance.v1.CreateVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1createvolumeresponse
- name: scaleway.instance.v1.Dashboard
  property_count: 16
  slug: scaleway-scalewayinstancev1dashboard
- name: scaleway.instance.v1.DetachServerFileSystemResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1detachserverfilesystemresponse
- name: scaleway.instance.v1.DetachServerVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1detachservervolumeresponse
- name: scaleway.instance.v1.ExportSnapshotResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1exportsnapshotresponse
- name: scaleway.instance.v1.GetDashboardResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getdashboardresponse
- name: scaleway.instance.v1.GetImageResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getimageresponse
- name: scaleway.instance.v1.GetIpResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getipresponse
- name: scaleway.instance.v1.GetPlacementGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getplacementgroupresponse
- name: scaleway.instance.v1.GetPlacementGroupServersResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getplacementgroupserversresponse
- name: scaleway.instance.v1.GetPrivateNICResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getprivatenicresponse
- name: scaleway.instance.v1.GetSecurityGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getsecuritygroupresponse
- name: scaleway.instance.v1.GetSecurityGroupRuleResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getsecuritygroupruleresponse
- name: scaleway.instance.v1.GetServerResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getserverresponse
- name: scaleway.instance.v1.GetServerTypesAvailabilityResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getservertypesavailabilityresponse
- name: scaleway.instance.v1.GetSnapshotResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getsnapshotresponse
- name: scaleway.instance.v1.GetVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1getvolumeresponse
- name: scaleway.instance.v1.Image
  property_count: 15
  slug: scaleway-scalewayinstancev1image
- name: scaleway.instance.v1.Image.State
  property_count: 0
  slug: scaleway-scalewayinstancev1imagestate
- name: scaleway.instance.v1.Ip
  property_count: 12
  slug: scaleway-scalewayinstancev1ip
- name: scaleway.instance.v1.Ip.State
  property_count: 0
  slug: scaleway-scalewayinstancev1ipstate
- name: scaleway.instance.v1.IpType
  property_count: 0
  slug: scaleway-scalewayinstancev1iptype
- name: scaleway.instance.v1.ListImagesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listimagesresponse
- name: scaleway.instance.v1.ListIpsResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listipsresponse
- name: scaleway.instance.v1.ListPlacementGroupsResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listplacementgroupsresponse
- name: scaleway.instance.v1.ListPrivateNICsResponse
  property_count: 2
  slug: scaleway-scalewayinstancev1listprivatenicsresponse
- name: scaleway.instance.v1.ListSecurityGroupRulesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listsecuritygrouprulesresponse
- name: scaleway.instance.v1.ListSecurityGroupsResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listsecuritygroupsresponse
- name: scaleway.instance.v1.ListServerActionsResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listserveractionsresponse
- name: scaleway.instance.v1.ListServersResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listserversresponse
- name: scaleway.instance.v1.ListServersTypesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listserverstypesresponse
- name: scaleway.instance.v1.ListServerUserDataResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listserveruserdataresponse
- name: scaleway.instance.v1.ListSnapshotsResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listsnapshotsresponse
- name: scaleway.instance.v1.ListVolumesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listvolumesresponse
- name: scaleway.instance.v1.ListVolumesTypesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1listvolumestypesresponse
- name: scaleway.instance.v1.MigrationPlan
  property_count: 3
  slug: scaleway-scalewayinstancev1migrationplan
- name: scaleway.instance.v1.NullableStringValue
  property_count: 0
  slug: scaleway-scalewayinstancev1nullablestringvalue
- name: scaleway.instance.v1.PlacementGroup
  property_count: 9
  slug: scaleway-scalewayinstancev1placementgroup
- name: scaleway.instance.v1.PlacementGroup.PolicyMode
  property_count: 0
  slug: scaleway-scalewayinstancev1placementgrouppolicymode
- name: scaleway.instance.v1.PlacementGroup.PolicyType
  property_count: 0
  slug: scaleway-scalewayinstancev1placementgrouppolicytype
- name: scaleway.instance.v1.PlacementGroupServer
  property_count: 3
  slug: scaleway-scalewayinstancev1placementgroupserver
- name: scaleway.instance.v1.PrivateNIC
  property_count: 8
  slug: scaleway-scalewayinstancev1privatenic
- name: scaleway.instance.v1.SecurityGroup
  property_count: 17
  slug: scaleway-scalewayinstancev1securitygroup
- name: scaleway.instance.v1.SecurityGroupRule
  property_count: 10
  slug: scaleway-scalewayinstancev1securitygrouprule
- name: scaleway.instance.v1.SecurityGroupRule.Action
  property_count: 0
  slug: scaleway-scalewayinstancev1securitygroupruleaction
- name: scaleway.instance.v1.SecurityGroupRule.Direction
  property_count: 0
  slug: scaleway-scalewayinstancev1securitygroupruledirection
- name: scaleway.instance.v1.SecurityGroupRule.Protocol
  property_count: 0
  slug: scaleway-scalewayinstancev1securitygroupruleprotocol
- name: scaleway.instance.v1.SecurityGroupTemplate
  property_count: 2
  slug: scaleway-scalewayinstancev1securitygrouptemplate
- name: scaleway.instance.v1.Server
  property_count: 36
  slug: scaleway-scalewayinstancev1server
- name: scaleway.instance.v1.Server.Action
  property_count: 0
  slug: scaleway-scalewayinstancev1serveraction
- name: scaleway.instance.v1.ServerActionResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1serveractionresponse
- name: scaleway.instance.v1.ServerCompatibleTypes
  property_count: 1
  slug: scaleway-scalewayinstancev1servercompatibletypes
- name: scaleway.instance.v1.Server.Filesystem
  property_count: 2
  slug: scaleway-scalewayinstancev1serverfilesystem
- name: scaleway.instance.v1.Server.Filesystem.State
  property_count: 0
  slug: scaleway-scalewayinstancev1serverfilesystemstate
- name: scaleway.instance.v1.Server.Ip
  property_count: 10
  slug: scaleway-scalewayinstancev1serverip
- name: scaleway.instance.v1.Server.Maintenance
  property_count: 2
  slug: scaleway-scalewayinstancev1servermaintenance
- name: scaleway.instance.v1.ServerSummary
  property_count: 2
  slug: scaleway-scalewayinstancev1serversummary
- name: scaleway.instance.v1.ServerType.Network.Interface
  property_count: 2
  slug: scaleway-scalewayinstancev1servertypenetworkinterface
- name: scaleway.instance.v1.ServerTypesAvailability
  property_count: 0
  slug: scaleway-scalewayinstancev1servertypesavailability
- name: scaleway.instance.v1.SetImageResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setimageresponse
- name: scaleway.instance.v1.SetPlacementGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setplacementgroupresponse
- name: scaleway.instance.v1.SetPlacementGroupServersResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setplacementgroupserversresponse
- name: scaleway.instance.v1.SetSecurityGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setsecuritygroupresponse
- name: scaleway.instance.v1.SetSecurityGroupRuleResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setsecuritygroupruleresponse
- name: scaleway.instance.v1.SetSecurityGroupRulesRequest.Rule
  property_count: 10
  slug: scaleway-scalewayinstancev1setsecuritygrouprulesrequestrule
- name: scaleway.instance.v1.SetSecurityGroupRulesResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setsecuritygrouprulesresponse
- name: scaleway.instance.v1.SetSnapshotResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setsnapshotresponse
- name: scaleway.instance.v1.SetVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1setvolumeresponse
- name: scaleway.instance.v1.Snapshot
  property_count: 13
  slug: scaleway-scalewayinstancev1snapshot
- name: scaleway.instance.v1.Snapshot.BaseVolume
  property_count: 2
  slug: scaleway-scalewayinstancev1snapshotbasevolume
- name: scaleway.instance.v1.Snapshot.State
  property_count: 0
  slug: scaleway-scalewayinstancev1snapshotstate
- name: scaleway.instance.v1.Task
  property_count: 9
  slug: scaleway-scalewayinstancev1task
- name: scaleway.instance.v1.UpdateImageResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updateimageresponse
- name: scaleway.instance.v1.UpdateIpResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updateipresponse
- name: scaleway.instance.v1.UpdatePlacementGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updateplacementgroupresponse
- name: scaleway.instance.v1.UpdatePlacementGroupServersResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updateplacementgroupserversresponse
- name: scaleway.instance.v1.UpdateSecurityGroupResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updatesecuritygroupresponse
- name: scaleway.instance.v1.UpdateSecurityGroupRuleResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updatesecuritygroupruleresponse
- name: scaleway.instance.v1.UpdateServerResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updateserverresponse
- name: scaleway.instance.v1.UpdateSnapshotResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updatesnapshotresponse
- name: scaleway.instance.v1.UpdateVolumeResponse
  property_count: 1
  slug: scaleway-scalewayinstancev1updatevolumeresponse
- name: scaleway.instance.v1.Volume
  property_count: 13
  slug: scaleway-scalewayinstancev1volume
- name: scaleway.instance.v1.VolumeServer.State
  property_count: 0
  slug: scaleway-scalewayinstancev1volumeserverstate
- name: scaleway.instance.v1.VolumeServerTemplate
  property_count: 8
  slug: scaleway-scalewayinstancev1volumeservertemplate
- name: scaleway.instance.v1.VolumeServer.VolumeType
  property_count: 0
  slug: scaleway-scalewayinstancev1volumeservervolumetype
- name: scaleway.instance.v1.VolumeSummary
  property_count: 4
  slug: scaleway-scalewayinstancev1volumesummary
- name: scaleway.instance.v1.VolumeType.Capabilities
  property_count: 1
  slug: scaleway-scalewayinstancev1volumetypecapabilities
- name: scaleway.instance.v1.VolumeType.Constraints
  property_count: 2
  slug: scaleway-scalewayinstancev1volumetypeconstraints
- name: scaleway.instance.v1.Volume.VolumeType
  property_count: 0
  slug: scaleway-scalewayinstancev1volumevolumetype
- name: scaleway.k8s.v1.ACLRule
  property_count: 4
  slug: scaleway-scalewayk8sv1aclrule
- name: scaleway.k8s.v1.ACLRuleRequest
  property_count: 3
  slug: scaleway-scalewayk8sv1aclrulerequest
- name: scaleway.k8s.v1.AddClusterACLRulesResponse
  property_count: 1
  slug: scaleway-scalewayk8sv1addclusteraclrulesresponse
- name: scaleway.k8s.v1.Cluster
  property_count: 29
  slug: scaleway-scalewayk8sv1cluster
- name: scaleway.k8s.v1.ClusterType
  property_count: 9
  slug: scaleway-scalewayk8sv1clustertype
- name: scaleway.k8s.v1.CNI
  property_count: 0
  slug: scaleway-scalewayk8sv1cni
- name: scaleway.k8s.v1.CoreV1Taint
  property_count: 3
  slug: scaleway-scalewayk8sv1corev1taint
- name: scaleway.k8s.v1.CreateClusterRequest.PoolConfig
  property_count: 20
  slug: scaleway-scalewayk8sv1createclusterrequestpoolconfig
- name: scaleway.k8s.v1.ExternalNode
  property_count: 14
  slug: scaleway-scalewayk8sv1externalnode
- name: scaleway.k8s.v1.ExternalNode.CoreV1Taint
  property_count: 3
  slug: scaleway-scalewayk8sv1externalnodecorev1taint
- name: scaleway.k8s.v1.ListClusterACLRulesResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listclusteraclrulesresponse
- name: scaleway.k8s.v1.ListClusterAvailableTypesResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listclusteravailabletypesresponse
- name: scaleway.k8s.v1.ListClusterAvailableVersionsResponse
  property_count: 1
  slug: scaleway-scalewayk8sv1listclusteravailableversionsresponse
- name: scaleway.k8s.v1.ListClustersResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listclustersresponse
- name: scaleway.k8s.v1.ListClusterTypesResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listclustertypesresponse
- name: scaleway.k8s.v1.ListNodesResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listnodesresponse
- name: scaleway.k8s.v1.ListPoolsResponse
  property_count: 2
  slug: scaleway-scalewayk8sv1listpoolsresponse
- name: scaleway.k8s.v1.ListVersionsResponse
  property_count: 1
  slug: scaleway-scalewayk8sv1listversionsresponse
- name: scaleway.k8s.v1.Node
  property_count: 10
  slug: scaleway-scalewayk8sv1node
- name: scaleway.k8s.v1.Pool
  property_count: 27
  slug: scaleway-scalewayk8sv1pool
- name: scaleway.k8s.v1.Runtime
  property_count: 0
  slug: scaleway-scalewayk8sv1runtime
- name: scaleway.k8s.v1.SetClusterACLRulesResponse
  property_count: 1
  slug: scaleway-scalewayk8sv1setclusteraclrulesresponse
- name: scaleway.k8s.v1.Version
  property_count: 11
  slug: scaleway-scalewayk8sv1version
- name: scaleway.lb.v1.Acl
  property_count: 9
  slug: scaleway-scalewaylbv1acl
- name: scaleway.lb.v1.AclSpec
  property_count: 5
  slug: scaleway-scalewaylbv1aclspec
- name: scaleway.lb.v1.Backend
  property_count: 25
  slug: scaleway-scalewaylbv1backend
- name: scaleway.lb.v1.BackendServerStats
  property_count: 6
  slug: scaleway-scalewaylbv1backendserverstats
- name: scaleway.lb.v1.Certificate
  property_count: 13
  slug: scaleway-scalewaylbv1certificate
- name: scaleway.lb.v1.Frontend
  property_count: 13
  slug: scaleway-scalewaylbv1frontend
- name: scaleway.lb.v1.HealthCheck
  property_count: 13
  slug: scaleway-scalewaylbv1healthcheck
- name: scaleway.lb.v1.Instance
  property_count: 7
  slug: scaleway-scalewaylbv1instance
- name: scaleway.lb.v1.Ip
  property_count: 9
  slug: scaleway-scalewaylbv1ip
- name: scaleway.lb.v1.Lb
  property_count: 20
  slug: scaleway-scalewaylbv1lb
- name: scaleway.lb.v1.LbStats
  property_count: 1
  slug: scaleway-scalewaylbv1lbstats
- name: scaleway.lb.v1.LbType
  property_count: 7
  slug: scaleway-scalewaylbv1lbtype
- name: scaleway.lb.v1.ListAclResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listaclresponse
- name: scaleway.lb.v1.ListBackendsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listbackendsresponse
- name: scaleway.lb.v1.ListBackendStatsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listbackendstatsresponse
- name: scaleway.lb.v1.ListCertificatesResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listcertificatesresponse
- name: scaleway.lb.v1.ListFrontendsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listfrontendsresponse
- name: scaleway.lb.v1.ListIpsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listipsresponse
- name: scaleway.lb.v1.ListLbPrivateNetworksResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listlbprivatenetworksresponse
- name: scaleway.lb.v1.ListLbsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listlbsresponse
- name: scaleway.lb.v1.ListLbTypesResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listlbtypesresponse
- name: scaleway.lb.v1.ListRoutesResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listroutesresponse
- name: scaleway.lb.v1.ListSubscriberResponse
  property_count: 2
  slug: scaleway-scalewaylbv1listsubscriberresponse
- name: scaleway.lb.v1.PrivateNetwork
  property_count: 8
  slug: scaleway-scalewaylbv1privatenetwork
- name: scaleway.lb.v1.Route
  property_count: 6
  slug: scaleway-scalewaylbv1route
- name: scaleway.lb.v1.SetAclsResponse
  property_count: 2
  slug: scaleway-scalewaylbv1setaclsresponse
- name: scaleway.lb.v1.Subscriber
  property_count: 4
  slug: scaleway-scalewaylbv1subscriber
- name: scaleway.rdb.v1.ACLRule
  property_count: 6
  slug: scaleway-scalewayrdbv1aclrule
- name: scaleway.rdb.v1.ACLRule.Action
  property_count: 0
  slug: scaleway-scalewayrdbv1aclruleaction
- name: scaleway.rdb.v1.ACLRule.Direction
  property_count: 0
  slug: scaleway-scalewayrdbv1aclruledirection
- name: scaleway.rdb.v1.ACLRule.Protocol
  property_count: 0
  slug: scaleway-scalewayrdbv1aclruleprotocol
- name: scaleway.rdb.v1.ACLRuleRequest
  property_count: 2
  slug: scaleway-scalewayrdbv1aclrulerequest
- name: scaleway.rdb.v1.AddInstanceACLRulesResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1addinstanceaclrulesresponse
- name: scaleway.rdb.v1.AddInstanceSettingsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1addinstancesettingsresponse
- name: scaleway.rdb.v1.Database
  property_count: 4
  slug: scaleway-scalewayrdbv1database
- name: scaleway.rdb.v1.DatabaseBackup
  property_count: 14
  slug: scaleway-scalewayrdbv1databasebackup
- name: scaleway.rdb.v1.DatabaseEngine
  property_count: 4
  slug: scaleway-scalewayrdbv1databaseengine
- name: scaleway.rdb.v1.DeleteInstanceACLRulesResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1deleteinstanceaclrulesresponse
- name: scaleway.rdb.v1.DeleteInstanceSettingsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1deleteinstancesettingsresponse
- name: scaleway.rdb.v1.Endpoint
  property_count: 8
  slug: scaleway-scalewayrdbv1endpoint
- name: scaleway.rdb.v1.EndpointSpec
  property_count: 2
  slug: scaleway-scalewayrdbv1endpointspec
- name: scaleway.rdb.v1.EngineSetting
  property_count: 11
  slug: scaleway-scalewayrdbv1enginesetting
- name: scaleway.rdb.v1.EngineVersion
  property_count: 7
  slug: scaleway-scalewayrdbv1engineversion
- name: scaleway.rdb.v1.Instance
  property_count: 23
  slug: scaleway-scalewayrdbv1instance
- name: scaleway.rdb.v1.InstanceLog
  property_count: 7
  slug: scaleway-scalewayrdbv1instancelog
- name: scaleway.rdb.v1.InstanceMetrics
  property_count: 1
  slug: scaleway-scalewayrdbv1instancemetrics
- name: scaleway.rdb.v1.InstanceSetting
  property_count: 2
  slug: scaleway-scalewayrdbv1instancesetting
- name: scaleway.rdb.v1.ListDatabaseBackupsResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listdatabasebackupsresponse
- name: scaleway.rdb.v1.ListDatabaseEnginesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listdatabaseenginesresponse
- name: scaleway.rdb.v1.ListDatabasesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listdatabasesresponse
- name: scaleway.rdb.v1.ListInstanceACLRulesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listinstanceaclrulesresponse
- name: scaleway.rdb.v1.ListInstanceLogsDetailsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1listinstancelogsdetailsresponse
- name: scaleway.rdb.v1.ListInstanceLogsDetailsResponse.InstanceLogDetail
  property_count: 2
  slug: scaleway-scalewayrdbv1listinstancelogsdetailsresponseinstancelogdetai
- name: scaleway.rdb.v1.ListInstanceLogsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1listinstancelogsresponse
- name: scaleway.rdb.v1.ListInstancesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listinstancesresponse
- name: scaleway.rdb.v1.ListNodeTypesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listnodetypesresponse
- name: scaleway.rdb.v1.ListPrivilegesResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listprivilegesresponse
- name: scaleway.rdb.v1.ListSnapshotsResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listsnapshotsresponse
- name: scaleway.rdb.v1.ListUsersResponse
  property_count: 2
  slug: scaleway-scalewayrdbv1listusersresponse
- name: scaleway.rdb.v1.Maintenance
  property_count: 7
  slug: scaleway-scalewayrdbv1maintenance
- name: scaleway.rdb.v1.NodeType
  property_count: 14
  slug: scaleway-scalewayrdbv1nodetype
- name: scaleway.rdb.v1.NodeType.VolumeType
  property_count: 6
  slug: scaleway-scalewayrdbv1nodetypevolumetype
- name: scaleway.rdb.v1.PrepareInstanceLogsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1prepareinstancelogsresponse
- name: scaleway.rdb.v1.Privilege
  property_count: 3
  slug: scaleway-scalewayrdbv1privilege
- name: scaleway.rdb.v1.ReadReplica
  property_count: 6
  slug: scaleway-scalewayrdbv1readreplica
- name: scaleway.rdb.v1.ReadReplicaEndpointSpec
  property_count: 2
  slug: scaleway-scalewayrdbv1readreplicaendpointspec
- name: scaleway.rdb.v1.SetInstanceACLRulesResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1setinstanceaclrulesresponse
- name: scaleway.rdb.v1.SetInstanceSettingsResponse
  property_count: 1
  slug: scaleway-scalewayrdbv1setinstancesettingsresponse
- name: scaleway.rdb.v1.Snapshot
  property_count: 12
  slug: scaleway-scalewayrdbv1snapshot
- name: scaleway.rdb.v1.StorageClass
  property_count: 0
  slug: scaleway-scalewayrdbv1storageclass
- name: scaleway.rdb.v1.UpgradableVersion
  property_count: 4
  slug: scaleway-scalewayrdbv1upgradableversion
- name: scaleway.rdb.v1.User
  property_count: 2
  slug: scaleway-scalewayrdbv1user
- name: scaleway.rdb.v1.Volume.Type
  property_count: 0
  slug: scaleway-scalewayrdbv1volumetype
- name: scaleway.secret_manager.v1beta1.AccessSecretVersionResponse
  property_count: 5
  slug: scaleway-scalewaysecret-managerv1beta1accesssecretversionresponse
- name: scaleway.secret_manager.v1beta1.ListSecretsRequest.OrderBy
  property_count: 0
  slug: scaleway-scalewaysecret-managerv1beta1listsecretsrequestorderby
- name: scaleway.secret_manager.v1beta1.ListSecretsResponse
  property_count: 2
  slug: scaleway-scalewaysecret-managerv1beta1listsecretsresponse
- name: scaleway.secret_manager.v1beta1.ListSecretVersionsResponse
  property_count: 2
  slug: scaleway-scalewaysecret-managerv1beta1listsecretversionsresponse
- name: scaleway.secret_manager.v1beta1.Product
  property_count: 0
  slug: scaleway-scalewaysecret-managerv1beta1product
- name: scaleway.secret_manager.v1beta1.Secret
  property_count: 18
  slug: scaleway-scalewaysecret-managerv1beta1secret
- name: scaleway.secret_manager.v1beta1.SecretVersion
  property_count: 11
  slug: scaleway-scalewaysecret-managerv1beta1secretversion
- name: scaleway.secret_manager.v1beta1.SecretVersion.Status
  property_count: 0
  slug: scaleway-scalewaysecret-managerv1beta1secretversionstatus
- name: scaleway.std.File
  property_count: 3
  slug: scaleway-scalewaystdfile
- name: scaleway.std.ServiceInfo
  property_count: 6
  slug: scaleway-scalewaystdserviceinfo
- name: scaleway.std.StringsValue
  property_count: 0
  slug: scaleway-scalewaystdstringsvalue
- name: scaleway.std.TimeSeries
  property_count: 3
  slug: scaleway-scalewaystdtimeseries
- name: scaleway.std.TimeSeries.Point
  property_count: 0
  slug: scaleway-scalewaystdtimeseriespoint
- name: scaleway.transactional_email.v1alpha1.Blocklist
  property_count: 9
  slug: scaleway-scalewaytransactional-emailv1alpha1blocklist
- name: scaleway.transactional_email.v1alpha1.BulkCreateBlocklistsResponse
  property_count: 1
  slug: scaleway-scalewaytransactional-emailv1alpha1bulkcreateblocklistsrespo
- name: scaleway.transactional_email.v1alpha1.CreateEmailRequest.Address
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1createemailrequestaddress
- name: scaleway.transactional_email.v1alpha1.CreateEmailRequest.Attachment
  property_count: 3
  slug: scaleway-scalewaytransactional-emailv1alpha1createemailrequestattachm
- name: scaleway.transactional_email.v1alpha1.CreateEmailRequest.Header
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1createemailrequestheader
- name: scaleway.transactional_email.v1alpha1.CreateEmailResponse
  property_count: 1
  slug: scaleway-scalewaytransactional-emailv1alpha1createemailresponse
- name: scaleway.transactional_email.v1alpha1.Domain
  property_count: 17
  slug: scaleway-scalewaytransactional-emailv1alpha1domain
- name: scaleway.transactional_email.v1alpha1.DomainLastStatus
  property_count: 7
  slug: scaleway-scalewaytransactional-emailv1alpha1domainlaststatus
- name: scaleway.transactional_email.v1alpha1.Domain.Status
  property_count: 0
  slug: scaleway-scalewaytransactional-emailv1alpha1domainstatus
- name: scaleway.transactional_email.v1alpha1.Email
  property_count: 15
  slug: scaleway-scalewaytransactional-emailv1alpha1email
- name: scaleway.transactional_email.v1alpha1.Email.Flag
  property_count: 0
  slug: scaleway-scalewaytransactional-emailv1alpha1emailflag
- name: scaleway.transactional_email.v1alpha1.Email.Status
  property_count: 0
  slug: scaleway-scalewaytransactional-emailv1alpha1emailstatus
- name: scaleway.transactional_email.v1alpha1.Email.Try
  property_count: 4
  slug: scaleway-scalewaytransactional-emailv1alpha1emailtry
- name: scaleway.transactional_email.v1alpha1.ListBlocklistsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listblocklistsresponse
- name: scaleway.transactional_email.v1alpha1.ListDomainsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listdomainsresponse
- name: scaleway.transactional_email.v1alpha1.ListEmailsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listemailsresponse
- name: scaleway.transactional_email.v1alpha1.ListOffersResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listoffersresponse
- name: scaleway.transactional_email.v1alpha1.ListOfferSubscriptionsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listoffersubscriptionsres
- name: scaleway.transactional_email.v1alpha1.ListPoolsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listpoolsresponse
- name: scaleway.transactional_email.v1alpha1.ListWebhookEventsResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listwebhookeventsresponse
- name: scaleway.transactional_email.v1alpha1.ListWebhooksResponse
  property_count: 2
  slug: scaleway-scalewaytransactional-emailv1alpha1listwebhooksresponse
- name: scaleway.transactional_email.v1alpha1.Offer
  property_count: 9
  slug: scaleway-scalewaytransactional-emailv1alpha1offer
- name: scaleway.transactional_email.v1alpha1.OfferSubscription
  property_count: 11
  slug: scaleway-scalewaytransactional-emailv1alpha1offersubscription
- name: scaleway.transactional_email.v1alpha1.Pool
  property_count: 6
  slug: scaleway-scalewaytransactional-emailv1alpha1pool
- name: scaleway.transactional_email.v1alpha1.ProjectConsumption
  property_count: 6
  slug: scaleway-scalewaytransactional-emailv1alpha1projectconsumption
- name: scaleway.transactional_email.v1alpha1.ProjectSettings
  property_count: 1
  slug: scaleway-scalewaytransactional-emailv1alpha1projectsettings
- name: scaleway.transactional_email.v1alpha1.Statistics
  property_count: 6
  slug: scaleway-scalewaytransactional-emailv1alpha1statistics
- name: scaleway.transactional_email.v1alpha1.Webhook
  property_count: 9
  slug: scaleway-scalewaytransactional-emailv1alpha1webhook
- name: scaleway.transactional_email.v1alpha1.WebhookEvent
  property_count: 11
  slug: scaleway-scalewaytransactional-emailv1alpha1webhookevent
- name: scaleway.transactional_email.v1alpha1.WebhookEvent.Status
  property_count: 0
  slug: scaleway-scalewaytransactional-emailv1alpha1webhookeventstatus
- name: scaleway.transactional_email.v1alpha1.WebhookEvent.Type
  property_count: 0
  slug: scaleway-scalewaytransactional-emailv1alpha1webhookeventtype
- name: scaleway.vpc.v2.AclRule
  property_count: 9
  slug: scaleway-scalewayvpcv2aclrule
- name: scaleway.vpc.v2.Action
  property_count: 0
  slug: scaleway-scalewayvpcv2action
- name: scaleway.vpc.v2.AddSubnetsResponse
  property_count: 1
  slug: scaleway-scalewayvpcv2addsubnetsresponse
- name: scaleway.vpc.v2.DeleteSubnetsResponse
  property_count: 1
  slug: scaleway-scalewayvpcv2deletesubnetsresponse
- name: scaleway.vpc.v2.GetAclResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2getaclresponse
- name: scaleway.vpc.v2.ListPrivateNetworksResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2listprivatenetworksresponse
- name: scaleway.vpc.v2.ListSubnetOverlapsResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2listsubnetoverlapsresponse
- name: scaleway.vpc.v2.ListSubnetOverlapsResponse.SubnetOverlap
  property_count: 4
  slug: scaleway-scalewayvpcv2listsubnetoverlapsresponsesubnetoverlap
- name: scaleway.vpc.v2.ListSubnetsResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2listsubnetsresponse
- name: scaleway.vpc.v2.ListVPCConnectorsResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2listvpcconnectorsresponse
- name: scaleway.vpc.v2.ListVPCsResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2listvpcsresponse
- name: scaleway.vpc.v2.PrivateNetwork
  property_count: 12
  slug: scaleway-scalewayvpcv2privatenetwork
- name: scaleway.vpc.v2.Route
  property_count: 13
  slug: scaleway-scalewayvpcv2route
- name: scaleway.vpc.v2.SetAclResponse
  property_count: 2
  slug: scaleway-scalewayvpcv2setaclresponse
- name: scaleway.vpc.v2.Subnet
  property_count: 7
  slug: scaleway-scalewayvpcv2subnet
- name: scaleway.vpc.v2.VPC
  property_count: 12
  slug: scaleway-scalewayvpcv2vpc
- name: scaleway.vpc.v2.VPCConnector
  property_count: 12
  slug: scaleway-scalewayvpcv2vpcconnector
- name: Scaleway Secret
  property_count: 14
  slug: scaleway-secret
json_structures:
- name: Scaleway Cluster Structure
  property_count: 0
  slug: scaleway-cluster-structure
- name: Scaleway Instance Structure
  property_count: 0
  slug: scaleway-instance-structure
- name: Scaleway Structure
  property_count: 0
  slug: scaleway-structure
jsonld:
- class_count: 1
  name: Scaleway Context
  property_count: 31
  slug: scaleway-context
layout: provider
modified: '2026-09-16'
name: Scaleway
nav: Providers
network: true
overview: 'Scaleway publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 74 APIs, including Access Control List API, Alert Subscribers API, API Keys API, and 71 more. Tagged areas include Artificial Intelligence, Cloud Computing, Containers, Database, and European Cloud.


  The Scaleway catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Scaleway''s developer surface includes authentication, developer portal, documentation, API reference, GitHub presence, CLI, pricing, and 26 more developer resources.'
plans:
- name: Scaleway Plans Pricing
  plan_count: 2
  slug: scaleway-plans-pricing
- name: Scaleway Price Estimates
  plan_count: 0
  slug: scaleway-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Scaleway Rate Limits
  slug: scaleway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scaleway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: scaleway-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Scaleway API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 6
  slug: scaleway-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.85
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.3
    catalog_earned_first_party: 8.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 65.1
    developer_ergonomics: 87.7
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.4
      total: 73
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scaleway/scaleway-2026-08-17T125218.png
security:
- kind: authentication
  name: Scaleway Authentication
  slug: scaleway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scaleway Domain Security
  slug: scaleway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scaleway Vulnerability Disclosure
  slug: scaleway-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Scaleway Trust Center
  slug: scaleway-trust-center
  summary_line: ISO 27001, GDPR, CSA STAR
slug: scaleway
tags:
- Artificial Intelligence
- Cloud Computing
- Containers
- Database
- European Cloud
- Infrastructure
- Kubernetes
- Serverless
- Storage
website: https://scaleway.com
---
