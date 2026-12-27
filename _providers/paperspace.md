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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 2
  name: Paperspace Agentic Access
  operation_count: 113
  slug: paperspace-agentic-access
  summary_line: 113 operations · 62 acting · 2 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: Container-as-a-service deployments that run user-provided images on Paperspace GPU machines with a managed endpoint, autoscaling, rolling updates, runs, metrics, logs, and revision history. Includes t
  name: Paperspace Deployments API
  phrasing_intents:
  - id: deployments-get
    intent: Get a deployment's configuration
    question: What image and machine type is a deployment configured with?
  - id: deployments-delete
    intent: Delete a deployment
    question: How do I remove a deployment I no longer need?
  - id: deployments-list
    intent: List deployments for my team
    question: Which deployments does my team have running?
  - id: deployments-upsert
    intent: Create or restart a deployment
    question: How do I deploy a new container image to Paperspace?
  - id: deploymentRuns-get
    intent: List a deployment's active runs
    question: Which runs of a deployment are currently active?
  - id: deploymentMetrics-get
    intent: Get performance metrics for a deployment
    question: How is a deployment performing over time?
  - id: deploymentLogs-list
    intent: Get logs for a deployment
    question: How do I read the log output of a running deployment?
  - id: deploymentHistory-list
    intent: Get a deployment's configuration change history
    question: What changes have been made to a deployment's configuration?
  phrasing_ops: 9
  slug: paperspace-deployments-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: Projects are the top-level organizing container in Paperspace. The Projects API covers project lifecycle, activity feeds, collaborator management, project-scoped secrets, tags, and model linkage.
  name: Paperspace Projects API
  phrasing_intents:
  - id: projects-create
    intent: Create a project
    question: How do I create a new project?
  - id: projects-list
    intent: List projects
    question: Which projects do I have in Paperspace?
  - id: projects-get
    intent: Get a project
    question: What are the details of one project?
  - id: projects-update
    intent: Update a project
    question: Can I rename a project?
  - id: projects-delete
    intent: Delete a project
    question: How do I delete a project?
  - id: projectModels-list
    intent: List a project's models
    question: Which models are in a project?
  - id: projectModels-add
    intent: Add a model to a project
    question: How do I attach an existing model to a project?
  - id: projectModels-remove
    intent: Remove a model from a project
    question: How do I detach a model from a project?
  phrasing_ops: 8
  slug: paperspace-projects-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: Manage container registry credentials used by Paperspace Deployments to pull private images, including a test-connection endpoint that verifies the configured credentials.
  name: Paperspace Container Registries API
  phrasing_intents:
  - id: containerRegistries-create
    intent: Add a private image registry
    question: How do I let deployments pull images from a private registry?
  - id: containerRegistries-list
    intent: List private image registries
    question: Which container registries does my team have configured for deployments?
  - id: containerRegistries-get
    intent: Get a private image registry
    question: What URL and credentials are stored for one registry?
  - id: containerRegistries-update
    intent: Update a private image registry
    question: Can I change the password on an existing registry?
  - id: containerRegistries-delete
    intent: Delete a private image registry
    question: How do I remove a registry we no longer use?
  - id: containerRegistries-testConnection
    intent: Test a registry's connection
    question: Can I check that a registry's credentials still work?
  phrasing_ops: 6
  slug: paperspace-container-registries-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  conformant_ops: 0
  description: The Authentication API from Paperspace — 1 operation(s) for authentication.
  name: Paperspace Authentication API
  phrasing_intents:
  - id: auth-session
    intent: Get the current session
    question: Which user is currently logged in to my Paperspace account?
  phrasing_ops: 1
  slug: paperspace-authentication-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Custom Templates API from Paperspace — 2 operation(s) for custom templates.
  name: Paperspace Custom Templates API
  phrasing_intents:
  - id: customTemplates-get
    intent: Get a custom template
    question: What is the name and note of one custom template?
  - id: customTemplates-update
    intent: Update a custom template
    question: Can I rename an existing custom template?
  - id: customTemplates-delete
    intent: Delete a custom template
    question: How do I delete a custom template I no longer use?
  - id: customTemplates-list
    intent: List custom machine templates
    question: Which custom templates have I saved for my Paperspace team?
  - id: customTemplates-create
    intent: Create a custom template from a machine
    question: How do I save a machine as a custom template?
  phrasing_ops: 5
  slug: paperspace-custom-templates-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: Region/availability lookups for machine types.
  name: Paperspace Machine Types API
  phrasing_intents:
  - id: machineAvailability-list
    intent: Check machine availability in a region
    question: Is a particular machine type available in a region?
  phrasing_ops: 1
  slug: paperspace-machine-types-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  conformant_ops: 0
  description: The OS Templates API from Paperspace — 1 operation(s) for os templates.
  name: Paperspace OS Templates API
  phrasing_intents:
  - id: osTemplates-list
    intent: List operating system templates
    question: Which base OS templates can I launch a machine from?
  phrasing_ops: 1
  slug: paperspace-os-templates-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Private Networks API from Paperspace — 2 operation(s) for private networks.
  name: Paperspace Private Networks API
  phrasing_intents:
  - id: privateNetworks-get
    intent: Get a private network
    question: What CIDR and status does a private network have?
  - id: privateNetworks-update
    intent: Rename a private network
    question: Can I rename an existing private network?
  - id: privateNetworks-delete
    intent: Delete a private network
    question: How do I delete a private network?
  - id: privateNetworks-list
    intent: List private networks
    question: Which private networks exist in my team?
  - id: privateNetworks-create
    intent: Create a private network
    question: How do I create a private network in a region?
  phrasing_ops: 5
  slug: paperspace-private-networks-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Public IPs API from Paperspace — 2 operation(s) for public ips.
  name: Paperspace Public IPs API
  phrasing_intents:
  - id: publicIps-list
    intent: List public IP addresses
    question: Which public IP addresses has my team claimed?
  - id: publicIps-claim
    intent: Claim a public IP address
    question: How do I get a new public IP for my team?
  - id: publicIps-assign
    intent: Assign a public IP to a machine
    question: How do I give a public IP to one of my machines?
  - id: publicIps-release
    intent: Release a public IP back to the pool
    question: How do I return a public IP so it can be reused?
  phrasing_ops: 4
  slug: paperspace-public-ips-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Shared Drives API from Paperspace — 2 operation(s) for shared drives.
  name: Paperspace Shared Drives API
  phrasing_intents:
  - id: sharedDrives-get
    intent: Get a shared drive
    question: How do I look up one shared drive by ID?
  - id: sharedDrives-update
    intent: Resize or rename a shared drive
    question: Can I resize an existing shared drive?
  - id: sharedDrives-delete
    intent: Delete a shared drive
    question: How do I delete a shared drive?
  - id: sharedDrives-list
    intent: List shared drives
    question: Which shared drives exist for my team?
  - id: sharedDrives-create
    intent: Create a shared drive
    question: How do I create a shared drive for a private network?
  phrasing_ops: 5
  slug: paperspace-shared-drives-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Snapshots API from Paperspace — 3 operation(s) for snapshots.
  name: Paperspace Snapshots API
  phrasing_intents:
  - id: snapshots-get
    intent: Get a snapshot
    question: What are the details of one snapshot?
  - id: snapshots-update
    intent: Rename or retag a snapshot
    question: Can I rename an existing snapshot?
  - id: snapshots-delete
    intent: Delete a snapshot
    question: How do I delete a snapshot I no longer need?
  - id: snapshots-list
    intent: List machine snapshots
    question: Which snapshots exist for one of my machines?
  - id: snapshots-create
    intent: Create a snapshot of a machine
    question: How do I take a snapshot of a machine before I make changes?
  - id: snapshots-restore
    intent: Restore a machine from a snapshot
    question: How do I roll a machine back to an earlier snapshot?
  phrasing_ops: 6
  slug: paperspace-snapshots-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Startup Scripts API from Paperspace — 4 operation(s) for startup scripts.
  name: Paperspace Startup Scripts API
  phrasing_intents:
  - id: startupScripts-get
    intent: Get a startup script
    question: What script and settings does a specific startup script contain?
  - id: startupScripts-update
    intent: Update a startup script
    question: Can I change the script or name of an existing startup script?
  - id: startupScripts-delete
    intent: Delete a startup script
    question: How do I remove a startup script I no longer use?
  - id: startupScripts-list
    intent: List startup scripts
    question: Which startup scripts are available to run on my machines?
  - id: startupScripts-create
    intent: Create a startup script
    question: How do I add a new bash script that runs at first boot?
  - id: startupScripts-assign
    intent: Assign a startup script to a machine
    question: How do I run a startup script on a specific machine?
  - id: startupScripts-unassign
    intent: Unassign a startup script from a machine
    question: How do I stop a startup script from running on a machine?
  phrasing_ops: 7
  slug: paperspace-startup-scripts-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: spec
  description: The Tags API from Paperspace — 1 operation(s) for tags.
  name: Paperspace Tags API
  phrasing_intents:
  - id: projectTags-list
    intent: List a project's tags
    question: Which tags are applied to my Paperspace project?
  - id: projectTags-add
    intent: Add a tag to a project
    question: How do I tag a project for cost tracking?
  - id: projectTags-remove
    intent: Remove a tag from a project
    question: How do I remove a tag from a project?
  phrasing_ops: 3
  slug: paperspace-tags-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Dataset API from Paperspace, for dataset.
  name: Paperspace Dataset API
  slug: paperspace-dataset-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Machine API from Paperspace, for machine.
  name: Paperspace Machine API
  slug: paperspace-machine-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Model API from Paperspace, for model.
  name: Paperspace Model API
  slug: paperspace-model-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Storage API from Paperspace, for storage.
  name: Paperspace Storage API
  slug: paperspace-storage-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Teams API from Paperspace, for teams.
  name: Paperspace Teams API
  slug: paperspace-teams-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Users API from Paperspace, for users.
  name: Paperspace Users API
  slug: paperspace-users-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Versions API from Paperspace, for versions.
  name: Paperspace Versions API
  slug: paperspace-versions-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Activity API from Paperspace, for activity.
  name: Paperspace Activity API
  phrasing_intents:
  - id: listProjectActivity
    intent: List a project's activity events
    question: What has happened on my project recently?
  phrasing_ops: 1
  slug: paperspace-activity-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Collaborators API from Paperspace, for collaborators.
  name: Paperspace Collaborators API
  phrasing_intents:
  - id: listProjectCollaborators
    intent: List a project's collaborators
    question: Who has access to a Paperspace project?
  - id: addProjectCollaborator
    intent: Add a collaborator to a project
    question: How do I give someone access to a project?
  - id: removeProjectCollaborator
    intent: Remove a collaborator from a project
    question: How do I revoke someone's access to a project?
  phrasing_ops: 3
  slug: paperspace-collaborators-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Dataset Versions API from Paperspace, for dataset versions.
  name: Paperspace Dataset Versions API
  phrasing_intents:
  - id: listDatasetVersions
    intent: List versions of a dataset
    question: What versions exist for a dataset?
  - id: createDatasetVersion
    intent: Create a new dataset version
    question: How do I add a new version to a dataset?
  - id: getDatasetVersion
    intent: Get a dataset version
    question: What metadata is stored on one dataset version?
  - id: updateDatasetVersion
    intent: Update a dataset version's message
    question: Can I change the message on an existing dataset version?
  - id: deleteDatasetVersion
    intent: Delete a dataset version
    question: How do I remove an old version from a dataset?
  phrasing_ops: 5
  slug: paperspace-dataset-versions-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Datasets API from Paperspace, for datasets.
  name: Paperspace Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List the team's datasets
    question: Which datasets are available to my team?
  - id: createDataset
    intent: Create a dataset
    question: How do I create a new dataset for my team?
  - id: getDataset
    intent: Get a dataset
    question: What are the details of one dataset?
  - id: updateDataset
    intent: Update a dataset's metadata
    question: Can I rename an existing dataset?
  - id: deleteDataset
    intent: Delete a dataset and its versions
    question: How do I delete a dataset I no longer need?
  phrasing_ops: 5
  slug: paperspace-datasets-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: Team-member access grants on individual machines.
  name: Paperspace Machine Access API
  phrasing_intents:
  - id: listMachineAccessors
    intent: List who has access to a machine
    question: Who on my team has been granted access to a machine?
  - id: grantMachineAccess
    intent: Grant a team member access to a machine
    question: How do I give a teammate access to a machine?
  - id: getMachineAccessor
    intent: Get one user's access to a machine
    question: What access level does a specific user have on a machine?
  - id: revokeMachineAccess
    intent: Revoke a user's access to a machine
    question: How do I take away a teammate's access to a machine?
  phrasing_ops: 4
  slug: paperspace-machine-access-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: Machine-event history stream.
  name: Paperspace Machine Events API
  phrasing_intents:
  - id: listMachineEvents
    intent: List machine events
    question: What happened on my team's machines recently?
  - id: getMachineEvent
    intent: Get a machine event
    question: What does one machine event record contain?
  phrasing_ops: 2
  slug: paperspace-machine-events-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: Virtual machine lifecycle and metadata.
  name: Paperspace Machines API
  phrasing_intents:
  - id: listMachines
    intent: List my team's machines
    question: Which machines does my team have running?
  - id: createMachine
    intent: Provision a new machine
    question: How do I spin up a new machine in a specific region?
  - id: getMachine
    intent: Get a machine
    question: What are the details of one machine?
  - id: updateMachine
    intent: Update a machine
    question: Can I rename a machine or change its auto-shutdown timeout?
  - id: deleteMachine
    intent: Delete a machine
    question: How do I delete a machine and release its resources?
  - id: startMachine
    intent: Start a stopped machine
    question: How do I start a machine that's stopped?
  - id: stopMachine
    intent: Stop a running machine
    question: How do I stop a machine without deleting it?
  - id: restartMachine
    intent: Restart a machine
    question: How do I reboot a machine?
  phrasing_ops: 9
  slug: paperspace-machines-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Models API from Paperspace, for models.
  name: Paperspace Models API
  phrasing_intents:
  - id: listModels
    intent: List models in the registry
    question: Which models are registered in our Gradient model registry?
  - id: createModel
    intent: Register a new model
    question: How do I register a new model with the Gradient model registry?
  - id: getModel
    intent: Get a model by ID
    question: What type and URL does a specific model have?
  - id: deleteModel
    intent: Delete a model
    question: How do I remove a model from the registry?
  phrasing_ops: 4
  slug: paperspace-models-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Secrets API from Paperspace, for secrets.
  name: Paperspace Secrets API
  phrasing_intents:
  - id: listProjectSecrets
    intent: List a project's secrets
    question: Which secrets are configured for my project?
  - id: createProjectSecret
    intent: Create a secret for a project
    question: How do I add a new secret to a project?
  - id: getProjectSecret
    intent: Get a project secret's details
    question: What type of secret is stored under a given name in a project?
  - id: updateProjectSecret
    intent: Update a project secret's value
    question: How do I rotate the value of an existing project secret?
  - id: deleteProjectSecret
    intent: Delete a project secret
    question: How do I remove a secret from a project?
  phrasing_ops: 5
  slug: paperspace-secrets-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Storage Providers API from Paperspace, for storage providers.
  name: Paperspace Storage Providers API
  phrasing_intents:
  - id: listStorageProviders
    intent: List external storage providers
    question: Which cloud buckets are configured as external storage providers for my team?
  - id: createStorageProvider
    intent: Add an external storage provider
    question: How do I connect a new S3 bucket as a storage provider?
  - id: getStorageProvider
    intent: Get a storage provider
    question: What bucket and type does a particular storage provider use?
  - id: updateStorageProvider
    intent: Update a storage provider
    question: How do I change the access key on an existing storage provider?
  - id: deleteStorageProvider
    intent: Delete a storage provider
    question: How do I remove a storage provider I no longer use?
  - id: getStorageUtilization
    intent: Break down team storage usage
    question: How much storage is used by datasets, models and notebooks?
  phrasing_ops: 6
  slug: paperspace-storage-providers-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Team Members API from Paperspace, for team members.
  name: Paperspace Team Members API
  phrasing_intents:
  - id: listTeamMembers
    intent: List members of a team
    question: Who are the members of my Paperspace team?
  - id: updateTeamMember
    intent: Make a team member an admin
    question: How do I make a team member an admin?
  - id: removeTeamMember
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  phrasing_ops: 3
  slug: paperspace-team-members-api
