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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Pipeline actions
  name: Seqera Labs Actions API
  phrasing_intents:
  - id: ListActions
    intent: List pipeline actions
    question: Which pipeline actions are available in my workspace?
  - id: CreateAction
    intent: Create a pipeline action
    question: How do I create a new pipeline action from a cron schedule?
  - id: ResolveCronExpression
    intent: Convert a schedule description to cron
    question: How do I turn a human-readable schedule into a cron expression?
  - id: ListActionTypes
    intent: List pipeline action event types
    question: What event types can trigger a pipeline action?
  - id: ValidateActionName
    intent: Check if an action name is valid
    question: Is a given action name valid for my workspace?
  - id: DeleteAction
    intent: Delete a pipeline action
    question: How do I delete a pipeline action I no longer need?
  - id: DescribeAction
    intent: Get a pipeline action's details
    question: What are the details of a specific pipeline action?
  - id: UpdateAction
    intent: Update a pipeline action
    question: How do I change the cron schedule of an existing action?
  phrasing_ops: 10
  slug: seqera-labs-actions-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The admin API from Seqera Labs — 3 operation(s) for admin.
  name: Seqera Labs Admin API
  phrasing_intents:
  - id: ListAuditLogsV2
    intent: List audit log entries
    question: Who changed what in the platform recently?
  - id: ExportAuditLogsV2Csv
    intent: Export audit logs as CSV
    question: Can I download the audit log as a CSV file?
  - id: DescribeAuditLogV2
    intent: Get a single audit log entry
    question: What did a specific audit log entry change?
  phrasing_ops: 3
  slug: seqera-labs-admin-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The agents API from Seqera Labs — 4 operation(s) for agents.
  name: Seqera Labs Agents API
  phrasing_intents:
  - id: ListAgents
    intent: List non-deleted agents in a workspace
    question: Which agents are registered in my workspace?
  - id: CreateAgent
    intent: Create an agent in a workspace
    question: How do I add a new agent to a workspace?
  - id: DeleteAgent
    intent: Tombstone an agent
    question: How do I permanently remove an agent?
  - id: DescribeAgent
    intent: Get an agent's details
    question: What system prompt and template does an agent use?
  - id: UpdateAgent
    intent: Update an agent's details
    question: Can I change an agent's system prompt?
  - id: DisableAgent
    intent: Deactivate an active agent
    question: Can I pause an agent without deleting it?
  - id: EnableAgent
    intent: Reactivate an inactive agent
    question: Can I turn an inactive agent back on?
  phrasing_ops: 7
  slug: seqera-labs-agents-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Avatars
  name: Seqera Labs Avatars API
  phrasing_intents:
  - id: CreateAvatar
    intent: Upload an avatar image
    question: How do I upload a custom image as my profile avatar?
  - id: DownloadAvatar
    intent: Download an avatar image
    question: How do I download my profile avatar?
  phrasing_ops: 2
  slug: seqera-labs-avatars-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Compute environments
  name: Seqera Labs Compute Envs API
  phrasing_intents:
  - id: ListComputeEnvs
    intent: List compute environments
    question: Which compute environments are available to me?
  - id: CreateComputeEnv
    intent: Create a compute environment
    question: How do I create a new compute environment?
  - id: ValidateComputeEnvName
    intent: Check a compute environment name is valid
    question: Is this name valid for a new compute environment?
  - id: DeleteComputeEnv
    intent: Delete a compute environment
    question: How do I delete a compute environment?
  - id: DescribeComputeEnv
    intent: Describe a compute environment
    question: What are the details of a compute environment?
  - id: UpdateComputeEnv
    intent: Update a compute environment
    question: How do I rename a compute environment?
  - id: DisableComputeEnv
    intent: Disable a compute environment
    question: How do I stop workflows from launching on a compute environment?
  - id: EnableComputeEnv
    intent: Enable a compute environment
    question: How do I re-enable a disabled compute environment?
  phrasing_ops: 10
  slug: seqera-labs-compute-envs-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Credentials
  name: Seqera Labs Credentials API
  phrasing_intents:
  - id: ListCredentials
    intent: List my cloud credentials
    question: Which cloud credentials do I have stored in Seqera?
  - id: CreateCredentials
    intent: Create cloud credentials
    question: How do I add AWS credentials so I can run workflows in a workspace?
  - id: ValidateCredentialsName
    intent: Check a credential name is valid
    question: Is a credential name already taken or invalid?
  - id: DeleteCredentials
    intent: Delete a credential
    question: How do I remove a credential I no longer use?
  - id: DescribeCredentials
    intent: Get a credential's details
    question: What are the details of one credential?
  - id: UpdateCredentials
    intent: Update a credential
    question: How do I change the details of an existing credential?
  - id: GetEncryptedCredentials
    intent: Get encrypted keys for a credential
    question: Where are the encrypted keys for my credential stored?
  - id: ValidateCredentials
    intent: Test credentials against the cloud provider
    question: How do I check that my credentials actually work with the cloud provider?
  phrasing_ops: 8
  slug: seqera-labs-credentials-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Cloud storage directory paths in Data Explorer
  name: Seqera Labs Data Links API
  phrasing_intents:
  - id: ListDataLinks
    intent: List data-links
    question: Which data-links are available in my workspace?
  - id: CreateCustomDataLink
    intent: Create a data-link
    question: How do I create a new data-link to a cloud storage location?
  - id: RefreshDataLinkCache
    intent: Refresh the data-link cache
    question: How do I force a refresh of the cached data-link listing?
  - id: DeleteCustomDataLink
    intent: Delete a data-link
    question: How do I remove a data-link I no longer use?
  - id: DescribeDataLink
    intent: Describe a data-link
    question: What provider and type is a given data-link?
  - id: UpdateCustomDataLink
    intent: Update a data-link
    question: How do I rename an existing data-link?
  - id: ExploreDataLink
    intent: Browse a data-link's content
    question: What files are inside a data-link?
  - id: ExploreDataLinkTree
    intent: List files in a data-link path
    question: How do I get a full file list under a path in a data-link?
  phrasing_ops: 17
  slug: seqera-labs-data-links-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Pipeline input datasets (samplesheets) in CSV or TSV format
  name: Seqera Labs Datasets API
  phrasing_intents:
  - id: DeleteDatasets
    intent: Delete several datasets by ID
    question: Can I delete multiple datasets at once by their IDs?
  - id: ListDatasetsV2
    intent: List datasets in the user context
    question: Which datasets are available to me across all workspaces?
  - id: CreateDatasetV2
    intent: Create a dataset in the user context
    question: How do I create a new dataset without a file attached?
  - id: HideDatasets
    intent: Hide datasets by ID
    question: How do I hide datasets I don't want to see?
  - id: PreviewDatasetUrl
    intent: Preview content from a URL without creating a dataset
    question: Can I see a sample of a remote CSV before linking it as a dataset?
  - id: ShowDatasets
    intent: Show hidden datasets by ID
    question: How do I unhide datasets I previously hid?
  - id: ValidateDatasetUrl
    intent: Validate a remote URL for dataset linking
    question: Is a remote URL accessible and in a supported format before I link it?
  - id: ListLatestDatasetVersionsV2
    intent: List the latest version of each dataset
    question: What is the newest version of every dataset I have?
  phrasing_ops: 26
  slug: seqera-labs-datasets-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: GA4GH workflow execution service runs
  name: Seqera Labs Ga4gh API
  phrasing_intents:
  - id: Ga4ghRunList
    intent: List workflow runs
    question: Which workflow runs have I launched on the WES server?
  - id: Ga4ghRunCreate
    intent: Launch a workflow run
    question: How do I submit a workflow to the WES server?
  - id: Ga4ghRunDescribe
    intent: Get a workflow run's details
    question: What are the details of a specific workflow run?
  - id: Ga4ghRunCancel
    intent: Cancel a workflow run
    question: How do I stop a workflow run that is still running?
  - id: Ga4ghRunStatus
    intent: Check a workflow run's status
    question: Is my workflow run still running or has it finished?
  - id: Ga4ghServiceInfo
    intent: Get WES server information
    question: What does the WES server report about itself?
  phrasing_ops: 6
  slug: seqera-labs-ga4gh-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The identities API from Seqera Labs — 4 operation(s) for identities.
  name: Seqera Labs Identities API
  phrasing_intents:
  - id: ListManagedIdentities
    intent: List managed identities in an organization
    question: Which managed identities exist in my organization?
  - id: CreateManagedIdentity
    intent: Create a managed identity
    question: How do I create a managed identity for a user?
  - id: DeleteManagedIdentity
    intent: Delete a managed identity
    question: How do I delete a managed identity?
  - id: DescribeManagedIdentity
    intent: Describe a managed identity
    question: What are the details of a managed identity?
  - id: UpdateManagedIdentity
    intent: Update a managed identity
    question: How do I change the details of a managed identity?
  - id: ListManagedCredentials
    intent: List credentials for a managed identity
    question: Which credentials are stored for a managed identity?
  - id: CreateManagedCredentials
    intent: Create credentials for a managed identity
    question: How do I add credentials for a user to a managed identity?
  - id: DeleteManagedCredentials
    intent: Delete a user's credentials from a managed identity
    question: How do I remove a user's credentials from a managed identity?
  phrasing_ops: 9
  slug: seqera-labs-identities-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Labels and resource labels
  name: Seqera Labs Labels API
  phrasing_intents:
  - id: AddLabelsToActions
    intent: Add labels to pipeline actions
    question: How do I tag several pipeline actions with new labels?
  - id: ApplyLabelsToActions
    intent: Replace labels on pipeline actions
    question: How do I overwrite the labels on several pipeline actions?
  - id: RemoveLabelsFromActions
    intent: Remove labels from pipeline actions
    question: How do I untag pipeline actions by removing labels?
  - id: AddLabelsToDatasets
    intent: Add labels to datasets
    question: How do I tag datasets with labels?
  - id: ApplyLabelsToDatasets
    intent: Replace labels on datasets
    question: How do I overwrite the labels on datasets?
  - id: RemoveLabelsFromDatasets
    intent: Remove labels from datasets
    question: How do I untag datasets by removing labels?
  - id: ListLabels
    intent: List labels
    question: What labels are available in my workspace?
  - id: CreateLabel
    intent: Create or get a label
    question: How do I create a label with a value?
  phrasing_ops: 17
  slug: seqera-labs-labels-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Workflow launch events
  name: Seqera Labs Launch API
  phrasing_intents:
  - id: DescribeLaunch
    intent: Get a launch record
    question: What are the details of a launch I started?
  phrasing_ops: 1
  slug: seqera-labs-launch-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Organizations
  name: Seqera Labs Orgs API
  phrasing_intents:
  - id: ListOrganizations
    intent: List my organizations
    question: Which organizations do I belong to in Seqera?
  - id: CreateOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: ValidateOrganizationName
    intent: Check if an organization name is valid
    question: Is a proposed organization name available?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: DescribeOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: UpdateOrganization
    intent: Update an organization's details
    question: How do I rename an organization or change its website?
  - id: ListOrganizationCollaborators
    intent: List an organization's collaborators
    question: Who are the collaborators on an organization?
  - id: ListOrganizationIdpGroups
    intent: List IdP groups for an organization
    question: Which identity provider groups are in my organization?
  phrasing_ops: 21
  slug: seqera-labs-orgs-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The pipeline-schemas API from Seqera Labs — 1 operation(s) for pipeline-schemas.
  name: Seqera Labs Pipeline Schemas API
  phrasing_intents:
  - id: CreatePipelineSchema
    intent: Create a pipeline schema
    question: How do I define a reusable pipeline schema for workflows?
  phrasing_ops: 1
  slug: seqera-labs-pipeline-schemas-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Pipeline secrets in a user or workspace context
  name: Seqera Labs Pipeline Secrets API
  phrasing_intents:
  - id: ListPipelineSecrets
    intent: List pipeline secrets
    question: Which secrets are available for my pipelines?
  - id: CreatePipelineSecret
    intent: Create a pipeline secret
    question: How do I add a new secret for my pipelines?
  - id: ValidatePipelineSecretName
    intent: Check a pipeline secret name is valid
    question: Is a secret name valid before I create it?
  - id: DeletePipelineSecret
    intent: Delete a pipeline secret
    question: How do I remove a secret from my pipelines?
  - id: DescribePipelineSecret
    intent: Get a pipeline secret's details
    question: What are the details of one pipeline secret?
  - id: UpdatePipelineSecret
    intent: Update a pipeline secret
    question: How do I rotate a pipeline secret's value?
  phrasing_ops: 6
  slug: seqera-labs-pipeline-secrets-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The pipeline-versions API from Seqera Labs — 4 operation(s) for pipeline-versions.
  name: Seqera Labs Pipeline Versions API
  phrasing_intents:
  - id: ListPipelineVersions
    intent: List a pipeline's versions
    question: Which versions of a pipeline are available to me?
  - id: ValidatePipelineVersionName
    intent: Check a pipeline version name is valid
    question: Is a given version name valid for a pipeline?
  - id: UpdatePipelineVersion
    intent: Update a pipeline version
    question: How do I change the description or icon of a pipeline version?
  - id: ManagePipelineVersion
    intent: Rename or set a pipeline version as default
    question: How do I make a pipeline version the default?
  phrasing_ops: 4
  slug: seqera-labs-pipeline-versions-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Pipelines
  name: Seqera Labs Pipelines API
  phrasing_intents:
  - id: ListPipelines
    intent: List my Nextflow pipelines
    question: Which Nextflow pipelines do I have access to?
  - id: CreatePipeline
    intent: Create a Nextflow pipeline
    question: How do I create a new Nextflow pipeline?
  - id: DescribePipelineRepository
    intent: Describe a Nextflow pipeline Git repo
    question: What are the details of a Nextflow pipeline in a Git repository?
  - id: ListPipelineRepositories
    intent: List my Nextflow pipeline repositories
    question: Which Nextflow pipeline Git repositories have I used?
  - id: ValidatePipelineName
    intent: Check a Nextflow pipeline name is valid
    question: Is a pipeline name already taken?
  - id: DeletePipeline
    intent: Delete a Nextflow pipeline
    question: How do I delete a Nextflow pipeline?
  - id: DescribePipeline
    intent: Get a Nextflow pipeline's details
    question: What are the details of a Nextflow pipeline?
  - id: UpdatePipeline
    intent: Update a Nextflow pipeline
    question: How do I rename a Nextflow pipeline?
  phrasing_ops: 10
  slug: seqera-labs-pipelines-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Computing platforms
  name: Seqera Labs Platforms API
  phrasing_intents:
  - id: ListPlatforms
    intent: List computing platforms
    question: Which computing platforms are available to me?
  - id: DescribePlatform
    intent: Describe a computing platform
    question: What are the details of a specific computing platform?
  - id: ListPlatformRegions
    intent: List regions available for a platform
    question: In which regions can I use a given computing platform?
  phrasing_ops: 3
  slug: seqera-labs-platforms-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The roles API from Seqera Labs — 4 operation(s) for roles.
  name: Seqera Labs Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List roles in an organization
    question: Which roles exist in my Seqera organization?
  - id: CreateRole
    intent: Create a custom role
    question: How do I create a new role with a set of permissions?
  - id: ListRolePermissions
    intent: List all available role permissions
    question: What permissions can I assign to roles?
  - id: ValidateRoleName
    intent: Check if a role name is available
    question: Is a role name already taken in my organization?
  - id: DeleteRole
    intent: Delete a role
    question: How do I remove a role I no longer need?
  - id: DescribeRole
    intent: Describe a role and its permissions
    question: What permissions does a given role grant?
  - id: UpdateRole
    intent: Update a role's permissions
    question: How do I change the permissions of an existing role?
  phrasing_ops: 7
  slug: seqera-labs-roles-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Seqera Platform API service information
  name: Seqera Labs Service Info API
  phrasing_intents:
  - id: Info
    intent: Get Seqera service features and version
    question: Which features does the Seqera service support?
  phrasing_ops: 1
  slug: seqera-labs-service-info-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: The ssh-keys API from Seqera Labs — 4 operation(s) for ssh-keys.
  name: Seqera Labs Ssh Keys API
  phrasing_intents:
  - id: ListSshKeys
    intent: List my SSH public keys
    question: Which SSH public keys do I have on my Seqera account?
  - id: CreateSshKey
    intent: Add an SSH public key
    question: How do I add a new SSH public key to my account?
  - id: ValidateSshKey
    intent: Check if an SSH key is available
    question: Is a given SSH public key already taken on my account?
  - id: ValidateSshKeyName
    intent: Check whether an SSH key name is available
    question: Is a given SSH key name still available to use?
  - id: DeleteSshKey
    intent: Delete an SSH public key
    question: How do I remove an SSH public key from my account?
  - id: DescribeSshKey
    intent: Get an SSH key's details
    question: What are the details of one SSH public key?
  phrasing_ops: 6
  slug: seqera-labs-ssh-keys-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Studios and Studio sessions
  name: Seqera Labs Studios API
  phrasing_intents:
  - id: ListDataStudios
    intent: List data studios
    question: Which data studios exist in my workspace?
  - id: CreateDataStudio
    intent: Create a data studio
    question: How do I spin up a new data studio environment?
  - id: ListMountedDataLinkIds
    intent: List data-links mounted in studios
    question: Which data-links are currently mounted in my studios?
  - id: ListDataStudioTemplates
    intent: List data studio templates
    question: What data studio templates are available to me?
  - id: ValidateDataStudioName
    intent: Check a data studio name is free
    question: Is a particular studio name still available?
  - id: DeleteDataStudio
    intent: Delete a data studio
    question: How do I delete a data studio I no longer need?
  - id: DescribeDataStudio
    intent: Get a data studio's details
    question: What are the details of a specific data studio session?
  - id: UpdateDataStudio
    intent: Update a data studio
    question: Can I rename or relabel an existing data studio?
  phrasing_ops: 15
  slug: seqera-labs-studios-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Teams in an organization context
  name: Seqera Labs Teams API
  phrasing_intents:
  - id: ListOrganizationTeams
    intent: List teams in an organization
    question: What teams exist in my organization?
  - id: CreateOrganizationTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: ValidateTeamName
    intent: Check whether a team name is valid
    question: Is a team name already taken in my organization?
  - id: DeleteOrganizationTeam
    intent: Delete a team
    question: How do I remove a team from my organization?
  - id: DescribeOrganizationTeam
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: UpdateOrganizationTeam
    intent: Update a team's details
    question: How do I rename a team or change its description?
  - id: ListOrganizationTeamMembers
    intent: List members of a team
    question: Who belongs to a particular team?
  - id: CreateOrganizationTeamMember
    intent: Add a member to a team
    question: How do I add a user to a team?
  phrasing_ops: 10
  slug: seqera-labs-teams-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: API access tokens
  name: Seqera Labs Tokens API
  phrasing_intents:
  - id: TokenList
    intent: List my API access tokens
    question: Which API access tokens do I have?
  - id: CreateToken
    intent: Create an API access token
    question: How do I get a new API key?
  - id: DeleteAllTokens
    intent: Delete all my API access tokens
    question: Can I revoke every token I own at once?
  - id: DeleteToken
    intent: Delete one API access token
    question: How do I revoke a single token?
  phrasing_ops: 4
  slug: seqera-labs-tokens-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Workflow execution traces
  name: Seqera Labs Trace API
  phrasing_intents:
  - id: CreateTrace
    intent: Create a workflow execution trace
    question: How do I start a workflow execution trace for a launch?
  - id: UpdateTraceBegin
    intent: Signal a workflow execution has started
    question: How do I mark a workflow as started in a trace?
  - id: UpdateTraceComplete
    intent: Signal a workflow execution has finished
    question: How do I mark a workflow as completed in a trace?
  - id: UpdateTraceHeartbeat
    intent: Send a heartbeat for a running workflow
    question: How do I keep a workflow trace alive while it runs?
  - id: UpdateTraceProgress
    intent: Record task progress for a workflow
    question: How do I record task progress for a workflow trace?
  phrasing_ops: 5
  slug: seqera-labs-trace-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Users
  name: Seqera Labs Users API
  phrasing_intents:
  - id: UserInfo
    intent: Describe the current user
    question: Who am I logged in as in the Seqera Platform?
  - id: ValidateUserName
    intent: Check whether a user name is valid
    question: Is a given user name valid for the platform?
  - id: DeleteUser
    intent: Delete a user
    question: How do I remove a user from the platform?
  - id: DescribeUser
    intent: Describe a user by ID
    question: How do I look up a user's profile by their ID?
  - id: UpdateUser
    intent: Update a user's profile
    question: How do I change a user's email or avatar?
  phrasing_ops: 5
  slug: seqera-labs-users-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Workflow executions
  name: Seqera Labs Workflows API
  phrasing_intents:
  - id: ListWorkflows
    intent: List workflows in a workspace
    question: Which workflows have I saved in my workspace?
  - id: DeleteWorkflowMany
    intent: Delete several workflows at once
    question: Can I bulk delete workflows I no longer need?
  - id: CreateWorkflowLaunch
    intent: Launch a workflow execution
    question: How do I submit a workflow for execution?
  - id: GenerateRandomWorkflowName
    intent: Generate a random workflow name
    question: Can I get a random name for a new workflow?
  - id: ValidateWorkflowConstraints
    intent: Check a workflow run name is valid
    question: Is my chosen workflow run name valid?
  - id: DeleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer use?
  - id: DescribeWorkflow
    intent: Get a workflow's details
    question: What are the details of a saved workflow?
  - id: UpdateWorkflow
    intent: Update a workflow's extension metadata
    question: Can I change the extension metadata on a workflow without touching its core fields?
  phrasing_ops: 21
  slug: seqera-labs-workflows-api
