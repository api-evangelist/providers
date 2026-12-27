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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 4
  name: Docker Hub Agentic Access
  operation_count: 159
  slug: docker-hub-agentic-access
  summary_line: 159 operations · 88 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Personal Access Token endpoints lets you manage personal access tokens. For more information, see [Access Tokens](https://docs.docker.com/security/access-tokens/). You can use a personal access to
  name: Docker Hub Access Tokens API
  phrasing_intents:
  - id: postV2AccessTokens
    intent: Create a personal access token
    question: How do I generate a personal access token for my CI/CD scripts?
  - id: getV2AccessTokens
    intent: List personal access tokens
    question: Which personal access tokens have I created?
  - id: patchV2AccessTokensByUuid
    intent: Rename or deactivate a personal access token
    question: Can I rename a personal access token?
  - id: getV2AccessTokensByUuid
    intent: Get a personal access token
    question: What scopes does a specific personal access token have?
  - id: deleteV2AccessTokensByUuid
    intent: Delete a personal access token
    question: How do I revoke a personal access token I no longer use?
  phrasing_ops: 5
  slug: docker-hub-access-tokens-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Audit Logs API endpoints allow you to query audit log events across a namespace. For more information, see [Audit Logs](https://docs.docker.com/admin/activity-logs/).
  name: Docker Hub Audit Logs API
  phrasing_intents:
  - id: AuditLogs_ListAuditActions
    intent: List audit log actions for a namespace
    question: Which audit log actions are available for a namespace?
  - id: AuditLogs_ListAuditLogs
    intent: List audit log events for a namespace
    question: Who pushed tags to a repository and when?
  phrasing_ops: 2
  slug: docker-hub-audit-logs-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The authentication endpoints allow you to authenticate with Docker Hub APIs. For more information, see [Authentication](#tag/authentication).
  name: Docker Hub Authentication API
  phrasing_intents:
  - id: PostUsersLogin
    intent: Get a bearer token with username and password
    question: How do I get a bearer token to call the Docker Hub API with a username and password?
  - id: PostUsers2FALogin
    intent: Complete 2FA and get a bearer token
    question: How do I finish two-factor authentication after logging in?
  - id: AuthCreateAccessToken
    intent: Create a short-lived access token
    question: How do I create a short-lived access token for an organization?
  phrasing_ops: 3
  slug: docker-hub-authentication-api-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The groups endpoints allow you to manage your organization's teams and their members. For more information, see [Create and manage a team](https://docs.docker.com/admin/organization/manage/manage-a-te
  name: Docker Hub Groups API
  phrasing_intents:
  - id: getV2OrgsByOrgNameGroups
    intent: List an organization's groups
    question: Which user groups exist in my Docker Hub organization?
  - id: postV2OrgsByOrgNameGroups
    intent: Create a group in an organization
    question: How do I create a new user group in my organization?
  - id: getV2OrgsByOrgNameGroupsByGroupName
    intent: Get an organization group
    question: What are the details of one group in my organization?
  - id: putV2OrgsByOrgNameGroupsByGroupName
    intent: Replace an organization group's details
    question: How do I rename or replace the description of an organization group?
  - id: patchV2OrgsByOrgNameGroupsByGroupName
    intent: Update some details of an organization group
    question: Can I change just the description of an organization group?
  - id: deleteV2OrgsByOrgNameGroupsByGroupName
    intent: Delete an organization group
    question: How do I remove a user group from my organization?
  - id: getV2OrgsByOrgNameGroupsByGroupNameMembers
    intent: List members of an organization group
    question: Who are the members of a particular group in my organization?
  - id: postV2OrgsByOrgNameGroupsByGroupNameMembers
    intent: Add a member to an organization group
    question: How do I add a user to a group in my organization?
  phrasing_ops: 9
  slug: docker-hub-groups-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The invites endpoints allow you to manage invites for users to join your Docker organization. For more information, see [Invite members](https://docs.docker.com/admin/organization/manage/members/#invi
  name: Docker Hub Invites API
  phrasing_intents:
  - id: getV2OrgsByOrgNameInvites
    intent: List pending org invites
    question: Who is still waiting on an invitation to my organization?
  - id: deleteV2InvitesById
    intent: Cancel an organization invite
    question: How do I cancel an invitation that was sent by mistake?
  - id: patchV2InvitesByIdResend
    intent: Resend an organization invite
    question: Can I send an invitation again to someone who didn't get it?
  - id: postV2InvitesBulk
    intent: Invite several people to an organization
    question: How do I invite a whole team to an organization by email?
  phrasing_ops: 4
  slug: docker-hub-invites-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The organization access token endpoints allow you to manage organization access tokens (OATs). See [Organization access tokens](https://docs.docker.com/security/for-admins/access-tokens/) for more inf
  name: Docker Hub Org Access Tokens API
  phrasing_intents:
  - id: postV2OrgsByNameAccessTokens
    intent: Create an access token for an organization
    question: How do I generate a new access token for my organization?
  - id: getV2OrgsByNameAccessTokens
    intent: List an organization's access tokens
    question: Which access tokens have been issued to my Docker Hub organization?
  - id: getV2OrgsByOrgNameAccessTokensByAccessTokenId
    intent: Get an organization access token
    question: What resources and expiry does a specific org access token cover?
  - id: patchV2OrgsByOrgNameAccessTokensByAccessTokenId
    intent: Update an organization access token
    question: Can I deactivate an organization access token without deleting it?
  - id: deleteV2OrgsByOrgNameAccessTokensByAccessTokenId
    intent: Revoke an organization access token
    question: How do I revoke an access token issued to my organization?
  phrasing_ops: 5
  slug: docker-hub-org-access-tokens-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Org Settings API endpoints allow you to manage your organization's settings.
  name: Docker Hub Org Settings API
  phrasing_intents:
  - id: getV2OrgsByNameSettings
    intent: Get an organization's settings
    question: What settings are configured for my Docker Hub organization?
  - id: putV2OrgsByNameSettings
    intent: Restrict images in an organization
    question: How do I restrict which images an organization can pull?
  phrasing_ops: 2
  slug: docker-hub-org-settings-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The organization endpoints allow you to interact with and manage your organizations. For more information, see [Organization administration overview](https://docs.docker.com/admin/organization/).
  name: Docker Hub Orgs API
  phrasing_intents:
  - id: getV2OrgsByOrgNameMembers
    intent: List members of an organization
    question: Who are the members of my Docker organization?
  - id: getV2OrgsByOrgNameMembersExport
    intent: Export an organization's members as CSV
    question: Can I download my organization's members as a CSV file?
  - id: putV2OrgsByOrgNameMembersByUsername
    intent: Change a member's role in an organization
    question: How do I promote a member to owner in my organization?
  - id: deleteV2OrgsByOrgNameMembersByUsername
    intent: Remove a member from an organization
    question: How do I remove a member from my organization?
  phrasing_ops: 4
  slug: docker-hub-orgs-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The repository endpoints allow you to access your repository's tags.
  name: Docker Hub Repositories API
  phrasing_intents:
  - id: ListRepositoryTags
    intent: List tags of a repository
    question: What tags exist for a repository?
  - id: headV2NamespacesByNamespaceRepositoriesByRepositoryTags
    intent: Check whether a repository has tags
    question: Is there a tag list for this repository?
  - id: GetRepositoryTag
    intent: Get one tag of a repository
    question: What is the digest of a specific tag on a repository?
  - id: headV2NamespacesByNamespaceRepositoriesByRepositoryTagsByTag
    intent: Check whether a repository tag exists
    question: Does a particular tag exist on a repository?
  - id: UpdateRepositoryImmutableTags
    intent: Set immutable tag rules for a repository
    question: How do I make certain tags on a repository immutable?
  - id: VerifyRepositoryImmutableTags
    intent: Test an immutable tag regex against a repository
    question: Which tags would match a given immutable tag regex?
  - id: CreateRepositoryGroup
    intent: Assign a team group to a repository
    question: How do I give a team group access to a repository?
  - id: listNamespaceRepositories
    intent: List repositories in a namespace
    question: Which repositories belong to an organization or user?
  phrasing_ops: 11
  slug: docker-hub-repositories-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: SCIM is a provisioning system that lets you manage users within your identity provider (IdP). For more information, see [System for Cross-domain Identity management](https://docs.docker.com/security/f
  name: Docker Hub SCIM API
  phrasing_intents:
  - id: getV2Scim20ServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM capabilities does Docker Hub support?
  - id: getV2Scim20ResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM support?
  - id: getV2Scim20ResourceTypesByName
    intent: Get a SCIM resource type
    question: What attributes does a particular SCIM resource type define?
  - id: getV2Scim20Schemas
    intent: List SCIM schemas
    question: What schemas are supported for SCIM provisioning?
  - id: getV2Scim20SchemasById
    intent: Get a SCIM schema
    question: What attributes does a specific SCIM schema define?
  - id: getV2Scim20Users
    intent: List organization users via SCIM
    question: How do I provision users into my organization through SCIM?
  - id: postV2Scim20Users
    intent: Create a user via SCIM
    question: How do I provision a new user into my organization?
  - id: getV2Scim20UsersById
    intent: Look up a SCIM user by ID
    question: How can I fetch a single user from Docker Hub via SCIM?
  phrasing_ops: 9
  slug: docker-hub-scim-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Configs are application configurations that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Hub Config API
  phrasing_intents:
  - id: ConfigList
    intent: List configs
    question: Which configs are available on my Docker Engine?
  - id: ConfigCreate
    intent: Create a config
    question: How do I create a config to share configuration data with services?
  - id: ConfigInspect
    intent: Inspect a config
    question: What data is stored in a particular config?
  - id: ConfigDelete
    intent: Delete a config
    question: How do I remove a config I no longer need?
  - id: ConfigUpdate
    intent: Update a config
    question: How do I change the data in an existing config?
  phrasing_ops: 5
  slug: docker-hub-config-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Create and manage containers.
  name: Docker Hub Container API
  phrasing_intents:
  - id: ContainerList
    intent: List containers
    question: Which containers are running on my Docker host?
  - id: ContainerCreate
    intent: Create a container
    question: How do I create a container from an image?
  - id: ContainerInspect
    intent: Inspect a container
    question: What are the details of a container, like its IP and ports?
  - id: ContainerTop
    intent: List processes inside a container
    question: Which processes are running inside a container?
  - id: ContainerLogs
    intent: Get a container's logs
    question: Where can I read the logs a container has output?
  - id: ContainerChanges
    intent: Show filesystem changes on a container
    question: What files have been added, changed or deleted in a container's filesystem?
  - id: ContainerExport
    intent: Export a container's filesystem
    question: How do I export a container's filesystem as a tarball?
  - id: ContainerStats
    intent: Get a container's resource usage
    question: How much CPU and memory is a container using?
  phrasing_ops: 25
  slug: docker-hub-container-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Distribution API from Docker Hub — 1 operation(s) for distribution.
  name: Docker Hub Distribution API
  phrasing_intents:
  - id: DistributionInspect
    intent: Get an image's registry digest and platforms
    question: What digest and platforms does a registry image have?
  phrasing_ops: 1
  slug: docker-hub-distribution-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Run new commands inside running containers. See the command-line reference for more information. To exec a command in a container, you first need to create an exec instance, then start it. These two A
  name: Docker Hub Exec API
  phrasing_intents:
  - id: ContainerExec
    intent: Create an exec instance in a container
    question: How do I run a command inside a running container?
  - id: ExecStart
    intent: Start a container exec instance
    question: How do I start a command I set up inside a container?
  - id: ExecResize
    intent: Resize a container exec TTY
    question: How do I resize the terminal window of a container exec session?
  - id: ExecInspect
    intent: Inspect a container exec instance
    question: What state is a container exec instance in?
  phrasing_ops: 4
  slug: docker-hub-exec-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Image API from Docker Hub — 15 operation(s) for image.
  name: Docker Hub Image API
  phrasing_intents:
  - id: ImageList
    intent: List images on the Docker daemon
    question: Which images are available on my Docker daemon?
  - id: ImageBuild
    intent: Build an image from a Dockerfile
    question: How do I build an image from a Dockerfile in a tar archive?
  - id: BuildPrune
    intent: Delete builder build cache
    question: How do I clean up the builder's build cache?
  - id: ImageCreate
    intent: Pull or import an image
    question: How do I pull an image from a registry?
  - id: ImageInspect
    intent: Inspect an image's details
    question: What layers and configuration make up a given image?
  - id: ImageHistory
    intent: Show an image's layer history
    question: Which parent layers make up an image?
  - id: ImagePush
    intent: Push an image to a registry
    question: How do I push an image to a private registry?
  - id: ImageTag
    intent: Tag an image into a repository
    question: How do I tag an image so it belongs to a repository?
  phrasing_ops: 15
  slug: docker-hub-image-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Networks are user-defined networks that containers can be attached to. See the networking documentation for more information.
  name: Docker Hub Network API
  phrasing_intents:
  - id: NetworkList
    intent: List Docker networks
    question: Which networks exist on my Docker host?
  - id: NetworkInspect
    intent: Inspect a network
    question: What are the settings of a specific network?
  - id: NetworkDelete
    intent: Remove a network
    question: How do I delete a network I no longer use?
  - id: NetworkCreate
    intent: Create a network
    question: How do I create a new user-defined network?
  - id: NetworkConnect
    intent: Connect a container to a network
    question: How do I attach a container to an existing network?
  - id: NetworkDisconnect
    intent: Disconnect a container from a network
    question: How do I detach a container from a network?
  - id: NetworkPrune
    intent: Remove unused networks
    question: How do I clean up networks that aren't used by any containers?
  phrasing_ops: 7
  slug: docker-hub-network-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Nodes are instances of the Engine participating in a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Hub Node API
  phrasing_intents:
  - id: NodeList
    intent: List nodes in the swarm
    question: Which nodes are part of my Docker Swarm cluster?
  - id: NodeInspect
    intent: Inspect a swarm node
    question: What role and status does a particular node have?
  - id: NodeDelete
    intent: Remove a node from the swarm
    question: How do I remove a failed node from the swarm?
  - id: NodeUpdate
    intent: Update a swarm node
    question: How do I change a node's role or availability?
  phrasing_ops: 4
  slug: docker-hub-node-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Plugin API from Docker Hub — 11 operation(s) for plugin.
  name: Docker Hub Plugin API
  phrasing_intents:
  - id: PluginList
    intent: List installed plugins
    question: Which plugins are installed on my Docker host?
  - id: GetPluginPrivileges
    intent: Get privileges for a plugin
    question: What privileges does a plugin need to run?
  - id: PluginPull
    intent: Install a plugin
    question: How do I install a plugin from a registry?
  - id: PluginInspect
    intent: Inspect a plugin
    question: What capabilities and configuration does a plugin have?
  - id: PluginDelete
    intent: Remove a plugin
    question: How do I remove a plugin I no longer use?
  - id: PluginEnable
    intent: Enable a plugin
    question: How do I turn on a plugin after installing it?
  - id: PluginDisable
    intent: Disable a plugin
    question: How do I temporarily turn off a plugin?
  - id: PluginUpgrade
    intent: Upgrade a plugin
    question: How do I upgrade a plugin to a newer version?
  phrasing_ops: 11
  slug: docker-hub-plugin-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Secrets are sensitive data that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Hub Secret API
  phrasing_intents:
  - id: SecretList
    intent: List secrets
    question: Which secrets are defined in my swarm?
  - id: SecretCreate
    intent: Create a secret
    question: How do I store a password or API key as a secret?
  - id: SecretInspect
    intent: Inspect a secret
    question: What data is stored in a given secret?
  - id: SecretDelete
    intent: Delete a secret
    question: How do I remove a secret?
  - id: SecretUpdate
    intent: Update a secret
    question: How do I rotate the data in an existing secret?
  phrasing_ops: 5
  slug: docker-hub-secret-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Services are the definitions of tasks to run on a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Hub Service API
  phrasing_intents:
  - id: ServiceList
    intent: List services
    question: Which services are running on my Swarm cluster?
  - id: ServiceCreate
    intent: Create a service
    question: How do I deploy a new service to Swarm?
  - id: ServiceInspect
    intent: Inspect a service
    question: What are the settings of a particular service?
  - id: ServiceDelete
    intent: Delete a service
    question: How do I remove a service from Swarm?
  - id: ServiceUpdate
    intent: Update a service
    question: How do I change the task template of an existing service?
  - id: ServiceLogs
    intent: Get a service's logs
    question: Where can I see the stdout and stderr of a service?
  phrasing_ops: 6
  slug: docker-hub-service-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Engines can be clustered together in a swarm. See the swarm mode documentation for more information.
  name: Docker Hub Swarm API
  phrasing_intents:
  - id: SwarmInspect
    intent: Inspect the swarm cluster
    question: What is the current state of my Docker Swarm cluster?
  - id: SwarmInit
    intent: Initialize a new swarm cluster
    question: How do I turn a single Docker Engine into a swarm cluster?
  - id: SwarmJoin
    intent: Join an existing swarm cluster
    question: How do I add a worker node to an existing swarm?
  - id: SwarmLeave
    intent: Leave the swarm cluster
    question: How do I remove a node from a swarm?
  - id: SwarmUpdate
    intent: Update swarm cluster settings
    question: How do I rename a swarm or change its labels?
  - id: SwarmUnlockkey
    intent: Get the swarm unlock key
    question: What is the unlock key for a locked swarm manager?
  - id: SwarmUnlock
    intent: Unlock a locked swarm manager
    question: How do I unlock a swarm manager that is locked?
  phrasing_ops: 7
  slug: docker-hub-swarm-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The System API from Docker Hub — 6 operation(s) for system.
  name: Docker Hub System API
  phrasing_intents:
  - id: SystemAuth
    intent: Check Docker registry credentials
    question: How do I validate my credentials against a Docker registry?
  - id: SystemInfo
    intent: Get Docker system information
    question: What system information does the Docker daemon report?
  - id: SystemVersion
    intent: Get the Docker daemon version
    question: Which version of Docker is running on my daemon?
  - id: SystemPing
    intent: Ping the Docker daemon
    question: Is the Docker daemon reachable?
  - id: SystemEvents
    intent: Stream Docker events
    question: How do I stream real-time events from the Docker daemon?
  - id: SystemDataUsage
    intent: Get Docker data usage
    question: How much disk space are containers, images and volumes using?
  phrasing_ops: 6
  slug: docker-hub-system-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: A task is a container running on a swarm. It is the atomic scheduling unit of swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Hub Task API
  phrasing_intents:
  - id: TaskList
    intent: List tasks
    question: Which tasks are running on my swarm cluster?
  - id: TaskInspect
    intent: Inspect a task
    question: What state is a specific task in?
  phrasing_ops: 2
  slug: docker-hub-task-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: Create and manage persistent storage that can be attached to containers.
  name: Docker Hub Volume API
  phrasing_intents:
  - id: VolumeList
    intent: List volumes
    question: Which volumes exist on my Docker host?
  - id: VolumeCreate
    intent: Create a volume
    question: How do I create a named volume for a container?
  - id: VolumeInspect
    intent: Inspect a volume
    question: What driver and mount point does a volume use?
  - id: VolumeDelete
    intent: Remove a volume
    question: How do I remove a volume that is no longer used?
  - id: VolumePrune
    intent: Delete unused volumes
    question: Can I clean up all unused volumes at once?
  phrasing_ops: 5
  slug: docker-hub-volume-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Session API from Docker Hub, for session.
  name: Docker Hub Session API
  slug: docker-hub-session-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Session (experimental) API from Docker Hub, for session (experimental).
  name: Docker Hub Session (experimental) API
  phrasing_intents:
  - id: Session
    intent: Start an interactive session with the server
    question: How do I start an interactive session with the Docker daemon?
  phrasing_ops: 1
  slug: docker-hub-session-experimental-api
- baseURL: https://hub.docker.com/v2
  baseurl_source: declared
  description: The Tasks API from Docker Hub, for tasks.
  name: Docker Hub Tasks API
  phrasing_intents:
  - id: TaskLogs
    intent: Get logs for a Swarm task
    question: How do I read the stdout and stderr logs of a Swarm task?
  phrasing_ops: 1
  slug: docker-hub-tasks-api
artifact_total: 111
collections:
- collection_type: open
  name: Docker HUB access-tokens API
  slug: open-docker-hub-access-tokens-api
- collection_type: open
  name: Docker HUB access-tokens audit-logs API
  slug: open-docker-hub-audit-logs-api
- collection_type: open
  name: Docker HUB access-tokens authentication-api API
  slug: open-docker-hub-authentication-api-api
- collection_type: open
  name: Docker HUB access-tokens groups API
  slug: open-docker-hub-groups-api
- collection_type: open
  name: Docker HUB access-tokens invites API
  slug: open-docker-hub-invites-api
- collection_type: open
  name: Docker HUB access-tokens org-access-tokens API
  slug: open-docker-hub-org-access-tokens-api
- collection_type: open
  name: Docker HUB access-tokens org-settings API
  slug: open-docker-hub-org-settings-api
- collection_type: open
  name: Docker HUB access-tokens orgs API
  slug: open-docker-hub-orgs-api
- collection_type: open
  name: Docker HUB access-tokens repositories API
  slug: open-docker-hub-repositories-api
- collection_type: open
  name: Docker HUB access-tokens scim API
  slug: open-docker-hub-scim-api
- collection_type: open
  name: Docker HUB API
  slug: open-docker-hub
common:
- group: design
  href: https://artifacts.apis.io/docker-hub/rules/docker-hub-rules.yml
  title: ''
  type: Spectral
  url: rules/docker-hub-rules.yml
- group: design
  href: https://artifacts.apis.io/docker-hub/json-ld/docker-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docker-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/docker-hub/vocabulary/docker-hub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docker-hub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docker-hub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docker-hub/data-model/docker-hub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docker-hub-data-model.yml
- group: design
  href: https://artifacts.apis.io/docker-hub/errors/docker-hub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docker-hub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docker-hub/conformance/docker-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docker-hub-conformance.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/overlays/docker-hub-access-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/docker-hub-access-tokens-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/docker-hub/llms/docker-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docker-hub-llms.txt
- group: auth
  href: https://artifacts.apis.io/docker-hub/well-known/docker-hub-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docker-hub-www-security.txt
- group: agent
  href: https://artifacts.apis.io/docker-hub/well-known/docker-hub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docker-hub-well-known.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/hosts/docker-hub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docker-hub-hosts.yml
- group: build
  href: https://artifacts.apis.io/docker-hub/integrations/docker-hub-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/docker-hub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/vendors/docker-hub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docker-hub-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.docker.com/trust/
- group: start
  title: ''
  type: SignUp
  url: https://app.docker.com/signup
- group: auth
  title: ''
  type: Security
  url: https://hub.docker.com/categories/security
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/docker/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.docker.com/company/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.docker.com/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.docker.com/developers/sdk/
- group: commercial
  href: https://artifacts.apis.io/docker-hub/plans/docker-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docker-hub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docker-hub/rate-limits/docker-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docker-hub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docker-hub/finops/docker-hub-finops.yml
  title: ''
  type: FinOps
  url: finops/docker-hub-finops.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/capabilities/docker-hub-capability-edges.yml
  title: Docker Hub Business Capability Map
  type: CapabilityMap
  url: capabilities/docker-hub-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/docker-hub/agentic-access/docker-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docker-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docker-hub/security/docker-hub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docker-hub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docker-hub/security/docker-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docker-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docker-hub/authentication/docker-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docker-hub-authentication.yml
- group: company
  title: Docker Hub Website
  type: Website
  url: https://hub.docker.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.docker.com/docker-hub/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://docs.docker.com/docker-hub/api/latest/
- group: start
  title: Sign Up
  type: Signup
  url: https://hub.docker.com/signup
- group: commercial
  title: Pricing
  type: Pricing
  url: https://hub.docker.com/pricing
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://docs.docker.com/docker-hub/release-notes/
- group: company
  title: Blog
  type: Blog
  url: https://www.docker.com/blog/
- group: operate
  title: Support
  type: Support
  url: https://www.docker.com/support/
- group: operate
  title: Community Forum
  type: Forums
  url: https://forums.docker.com/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.docker.com/legal/docker-terms-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.docker.com/legal/privacy/
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.docker.com/
- group: build
  title: GitHub
  type: GitHub
  url: https://github.com/docker
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/Docker
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/docker
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/user/dockerrun
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.docker.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/docker-hub/terms/docker-hub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docker-hub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/privacy/docker-hub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docker-hub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docker-hub/eligibility/docker-hub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docker-hub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docker-hub/ai-preferences/docker-hub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docker-hub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docker-hub/data-license/docker-hub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docker-hub-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation pages for Docker Hub API are rendered via JavaScript and do not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.docker.com/docker-hub/api/latest/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Docker Hub is the world’s largest container image registry, offering a cloud‑based platform for developers and organizations to find, store, share, and manage container images. It supports public and private repositories, automated builds, webhooks, and deep integrations with Docker CLI, Docker Desktop, and CI/CD pipelines, enabling seamless image lifecycle management across development, testing, and production environments.
finops:
- has_sources: true
  method: derived
  name: Docker Hub Finops
  primary_unit: user/month (monthly plan)
  service_category: ''
  slug: docker-hub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docker-hub.png
json_schemas:
- name: accessToken
  property_count: 12
  slug: docker-hub-access-token
- name: AuthConfig
  property_count: 4
  slug: docker-hub-auth-config
- name: AuthCreateTokenResponse
  property_count: 1
  slug: docker-hub-auth-create-token-response
- name: bulk_invite
  property_count: 1
  slug: docker-hub-bulk-invite
- name: Config
  property_count: 5
  slug: docker-hub-config
- name: ConfigSpec
  property_count: 3
  slug: docker-hub-config-spec
- name: ContainerConfig
  property_count: 25
  slug: docker-hub-container-config
- name: ContainerSummary
  property_count: 0
  slug: docker-hub-container-summary
- name: createAccessTokenRequest
  property_count: 3
  slug: docker-hub-create-access-token-request
- name: createAccessTokensResponse
  property_count: 12
  slug: docker-hub-create-access-tokens-response
- name: createOrgAccessTokenRequest
  property_count: 4
  slug: docker-hub-create-org-access-token-request
- name: createOrgAccessTokenResponse
  property_count: 8
  slug: docker-hub-create-org-access-token-response
- name: DistributionInspectResponse
  property_count: 2
  slug: docker-hub-distribution-inspect
- name: EndpointSettings
  property_count: 13
  slug: docker-hub-endpoint-settings
- name: getAccessTokensResponse
  property_count: 5
  slug: docker-hub-get-access-tokens-response
- name: GetAuditActionsResponse
  property_count: 1
  slug: docker-hub-get-audit-actions-response
- name: GetAuditLogsResponse
  property_count: 1
  slug: docker-hub-get-audit-logs-response
- name: getOrgAccessTokenResponse
  property_count: 8
  slug: docker-hub-get-org-access-token-response
- name: getOrgAccessTokensResponse
  property_count: 4
  slug: docker-hub-get-org-access-tokens-response
- name: group_member
  property_count: 11
  slug: docker-hub-group-member
- name: HostConfig
  property_count: 65
  slug: docker-hub-host-config
- name: IdResponse
  property_count: 1
  slug: docker-hub-id-response
- name: ImageDeleteResponseItem
  property_count: 2
  slug: docker-hub-image-delete-response-item
- name: Image
  property_count: 19
  slug: docker-hub-image
- name: ImageSummary
  property_count: 10
  slug: docker-hub-image-summary
- name: invite
  property_count: 6
  slug: docker-hub-invite
- name: IPAM
  property_count: 3
  slug: docker-hub-ipam
- name: list_repositories_response
  property_count: 4
  slug: docker-hub-list-repositories-response
- name: Network
  property_count: 13
  slug: docker-hub-network
- name: NetworkSettings
  property_count: 18
  slug: docker-hub-network-settings
- name: Node
  property_count: 8
  slug: docker-hub-node
- name: NodeSpec
  property_count: 4
  slug: docker-hub-node-spec
- name: org_group
  property_count: 5
  slug: docker-hub-org-group
- name: org_member_paginated
  property_count: 4
  slug: docker-hub-org-member-paginated
- name: org_member
  property_count: 18
  slug: docker-hub-org-member
- name: orgSettings
  property_count: 1
  slug: docker-hub-org-settings
- name: patchAccessTokenRequest
  property_count: 2
  slug: docker-hub-patch-access-token-request
- name: patchAccessTokenResponse
  property_count: 12
  slug: docker-hub-patch-access-token-response
- name: Plugin
  property_count: 6
  slug: docker-hub-plugin
- name: PostUsersLoginSuccessResponse
  property_count: 1
  slug: docker-hub-post-users-login-success-response
- name: ProcessConfig
  property_count: 5
  slug: docker-hub-process-config
- name: repo_creation_request
  property_count: 6
  slug: docker-hub-repo-creation-request
- name: RepositoryGroupCreationRequest
  property_count: 2
  slug: docker-hub-repository-group-creation-request
- name: RepositoryGroup
  property_count: 3
  slug: docker-hub-repository-group
- name: repository_info
  property_count: 26
  slug: docker-hub-repository-info
- name: Resources
  property_count: 30
  slug: docker-hub-resources
- name: restricted_images
  property_count: 3
  slug: docker-hub-restricted-images
- name: Secret
  property_count: 5
  slug: docker-hub-secret
- name: SecretSpec
  property_count: 4
  slug: docker-hub-secret-spec
- name: Service
  property_count: 7
  slug: docker-hub-service
- name: ServiceSpec
  property_count: 8
  slug: docker-hub-service-spec
- name: ServiceUpdateResponse
  property_count: 1
  slug: docker-hub-service-update-response
- name: Swarm
  property_count: 8
  slug: docker-hub-swarm
- name: SwarmSpec
  property_count: 8
  slug: docker-hub-swarm-spec
- name: SystemInfo
  property_count: 57
  slug: docker-hub-system-info
- name: Task
  property_count: 13
  slug: docker-hub-task
- name: updateOrgAccessTokenRequest
  property_count: 4
  slug: docker-hub-update-org-access-token-request
- name: updateOrgAccessTokenResponse
  property_count: 8
  slug: docker-hub-update-org-access-token-response
- name: UsersLoginRequest
  property_count: 2
  slug: docker-hub-users-login-request
- name: Users2FALoginRequest
  property_count: 2
  slug: docker-hub-users2-falogin-request
- name: Volume
  property_count: 9
  slug: docker-hub-volume
jsonld:
- class_count: 120
  name: Docker Hub Context
  property_count: 319
  slug: docker-hub-context
layout: provider
modified: '2026-09-16'
name: Docker Hub
nav: Providers
network: true
overview: 'Docker Hub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Access Tokens API, Audit Logs API, Authentication API, and 24 more. Tagged areas include Containers, DevOps, Docker, Registry, and CI/CD.


  The Docker Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Docker Hub''s developer surface includes signup flow, getting-started guide, authentication, documentation, pricing, changelog, engineering blog, and 44 more developer resources.'
plans:
- name: Docker Hub Plans Pricing
  plan_count: 9
  slug: docker-hub-plans-pricing
- name: Docker Hub Price Estimates
  plan_count: 0
  slug: docker-hub-price-estimates
random_paper: 36
rate_limits:
- limit_count: 5
  name: Docker Hub Rate Limits
  slug: docker-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Docker Hub API Rules
  rule_count: 51
  severity_counts:
    error: 30
    hint: 0
    info: 4
    warn: 17
  slug: docker-hub-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 50.6
    discoverability: 80.4
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 37.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/docker-hub/docker-hub-2026-06-20T180106.png
security:
- kind: authentication
  name: Docker Hub Authentication
  slug: docker-hub-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Docker Hub Domain Security
  slug: docker-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Docker Hub Vulnerability Disclosure
  slug: docker-hub-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: docker-hub-manage-access-tokens
  slug: docker-hub-manage-access-tokens
  url: https://artifacts.apis.io/docker-hub/skills/docker-hub-manage-access-tokens.md
- name: docker-hub-push-image
  slug: docker-hub-push-image
  url: https://artifacts.apis.io/docker-hub/skills/docker-hub-push-image.md
slug: docker-hub
tags:
- Containers
- DevOps
- Docker
- Registry
- CI/CD
website: https://hub.docker.com/
---