- baseURL: https://api.paperspace.com/v1
  baseurl_source: declared
  description: The Team Secrets API from Paperspace, for team secrets.
  name: Paperspace Team Secrets API
  phrasing_intents:
  - id: listTeamSecrets
    intent: List a team's secrets
    question: Which secrets are stored for my team?
  - id: createTeamSecret
    intent: Create a team secret
    question: How do I add a new secret for my whole team?
  - id: getTeamSecret
    intent: Get a team secret
    question: What is the current value of a team secret?
  - id: updateTeamSecret
    intent: Update a team secret
    question: How do I rotate the value of a team secret?
  - id: deleteTeamSecret
    intent: Delete a team secret
    question: How do I remove a secret from my team?
  phrasing_ops: 5
  slug: paperspace-team-secrets-api
artifact_total: 150
collections:
- collection_type: postman
  name: Paperspace Container Registries Activity API
  slug: postman-paperspace-activity-api
- collection_type: postman
  name: Paperspace Container Registries Activity Authentication API
  slug: postman-paperspace-authentication-api
- collection_type: postman
  name: Paperspace Container Registries Activity Collaborators API
  slug: postman-paperspace-collaborators-api
- collection_type: postman
  name: Paperspace Activity Container Registries API
  slug: postman-paperspace-container-registries-api
