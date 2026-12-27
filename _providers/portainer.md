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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 127
  human_in_the_loop: 5
  name: Portainer Agentic Access
  operation_count: 240
  slug: portainer-agentic-access
  summary_line: 240 operations · 127 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Authenticate against Portainer HTTP API
  name: Portainer Auth API
  phrasing_intents:
  - id: AuthenticateUser
    intent: Log in to Portainer with a username and password
    question: How do I log in to Portainer using my username and password?
  - id: Logout
    intent: Log out of Portainer
    question: How do I log out of Portainer?
  - id: ValidateOAuth
    intent: Authenticate with an OAuth code
    question: How do I authenticate against Portainer using an OAuth code?
  phrasing_ops: 3
  slug: portainer-auth-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage backups
  name: Portainer Backup API
  phrasing_intents:
  - id: Backup
    intent: Create a Portainer system backup
    question: How do I back up my Portainer system data?
  - id: Restore
    intent: Restore Portainer from a backup
    question: How do I restore Portainer from a backup file?
  phrasing_ops: 2
  slug: portainer-backup-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Custom Templates
  name: Portainer Custom Templates API
  phrasing_intents:
  - id: CustomTemplateList
    intent: List custom templates
    question: Which custom templates are available to deploy?
  - id: CustomTemplateDelete
    intent: Remove a custom template
    question: How do I delete a custom template?
  - id: CustomTemplateInspect
    intent: Inspect a custom template
    question: What file and variables does a custom template use?
  - id: CustomTemplateUpdate
    intent: Update a custom template
    question: How do I change the file content of an existing template?
  - id: CustomTemplateFile
    intent: Get a template's stack file content
    question: What does the stack file of a custom template contain?
  - id: CustomTemplateGitFetch
    intent: Fetch a template's latest Git config
    question: How do I reload a Git-backed template with the latest config?
  - id: CustomTemplateCreateFile
    intent: Create a template from a file
    question: How do I create a custom template from a stack file on disk?
  - id: CustomTemplateCreateRepository
    intent: Create a template from a Git repository
    question: How do I create a template from a Git repository?
  phrasing_ops: 9
  slug: portainer-custom-templates-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Docker resources
  name: Portainer Docker API
  phrasing_intents:
  - id: dockerContainerGpusInspect
    intent: Get GPU usage for a container
    question: How much GPU memory is a container using?
  - id: dockerDashboard
    intent: Get Docker environment dashboard counters
    question: What are the current Docker container, image and volume counts?
  - id: dockerImagesList
    intent: List Docker images
    question: Which Docker images are available on my environment?
  phrasing_ops: 3
  slug: portainer-docker-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Edge related environment(endpoint) settings
  name: Portainer Edge API
  phrasing_intents:
  - id: postEndpointsByIdEdgeJobsByJobIDLogs
    intent: Send logs from an Edge job
    question: How do I send logs collected by an Edge job back to the Edge agent?
  - id: getEndpointsByIdEdgeStacksByStackId
    intent: Inspect an Edge stack
    question: What is the status of an Edge stack on an environment?
  phrasing_ops: 2
  slug: portainer-edge-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Edge Groups
  name: Portainer Edge Groups API
  phrasing_intents:
  - id: EdgeGroupList
    intent: List edge groups
    question: Which edge groups are defined in my Portainer instance?
  - id: EdgeGroupCreate
    intent: Create an edge group
    question: How do I group several edge endpoints together?
  - id: EdgeGroupDelete
    intent: Delete an edge group
    question: How do I remove an edge group?
  - id: EdgeGroupInspect
    intent: Inspect an edge group
    question: What endpoints belong to a given edge group?
  - id: EdgeGroupUpdate
    intent: Update an edge group
    question: How do I change which endpoints an edge group includes?
  phrasing_ops: 5
  slug: portainer-edge-groups-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Edge Jobs
  name: Portainer Edge Jobs API
  phrasing_intents:
  - id: EdgeJobList
    intent: List scheduled Edge jobs
    question: Which scheduled jobs are running on my Portainer Edge agents?
  - id: EdgeJobDelete
    intent: Delete an Edge job
    question: How do I remove a scheduled job from my edge agents?
  - id: EdgeJobInspect
    intent: Inspect an Edge job
    question: What cron expression and endpoints does a particular Edge job use?
  - id: EdgeJobUpdate
    intent: Update an Edge job
    question: Can I change the cron schedule of an existing Edge job?
  - id: EdgeJobFile
    intent: Download an Edge job's file
    question: Can I download the file that defines a scheduled job?
  - id: EdgeJobTasksList
    intent: List tasks of an Edge job
    question: Which tasks has a scheduled Edge job run so far?
  - id: EdgeJobTasksClear
    intent: Clear one task's logs
    question: How do I clear the logs of a single task?
  - id: EdgeJobTaskLogsInspect
    intent: Get one task's logs
    question: What did a specific task of an Edge job output?
  phrasing_ops: 11
  slug: portainer-edge-jobs-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Edge Stacks
  name: Portainer Edge Stacks API
  phrasing_intents:
  - id: EdgeStackList
    intent: List Edge stacks
    question: Which Edge stacks are deployed across my edge groups?
  - id: EdgeStackDelete
    intent: Delete an Edge stack
    question: How do I remove an Edge stack from my edge groups?
  - id: EdgeStackInspect
    intent: Inspect an Edge stack
    question: What is the current status of one of my Edge stacks?
  - id: EdgeStackUpdate
    intent: Update an Edge stack
    question: How do I change the stack file content of an existing Edge stack?
  - id: EdgeStackFile
    intent: Get an Edge stack's file
    question: Where can I download the stack file of an Edge stack?
  - id: EdgeStackStatusUpdate
    intent: Report an Edge stack's status
    question: How does an edge environment report the status of a stack it deployed?
  - id: EdgeStackCreateFile
    intent: Create an Edge stack from a file
    question: How do I deploy a new Edge stack from a compose or Kubernetes file?
  - id: EdgeStackCreateRepository
    intent: Create an Edge stack from a Git repo
    question: How do I deploy an Edge stack from a Git repository?
  phrasing_ops: 10
  slug: portainer-edge-stacks-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage environment(endpoint) groups
  name: Portainer Endpoint Groups API
  phrasing_intents:
  - id: EndpointGroupList
    intent: List endpoint groups
    question: Which endpoint groups can I see?
  - id: postEndpointGroups
    intent: Create an endpoint group
    question: How do I group several endpoints together?
  - id: EndpointGroupDelete
    intent: Remove an endpoint group
    question: How do I delete an endpoint group?
  - id: getEndpointGroupsById
    intent: Inspect an endpoint group
    question: What endpoints are in a given endpoint group?
  - id: EndpointGroupUpdate
    intent: Update an endpoint group
    question: Can I rename an existing endpoint group?
  - id: EndpointGroupDeleteEndpoint
    intent: Remove an endpoint from a group
    question: How do I take an endpoint out of a group?
  - id: EndpointGroupAddEndpoint
    intent: Add an endpoint to a group
    question: How do I add an endpoint to an existing group?
  phrasing_ops: 7
  slug: portainer-endpoint-groups-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Docker environments(endpoints)
  name: Portainer Endpoints API
  phrasing_intents:
  - id: EndpointDeleteBatchDeprecated
    intent: Remove several endpoints (deprecated)
    question: Is there an older deprecated call to remove multiple endpoints at once?
  - id: EndpointList
    intent: List environments (endpoints)
    question: Which Docker and Kubernetes environments can I manage?
  - id: EndpointCreate
    intent: Add a new environment (endpoint)
    question: How do I add a new Docker host as an environment?
  - id: EndpointDelete
    intent: Remove an environment
    question: How do I remove an environment I no longer manage?
  - id: EndpointInspect
    intent: Inspect an environment (endpoint)
    question: What URL and status does a specific endpoint have?
  - id: EndpointUpdate
    intent: Update an environment (endpoint)
    question: How do I change the URL or TLS settings of an existing endpoint?
  - id: EndpointAssociationDelete
    intent: De-associate an edge endpoint
    question: How do I de-associate an edge environment from its group?
  - id: postEndpointsByIdDockerV2BrowsePut
    intent: Upload TLS files to an environment
    question: How do I upload a TLS certificate file to an environment?
  phrasing_ops: 21
  slug: portainer-endpoints-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Helm charts
  name: Portainer Helm API
  phrasing_intents:
  - id: HelmList
    intent: List Helm releases in a Kubernetes environment
    question: Which Helm releases are deployed in my Kubernetes environment?
  - id: HelmInstall
    intent: Install a Helm chart into a Kubernetes environment
    question: How do I install a Helm chart into a Kubernetes environment through Portainer?
  - id: HelmGet
    intent: Get a Helm release's details
    question: What are the details of a Helm release in my Kubernetes environment?
  - id: HelmDelete
    intent: Uninstall a Helm release
    question: How do I uninstall a Helm release from Kubernetes?
  - id: HelmGetHistory
    intent: Get the Helm release history
    question: What has changed in a Helm release over time?
  - id: HelmRollback
    intent: Roll back a Helm release to a previous revision
    question: How do I roll back a Helm release to an earlier revision?
  - id: HelmRepoSearch
    intent: Search Helm charts in a Helm repository
    question: Which Helm charts are available in a Helm repository?
  - id: HelmShow
    intent: Show Helm chart information
    question: What does a Helm chart's values and readme contain?
  phrasing_ops: 11
  slug: portainer-helm-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Intel AMT settings
  name: Portainer Intel API
  phrasing_intents:
  - id: OpenAMTConfigure
    intent: Enable OpenAMT management
    question: How do I enable OpenAMT management for remote device management?
  - id: openAMTActivate
    intent: Activate an OpenAMT device
    question: How do I activate an OpenAMT device and register it with an agent?
  - id: OpenAMTDevices
    intent: List OpenAMT managed devices
    question: Which Intel AMT devices are managed by an endpoint?
  - id: DeviceAction
    intent: Run an out-of-band action on an AMT device
    question: How do I reboot or power off an AMT-managed device remotely?
  - id: DeviceFeatures
    intent: Enable features on an AMT device
    question: How do I enable features on an Intel AMT device?
  - id: OpenAMTHostInfo
    intent: Get OpenAMT info from a node
    question: What OpenAMT information does a node report?
  phrasing_ops: 6
  slug: portainer-intel-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Kubernetes cluster
  name: Portainer Kubernetes API
  phrasing_intents:
  - id: GetAllKubernetesApplications
    intent: List Kubernetes apps across namespaces
    question: Which applications are running across all namespaces in my cluster?
  - id: GetAllKubernetesApplicationsCount
    intent: Count Kubernetes apps across namespaces
    question: How many applications are running across all namespaces?
  - id: DeleteClusterRoleBindings
    intent: Delete cluster role bindings
    question: How do I remove cluster role bindings from a cluster?
  - id: DeleteClusterRoles
    intent: Delete cluster roles
    question: How do I delete cluster roles from a cluster?
  - id: GetAllKubernetesClusterRoleBindings
    intent: List cluster role bindings
    question: What cluster role bindings exist in my cluster?
  - id: GetAllKubernetesClusterRoles
    intent: List cluster roles
    question: Which cluster roles are defined in my cluster?
  - id: GetAllKubernetesConfigMaps
    intent: List ConfigMaps across namespaces
    question: Which ConfigMaps exist across all namespaces?
  - id: GetAllKubernetesConfigMapsCount
    intent: Count ConfigMaps across namespaces
    question: How many ConfigMaps are there across all namespaces?
  phrasing_ops: 65
  slug: portainer-kubernetes-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage LDAP settings
  name: Portainer Ldap API
  phrasing_intents:
  - id: LDAPCheck
    intent: Test LDAP connectivity
    question: Can I test that Portainer can reach my LDAP server before saving settings?
  phrasing_ops: 1
  slug: portainer-ldap-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Fetch the message of the day
  name: Portainer Motd API
  phrasing_intents:
  - id: MOTD
    intent: Read the message of the day
    question: What is the message of the day on my Portainer instance?
  phrasing_ops: 1
  slug: portainer-motd-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Docker registries
  name: Portainer Registries API
  phrasing_intents:
  - id: RegistryList
    intent: List registries
    question: Which container registries are configured in my Portainer instance?
  - id: RegistryCreate
    intent: Add a container registry
    question: How do I add a private container registry to Portainer?
  - id: RegistryDelete
    intent: Remove a registry
    question: How do I remove a registry I no longer use?
  - id: RegistryInspect
    intent: Inspect a registry
    question: What URL and type does a particular registry have?
  - id: RegistryUpdate
    intent: Update a registry
    question: How do I change the URL or credentials of an existing registry?
  - id: RegistryConfigure
    intent: Configure a registry's TLS settings
    question: How do I test a registry connection with TLS?
  - id: RegistryPing
    intent: Test a registry connection
    question: Can I test that Portainer can reach a registry before adding it?
  phrasing_ops: 7
  slug: portainer-registries-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage access control on Docker resources
  name: Portainer Resource Controls API
  phrasing_intents:
  - id: ResourceControlCreate
    intent: Restrict access to a Docker resource
    question: How do I stop non-admin users from touching a container?
  - id: ResourceControlDelete
    intent: Remove a resource control
    question: How do I remove a resource control I no longer need?
  - id: ResourceControlUpdate
    intent: Change a resource control
    question: Can I change who has access to a service I already protected?
  phrasing_ops: 3
  slug: portainer-resource-controls-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage roles
  name: Portainer Roles API
  phrasing_intents:
  - id: RoleList
    intent: List roles available for use
    question: Which roles can I assign to users?
  phrasing_ops: 1
  slug: portainer-roles-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Portainer settings
  name: Portainer Settings API
  phrasing_intents:
  - id: SettingsInspect
    intent: Get the Portainer instance settings
    question: What authentication method is Portainer configured to use?
  - id: SettingsUpdate
    intent: Update Portainer settings
    question: How do I change the Portainer session timeout?
  - id: SettingsPublic
    intent: Get the public Portainer settings
    question: Which public settings are available without being an admin?
  phrasing_ops: 3
  slug: portainer-settings-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage ssl settings
  name: Portainer Ssl API
  phrasing_intents:
  - id: SSLInspect
    intent: Inspect the SSL settings
    question: Are SSL settings enabled on my Portainer instance?
  - id: SSLUpdate
    intent: Update the SSL settings
    question: How do I enable HTTPS on Portainer?
  phrasing_ops: 2
  slug: portainer-ssl-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage stacks
  name: Portainer Stacks API
  phrasing_intents:
  - id: StackList
    intent: List stacks
    question: Which Docker stacks do I have access to?
  - id: StackDelete
    intent: Remove a stack
    question: How do I remove a stack I no longer need?
  - id: StackInspect
    intent: Inspect a stack
    question: What services and endpoints does a stack run?
  - id: StackUpdate
    intent: Update a file-based stack
    question: How do I redeploy a file-based stack with a new Compose file?
  - id: StackAssociate
    intent: Associate an orphaned stack
    question: How do I attach an orphaned stack to a swarm cluster?
  - id: StackFileInspect
    intent: Get a stack's Compose file
    question: What does the Compose file of a stack look like?
  - id: StackUpdateGit
    intent: Update a stack's Git settings
    question: How do I turn on Git auto-update for a stack?
  - id: StackGitRedeploy
    intent: Pull and redeploy a Git stack
    question: How do I pull the latest Git changes and redeploy a stack?
  phrasing_ops: 22
  slug: portainer-stacks-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Information about the Portainer instance
  name: Portainer Status API
  phrasing_intents:
  - id: StatusInspect
    intent: Check Portainer status
    question: Is Portainer up and running?
  phrasing_ops: 1
  slug: portainer-status-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage Portainer system
  name: Portainer System API
  phrasing_intents:
  - id: systemInfo
    intent: Get Portainer system info
    question: What version and build of Portainer is running?
  - id: systemNodesCount
    intent: Count the nodes in the system
    question: How many nodes are registered in this Portainer instance?
  - id: systemStatus
    intent: Check Portainer status
    question: Is Portainer up and running?
  - id: systemUpgrade
    intent: Upgrade Portainer to the BE version
    question: How do I upgrade Portainer to the BE version?
  - id: systemVersion
    intent: Check for Portainer updates
    question: Is there a newer version of Portainer available?
  phrasing_ops: 5
  slug: portainer-system-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage tags
  name: Portainer Tags API
  phrasing_intents:
  - id: TagList
    intent: List custom tags
    question: Which custom tags have I defined?
  - id: TagCreate
    intent: Create a custom tag
    question: How do I create a new label for my resources?
  - id: TagDelete
    intent: Remove a custom tag
    question: Can I delete a tag I no longer use?
  phrasing_ops: 3
  slug: portainer-tags-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage team memberships
  name: Portainer Team Memberships API
  phrasing_intents:
  - id: TeamMembershipList
    intent: List team memberships
    question: Who are the members of each team in my Portainer instance?
  - id: TeamMembershipCreate
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: TeamMembershipDelete
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  - id: TeamMembershipUpdate
    intent: Change a team membership's role
    question: Can I change a user's role in a team?
  - id: TeamMemberships
    intent: List a team's memberships
    question: Who belongs to a particular team?
  phrasing_ops: 5
  slug: portainer-team-memberships-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage teams
  name: Portainer Teams API
  phrasing_intents:
  - id: TeamList
    intent: List teams
    question: Which teams do I belong to?
  - id: TeamCreate
    intent: Create a team
    question: How do I create a new team?
  - id: TeamDelete
    intent: Remove a team
    question: How do I delete a team?
  - id: TeamInspect
    intent: Inspect a team
    question: Who are the members of a team?
  - id: TeamUpdate
    intent: Update a team
    question: How do I rename a team?
  phrasing_ops: 5
  slug: portainer-teams-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage App Templates
  name: Portainer Templates API
  phrasing_intents:
  - id: TemplateList
    intent: List available templates
    question: Which Portainer templates can I use to deploy stacks?
  - id: TemplateFile
    intent: Get a template's file
    question: How do I download the file behind a template?
  phrasing_ops: 2
  slug: portainer-templates-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Upload files
  name: Portainer Upload API
  phrasing_intents:
  - id: UploadTLS
    intent: Upload a TLS certificate file
    question: How do I upload a CA certificate for TLS?
  phrasing_ops: 1
  slug: portainer-upload-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage users
  name: Portainer Users API
  phrasing_intents:
  - id: UserList
    intent: List Portainer users
    question: Who are the users in my Portainer instance?
  - id: UserCreate
    intent: Create a Portainer user
    question: How do I add a new user to Portainer?
  - id: UserDelete
    intent: Remove a Portainer user
    question: How do I delete a user from Portainer?
  - id: UserInspect
    intent: Inspect a Portainer user
    question: What role and theme does a given user have?
  - id: UserUpdate
    intent: Update a Portainer user's details
    question: How do I change a user's theme or role?
  - id: UserMembershipsInspect
    intent: List a user's memberships
    question: Which environments and stacks does a user have access to?
  - id: UserUpdatePassword
    intent: Change a user's password
    question: How do I reset a user's password?
  - id: UserGetAPIKeys
    intent: List a user's API keys
    question: What API keys exist for a user?
  phrasing_ops: 13
  slug: portainer-users-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Manage webhooks
  name: Portainer Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured in Portainer?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I create a webhook that restarts a Docker service?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook?
  - id: postWebhooksById
    intent: Execute a webhook by token
    question: How do I trigger a webhook using its token UUID?
  - id: putWebhooksById
    intent: Update a webhook
    question: Can I change the registry a webhook points to?
  phrasing_ops: 5
  slug: portainer-webhooks-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Create exec sessions using websockets
  name: Portainer Websocket API
  phrasing_intents:
  - id: getWebsocketAttach
    intent: Attach a websocket to an environment
    question: How do I open a websocket session to an environment?
  - id: getWebsocketExec
    intent: Execute a command over a websocket
    question: How do I run a command on an environment over a websocket?
  - id: getWebsocketKubernetesShell
    intent: Open a kubectl shell websocket
    question: How do I open a kubectl shell session over a websocket?
  - id: getWebsocketPod
    intent: Exec a command in a container over a websocket
    question: How do I run a command inside a container over a websocket?
  phrasing_ops: 4
  slug: portainer-websocket-api