- baseURL: https://api.cloud.seqera.io
  baseurl_source: declared
  description: Workspaces in an organization context
  name: Seqera Labs Workspaces API
  phrasing_intents:
  - id: ListWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces does my user belong to in an organization?
  - id: CreateWorkspace
    intent: Create a workspace in an organization
    question: How do I create a new workspace for my organization?
  - id: ValidateWorkspaceName
    intent: Check if a workspace name is valid
    question: Is a proposed workspace name already taken or invalid?
  - id: DeleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer need?
  - id: DescribeWorkspace
    intent: Get a workspace's details
    question: What are the details of a specific workspace?
  - id: UpdateWorkspace
    intent: Update a workspace's details
    question: How do I rename a workspace or change its visibility?
  - id: LeaveWorkspaceParticipant
    intent: Leave a workspace
    question: How do I leave a workspace I no longer work on?
  - id: ListWorkspaceParticipants
    intent: List the members of a workspace
    question: Who are the participants in a workspace?
  phrasing_ops: 15
  slug: seqera-labs-workspaces-api
artifact_total: 64
collections:
- collection_type: open
  name: Seqera actions API
  slug: open-seqera-labs-actions-api
- collection_type: open
  name: Seqera actions admin API
  slug: open-seqera-labs-admin-api