- collection_type: postman
  name: Paperspace Container Registries Activity Custom Templates API
  slug: postman-paperspace-custom-templates-api
- collection_type: postman
  name: Paperspace Container Registries Activity Dataset Versions API
  slug: postman-paperspace-dataset-versions-api
- collection_type: postman
  name: Paperspace Container Registries Activity Datasets API
  slug: postman-paperspace-datasets-api
- collection_type: postman
  name: Paperspace Container Registries Activity Deployments API
  slug: postman-paperspace-deployments-api
- collection_type: postman
  name: Paperspace Container Registries Activity Machine Access API
  slug: postman-paperspace-machine-access-api
- collection_type: postman
  name: Paperspace Container Registries Activity Machine Events API
  slug: postman-paperspace-machine-events-api
- collection_type: postman
  name: Paperspace Container Registries Activity Machine Types API
  slug: postman-paperspace-machine-types-api
- collection_type: postman
  name: Paperspace Container Registries Activity Machines API
  slug: postman-paperspace-machines-api
- collection_type: postman
  name: Paperspace Container Registries Activity Models API
  slug: postman-paperspace-models-api
- collection_type: postman
  name: Paperspace Container Registries Activity OS Templates API
  slug: postman-paperspace-os-templates-api
- collection_type: postman
  name: Paperspace Container Registries Activity Private Networks API
  slug: postman-paperspace-private-networks-api