- baseURL: https://api-docs.portainer.io
  baseurl_source: declared
  description: Operate git repository
  name: Portainer Git Ops API
  phrasing_intents:
  - id: GitOperationRepoFilePreview
    intent: Preview a file in a Git repository
    question: How do I see the content of a file in a Git repository before applying it?
  phrasing_ops: 1
  slug: portainer-git-ops-api
artifact_total: 174
collections:
- collection_type: open
  name: PortainerCE auth API
  slug: open-portainer-auth-api
- collection_type: open
  name: PortainerCE auth backup API
  slug: open-portainer-backup-api
- collection_type: open
  name: PortainerCE auth custom_templates API
  slug: open-portainer-custom-templates-api
- collection_type: open
  name: PortainerCE auth docker API
  slug: open-portainer-docker-api
- collection_type: open
  name: PortainerCE auth edge API
  slug: open-portainer-edge-api
- collection_type: open
  name: PortainerCE auth edge_groups API
  slug: open-portainer-edge-groups-api
- collection_type: open
  name: PortainerCE auth edge_jobs API
  slug: open-portainer-edge-jobs-api
- collection_type: open
  name: PortainerCE auth edge_stacks API
  slug: open-portainer-edge-stacks-api
- collection_type: open
  name: PortainerCE auth endpoint_groups API
  slug: open-portainer-endpoint-groups-api