- collection_type: open
  name: Seqera actions agents API
  slug: open-seqera-labs-agents-api
- collection_type: open
  name: Seqera actions avatars API
  slug: open-seqera-labs-avatars-api
- collection_type: open
  name: Seqera actions compute-envs API
  slug: open-seqera-labs-compute-envs-api
- collection_type: open
  name: Seqera actions credentials API
  slug: open-seqera-labs-credentials-api
- collection_type: open
  name: Seqera actions data-links API
  slug: open-seqera-labs-data-links-api
- collection_type: open
  name: Seqera actions datasets API
  slug: open-seqera-labs-datasets-api
- collection_type: open
  name: Seqera actions ga4gh API
  slug: open-seqera-labs-ga4gh-api
- collection_type: open
  name: Seqera actions identities API
  slug: open-seqera-labs-identities-api
- collection_type: open
  name: Seqera actions labels API
  slug: open-seqera-labs-labels-api
- collection_type: open
  name: Seqera actions launch API
  slug: open-seqera-labs-launch-api
- collection_type: open
  name: Seqera actions orgs API
  slug: open-seqera-labs-orgs-api
- collection_type: open
  name: Seqera actions pipeline-schemas API
  slug: open-seqera-labs-pipeline-schemas-api
- collection_type: open
  name: Seqera actions pipeline-secrets API
  slug: open-seqera-labs-pipeline-secrets-api