- collection_type: postman
  name: Paperspace Container Registries Activity Projects API
  slug: postman-paperspace-projects-api
- collection_type: postman
  name: Paperspace Container Registries Activity Public IPs API
  slug: postman-paperspace-public-ips-api
- collection_type: postman
  name: Paperspace Container Registries Activity Secrets API
  slug: postman-paperspace-secrets-api
- collection_type: postman
  name: Paperspace Container Registries Activity Shared Drives API
  slug: postman-paperspace-shared-drives-api
- collection_type: postman
  name: Paperspace Container Registries Activity Snapshots API
  slug: postman-paperspace-snapshots-api
- collection_type: postman
  name: Paperspace Container Registries Activity Startup Scripts API
  slug: postman-paperspace-startup-scripts-api
- collection_type: postman
  name: Paperspace Container Registries Activity Storage Providers API
  slug: postman-paperspace-storage-providers-api
- collection_type: postman
  name: Paperspace Container Registries Activity Tags API
  slug: postman-paperspace-tags-api
- collection_type: postman
  name: Paperspace Container Registries Activity Team Members API
  slug: postman-paperspace-team-members-api
- collection_type: postman
  name: Paperspace Container Registries Activity Team Secrets API
  slug: postman-paperspace-team-secrets-api
- collection_type: open
  name: Paperspace Container Registries Activity API
  slug: open-paperspace-activity-api