- collection_type: open
  name: PortainerCE auth endpoints API
  slug: open-portainer-endpoints-api
- collection_type: open
  name: PortainerCE auth gitops API
  slug: open-portainer-gitops-api
- collection_type: open
  name: PortainerCE auth helm API
  slug: open-portainer-helm-api
- collection_type: open
  name: PortainerCE auth intel API
  slug: open-portainer-intel-api
- collection_type: open
  name: PortainerCE auth kubernetes API
  slug: open-portainer-kubernetes-api
- collection_type: open
  name: PortainerCE auth ldap API
  slug: open-portainer-ldap-api
- collection_type: open
  name: PortainerCE auth motd API
  slug: open-portainer-motd-api
- collection_type: open
  name: PortainerCE auth registries API
  slug: open-portainer-registries-api
- collection_type: open
  name: PortainerCE auth resource_controls API
  slug: open-portainer-resource-controls-api
- collection_type: open
  name: PortainerCE auth roles API
  slug: open-portainer-roles-api
- collection_type: open
  name: PortainerCE auth settings API
  slug: open-portainer-settings-api
- collection_type: open
  name: PortainerCE auth ssl API
  slug: open-portainer-ssl-api
- collection_type: open
  name: PortainerCE auth stacks API
  slug: open-portainer-stacks-api
