---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: half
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
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 4
  name: Docker Agentic Access
  operation_count: 107
  slug: docker-agentic-access
  summary_line: 107 operations · 62 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: /v1.54
  baseurl_source: spec
  description: Configs are application configurations that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Config API
  phrasing_intents:
  - id: ConfigList
    intent: List configs
    question: Which configs are available in my swarm?
  - id: ConfigCreate
    intent: Create a config
    question: How do I create a config for a service to read?
  - id: ConfigInspect
    intent: Inspect a config
    question: What data does a given config contain?
  - id: ConfigDelete
    intent: Delete a config
    question: How do I remove a config?
  - id: ConfigUpdate
    intent: Update a config
    question: How do I change the data in an existing config?
  phrasing_ops: 5
  slug: docker-config-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Create and manage containers.
  name: Docker Container API
  phrasing_intents:
  - id: ContainerList
    intent: List containers
    question: Which containers are running on my Docker host?
  - id: ContainerCreate
    intent: Create a container
    question: How do I create a container from an image?
  - id: ContainerInspect
    intent: Inspect a container
    question: What are the details of a container, like its IP and status?
  - id: ContainerTop
    intent: List processes in a container
    question: Which processes are running inside a container?
  - id: ContainerLogs
    intent: Get a container's logs
    question: Where can I read the output of a container?
  - id: ContainerChanges
    intent: See changes to a container's filesystem
    question: What files were added, changed or deleted in a container?
  - id: ContainerExport
    intent: Export a container's filesystem
    question: Can I export a container's filesystem as a tarball?
  - id: ContainerStats
    intent: Get a container's resource usage
    question: How much CPU and memory is a container using?
  phrasing_ops: 25
  slug: docker-container-api