- collection_type: open
  name: Paperspace Container Registries Activity Authentication API
  slug: open-paperspace-authentication-api
- collection_type: open
  name: Paperspace Container Registries Activity Collaborators API
  slug: open-paperspace-collaborators-api
- collection_type: open
  name: Paperspace Activity Container Registries API
  slug: open-paperspace-container-registries-api
- collection_type: open
  name: Paperspace Container Registries Activity Custom Templates API
  slug: open-paperspace-custom-templates-api
- collection_type: open
  name: Paperspace Container Registries Activity Dataset Versions API
  slug: open-paperspace-dataset-versions-api
- collection_type: open
  name: Paperspace Container Registries Activity Datasets API
  slug: open-paperspace-datasets-api
- collection_type: open
  name: Paperspace Container Registries Activity Deployments API
  slug: open-paperspace-deployments-api
- collection_type: open
  name: Paperspace Container Registries Activity Machine Access API
  slug: open-paperspace-machine-access-api
- collection_type: open
  name: Paperspace Container Registries Activity Machine Events API
  slug: open-paperspace-machine-events-api
- collection_type: open
  name: Paperspace Container Registries Activity Machine Types API
  slug: open-paperspace-machine-types-api
- collection_type: open
  name: Paperspace Container Registries Activity Machines API
  slug: open-paperspace-machines-api
- collection_type: open
  name: Paperspace Container Registries Activity Models API
  slug: open-paperspace-models-api
- collection_type: open
  name: Paperspace Networking API
  slug: open-paperspace-networking-api
- collection_type: open
  name: Paperspace Container Registries Activity OS Templates API
  slug: open-paperspace-os-templates-api
- collection_type: open
  name: Paperspace Container Registries Activity Private Networks API
  slug: open-paperspace-private-networks-api
- collection_type: open
  name: Paperspace Container Registries Activity Projects API
  slug: open-paperspace-projects-api
- collection_type: open
  name: Paperspace Container Registries Activity Public IPs API
  slug: open-paperspace-public-ips-api
- collection_type: open
  name: Paperspace Container Registries Activity Secrets API
  slug: open-paperspace-secrets-api
- collection_type: open
  name: Paperspace Container Registries Activity Shared Drives API
  slug: open-paperspace-shared-drives-api
- collection_type: open
  name: Paperspace Container Registries Activity Snapshots API
  slug: open-paperspace-snapshots-api
- collection_type: open
  name: Paperspace Container Registries Activity Startup Scripts API
  slug: open-paperspace-startup-scripts-api