- collection_type: open
  name: Seqera actions pipeline-versions API
  slug: open-seqera-labs-pipeline-versions-api
- collection_type: open
  name: Seqera actions pipelines API
  slug: open-seqera-labs-pipelines-api
- collection_type: open
  name: Seqera actions platforms API
  slug: open-seqera-labs-platforms-api
- collection_type: open
  name: Seqera actions roles API
  slug: open-seqera-labs-roles-api
- collection_type: open
  name: Seqera actions service-info API
  slug: open-seqera-labs-service-info-api
- collection_type: open
  name: Seqera actions ssh-keys API
  slug: open-seqera-labs-ssh-keys-api
- collection_type: open
  name: Seqera actions studios API
  slug: open-seqera-labs-studios-api
- collection_type: open
  name: Seqera actions teams API
  slug: open-seqera-labs-teams-api
- collection_type: open
  name: Seqera actions tokens API
  slug: open-seqera-labs-tokens-api
- collection_type: open
  name: Seqera actions trace API
  slug: open-seqera-labs-trace-api
- collection_type: open
  name: Seqera actions users API
  slug: open-seqera-labs-users-api
- collection_type: open
  name: Seqera actions workflows API
  slug: open-seqera-labs-workflows-api
- collection_type: open
  name: Seqera actions workspaces API
  slug: open-seqera-labs-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/seqera-labs/plans/seqera-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seqera-labs-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.seqera.io/