- collection_type: open
  name: PortainerCE auth status API
  slug: open-portainer-status-api
- collection_type: open
  name: PortainerCE auth system API
  slug: open-portainer-system-api
- collection_type: open
  name: PortainerCE auth tags API
  slug: open-portainer-tags-api
- collection_type: open
  name: PortainerCE auth team_memberships API
  slug: open-portainer-team-memberships-api
- collection_type: open
  name: PortainerCE auth teams API
  slug: open-portainer-teams-api
- collection_type: open
  name: PortainerCE auth templates API
  slug: open-portainer-templates-api
- collection_type: open
  name: PortainerCE auth upload API
  slug: open-portainer-upload-api
- collection_type: open
  name: PortainerCE auth users API
  slug: open-portainer-users-api
- collection_type: open
  name: PortainerCE auth webhooks API
  slug: open-portainer-webhooks-api
- collection_type: open
  name: PortainerCE auth websocket API
  slug: open-portainer-websocket-api
- collection_type: open
  name: PortainerCE API
  slug: open-portainer
common:
- group: other
  href: https://artifacts.apis.io/portainer/capabilities/portainer-capability-edges.yml
  title: Portainer Business Capability Map
  type: CapabilityMap
  url: capabilities/portainer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portainer/mcp/portainer-mcp.yml
  title: Portainer Documentation MCP Server — GitBook-hosted remote https://docs.portainer.io/~gitbook/mcp
  type: MCPServer
  url: mcp/portainer-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/portainer/finops/portainer-finops.yml
  title: ''
  type: FinOps
  url: finops/portainer-finops.yml