- collection_type: open
  name: Paperspace Storage API
  slug: open-paperspace-storage-api
- collection_type: open
  name: Paperspace Container Registries Activity Storage Providers API
  slug: open-paperspace-storage-providers-api
- collection_type: open
  name: Paperspace Container Registries Activity Tags API
  slug: open-paperspace-tags-api
- collection_type: open
  name: Paperspace Team and Authentication API
  slug: open-paperspace-team-auth-api
- collection_type: open
  name: Paperspace Container Registries Activity Team Members API
  slug: open-paperspace-team-members-api
- collection_type: open
  name: Paperspace Container Registries Activity Team Secrets API
  slug: open-paperspace-team-secrets-api
- collection_type: open
  name: Paperspace Templates and Startup Scripts API
  slug: open-paperspace-templates-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://cloud.digitalocean.com/v1/oauth/register
- group: design
  href: https://artifacts.apis.io/paperspace/rules/paperspace-rules.yml
  title: ''
  type: Spectral
  url: rules/paperspace-rules.yml
- group: design
  href: https://artifacts.apis.io/paperspace/rules/paperspace-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paperspace-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/paperspace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paperspace/data-model/paperspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paperspace-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.paperspace.com/security
- group: design
  href: https://artifacts.apis.io/paperspace/errors/paperspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paperspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paperspace/conformance/paperspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paperspace-conformance.yml
- group: other
  href: https://artifacts.apis.io/paperspace/overlays/paperspace-activity-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paperspace-activity-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paperspace/llms/paperspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperspace-llms.txt
- group: other
  href: https://artifacts.apis.io/paperspace/hosts/paperspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperspace-hosts.yml
- group: build
  href: https://artifacts.apis.io/paperspace/integrations/paperspace-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paperspace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paperspace/vendors/paperspace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperspace-vendors.yml
- group: build
  href: https://artifacts.apis.io/paperspace/packages/paperspace-packages.yml
  title: ''
  type: Packages
  url: packages/paperspace-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.paperspace.com/security
- group: docs
  title: ''
  type: APIReference
  url: https://docs.digitalocean.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.paperspace.com/
- group: other
  title: DigitalOcean
  type: ParentCompany
  url: https://apis.io/providers/digital-ocean/
- group: other
  href: https://artifacts.apis.io/paperspace/capabilities/paperspace-capability-edges.yml
  title: Paperspace Business Capability Map
  type: CapabilityMap
  url: capabilities/paperspace-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paperspace/overview
- group: agent
  href: https://artifacts.apis.io/paperspace/agentic-access/paperspace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paperspace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paperspace/security/paperspace-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paperspace-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paperspace/security/paperspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperspace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paperspace/authentication/paperspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperspace-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.paperspace.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.digitalocean.com/products/paperspace/
- group: docs
  title: Paperspace API Reference
  type: Documentation
  url: https://docs.digitalocean.com/reference/paperspace/api-reference/
- group: docs
  title: API Keys
  type: Documentation
  url: https://docs.digitalocean.com/reference/paperspace/api-keys/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paperspace.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://console.paperspace.com/signup
- group: start
  title: ''
  type: Console
  url: https://console.paperspace.com
- group: company
  title: ''
  type: Blog
  url: https://blog.paperspace.com
- group: operate
  title: ''
  type: Forums
  url: https://community.paperspace.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paperspace.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperspace.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperspace.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.paperspace.com/contact-sales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paperspace
- group: build
  title: Paperspace CLI
  type: CLI
  url: https://github.com/Paperspace/cli
- group: docs
  title: Paperspace CORE API Docs (legacy)
  type: Documentation
  url: https://github.com/Paperspace/CORE-API-Docs
- group: build
  title: paperspace-node (legacy Node SDK)
  type: SDKs
  url: https://github.com/Paperspace/paperspace-node
- group: build
  title: paperspace-go (Go SDK)
  type: SDKs
  url: https://github.com/Paperspace/paperspace-go
- group: build
  title: paperspace-python (legacy Python SDK)
  type: SDKs
  url: https://github.com/Paperspace/paperspace-python
- group: build
  title: Gradient CLI
  type: CLI
  url: https://github.com/Paperspace/gradient-cli
- group: build
  title: Terraform Provider
  type: Tools
  url: https://github.com/Paperspace/terraform-provider-paperspace
- group: build
  title: Paperspace Deploy GitHub Action
  type: Tools
  url: https://github.com/Paperspace/deploy-action
- group: build
  title: ml-in-a-box
  type: Tools
  url: https://github.com/Paperspace/ml-in-a-box