- group: other
  href: https://artifacts.apis.io/seqera-labs/capabilities/seqera-labs-capability-edges.yml
  title: Seqera Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/seqera-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/seqera-labs/overlays/seqera-labs-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seqera-labs-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/seqera-labs/security/seqera-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seqera-labs-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.seqera.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seqera.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.seqera.io/platform-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.seqera.io/platform-cloud/getting-started/quickstart-demo/comm-showcase
- group: start
  title: ''
  type: SignUp
  url: https://cloud.seqera.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://seqera.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://seqera.io/blog
- group: operate
  title: ''
  type: Support
  url: https://community.seqera.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seqeralabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seqera.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seqera.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.seqera.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seqera.io
- group: auth
  href: https://artifacts.apis.io/seqera-labs/authentication/seqera-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seqera-labs-authentication.yml
- group: build
  href: https://artifacts.apis.io/seqera-labs/packages/seqera-labs-packages.yml
  title: ''
  type: Packages
  url: packages/seqera-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/seqera-labs/packages/seqera-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/seqera-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/seqera-labs/cli/seqera-labs-cli.yml
  title: ''
  type: CLI
  url: cli/seqera-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/seqera-labs/conventions/seqera-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seqera-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/seqera-labs/conformance/seqera-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seqera-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/seqera-labs/lifecycle/seqera-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seqera-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/seqera-labs/lifecycle/seqera-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/seqera-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/seqera-labs/changelog/seqera-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seqera-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/seqera-labs/data-model/seqera-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seqera-labs-data-model.yml