- group: operate
  href: https://artifacts.apis.io/portainer/rate-limits/portainer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portainer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portainer/plans/portainer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portainer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/portainer/rules/portainer-rules.yml
  title: ''
  type: Spectral
  url: rules/portainer-rules.yml
- group: design
  href: https://artifacts.apis.io/portainer/json-ld/portainer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portainer-context.jsonld
- group: design
  href: https://artifacts.apis.io/portainer/vocabulary/portainer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portainer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portainer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portainer/data-model/portainer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portainer-data-model.yml
- group: design
  href: https://artifacts.apis.io/portainer/errors/portainer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portainer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portainer/conformance/portainer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portainer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portainer/llms/portainer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portainer-llms.txt
- group: agent
  href: https://artifacts.apis.io/portainer/well-known/portainer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portainer-well-known.yml
- group: other
  href: https://artifacts.apis.io/portainer/hosts/portainer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portainer-hosts.yml
- group: other
  href: https://artifacts.apis.io/portainer/vendors/portainer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portainer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portainer.io/terms-and-license-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.portainer.io/privacy
- group: start
  title: Portainer Business Capability Map
  type: GettingStarted
  url: https://docs.portainer.io/start/install/server/setup
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/portainer/portainer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/portainer/portainer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/portainer/portainer/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/portainer/portainer/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/portainer/portainer/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Zlib
  type: License
  url: https://github.com/portainer/portainer/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/portainer/agentic-access/portainer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portainer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/portainer/security/portainer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portainer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/portainer/authentication/portainer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portainer-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portainer