- group: build
  title: fast.ai Docker image
  type: Tools
  url: https://github.com/Paperspace/fastai-docker
- group: build
  title: Paperspace app template
  type: CodeExamples
  url: https://github.com/Paperspace/app-template
- group: build
  title: Stable Diffusion on Paperspace
  type: CodeExamples
  url: https://github.com/Paperspace/stable-diffusion-app
- group: build
  title: FastAPI template
  type: CodeExamples
  url: https://github.com/Paperspace/FastAPI-Template-App
- group: build
  title: FastAPI Hugging Face template
  type: CodeExamples
  url: https://github.com/Paperspace/FastAPI-Hugging-Face-Template-App
- group: build
  title: Flask template
  type: CodeExamples
  url: https://github.com/Paperspace/Flask-Template-App
- group: learn
  title: PyTorch 101 tutorial series
  type: Courses
  url: https://github.com/Paperspace/PyTorch-101-Tutorial-Series
- group: build
  title: Data Augmentation for Object Detection
  type: CodeExamples
  url: https://github.com/Paperspace/DataAugmentationForObjectDetection
- group: other
  title: ''
  type: X
  url: https://x.com/HelloPaperspace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paperspace
- group: commercial
  href: https://artifacts.apis.io/paperspace/plans/paperspace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperspace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paperspace/rate-limits/paperspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paperspace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paperspace/finops/paperspace-finops.yml
  title: ''
  type: FinOps
  url: finops/paperspace-finops.yml
- group: design
  href: https://artifacts.apis.io/paperspace/vocabulary/paperspace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paperspace-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paperspace/rules/paperspace-rules.yml
  title: ''
  type: SpectralRules
  url: rules/paperspace-rules.yml
- group: commercial
  href: https://artifacts.apis.io/paperspace/terms/paperspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paperspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paperspace/privacy/paperspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paperspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paperspace/compliance/paperspace-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paperspace-compliance.yml
- group: other
  href: https://artifacts.apis.io/paperspace/eligibility/paperspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paperspace-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paperspace/data-license/paperspace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paperspace-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Docs are served as JavaScript-rendered pages, preventing machine‑readable contract extraction.
  evidence:
  - status: 200
    url: https://api.paperspace.com/v1/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25T00:00:00.000Z'
description: Paperspace is a GPU cloud platform for AI, ML, and 3D rendering workloads, acquired by DigitalOcean in 2023. The platform combines on-demand GPU/CPU machines (Core), the Gradient ML workflow stack (Notebooks, Datasets, Models, Workflows), and container-as-a-service Deployments under a single team-scoped REST API at api.paperspace.com/v1. Compute is billed per second across H100, A100, A6000, V100, A5000, A4000, and P6000 SKUs, with Bearer-token authentication using team-scoped API keys.
examples:
- key_count: 2
  name: Paperspace Create Machine Example
  slug: paperspace-create-machine-example
- key_count: 2
  name: Paperspace Upsert Deployment Example
  slug: paperspace-upsert-deployment-example
features:
- GPU and CPU virtual machines (Machines API) — H100, A100-80G, A6000, A5000, A4000, V100, P6000 SKUs
- Container-as-a-service Deployments with autoscaling, managed endpoint, rolling updates, runs, metrics, logs, and revision history
- Gradient ML platform — Notebooks (Jupyter), versioned Datasets, and a model registry
- Projects as the organizing container with collaborators, secrets, tags, activity feeds, and model linkage
- Private networks (VPCs) and claim/assign/release lifecycle for public IPv4 addresses
- Shared drives attached to a private network and per-machine snapshots with point-in-time restore
- External storage providers (S3, GCS, Azure Blob) plus a team-level storage utilization breakdown
- OS and custom machine templates plus startup scripts with assign/unassign-to-machine semantics
- Container registry credentials with a test-connection endpoint, consumed by Deployments
- Team-scoped API keys (Bearer auth) and a session lookup endpoint that returns user, team, and preferences
- Team-member roster management plus team-scoped secrets shared across projects in a team
- Per-second compute billing with up to 70% advertised savings vs. major cloud providers
- Terraform provider, GitHub Action for deployments, Paperspace CLI, and a Gradient Python CLI
- DigitalOcean acquisition — Paperspace billing is consolidated into the DigitalOcean account billing surface
finops:
- has_sources: true
  method: derived
  name: Paperspace Finops
  primary_unit: hour
  service_category: ''
  slug: paperspace-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paperspace.png
json_schemas:
- name: Accessor
  property_count: 4
  slug: paperspace-accessor
- name: ActivityEvent
  property_count: 5
  slug: paperspace-activity-event
- name: Collaborator
  property_count: 4
  slug: paperspace-collaborator