- group: agent
  href: https://artifacts.apis.io/seqera-labs/mcp/seqera-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/seqera-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seqera-labs/llms/seqera-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seqera-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/seqera-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/seqera-labs/well-known/seqera-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seqera-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seqera-labs/well-known/seqera-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seqera-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/seqera-labs/security/seqera-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seqera-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seqera-labs/security/seqera-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seqera-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seqera-labs/security/seqera-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seqera-labs-trust-center.yml
- group: other
  href: https://artifacts.apis.io/seqera-labs/privacy/seqera-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seqera-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seqera-labs/compliance/seqera-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seqera-labs-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/seqeralabs/nextflow-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/seqeralabs/rewrites.bio
created: '2026-07-17'
description: Seqera (Seqera Labs) builds open, cloud-based software for scientific data analysis at scale. It is the company behind Nextflow, the widely adopted open-source workflow orchestration engine, and the Seqera Platform (formerly Nextflow Tower) for launching, monitoring, and governing data pipelines across cloud and HPC compute. Its product family also includes Wave (on-demand container provisioning), Fusion (a distributed file system for cloud pipelines), Data Studios (interactive analysis environments), and MultiQC. The Seqera Platform exposes a REST API (OpenAPI 3.0.1, 250 operations) plus a CLI (tw) and Python automation (seqerakit), and implements the GA4GH Workflow Execution Service (WES) standard.
finops:
- has_sources: true
  method: derived
  name: Seqera Labs Finops
  primary_unit: cpu hour
  service_category: ''
  slug: seqera-labs-finops
  template: false