- baseURL: /v1.54
  baseurl_source: spec
  description: The Distribution API from Docker — 1 operation(s) for distribution.
  name: Docker Distribution API
  phrasing_intents:
  - id: DistributionInspect
    intent: Get image manifest list information from the registry
    question: What digest and platform information does the registry have for an image?
  phrasing_ops: 1
  slug: docker-distribution-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Run new commands inside running containers. Refer to the [command-line reference](https://docs.docker.com/engine/reference/commandline/exec/) for more information. To exec a command in a container, yo
  name: Docker Exec API
  phrasing_intents:
  - id: ContainerExec
    intent: Run a command inside a container
    question: How do I run a shell command inside a running container?
  - id: ExecStart
    intent: Start a command running inside a container
    question: How do I start a command I set up inside a container?
  - id: ExecResize
    intent: Resize the TTY of a container command
    question: How do I resize the terminal window of a command running in a container?
  - id: ExecInspect
    intent: Inspect a command running in a container
    question: What state is a command running inside a container in?
  phrasing_ops: 4
  slug: docker-exec-api
- baseURL: /v1.54
  baseurl_source: spec
  description: The Image API from Docker — 15 operation(s) for image.
  name: Docker Image API
  phrasing_intents:
  - id: ImageList
    intent: List images on the Docker daemon
    question: Which images are sitting on my Docker daemon right now?
  - id: ImageBuild
    intent: Build an image from a Dockerfile
    question: How do I build an image from a Dockerfile in a tar archive?
  - id: BuildPrune
    intent: Delete build cache
    question: How do I clean up the builder cache to free disk space?
  - id: ImageCreate
    intent: Pull or import an image
    question: How do I pull an image from a registry?
  - id: ImageInspect
    intent: Inspect an image
    question: What are the details of a specific image on the daemon?
  - id: ImageHistory
    intent: Show an image's layer history
    question: Which Dockerfile instructions built up this image?
  - id: ImagePush
    intent: Push an image to a registry
    question: How do I push an image to a private registry?
  - id: ImageTag
    intent: Tag an image
    question: How do I retag an image with a different repository name?
  phrasing_ops: 15
  slug: docker-image-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Networks are user-defined networks that containers can be attached to. See the [networking documentation](https://docs.docker.com/network/) for more information.
  name: Docker Network API
  phrasing_intents:
  - id: NetworkList
    intent: List Docker networks
    question: Which Docker networks exist on my host?
  - id: NetworkInspect
    intent: Inspect a Docker network
    question: What are the details of a particular Docker network?
  - id: NetworkDelete
    intent: Remove a Docker network
    question: How do I delete a Docker network I no longer use?
  - id: NetworkCreate
    intent: Create a Docker network
    question: How do I create a new Docker network?
  - id: NetworkConnect
    intent: Connect a container to a network
    question: How do I attach a container to a network?
  - id: NetworkDisconnect
    intent: Disconnect a container from a network
    question: How do I detach a container from a network?
  - id: NetworkPrune
    intent: Delete unused networks
    question: How do I clean up networks that are no longer used?
  phrasing_ops: 7
  slug: docker-network-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Nodes are instances of the Engine participating in a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Node API
  phrasing_intents:
  - id: NodeList
    intent: List nodes in the swarm
    question: Which nodes are in my Docker Swarm cluster?
  - id: NodeInspect
    intent: Inspect a swarm node
    question: What is the role and status of a specific node?
  - id: NodeDelete
    intent: Remove a node from the swarm
    question: How do I remove a node from the swarm?
  - id: NodeUpdate
    intent: Update a swarm node
    question: How do I change a node's role or availability?
  phrasing_ops: 4
  slug: docker-node-api
- baseURL: /v1.54
  baseurl_source: spec
  description: The Plugin API from Docker — 11 operation(s) for plugin.
  name: Docker Plugin API
  phrasing_intents:
  - id: PluginList
    intent: List installed plugins
    question: Which plugins are installed on my Docker host?
  - id: GetPluginPrivileges
    intent: Get a plugin's privileges
    question: What privileges does a plugin need to run?
  - id: PluginPull
    intent: Install a plugin
    question: How do I install a plugin from a registry?
  - id: PluginInspect
    intent: Inspect a plugin
    question: How do I see the details of an installed plugin?
  - id: PluginDelete
    intent: Remove a plugin
    question: How do I uninstall a plugin?
  - id: PluginEnable
    intent: Enable a plugin
    question: How do I turn on a plugin after installing it?
  - id: PluginDisable
    intent: Disable a plugin
    question: How do I stop a plugin from running?
  - id: PluginUpgrade
    intent: Upgrade a plugin
    question: How do I upgrade an existing plugin to a newer version?
  phrasing_ops: 11
  slug: docker-plugin-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Secrets are sensitive data that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Secret API
  phrasing_intents:
  - id: SecretList
    intent: List secrets
    question: Which secrets are defined in my swarm?
  - id: SecretCreate
    intent: Create a secret
    question: How do I store a password as a secret for my services?
  - id: SecretInspect
    intent: Inspect a secret
    question: What data is stored in a particular secret?
  - id: SecretDelete
    intent: Delete a secret
    question: How do I remove a secret I no longer use?
  - id: SecretUpdate
    intent: Update a secret
    question: How do I rotate the data in an existing secret?
  phrasing_ops: 5
  slug: docker-secret-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Services are the definitions of tasks to run on a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Service API
  phrasing_intents:
  - id: ServiceList
    intent: List services
    question: Which services are running on my swarm?
  - id: ServiceCreate
    intent: Create a service
    question: How do I deploy a new service to my swarm?
  - id: ServiceInspect
    intent: Inspect a service
    question: What is the current spec of a service?
  - id: ServiceDelete
    intent: Delete a service
    question: How do I remove a service from my swarm?
  - id: ServiceUpdate
    intent: Update a service
    question: How do I scale a service or change its update strategy?
  - id: ServiceLogs
    intent: Get a service's logs
    question: How do I stream the logs of a service?
  phrasing_ops: 6
  slug: docker-service-api
- baseURL: /v1.54
  baseurl_source: spec
  description: The Session API from Docker — 1 operation(s) for session.
  name: Docker Session API
  phrasing_intents:
  - id: Session
    intent: Start an interactive session with the server
    question: How do I start an interactive session with the Docker daemon?
  phrasing_ops: 1
  slug: docker-session-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Engines can be clustered together in a swarm. Refer to the [swarm mode documentation](https://docs.docker.com/engine/swarm/) for more information.
  name: Docker Swarm API
  phrasing_intents:
  - id: SwarmInspect
    intent: Inspect the swarm
    question: Is my swarm initialized and what are its settings?
  - id: SwarmInit
    intent: Initialize a new swarm
    question: How do I turn a single Docker engine into a swarm cluster?
  - id: SwarmJoin
    intent: Join an existing swarm
    question: How do I add a worker node to an existing swarm?
  - id: SwarmLeave
    intent: Leave the swarm
    question: How do I remove a node from a swarm?
  - id: SwarmUpdate
    intent: Update the swarm configuration
    question: How do I change the swarm's orchestration or Raft settings?
  - id: SwarmUnlockkey
    intent: Get the swarm unlock key
    question: What is the unlock key for a locked swarm manager?
  - id: SwarmUnlock
    intent: Unlock a locked swarm manager
    question: How do I unlock a swarm manager that is locked?
  phrasing_ops: 7
  slug: docker-swarm-api
- baseURL: /v1.54
  baseurl_source: spec
  description: The System API from Docker — 6 operation(s) for system.
  name: Docker System API
  phrasing_intents:
  - id: SystemAuth
    intent: Check registry credentials
    question: How do I validate my credentials against a registry before pulling images?
  - id: SystemInfo
    intent: Get Docker system information
    question: What version of Docker is running and what's the system it runs on?
  - id: SystemVersion
    intent: Get the Docker version
    question: Which version of Docker is installed on my host?
  - id: SystemPing
    intent: Ping the Docker daemon
    question: Is the Docker daemon up and reachable?
  - id: SystemPingHead
    intent: Ping the Docker daemon with a HEAD request
    question: Can I check the Docker daemon is up with a HEAD request?
  - id: SystemEvents
    intent: Stream Docker events
    question: How do I stream real-time events from the Docker daemon?
  - id: SystemDataUsage
    intent: Get disk usage for containers, images and volumes
    question: How much disk space are containers, images and volumes using?
  phrasing_ops: 7
  slug: docker-system-api
- baseURL: /v1.54
  baseurl_source: spec
  description: A task is a container running on a swarm. It is the atomic scheduling unit of swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Task API
  phrasing_intents:
  - id: TaskList
    intent: List tasks
    question: Which tasks are running on my swarm?
  - id: TaskInspect
    intent: Inspect a task
    question: What state is a particular task in?
  - id: TaskLogs
    intent: Get a task's logs
    question: How do I read the stdout and stderr of a task?
  phrasing_ops: 3
  slug: docker-task-api
- baseURL: /v1.54
  baseurl_source: spec
  description: Create and manage persistent storage that can be attached to containers.
  name: Docker Volume API
  phrasing_intents:
  - id: VolumeList
    intent: List volumes
    question: Which volumes exist on my Docker host?
  - id: VolumeCreate
    intent: Create a volume
    question: How do I create a named volume for containers?
  - id: VolumeInspect
    intent: Inspect a volume
    question: What driver and mount point does a volume use?
  - id: VolumeUpdate
    intent: Update a Swarm cluster volume
    question: How do I change the spec of a Swarm cluster volume?
  - id: VolumeDelete
    intent: Remove a volume
    question: How do I remove a volume that containers no longer use?
  - id: VolumePrune
    intent: Remove unused volumes
    question: How do I clean up volumes that aren't used by any container?
  phrasing_ops: 6
  slug: docker-volume-api
arazzos:
- description: Check registry credentials, build an image from a build context, tag it for a registry, and push it.
  name: Docker Build, Tag, and Push an Image
  slug: docker-build-and-push-image-workflow
- description: Pause a running container, commit its filesystem to a new image, unpause it, and tag the snapshot for a registry.
  name: Docker Snapshot a Running Container as an Image
  slug: docker-commit-container-to-image-workflow
- description: Confirm the node is in a swarm, create a secret, deploy a replicated service that mounts it, and watch the tasks converge.
  name: Docker Deploy a Replicated Swarm Service with a Secret
  slug: docker-deploy-swarm-service-workflow
- description: Confirm a container is running, create an exec instance, start it, and read back the command exit code.
  name: Docker Run a Command Inside a Running Container
  slug: docker-exec-command-in-container-workflow
- description: Read the privileges a plugin demands, install it with those privileges acknowledged, enable it, and confirm it is running.
  name: Docker Review Privileges and Install a Plugin
  slug: docker-install-plugin-workflow
- description: Create a user-defined bridge network, create a container, connect it with an alias, start it, and verify the attachment.
  name: Docker Create a Network and Attach a Container
  slug: docker-provision-network-workflow
- description: Create a named volume, create a container that binds it to a mount path, start the container, and confirm the volume is in use.
  name: Docker Create a Volume and Mount It Into a Container
  slug: docker-provision-volume-workflow
- description: Measure disk usage, prune stopped containers, dangling images, unused volumes and networks, and the build cache, then measure again.
  name: Docker Reclaim Disk Space on a Host
  slug: docker-reclaim-disk-space-workflow
- description: Read a service's current version, update it to a new image, watch the tasks reconverge, and tail the service logs.
  name: Docker Roll a Swarm Service Onto a New Image
  slug: docker-rolling-update-service-workflow
- description: Pull an image from a registry, create a container from it, start it, and read back its running state.
  name: Docker Pull an Image and Run a Container
  slug: docker-run-container-workflow
- description: Search the registry for an official image, pull it, then inspect its metadata and layer history before use.
  name: Docker Search, Pull, and Vet an Image
  slug: docker-search-and-pull-image-workflow
- description: Find a container by name, stop it gracefully, wait for it to exit, and remove it with its anonymous volumes.
  name: Docker Stop and Remove a Container
  slug: docker-stop-and-remove-container-workflow
- description: Gather the full diagnostic picture for a container — state, logs, processes, resource stats, and filesystem drift.
  name: Docker Troubleshoot a Failing Container
  slug: docker-troubleshoot-container-workflow
artifact_total: 54
collections:
- collection_type: open
  name: Docker Engine Config API
  slug: open-docker-config-api
- collection_type: open
  name: Docker Engine Config Container API
  slug: open-docker-container-api
- collection_type: open
  name: Docker Engine Config Distribution API
  slug: open-docker-distribution-api
- collection_type: open
  name: Docker Engine Config Exec API
  slug: open-docker-exec-api
- collection_type: open
  name: Docker Engine Config Image API
  slug: open-docker-image-api
- collection_type: open
  name: Docker Engine Config Network API
  slug: open-docker-network-api
- collection_type: open
  name: Docker Engine Config Node API
  slug: open-docker-node-api
- collection_type: open
  name: Docker Engine Config Plugin API
  slug: open-docker-plugin-api
- collection_type: open
  name: Docker Engine Config Secret API
  slug: open-docker-secret-api
- collection_type: open
  name: Docker Engine Config Service API
  slug: open-docker-service-api
- collection_type: open
  name: Docker Engine Config Session API
  slug: open-docker-session-api
- collection_type: open
  name: Docker Engine Config Swarm API
  slug: open-docker-swarm-api
- collection_type: open
  name: Docker Engine Config System API
  slug: open-docker-system-api
- collection_type: open
  name: Docker Engine Config Task API
  slug: open-docker-task-api
- collection_type: open
  name: Docker Engine Config Volume API
  slug: open-docker-volume-api
- collection_type: open
  name: Docker Engine API
  slug: open-docker
common:
- group: agent
  href: https://artifacts.apis.io/docker/mcp/docker-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/docker-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/docker/plans/docker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docker/rate-limits/docker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docker/finops/docker-finops.yml
  title: ''
  type: FinOps
  url: finops/docker-finops.yml
- group: other
  href: https://artifacts.apis.io/docker/capabilities/docker-capability-edges.yml
  title: Docker Business Capability Map
  type: CapabilityMap
  url: capabilities/docker-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/docker/agentic-access/docker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docker/security/docker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docker-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docker/security/docker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docker-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docker
- group: company
  title: ''
  type: Website
  url: https://www.docker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.docker.com/
- group: company
  title: ''
  type: Blog
  url: https://www.docker.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docker
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docker.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://hub.docker.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://www.dockerstatus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docker.com/legal/docker-terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docker.com/legal/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/docker
- group: build
  title: ''
  type: Integrations
  url: https://www.docker.com/partners/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/docker/mcp-gateway
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.docker.com/llms.txt
- group: build
  href: https://artifacts.apis.io/docker/packages/docker-packages.yml
  title: ''
  type: Packages
  url: packages/docker-packages.yml
- group: agent
  href: https://artifacts.apis.io/docker/well-known/docker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docker-well-known.yml
- group: auth
  href: https://artifacts.apis.io/docker/well-known/docker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docker-security.txt
- group: agent
  href: https://artifacts.apis.io/docker/mcp/docker-mcp.yml
  title: Docker MCP (artifact)
  type: MCPServer
  url: mcp/docker-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docker/llms/docker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docker-llms.txt
- group: other
  href: https://artifacts.apis.io/docker/overlays/docker-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/docker-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/docker/conformance/docker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docker-conformance.yml
- group: design
  href: https://artifacts.apis.io/docker/errors/docker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docker/lifecycle/docker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docker/conventions/docker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docker-conventions.yml
- group: operate
  href: https://artifacts.apis.io/docker/changelog/docker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docker-changelog.yml
- group: build
  href: https://artifacts.apis.io/docker/cli/docker-cli.yml
  title: ''
  type: CLI
  url: cli/docker-cli.yml
- group: design
  href: https://artifacts.apis.io/docker/data-model/docker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docker-data-model.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-run-container-workflow.yml
  title: Docker Pull an Image and Run a Container
  type: Arazzo
  url: arazzo/docker-run-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-stop-and-remove-container-workflow.yml
  title: Docker Stop and Remove a Container
  type: Arazzo
  url: arazzo/docker-stop-and-remove-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-build-and-push-image-workflow.yml
  title: Docker Build, Tag, and Push an Image
  type: Arazzo
  url: arazzo/docker-build-and-push-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-exec-command-in-container-workflow.yml
  title: Docker Run a Command Inside a Running Container
  type: Arazzo
  url: arazzo/docker-exec-command-in-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-troubleshoot-container-workflow.yml
  title: Docker Troubleshoot a Failing Container
  type: Arazzo
  url: arazzo/docker-troubleshoot-container-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-search-and-pull-image-workflow.yml
  title: Docker Search, Pull, and Vet an Image
  type: Arazzo
  url: arazzo/docker-search-and-pull-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-provision-network-workflow.yml
  title: Docker Create a Network and Attach a Container
  type: Arazzo
  url: arazzo/docker-provision-network-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-provision-volume-workflow.yml
  title: Docker Create a Volume and Mount It Into a Container
  type: Arazzo
  url: arazzo/docker-provision-volume-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-deploy-swarm-service-workflow.yml
  title: Docker Deploy a Replicated Swarm Service with a Secret
  type: Arazzo
  url: arazzo/docker-deploy-swarm-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-rolling-update-service-workflow.yml
  title: Docker Roll a Swarm Service Onto a New Image
  type: Arazzo
  url: arazzo/docker-rolling-update-service-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-reclaim-disk-space-workflow.yml
  title: Docker Reclaim Disk Space on a Host
  type: Arazzo
  url: arazzo/docker-reclaim-disk-space-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-commit-container-to-image-workflow.yml
  title: Docker Snapshot a Running Container as an Image
  type: Arazzo
  url: arazzo/docker-commit-container-to-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/docker/arazzo/docker-install-plugin-workflow.yml
  title: Docker Review Privileges and Install a Plugin
  type: Arazzo
  url: arazzo/docker-install-plugin-workflow.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/docker/docs/blob/63cc3634e3a27ecb0cfdecba216fa74bf1fdceec/hack/api-docs/validation/rules.yaml
- group: commercial
  href: https://artifacts.apis.io/docker/terms/docker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docker/privacy/docker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docker/eligibility/docker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docker-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docker/ai-preferences/docker-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docker-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docker/data-license/docker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docker-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docker/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docker/docker-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docker/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docker/docker-agent-action
created: '2025-06-05'
description: Docker is a platform for developers and sysadmins to build, share, and run applications in containers, packaging code and dependencies together for consistent deployment across environments.
finops:
- has_sources: true
  method: derived
  name: Docker Finops
  primary_unit: user/month (monthly plan)
  service_category: ''
  slug: docker-finops
  template: false
image: https://www.docker.com/sites/default/files/d8/2019-07/docker-logo-blue.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: 'Docker publishes first-party MCP infrastructure: the Docker MCP Gateway (a `docker mcp` CLI plugin that runs, secures, and orchestrates MCP servers as containers), the Docker MCP Catalog (200+ verifie'
  name: Docker MCP (artifact)
  slug: docker-mcp-artifact
modified: '2026-06-20'
name: Docker
nav: Providers
network: true
overview: 'Docker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Config API, Container API, Distribution API, and 12 more. Tagged areas include Cloud, Containers, Developer Tools, DevOps, and Infrastructure.


  The Docker catalog on APIs.io includes 1 Spectral governance ruleset.


  Docker''s developer surface includes documentation, engineering blog, pricing, signup flow, changelog, CLI, and 52 more developer resources.'
plans:
- name: Docker Plans Pricing
  plan_count: 9
  slug: docker-plans-pricing
- name: Docker Price Estimates
  plan_count: 0
  slug: docker-price-estimates
random_paper: 32
rate_limits:
- limit_count: 5
  name: Docker Rate Limits
  slug: docker-rate-limits
rules:
- authorship: provider
  effective_rule_count: 3
  extends: []
  name: Docker — docs rules
  rule_count: 3
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 0
  slug: docker-docs-spectral-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.07
  coverage:
    artifact_dirs: 37
    catalog_earned: 55.0
    catalog_earned_first_party: 22.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 34.8
    contract_quality: 47.7
    developer_ergonomics: 38.8
    discoverability: 58.3
    operational_transparency: 50.0
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/docker/docker-2026-06-20T180111.png
security:
- kind: domain-security
  name: Docker Domain Security
  slug: docker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Docker Vulnerability Disclosure
  slug: docker-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: docker
tags:
- Cloud
- Containers
- Developer Tools
- DevOps
- Infrastructure
- Microservices
- Docker
website: https://www.docker.com/
---