- name: ContainerRegistryCreate
  property_count: 4
  slug: paperspace-container-registry-create
- name: ContainerRegistry
  property_count: 6
  slug: paperspace-container-registry
- name: CustomTemplate
  property_count: 6
  slug: paperspace-custom-template
- name: DatasetCreate
  property_count: 3
  slug: paperspace-dataset-create
- name: Dataset
  property_count: 6
  slug: paperspace-dataset
- name: DatasetVersionCreate
  property_count: 1
  slug: paperspace-dataset-version-create
- name: DatasetVersion
  property_count: 5
  slug: paperspace-dataset-version
- name: Paperspace Deployment
  property_count: 11
  slug: paperspace-deployment
- name: MachineEventList
  property_count: 3
  slug: paperspace-machine-event-list
- name: MachineEvent
  property_count: 5
  slug: paperspace-machine-event
- name: Paperspace Machine
  property_count: 18
  slug: paperspace-machine
- name: ModelCreate
  property_count: 4
  slug: paperspace-model-create
- name: Model
  property_count: 7
  slug: paperspace-model
- name: OsTemplate
  property_count: 5
  slug: paperspace-os-template
- name: PrivateNetworkCreate
  property_count: 3
  slug: paperspace-private-network-create
- name: PrivateNetwork
  property_count: 6
  slug: paperspace-private-network
- name: ProjectList
  property_count: 3
  slug: paperspace-project-list
- name: Project
  property_count: 5
  slug: paperspace-project
- name: PublicIp
  property_count: 5
  slug: paperspace-public-ip
- name: SecretCreate
  property_count: 2
  slug: paperspace-secret-create
- name: Secret
  property_count: 3
  slug: paperspace-secret
- name: Session
  property_count: 2
  slug: paperspace-session
- name: SharedDriveCreate
  property_count: 4
  slug: paperspace-shared-drive-create
- name: SharedDrive
  property_count: 6
  slug: paperspace-shared-drive
- name: Snapshot
  property_count: 6
  slug: paperspace-snapshot
- name: StartupScriptCreate
  property_count: 4
  slug: paperspace-startup-script-create
- name: StartupScript
  property_count: 6
  slug: paperspace-startup-script
- name: StorageProviderCreate
  property_count: 6
  slug: paperspace-storage-provider-create
- name: StorageProvider
  property_count: 6
  slug: paperspace-storage-provider
- name: StorageUtilization
  property_count: 5
  slug: paperspace-storage-utilization
- name: TeamMember
  property_count: 4
  slug: paperspace-team-member
json_structures:
- name: Paperspace Machine Structure
  property_count: 0
  slug: paperspace-machine-structure
jsonld:
- class_count: 22
  name: Paperspace Context
  property_count: 2
  slug: paperspace-context
layout: provider
modified: '2026-05-25'
name: Paperspace
nav: Providers
network: true
overview: 'Paperspace publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Deployments API, Projects API, Container Registries API, and 29 more. Tagged areas include GPU, Cloud, Artificial Intelligence, Machine Learning, and Deep Learning.


  The Paperspace catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Paperspace''s developer surface includes signup flow, API reference, authentication, developer portal, documentation, pricing, developer console, and 60 more developer resources.'
plans:
- name: Paperspace Plans Pricing
  plan_count: 29
  slug: paperspace-plans-pricing
- name: Paperspace Price Estimates
  plan_count: 0
  slug: paperspace-price-estimates
random_paper: 20
rate_limits:
- limit_count: 6
  name: Paperspace Rate Limits
  slug: paperspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paperspace — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: paperspace-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Paperspace API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: paperspace-rules
score:
  band: exemplar
  composite: 74.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.42
  coverage:
    artifact_dirs: 46
    catalog_earned: 88.0
    catalog_earned_first_party: 24.0
    catalog_gap: 27.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 74.0
    developer_ergonomics: 72.7
    discoverability: 69.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 74.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/paperspace/paperspace-2026-06-20T191351.png
security:
- kind: authentication
  name: Paperspace Authentication
  slug: paperspace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paperspace Domain Security
  slug: paperspace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Paperspace Trust Center
  slug: paperspace-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 2
skills:
- name: paperspace-create-and-retrieve-project
  slug: paperspace-create-and-retrieve-project
  url: https://artifacts.apis.io/paperspace/skills/paperspace-create-and-retrieve-project.md
- name: paperspace-manage-models
  slug: paperspace-manage-models
  url: https://artifacts.apis.io/paperspace/skills/paperspace-manage-models.md
slug: paperspace
tags:
- GPU
- Cloud
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Compute
- DigitalOcean
- Containers
- Notebooks
- Gradient
website: https://www.paperspace.com/
---