image: https://avatars.githubusercontent.com/u/32700669?v=4
layout: provider
modified: '2026-07-21'
name: Seqera Labs
nav: Providers
network: true
overview: 'Seqera Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Actions API, Admin API, Agents API, and 25 more. Tagged areas include Company, Bioinformatics, Workflow Orchestration, Data Pipeline, and Scientific Computing.


  The Seqera Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Seqera Labs'' developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 33 more developer resources.'
plans:
- name: Seqera Labs Plans Pricing
  plan_count: 8
  slug: seqera-labs-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Seqera Labs API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 19
  slug: seqera-labs-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 12.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.22
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 64.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 63.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seqera-labs/seqera-labs-2026-08-17T081807.png
security:
- kind: authentication
  name: Seqera Labs Authentication
  slug: seqera-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Seqera Labs Domain Security
  slug: seqera-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seqera Labs Vulnerability Disclosure
  slug: seqera-labs-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Seqera Labs Trust Center
  slug: seqera-labs-trust-center
  summary_line: status, note
skill_count: 1
skills:
- name: seqera-labs-launch-pipeline
  slug: seqera-labs-launch-pipeline
  url: https://artifacts.apis.io/seqera-labs/skills/seqera-labs-launch-pipeline.md
slug: seqera-labs
tags:
- Company
- Bioinformatics
- Workflow Orchestration
- Data Pipeline
- Scientific Computing
- Nextflow
- Cloud Compute
- Life Sciences
- Containers
- GA4GH
website: https://www.seqera.io/
---