- group: company
  title: ''
  type: Website
  url: https://www.portainer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.portainer.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.portainer.io/
- group: company
  title: ''
  type: Blog
  url: https://www.portainer.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.portainer.io/pricing
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/portainer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/portainer/portainer
- group: operate
  title: ''
  type: Community
  url: https://www.portainer.io/community
- group: operate
  title: ''
  type: Slack
  url: https://www.portainer.io/slack
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.portainer.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/portainer/terms/portainer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/portainer-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/portainer/data-license/portainer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/portainer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/portainer/portainer-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/portainer/portainer-mcp
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at known endpoints (e.g., https://api.portainer.io/openapi.json returned empty).
  evidence:
  - status: 200
    url: https://api.portainer.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-26'
description: Portainer provides a centralized multi‑cluster management platform for Kubernetes, Docker, Swarm and Podman workloads. It offers enterprise identity and access features such as SSO, LDAP and OIDC, as well as GitOps deployment workflows and self‑service guardrails. The product is aimed at engineering teams and enterprises that need to govern containerized applications across on‑premises, cloud and edge environments from a single console.
finops:
- has_sources: true
  method: derived
  name: Portainer Finops
  primary_unit: node tier (5, 10, or 15 nodes)
  service_category: ''
  slug: portainer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portainer.png
json_schemas:
- name: auth.authenticatePayload
  property_count: 2
  slug: portainer-auth-authenticate-payload
- name: auth.authenticateResponse
  property_count: 1
  slug: portainer-auth-authenticate-response
- name: auth.oauthPayload
  property_count: 1
  slug: portainer-auth-oauth-payload
- name: backup.backupPayload
  property_count: 1
  slug: portainer-backup-backup-payload
- name: backup.restorePayload
  property_count: 3
  slug: portainer-backup-restore-payload
- name: containers.containerGpusResponse
  property_count: 1
  slug: portainer-containers-container-gpus-response
- name: customtemplates.customTemplateFromFileContentPayload
  property_count: 9
  slug: portainer-customtemplates-custom-template-from-file-content-payload
- name: customtemplates.customTemplateFromGitRepositoryPayload
  property_count: 16
  slug: portainer-customtemplates-custom-template-from-git-repository-payload
- name: customtemplates.customTemplateUpdatePayload
  property_count: 19
  slug: portainer-customtemplates-custom-template-update-payload
- name: customtemplates.fileResponse
  property_count: 1
  slug: portainer-customtemplates-file-response
- name: docker.dashboardResponse
  property_count: 6
  slug: portainer-docker-dashboard-response
- name: edge.StackPayload
  property_count: 24
  slug: portainer-edge-stack-payload
- name: edgegroups.decoratedEdgeGroup
  property_count: 11
  slug: portainer-edgegroups-decorated-edge-group
- name: edgegroups.edgeGroupCreatePayload
  property_count: 5
  slug: portainer-edgegroups-edge-group-create-payload
- name: edgegroups.edgeGroupUpdatePayload
  property_count: 5
  slug: portainer-edgegroups-edge-group-update-payload
- name: edgejobs.edgeJobCreateFromFileContentPayload
  property_count: 6
  slug: portainer-edgejobs-edge-job-create-from-file-content-payload
- name: edgejobs.edgeJobFileResponse
  property_count: 1
  slug: portainer-edgejobs-edge-job-file-response
- name: edgejobs.edgeJobUpdatePayload
  property_count: 6
  slug: portainer-edgejobs-edge-job-update-payload
- name: edgejobs.taskContainer
  property_count: 4
  slug: portainer-edgejobs-task-container
- name: edgestacks.edgeStackFromGitRepositoryPayload
  property_count: 13
  slug: portainer-edgestacks-edge-stack-from-git-repository-payload
- name: edgestacks.edgeStackFromStringPayload
  property_count: 6
  slug: portainer-edgestacks-edge-stack-from-string-payload
- name: edgestacks.updateEdgeStackPayload
  property_count: 5
  slug: portainer-edgestacks-update-edge-stack-payload
- name: edgestacks.updateStatusPayload
  property_count: 5
  slug: portainer-edgestacks-update-status-payload
- name: endpointedge.endpointEdgeStatusInspectResponse
  property_count: 6
  slug: portainer-endpointedge-endpoint-edge-status-inspect-response
- name: endpointgroups.endpointGroupCreatePayload
  property_count: 4
  slug: portainer-endpointgroups-endpoint-group-create-payload
- name: endpointgroups.endpointGroupUpdatePayload
  property_count: 6
  slug: portainer-endpointgroups-endpoint-group-update-payload
- name: endpoints.endpointSettingsUpdatePayload
  property_count: 11
  slug: portainer-endpoints-endpoint-settings-update-payload
- name: endpoints.endpointUpdatePayload
  property_count: 17
  slug: portainer-endpoints-endpoint-update-payload
- name: github_com_portainer_portainer_pkg_libhelm_release.Release
  property_count: 12
  slug: portainer-github-com-portainer-portainer-pkg-libhelm-release-release
- name: gitops.fileResponse
  property_count: 1
  slug: portainer-gitops-file-response
- name: gitops.repositoryFilePreviewPayload
  property_count: 7
  slug: portainer-gitops-repository-file-preview-payload
- name: helm.installChartPayload
  property_count: 7
  slug: portainer-helm-install-chart-payload
- name: images.ImageResponse
  property_count: 6
  slug: portainer-images-image-response
- name: kubernetes.K8sApplication
  property_count: 31
  slug: portainer-kubernetes-k8s-application
- name: kubernetes.K8sServiceInfo
  property_count: 15
  slug: portainer-kubernetes-k8s-service-info
- name: ldap.checkPayload
  property_count: 1
  slug: portainer-ldap-check-payload
- name: motd.motdResponse
  property_count: 5
  slug: portainer-motd-motd-response
- name: openamt.deviceActionPayload
  property_count: 1
  slug: portainer-openamt-device-action-payload
- name: openamt.deviceFeaturesPayload
  property_count: 1
  slug: portainer-openamt-device-features-payload
- name: openamt.openAMTConfigurePayload
  property_count: 8
  slug: portainer-openamt-open-amtconfigure-payload
- name: portainer.APIKey
  property_count: 7
  slug: portainer-portainer-apikey
- name: portainer.CustomTemplate
  property_count: 15
  slug: portainer-portainer-custom-template
- name: portainer.EdgeGroup
  property_count: 7
  slug: portainer-portainer-edge-group
- name: portainer.EdgeJob
  property_count: 10
  slug: portainer-portainer-edge-job
- name: portainer.EdgeStack
  property_count: 14
  slug: portainer-portainer-edge-stack
- name: portainer.EndpointGroup
  property_count: 10
  slug: portainer-portainer-endpoint-group
- name: portainer.Endpoint
  property_count: 37
  slug: portainer-portainer-endpoint
- name: portainer.HelmUserRepository
  property_count: 3
  slug: portainer-portainer-helm-user-repository
- name: portainer.Registry
  property_count: 20
  slug: portainer-portainer-registry
- name: portainer.ResourceControl
  property_count: 11
  slug: portainer-portainer-resource-control
- name: portainer.Role
  property_count: 5
  slug: portainer-portainer-role
- name: portainer.Settings
  property_count: 33
  slug: portainer-portainer-settings
- name: portainer.SSLSettings
  property_count: 4
  slug: portainer-portainer-sslsettings
- name: portainer.Stack
  property_count: 20
  slug: portainer-portainer-stack
- name: portainer.Tag
  property_count: 4
  slug: portainer-portainer-tag
- name: portainer.TeamMembership
  property_count: 4
  slug: portainer-portainer-team-membership
- name: portainer.Team
  property_count: 2
  slug: portainer-portainer-team
- name: portainer.User
  property_count: 9
  slug: portainer-portainer-user
- name: portainer.Webhook
  property_count: 6
  slug: portainer-portainer-webhook
- name: registries.registryConfigurePayload
  property_count: 9
  slug: portainer-registries-registry-configure-payload
- name: registries.registryCreatePayload
  property_count: 11
  slug: portainer-registries-registry-create-payload
- name: registries.registryPingPayload
  property_count: 5
  slug: portainer-registries-registry-ping-payload
- name: registries.registryPingResponse
  property_count: 2
  slug: portainer-registries-registry-ping-response
- name: registries.registryUpdatePayload
  property_count: 9
  slug: portainer-registries-registry-update-payload
- name: release.ReleaseElement
  property_count: 7
  slug: portainer-release-release-element
- name: resourcecontrols.resourceControlCreatePayload
  property_count: 7
  slug: portainer-resourcecontrols-resource-control-create-payload
- name: settings.publicSettingsResponse
  property_count: 13
  slug: portainer-settings-public-settings-response
- name: settings.settingsUpdatePayload
  property_count: 18
  slug: portainer-settings-settings-update-payload
- name: ssl.sslUpdatePayload
  property_count: 3
  slug: portainer-ssl-ssl-update-payload
- name: stacks.composeStackFromGitRepositoryPayload
  property_count: 12
  slug: portainer-stacks-compose-stack-from-git-repository-payload
- name: stacks.stackGitRedployPayload
  property_count: 10
  slug: portainer-stacks-stack-git-redploy-payload
- name: stacks.swarmStackFromFileContentPayload
  property_count: 5
  slug: portainer-stacks-swarm-stack-from-file-content-payload
- name: stacks.swarmStackFromGitRepositoryPayload
  property_count: 13
  slug: portainer-stacks-swarm-stack-from-git-repository-payload
- name: stacks.updateSwarmStackPayload
  property_count: 5
  slug: portainer-stacks-update-swarm-stack-payload
- name: system.nodesCountResponse
  property_count: 1
  slug: portainer-system-nodes-count-response
- name: system.status
  property_count: 2
  slug: portainer-system-status
- name: system.systemInfoResponse
  property_count: 3
  slug: portainer-system-system-info-response
- name: system.versionResponse
  property_count: 9
  slug: portainer-system-version-response
- name: tags.tagCreatePayload
  property_count: 1
  slug: portainer-tags-tag-create-payload
- name: teammemberships.teamMembershipCreatePayload
  property_count: 3
  slug: portainer-teammemberships-team-membership-create-payload
- name: teammemberships.teamMembershipUpdatePayload
  property_count: 3
  slug: portainer-teammemberships-team-membership-update-payload
- name: teams.teamCreatePayload
  property_count: 2
  slug: portainer-teams-team-create-payload
- name: teams.teamUpdatePayload
  property_count: 1
  slug: portainer-teams-team-update-payload
- name: templates.fileResponse
  property_count: 1
  slug: portainer-templates-file-response
- name: templates.listResponse
  property_count: 2
  slug: portainer-templates-list-response
- name: users.addHelmRepoUrlPayload
  property_count: 1
  slug: portainer-users-add-helm-repo-url-payload
- name: users.adminInitPayload
  property_count: 2
  slug: portainer-users-admin-init-payload
- name: users.helmUserRepositoryResponse
  property_count: 2
  slug: portainer-users-helm-user-repository-response
- name: users.userCreatePayload
  property_count: 3
  slug: portainer-users-user-create-payload
- name: users.userUpdatePayload
  property_count: 6
  slug: portainer-users-user-update-payload
- name: v1beta1.NodeMetricsList
  property_count: 4
  slug: portainer-v1beta1-node-metrics-list
- name: v1beta1.NodeMetrics
  property_count: 6
  slug: portainer-v1beta1-node-metrics
- name: v1beta1.PodMetricsList
  property_count: 4
  slug: portainer-v1beta1-pod-metrics-list
- name: v1beta1.PodMetrics
  property_count: 6
  slug: portainer-v1beta1-pod-metrics
- name: webhooks.webhookCreatePayload
  property_count: 4
  slug: portainer-webhooks-webhook-create-payload
- name: webhooks.webhookUpdatePayload
  property_count: 1
  slug: portainer-webhooks-webhook-update-payload
jsonld:
- class_count: 120
  name: Portainer Context
  property_count: 350
  slug: portainer-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.portainer.io over HTTP.
  name: Portainer Documentation MCP Server — GitBook-hosted remote https://docs.portainer.io/~gitbook/mcp
  slug: portainer
modified: '2026-05-19'
name: Portainer
nav: Providers
network: true
overview: 'Portainer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Auth API, Backup API, Custom Templates API, and 29 more. Tagged areas include Container Management, Containers, Docker, Kubernetes, and Kubernetes Management.


  The Portainer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portainer''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Portainer Plans Pricing
  plan_count: 4
  slug: portainer-plans-pricing
- name: Portainer Price Estimates
  plan_count: 0
  slug: portainer-price-estimates
random_paper: 20
rate_limits:
- limit_count: 5
  name: Portainer Rate Limits
  slug: portainer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Portainer API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 2
  slug: portainer-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: base
      contribution: 4.71
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.8
  coverage:
    artifact_dirs: 38
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/portainer/portainer-2026-06-20T191931.png
security:
- kind: authentication
  name: Portainer Authentication
  slug: portainer-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Portainer Domain Security
  slug: portainer-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: portainer-create-user-with-api-key
  slug: portainer-create-user-with-api-key
  url: https://artifacts.apis.io/portainer/skills/portainer-create-user-with-api-key.md
- name: portainer-team-create-and-inspect
  slug: portainer-team-create-and-inspect
  url: https://artifacts.apis.io/portainer/skills/portainer-team-create-and-inspect.md
- name: portainer-webhooks-manage
  slug: portainer-webhooks-manage
  url: https://artifacts.apis.io/portainer/skills/portainer-webhooks-manage.md
slug: portainer
tags:
- Container Management
- Containers
- Docker
- Kubernetes
- Kubernetes Management
- Enterprise Identity
- GitOps
website: https://www.portainer.io/
---
