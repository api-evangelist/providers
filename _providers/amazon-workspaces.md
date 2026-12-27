---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 9
  name: Amazon WorkSpaces Agentic Access
  operation_count: 97
  slug: amazon-workspaces-agentic-access
  summary_line: 97 operations · 94 acting · 9 human-in-the-loop
api_count: 10
apis:
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Amazon WorkSpaces API from Amazon WorkSpaces — 65 operation(s) for amazon workspaces.
  name: Amazon WorkSpaces Amazon WorkSpaces API
  phrasing_intents:
  - id: AssociateConnectionAlias
    intent: Associate a connection alias with a directory
    question: How do I enable cross-Region redirection by associating a connection alias with a directory?
  - id: CreateConnectionAlias
    intent: Create a connection alias for redirection
    question: Can I redirect WorkSpaces users across Regions with a connection alias?
  - id: DeleteConnectionAlias
    intent: Delete a connection alias
    question: How do I delete a connection alias I no longer use for redirection?
  - id: DisassociateConnectionAlias
    intent: Disassociate a connection alias from a directory
    question: How do I stop cross-Region redirection by disassociating a connection alias?
  - id: AssociateIpGroups
    intent: Associate IP access control groups with a directory
    question: How do I restrict which IP ranges can access a directory by associating IP groups?
  - id: CreateIpGroup
    intent: Create an IP access control group
    question: How do I create an IP access control group to restrict access to my WorkSpaces?
  - id: DeleteIpGroup
    intent: Delete an IP access control group
    question: How do I delete an IP access control group I no longer use?
  - id: DescribeIpGroups
    intent: Describe IP access control groups
    question: Which IP access control groups exist in my account?
  phrasing_ops: 65
  slug: amazon-workspaces-amazon-workspaces-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Account Link Invitation API from Amazon WorkSpaces — 4 operation(s) for workspaces account link invitation.
  name: Amazon WorkSpaces Workspaces Account Link Invitation API
  phrasing_intents:
  - id: AcceptAccountLinkInvitation
    intent: Accept an account link invitation
    question: How do I accept an account link invitation from another AWS account?
  - id: CreateAccountLinkInvitation
    intent: Invite another account to link
    question: How do I invite another account to link with mine?
  - id: DeleteAccountLinkInvitation
    intent: Delete an account link invitation
    question: How do I withdraw an account link invitation I sent?
  - id: RejectAccountLinkInvitation
    intent: Reject an account link invitation
    question: How do I decline an account link invitation?
  phrasing_ops: 4
  slug: amazon-workspaces-account-link-invitation-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Operations API from Amazon WorkSpaces — 17 operation(s) for workspaces operations.
  name: Amazon WorkSpaces Workspaces Operations API
  phrasing_intents:
  - id: AuthorizeIpRules
    intent: Add IP rules to a WorkSpaces access group
    question: How do I let users access their WorkSpaces from certain IP ranges?
  - id: CopyWorkspaceImage
    intent: Copy a WorkSpaces image to the current Region
    question: How do I copy a custom WorkSpaces image from another Region?
  - id: DeployWorkspaceApplications
    intent: Deploy applications to a WorkSpace
    question: How do I push an application to a user's WorkSpace?
  - id: MigrateWorkspace
    intent: Migrate a WorkSpace to a different bundle
    question: How do I move a WorkSpace to a different operating system bundle?
  - id: RebootWorkspaces
    intent: Reboot WorkSpaces
    question: How do I reboot a WorkSpace that's stuck in the REBOOTING state?
  - id: RebuildWorkspaces
    intent: Rebuild WorkSpaces
    question: How do I rebuild a WorkSpace that's in an ERROR state?
  - id: TerminateWorkspaces
    intent: Terminate WorkSpaces
    question: How do I permanently terminate WorkSpaces?
  - id: TerminateWorkspacesPool
    intent: Terminate a WorkSpaces pool
    question: How do I end a WorkSpaces pool?
  phrasing_ops: 30
  slug: amazon-workspaces-operations-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Workspaces Pool API from Amazon WorkSpaces — 5 operation(s) for workspaces workspaces pool.
  name: Amazon WorkSpaces Workspaces Workspaces Pool API
  phrasing_intents:
  - id: CreateWorkspacesPool
    intent: Create a WorkSpaces pool
    question: How do I create a pool of WorkSpaces for my users?
  - id: DescribeWorkspacesPools
    intent: Describe WorkSpaces pools
    question: What are the details of my WorkSpaces pools?
  - id: StartWorkspacesPool
    intent: Start a WorkSpaces pool
    question: How do I start a WorkSpaces pool that is stopped?
  - id: StopWorkspacesPool
    intent: Stop a WorkSpaces pool
    question: How do I stop a WorkSpaces pool?
  - id: UpdateWorkspacesPool
    intent: Update a WorkSpaces pool
    question: How do I change the bundle or capacity of a WorkSpaces pool?
  phrasing_ops: 5
  slug: amazon-workspaces-workspaces-pool-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Devices API from Amazon WorkSpaces — 2 operation(s) for workspaces devices.
  name: Amazon WorkSpaces Workspaces Devices API
  phrasing_intents:
  - id: DeleteDevice
    intent: Delete a thin client device
    question: How do I remove a thin client device?
  - id: GetDevice
    intent: Get a thin client device
    question: What is the status of a thin client device?
  - id: UpdateDevice
    intent: Update a thin client device
    question: Can I rename a thin client device?
  - id: ListDevices
    intent: List thin client devices
    question: Which thin client devices are registered?
  phrasing_ops: 4
  slug: amazon-workspaces-devices-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Environments API from Amazon WorkSpaces — 2 operation(s) for workspaces environments.
  name: Amazon WorkSpaces Workspaces Environments API
  phrasing_intents:
  - id: CreateEnvironment
    intent: Create a thin client environment
    question: How do I stream a desktop to thin client devices?
  - id: ListEnvironments
    intent: List thin client environments
    question: Which thin client environments have I set up?
  - id: DeleteEnvironment
    intent: Delete a thin client environment
    question: How do I remove a thin client environment?
  - id: GetEnvironment
    intent: Get a thin client environment
    question: What desktop and tags does one environment use?
  - id: UpdateEnvironment
    intent: Update a thin client environment
    question: Can I change the software update schedule on an existing environment?
  phrasing_ops: 5
  slug: amazon-workspaces-environments-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Softwaresets API from Amazon WorkSpaces — 2 operation(s) for workspaces softwaresets.
  name: Amazon WorkSpaces Workspaces Softwaresets API
  phrasing_intents:
  - id: GetSoftwareSet
    intent: Get a software set
    question: What software is included in a software set?
  - id: UpdateSoftwareSet
    intent: Set a software set's validation status
    question: How do I mark a software set as validated?
  - id: ListSoftwareSets
    intent: List software sets
    question: Which software sets have I created?
  phrasing_ops: 3
  slug: amazon-workspaces-softwaresets-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Tags API from Amazon WorkSpaces — 1 operation(s) for workspaces tags.
  name: Amazon WorkSpaces Workspaces Tags API
  phrasing_intents:
  - id: CreateTags
    intent: Tag a WorkSpaces resource
    question: How do I add a cost-center tag to a WorkSpaces bundle?
  - id: DeleteTags
    intent: Remove tags from a WorkSpaces resource
    question: How do I remove a tag from a WorkSpaces image?
  - id: DescribeTags
    intent: Describe tags on a WorkSpaces resource
    question: What tags are attached to a WorkSpaces bundle?
  - id: ListTagsForResource
    intent: List tags on a WorkSpace instance
    question: Which tags are on a specific WorkSpace instance?
  - id: ListTagsForResource
    intent: List tags on a WorkSpaces resource by ARN
    question: How do I list tags on a WorkSpaces resource using its ARN?
  - id: TagResource
    intent: Assign tags to a WorkSpaces resource
    question: How do I attach key-value tags to a WorkSpaces resource using its ARN?
  - id: UntagResource
    intent: Untag a WorkSpaces resource by ARN
    question: How do I remove a tag from a WorkSpace by its ARN?
  phrasing_ops: 7
  slug: amazon-workspaces-tags-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Volume API from Amazon WorkSpaces — 5 operation(s) for workspaces volume.
  name: Amazon WorkSpaces Workspaces Volume API
  phrasing_intents:
  - id: AssociateVolume
    intent: Attach a volume to a WorkSpace
    question: How do I attach a persistent volume to a WorkSpace instance?
  - id: CreateVolume
    intent: Create a volume for WorkSpaces
    question: How do I create a new EBS volume for WorkSpace instances?
  - id: DeleteVolume
    intent: Delete a WorkSpace volume
    question: How do I delete a WorkSpace volume I no longer need?
  - id: DisassociateVolume
    intent: Detach a volume from a WorkSpace
    question: How do I detach a volume from a WorkSpace instance?
  - id: ModifyVolume
    intent: Resize or change a WorkSpace volume
    question: How do I resize a WorkSpace volume?
  phrasing_ops: 5
  slug: amazon-workspaces-volume-api
- baseURL: https://workspaces.amazonaws.com
  baseurl_source: declared
  description: The Workspaces Workspace Instance API from Amazon WorkSpaces — 4 operation(s) for workspaces workspace instance.
  name: Amazon WorkSpaces Workspaces Workspace Instance API
  phrasing_intents:
  - id: CreateWorkspaceInstance
    intent: Launch a WorkSpace instance
    question: How do I launch a new WorkSpace programmatically?
  - id: DeleteWorkspaceInstance
    intent: Delete a WorkSpace instance
    question: How do I delete a WorkSpace instance?
  - id: GetWorkspaceInstance
    intent: Get a WorkSpace instance
    question: What is the state of a specific WorkSpace instance?
  - id: ListWorkspaceInstances
    intent: List WorkSpace instances
    question: Which WorkSpace instances exist in my directory?
  phrasing_ops: 4
  slug: amazon-workspaces-workspace-instance-api
artifact_total: 1041
collections:
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-associateconnectionalias-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateIpGroups API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-associateipgroups-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AuthorizeIpRules API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-authorizeiprules-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CopyWorkspaceImage API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-copyworkspaceimage-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateConnectClientAddIn API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createconnectclientaddin-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateConnectionAlias API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createconnectionalias-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateIpGroup API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createipgroup-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateStandbyWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createstandbyworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateTags API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createtags-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateUpdatedWorkspaceImage API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createupdatedworkspaceimage-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaceBundle API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createworkspacebundle-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaceImage API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createworkspaceimage-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-createworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteClientBranding API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteclientbranding-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteConnectClientAddIn API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteconnectclientaddin-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteConnectionAlias API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteconnectionalias-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteIpGroup API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteipgroup-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteTags API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deletetags-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteWorkspaceBundle API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteworkspacebundle-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteWorkspaceImage API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deleteworkspaceimage-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeregisterWorkspaceDirectory API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-deregisterworkspacedirectory-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeAccount API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeaccount-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeAccountModifications API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeaccountmodifications-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeClientBranding API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeclientbranding-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeClientProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeclientproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectClientAddIns API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeconnectclientaddins-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectionAliases API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeconnectionaliases-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectionAliasPermissions API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeconnectionaliaspermissions-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeIpGroups API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeipgroups-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeTags API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describetags-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceBundles API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacebundles-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceDirectories API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacedirectories-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceImagePermissions API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaceimagepermissions-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceImages API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaceimages-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspacesConnectionStatus API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacesconnectionstatus-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceSnapshots API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacesnapshots-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DisassociateConnectionAlias API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-disassociateconnectionalias-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DisassociateIpGroups API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-disassociateipgroups-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ImportClientBranding API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-importclientbranding-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ImportWorkspaceImage API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-importworkspaceimage-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ListAvailableManagementCidrRanges API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-listavailablemanagementcidrranges-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.MigrateWorkspace API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-migrateworkspace-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyAccount API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyaccount-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyCertificateBasedAuthProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifycertificatebasedauthproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyClientProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyclientproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifySamlProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifysamlproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifySelfservicePermissions API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyselfservicepermissions-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceAccessProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspaceaccessproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceCreationProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspacecreationproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceProperties API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspaceproperties-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceState API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspacestate-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RebootWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-rebootworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RebuildWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-rebuildworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RegisterWorkspaceDirectory API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-registerworkspacedirectory-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RestoreWorkspace API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-restoreworkspace-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RevokeIpRules API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-revokeiprules-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.StartWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-startworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.StopWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-stopworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.TerminateWorkspaces API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-terminateworkspaces-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateConnectClientAddIn API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-updateconnectclientaddin-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateConnectionAliasPermission API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-updateconnectionaliaspermission-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateRulesOfIpGroup API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-updaterulesofipgroup-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateWorkspaceBundle API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-updateworkspacebundle-api
- collection_type: postman
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateWorkspaceImagePermission API'
  slug: postman-amazon-workspaces-x-amz-target-workspacesservice-updateworkspaceimagepermission-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-associateconnectionalias-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateIpGroups API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-associateipgroups-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AuthorizeIpRules API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-authorizeiprules-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CopyWorkspaceImage API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-copyworkspaceimage-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateConnectClientAddIn API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createconnectclientaddin-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateConnectionAlias API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createconnectionalias-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateIpGroup API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createipgroup-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateStandbyWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createstandbyworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateTags API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createtags-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateUpdatedWorkspaceImage API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createupdatedworkspaceimage-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaceBundle API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createworkspacebundle-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaceImage API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createworkspaceimage-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.CreateWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-createworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteClientBranding API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteclientbranding-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteConnectClientAddIn API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteconnectclientaddin-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteConnectionAlias API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteconnectionalias-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteIpGroup API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteipgroup-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteTags API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deletetags-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteWorkspaceBundle API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteworkspacebundle-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeleteWorkspaceImage API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deleteworkspaceimage-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DeregisterWorkspaceDirectory API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-deregisterworkspacedirectory-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeAccount API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeaccount-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeAccountModifications API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeaccountmodifications-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeClientBranding API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeclientbranding-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeClientProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeclientproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectClientAddIns API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeconnectclientaddins-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectionAliases API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeconnectionaliases-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeConnectionAliasPermissions API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeconnectionaliaspermissions-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeIpGroups API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeipgroups-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeTags API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describetags-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceBundles API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacebundles-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceDirectories API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacedirectories-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceImagePermissions API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaceimagepermissions-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceImages API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaceimages-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspacesConnectionStatus API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacesconnectionstatus-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DescribeWorkspaceSnapshots API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-describeworkspacesnapshots-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DisassociateConnectionAlias API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-disassociateconnectionalias-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.DisassociateIpGroups API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-disassociateipgroups-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ImportClientBranding API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-importclientbranding-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ImportWorkspaceImage API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-importworkspaceimage-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ListAvailableManagementCidrRanges API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-listavailablemanagementcidrranges-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.MigrateWorkspace API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-migrateworkspace-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyAccount API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyaccount-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyCertificateBasedAuthProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifycertificatebasedauthproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyClientProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyclientproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifySamlProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifysamlproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifySelfservicePermissions API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyselfservicepermissions-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceAccessProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspaceaccessproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceCreationProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspacecreationproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceProperties API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspaceproperties-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.ModifyWorkspaceState API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-modifyworkspacestate-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RebootWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-rebootworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RebuildWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-rebuildworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RegisterWorkspaceDirectory API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-registerworkspacedirectory-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RestoreWorkspace API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-restoreworkspace-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.RevokeIpRules API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-revokeiprules-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.StartWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-startworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.StopWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-stopworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.TerminateWorkspaces API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-terminateworkspaces-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateConnectClientAddIn API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-updateconnectclientaddin-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateConnectionAliasPermission API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-updateconnectionaliaspermission-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateRulesOfIpGroup API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-updaterulesofipgroup-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateWorkspaceBundle API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-updateworkspacebundle-api
- collection_type: open
  name: 'Amazon WorkSpaces #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.AssociateConnectionAlias #X Amz Target=WorkspacesService.UpdateWorkspaceImagePermission API'
  slug: open-amazon-workspaces-x-amz-target-workspacesservice-updateworkspaceimagepermission-api
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/rules/amazon-workspaces-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/rules/amazon-workspaces-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/rules/amazon-workspaces-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-workspaces-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/vocabulary/amazon-workspaces-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-workspaces-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/data-model/amazon-workspaces-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-workspaces-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/conventions/amazon-workspaces-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-workspaces-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/conventions/amazon-workspaces-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-workspaces-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/lifecycle/amazon-workspaces-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-workspaces-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/errors/amazon-workspaces-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-workspaces-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/conformance/amazon-workspaces-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-workspaces-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces/llms/amazon-workspaces-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-workspaces-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces/well-known/amazon-workspaces-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-workspaces-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces/well-known/amazon-workspaces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-workspaces-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces/hosts/amazon-workspaces-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-workspaces-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces/vendors/amazon-workspaces-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-workspaces-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-workspaces/packages/amazon-workspaces-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-workspaces-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-workspaces/packages/amazon-workspaces-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-workspaces-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: operate
  href: https://artifacts.apis.io/amazon-workspaces/rate-limits/amazon-workspaces-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-workspaces-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces/finops/amazon-workspaces-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-workspaces-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces/plans/amazon-workspaces-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-workspaces-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-workspaces/capabilities/amazon-workspaces-capability-edges.yml
  title: Amazon WorkSpaces Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-workspaces-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-workspaces/overview
- group: agent
  href: https://artifacts.apis.io/amazon-workspaces/agentic-access/amazon-workspaces-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-workspaces-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces/security/amazon-workspaces-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-workspaces-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces/security/amazon-workspaces-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-workspaces-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces/security/amazon-workspaces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-workspaces-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-workspaces/authentication/amazon-workspaces-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-workspaces-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/desktop-and-application-streaming/feed/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/workspaces/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/workspaces/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/rules/amazon-workspaces-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-workspaces-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-workspaces/vocabulary/amazon-workspaces-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-workspaces-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: commercial
  href: https://artifacts.apis.io/amazon-workspaces/terms/amazon-workspaces-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-workspaces-terms-of-service.yml
created: '2024-01-15'
description: Amazon WorkSpaces is a managed, secure Desktop-as-a-Service (DaaS) solution that enables you to provision cloud-based virtual desktops for your users. It eliminates the need to procure and deploy hardware or install complex software, providing persistent desktops accessible from various devices with built-in security and management capabilities. The API provides 65 operations for workspace lifecycle management, bundle and directory management, image management, and IP access control groups.
examples:
- key_count: 6
  name: Workspaces Account Modification Example
  slug: workspaces-account-modification-example
- key_count: 2
  name: Workspaces Associate Connection Alias Request Example
  slug: workspaces-associate-connection-alias-request-example
- key_count: 1
  name: Workspaces Associate Connection Alias Result Example
  slug: workspaces-associate-connection-alias-result-example
- key_count: 2
  name: Workspaces Associate Ip Groups Request Example
  slug: workspaces-associate-ip-groups-request-example
- key_count: 2
  name: Workspaces Authorize Ip Rules Request Example
  slug: workspaces-authorize-ip-rules-request-example
- key_count: 2
  name: Workspaces Certificate Based Auth Properties Example
  slug: workspaces-certificate-based-auth-properties-example
- key_count: 2
  name: Workspaces Client Properties Example
  slug: workspaces-client-properties-example
- key_count: 2
  name: Workspaces Client Properties Result Example
  slug: workspaces-client-properties-result-example
- key_count: 1
  name: Workspaces Compute Type Example
  slug: workspaces-compute-type-example
- key_count: 4
  name: Workspaces Connect Client Add In Example
  slug: workspaces-connect-client-add-in-example
- key_count: 4
  name: Workspaces Connection Alias Association Example
  slug: workspaces-connection-alias-association-example
- key_count: 5
  name: Workspaces Connection Alias Example
  slug: workspaces-connection-alias-example
- key_count: 2
  name: Workspaces Connection Alias Permission Example
  slug: workspaces-connection-alias-permission-example
- key_count: 5
  name: Workspaces Copy Workspace Image Request Example
  slug: workspaces-copy-workspace-image-request-example
- key_count: 1
  name: Workspaces Copy Workspace Image Result Example
  slug: workspaces-copy-workspace-image-result-example
- key_count: 3
  name: Workspaces Create Connect Client Add In Request Example
  slug: workspaces-create-connect-client-add-in-request-example
- key_count: 1
  name: Workspaces Create Connect Client Add In Result Example
  slug: workspaces-create-connect-client-add-in-result-example
- key_count: 2
  name: Workspaces Create Connection Alias Request Example
  slug: workspaces-create-connection-alias-request-example
- key_count: 1
  name: Workspaces Create Connection Alias Result Example
  slug: workspaces-create-connection-alias-result-example
- key_count: 4
  name: Workspaces Create Ip Group Request Example
  slug: workspaces-create-ip-group-request-example
- key_count: 1
  name: Workspaces Create Ip Group Result Example
  slug: workspaces-create-ip-group-result-example
- key_count: 2
  name: Workspaces Create Standby Workspaces Request Example
  slug: workspaces-create-standby-workspaces-request-example
- key_count: 2
  name: Workspaces Create Standby Workspaces Result Example
  slug: workspaces-create-standby-workspaces-result-example
- key_count: 2
  name: Workspaces Create Tags Request Example
  slug: workspaces-create-tags-request-example
- key_count: 4
  name: Workspaces Create Updated Workspace Image Request Example
  slug: workspaces-create-updated-workspace-image-request-example
- key_count: 1
  name: Workspaces Create Updated Workspace Image Result Example
  slug: workspaces-create-updated-workspace-image-result-example
- key_count: 7
  name: Workspaces Create Workspace Bundle Request Example
  slug: workspaces-create-workspace-bundle-request-example
- key_count: 1
  name: Workspaces Create Workspace Bundle Result Example
  slug: workspaces-create-workspace-bundle-result-example
- key_count: 4
  name: Workspaces Create Workspace Image Request Example
  slug: workspaces-create-workspace-image-request-example
- key_count: 8
  name: Workspaces Create Workspace Image Result Example
  slug: workspaces-create-workspace-image-result-example
- key_count: 1
  name: Workspaces Create Workspaces Request Example
  slug: workspaces-create-workspaces-request-example
- key_count: 2
  name: Workspaces Create Workspaces Result Example
  slug: workspaces-create-workspaces-result-example
- key_count: 5
  name: Workspaces Default Client Branding Attributes Example
  slug: workspaces-default-client-branding-attributes-example
- key_count: 5
  name: Workspaces Default Import Client Branding Attributes Example
  slug: workspaces-default-import-client-branding-attributes-example
- key_count: 6
  name: Workspaces Default Workspace Creation Properties Example
  slug: workspaces-default-workspace-creation-properties-example
- key_count: 2
  name: Workspaces Delete Client Branding Request Example
  slug: workspaces-delete-client-branding-request-example
- key_count: 2
  name: Workspaces Delete Connect Client Add In Request Example
  slug: workspaces-delete-connect-client-add-in-request-example
- key_count: 1
  name: Workspaces Delete Connection Alias Request Example
  slug: workspaces-delete-connection-alias-request-example
- key_count: 1
  name: Workspaces Delete Ip Group Request Example
  slug: workspaces-delete-ip-group-request-example
- key_count: 2
  name: Workspaces Delete Tags Request Example
  slug: workspaces-delete-tags-request-example
- key_count: 1
  name: Workspaces Delete Workspace Bundle Request Example
  slug: workspaces-delete-workspace-bundle-request-example
- key_count: 1
  name: Workspaces Delete Workspace Image Request Example
  slug: workspaces-delete-workspace-image-request-example
- key_count: 1
  name: Workspaces Deregister Workspace Directory Request Example
  slug: workspaces-deregister-workspace-directory-request-example
- key_count: 1
  name: Workspaces Describe Account Modifications Request Example
  slug: workspaces-describe-account-modifications-request-example
- key_count: 2
  name: Workspaces Describe Account Modifications Result Example
  slug: workspaces-describe-account-modifications-result-example
- key_count: 2
  name: Workspaces Describe Account Result Example
  slug: workspaces-describe-account-result-example
- key_count: 1
  name: Workspaces Describe Client Branding Request Example
  slug: workspaces-describe-client-branding-request-example
- key_count: 6
  name: Workspaces Describe Client Branding Result Example
  slug: workspaces-describe-client-branding-result-example
- key_count: 1
  name: Workspaces Describe Client Properties Request Example
  slug: workspaces-describe-client-properties-request-example
- key_count: 1
  name: Workspaces Describe Client Properties Result Example
  slug: workspaces-describe-client-properties-result-example
- key_count: 3
  name: Workspaces Describe Connect Client Add Ins Request Example
  slug: workspaces-describe-connect-client-add-ins-request-example
- key_count: 2
  name: Workspaces Describe Connect Client Add Ins Result Example
  slug: workspaces-describe-connect-client-add-ins-result-example
- key_count: 3
  name: Workspaces Describe Connection Alias Permissions Request Example
  slug: workspaces-describe-connection-alias-permissions-request-example
- key_count: 3
  name: Workspaces Describe Connection Alias Permissions Result Example
  slug: workspaces-describe-connection-alias-permissions-result-example
- key_count: 4
  name: Workspaces Describe Connection Aliases Request Example
  slug: workspaces-describe-connection-aliases-request-example
- key_count: 2
  name: Workspaces Describe Connection Aliases Result Example
  slug: workspaces-describe-connection-aliases-result-example
- key_count: 3
  name: Workspaces Describe Ip Groups Request Example
  slug: workspaces-describe-ip-groups-request-example
- key_count: 2
  name: Workspaces Describe Ip Groups Result Example
  slug: workspaces-describe-ip-groups-result-example
- key_count: 1
  name: Workspaces Describe Tags Request Example
  slug: workspaces-describe-tags-request-example
- key_count: 1
  name: Workspaces Describe Tags Result Example
  slug: workspaces-describe-tags-result-example
- key_count: 3
  name: Workspaces Describe Workspace Bundles Request Example
  slug: workspaces-describe-workspace-bundles-request-example
- key_count: 2
  name: Workspaces Describe Workspace Bundles Result Example
  slug: workspaces-describe-workspace-bundles-result-example
- key_count: 3
  name: Workspaces Describe Workspace Directories Request Example
  slug: workspaces-describe-workspace-directories-request-example
- key_count: 2
  name: Workspaces Describe Workspace Directories Result Example
  slug: workspaces-describe-workspace-directories-result-example
- key_count: 3
  name: Workspaces Describe Workspace Image Permissions Request Example
  slug: workspaces-describe-workspace-image-permissions-request-example
- key_count: 3
  name: Workspaces Describe Workspace Image Permissions Result Example
  slug: workspaces-describe-workspace-image-permissions-result-example
- key_count: 4
  name: Workspaces Describe Workspace Images Request Example
  slug: workspaces-describe-workspace-images-request-example
- key_count: 2
  name: Workspaces Describe Workspace Images Result Example
  slug: workspaces-describe-workspace-images-result-example
- key_count: 1
  name: Workspaces Describe Workspace Snapshots Request Example
  slug: workspaces-describe-workspace-snapshots-request-example
- key_count: 2
  name: Workspaces Describe Workspace Snapshots Result Example
  slug: workspaces-describe-workspace-snapshots-result-example
- key_count: 2
  name: Workspaces Describe Workspaces Connection Status Request Example
  slug: workspaces-describe-workspaces-connection-status-request-example
- key_count: 2
  name: Workspaces Describe Workspaces Connection Status Result Example
  slug: workspaces-describe-workspaces-connection-status-result-example
- key_count: 6
  name: Workspaces Describe Workspaces Request Example
  slug: workspaces-describe-workspaces-request-example
- key_count: 2
  name: Workspaces Describe Workspaces Result Example
  slug: workspaces-describe-workspaces-result-example
- key_count: 1
  name: Workspaces Disassociate Connection Alias Request Example
  slug: workspaces-disassociate-connection-alias-request-example
- key_count: 2
  name: Workspaces Disassociate Ip Groups Request Example
  slug: workspaces-disassociate-ip-groups-request-example
- key_count: 3
  name: Workspaces Failed Create Standby Workspaces Request Example
  slug: workspaces-failed-create-standby-workspaces-request-example
- key_count: 3
  name: Workspaces Failed Create Workspace Request Example
  slug: workspaces-failed-create-workspace-request-example
- key_count: 3
  name: Workspaces Failed Workspace Change Request Example
  slug: workspaces-failed-workspace-change-request-example
- key_count: 1
  name: Workspaces Image Permission Example
  slug: workspaces-image-permission-example
- key_count: 7
  name: Workspaces Import Client Branding Request Example
  slug: workspaces-import-client-branding-request-example
- key_count: 6
  name: Workspaces Import Client Branding Result Example
  slug: workspaces-import-client-branding-result-example
- key_count: 6
  name: Workspaces Import Workspace Image Request Example
  slug: workspaces-import-workspace-image-request-example
- key_count: 1
  name: Workspaces Import Workspace Image Result Example
  slug: workspaces-import-workspace-image-result-example
- key_count: 7
  name: Workspaces Ios Client Branding Attributes Example
  slug: workspaces-ios-client-branding-attributes-example
- key_count: 7
  name: Workspaces Ios Import Client Branding Attributes Example
  slug: workspaces-ios-import-client-branding-attributes-example
- key_count: 2
  name: Workspaces Ip Rule Item Example
  slug: workspaces-ip-rule-item-example
- key_count: 3
  name: Workspaces List Available Management Cidr Ranges Request Example
  slug: workspaces-list-available-management-cidr-ranges-request-example
- key_count: 2
  name: Workspaces List Available Management Cidr Ranges Result Example
  slug: workspaces-list-available-management-cidr-ranges-result-example
- key_count: 2
  name: Workspaces Migrate Workspace Request Example
  slug: workspaces-migrate-workspace-request-example
- key_count: 2
  name: Workspaces Migrate Workspace Result Example
  slug: workspaces-migrate-workspace-result-example
- key_count: 2
  name: Workspaces Modification State Example
  slug: workspaces-modification-state-example
- key_count: 2
  name: Workspaces Modify Account Request Example
  slug: workspaces-modify-account-request-example
- key_count: 3
  name: Workspaces Modify Certificate Based Auth Properties Request Example
  slug: workspaces-modify-certificate-based-auth-properties-request-example
- key_count: 2
  name: Workspaces Modify Client Properties Request Example
  slug: workspaces-modify-client-properties-request-example
- key_count: 3
  name: Workspaces Modify Saml Properties Request Example
  slug: workspaces-modify-saml-properties-request-example
- key_count: 2
  name: Workspaces Modify Selfservice Permissions Request Example
  slug: workspaces-modify-selfservice-permissions-request-example
- key_count: 2
  name: Workspaces Modify Workspace Access Properties Request Example
  slug: workspaces-modify-workspace-access-properties-request-example
- key_count: 2
  name: Workspaces Modify Workspace Creation Properties Request Example
  slug: workspaces-modify-workspace-creation-properties-request-example
- key_count: 2
  name: Workspaces Modify Workspace Properties Request Example
  slug: workspaces-modify-workspace-properties-request-example
- key_count: 2
  name: Workspaces Modify Workspace State Request Example
  slug: workspaces-modify-workspace-state-request-example
- key_count: 1
  name: Workspaces Operating System Example
  slug: workspaces-operating-system-example
- key_count: 4
  name: Workspaces Pending Create Standby Workspaces Request Example
  slug: workspaces-pending-create-standby-workspaces-request-example
- key_count: 1
  name: Workspaces Reboot Request Example
  slug: workspaces-reboot-request-example
- key_count: 1
  name: Workspaces Reboot Workspaces Request Example
  slug: workspaces-reboot-workspaces-request-example
- key_count: 1
  name: Workspaces Reboot Workspaces Result Example
  slug: workspaces-reboot-workspaces-result-example
- key_count: 1
  name: Workspaces Rebuild Request Example
  slug: workspaces-rebuild-request-example
- key_count: 1
  name: Workspaces Rebuild Workspaces Request Example
  slug: workspaces-rebuild-workspaces-request-example
- key_count: 1
  name: Workspaces Rebuild Workspaces Result Example
  slug: workspaces-rebuild-workspaces-result-example
- key_count: 6
  name: Workspaces Register Workspace Directory Request Example
  slug: workspaces-register-workspace-directory-request-example
- key_count: 4
  name: Workspaces Related Workspace Properties Example
  slug: workspaces-related-workspace-properties-example
- key_count: 1
  name: Workspaces Restore Workspace Request Example
  slug: workspaces-restore-workspace-request-example
- key_count: 2
  name: Workspaces Revoke Ip Rules Request Example
  slug: workspaces-revoke-ip-rules-request-example
- key_count: 1
  name: Workspaces Root Storage Example
  slug: workspaces-root-storage-example
- key_count: 3
  name: Workspaces Saml Properties Example
  slug: workspaces-saml-properties-example
- key_count: 5
  name: Workspaces Selfservice Permissions Example
  slug: workspaces-selfservice-permissions-example
- key_count: 1
  name: Workspaces Snapshot Example
  slug: workspaces-snapshot-example
- key_count: 4
  name: Workspaces Standby Workspace Example
  slug: workspaces-standby-workspace-example
- key_count: 1
  name: Workspaces Start Request Example
  slug: workspaces-start-request-example
- key_count: 1
  name: Workspaces Start Workspaces Request Example
  slug: workspaces-start-workspaces-request-example
- key_count: 1
  name: Workspaces Start Workspaces Result Example
  slug: workspaces-start-workspaces-result-example
- key_count: 1
  name: Workspaces Stop Request Example
  slug: workspaces-stop-request-example
- key_count: 1
  name: Workspaces Stop Workspaces Request Example
  slug: workspaces-stop-workspaces-request-example
- key_count: 1
  name: Workspaces Stop Workspaces Result Example
  slug: workspaces-stop-workspaces-result-example
- key_count: 2
  name: Workspaces Tag Example
  slug: workspaces-tag-example
- key_count: 1
  name: Workspaces Terminate Request Example
  slug: workspaces-terminate-request-example
- key_count: 1
  name: Workspaces Terminate Workspaces Request Example
  slug: workspaces-terminate-workspaces-request-example
- key_count: 1
  name: Workspaces Terminate Workspaces Result Example
  slug: workspaces-terminate-workspaces-result-example
- key_count: 4
  name: Workspaces Update Connect Client Add In Request Example
  slug: workspaces-update-connect-client-add-in-request-example
- key_count: 2
  name: Workspaces Update Connection Alias Permission Request Example
  slug: workspaces-update-connection-alias-permission-request-example
- key_count: 2
  name: Workspaces Update Result Example
  slug: workspaces-update-result-example
- key_count: 2
  name: Workspaces Update Rules Of Ip Group Request Example
  slug: workspaces-update-rules-of-ip-group-request-example
- key_count: 2
  name: Workspaces Update Workspace Bundle Request Example
  slug: workspaces-update-workspace-bundle-request-example
- key_count: 3
  name: Workspaces Update Workspace Image Permission Request Example
  slug: workspaces-update-workspace-image-permission-request-example
- key_count: 1
  name: Workspaces User Storage Example
  slug: workspaces-user-storage-example
- key_count: 8
  name: Workspaces Workspace Access Properties Example
  slug: workspaces-workspace-access-properties-example
- key_count: 12
  name: Workspaces Workspace Bundle Example
  slug: workspaces-workspace-bundle-example
- key_count: 4
  name: Workspaces Workspace Connection Status Example
  slug: workspaces-workspace-connection-status-example
- key_count: 6
  name: Workspaces Workspace Creation Properties Example
  slug: workspaces-workspace-creation-properties-example
- key_count: 18
  name: Workspaces Workspace Directory Example
  slug: workspaces-workspace-directory-example
- key_count: 16
  name: Workspaces Workspace Example
  slug: workspaces-workspace-example
- key_count: 11
  name: Workspaces Workspace Image Example
  slug: workspaces-workspace-image-example
- key_count: 6
  name: Workspaces Workspace Properties Example
  slug: workspaces-workspace-properties-example
- key_count: 8
  name: Workspaces Workspace Request Example
  slug: workspaces-workspace-request-example
- key_count: 4
  name: Workspaces Workspaces Ip Group Example
  slug: workspaces-workspaces-ip-group-example
features:
- description: Cloud-based Windows or Linux desktops with persistent storage that users can access from any device or location.
  name: Persistent Virtual Desktops
- description: Configurable compute bundles ranging from Value to Graphics.g4dn to match workload requirements and cost targets.
  name: Desktop Bundle Catalog
- description: Integration with AWS Managed Microsoft AD and AD Connector for user authentication and policy management.
  name: Active Directory Integration
- description: Deploy and manage applications across WorkSpaces using application assignment and streaming capabilities.
  name: Application Management
- description: Restrict workspace access by IP address ranges to enforce network-based access controls.
  name: IP Access Control Groups
- description: AlwaysOn mode for power users and AutoStop mode for cost optimization of occasional-use desktops.
  name: Running Mode Flexibility
- description: Thin client, web browser, iOS, Android, Linux, macOS, and Windows client access for bring-your-own-device scenarios.
  name: BYOD Support
- description: Automated snapshots enable restoring workspaces to previous states for disaster recovery and user error correction.
  name: Workspace Snapshots and Restore
finops:
- has_sources: true
  method: derived
  name: Amazon WorkSpaces Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-workspaces-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-workspaces.png
integrations:
- description: Managed Microsoft AD and AD Connector for user authentication and group policy management.
  name: AWS Directory Service
- description: IAM-based access control for WorkSpaces API operations and resource-level permissions.
  name: AWS IAM
- description: User storage and workspace image storage backed by Amazon S3.
  name: Amazon S3
- description: Audit logging of all WorkSpaces API calls for compliance and security monitoring.
  name: AWS CloudTrail
- description: Metrics and monitoring for workspace performance, connectivity, and health status.
  name: Amazon CloudWatch
json_schemas:
- name: AcceptAccountLinkInvitationRequest
  property_count: 2
  slug: amazon-workspaces-accept-account-link-invitation-request
- name: AcceptAccountLinkInvitationResult
  property_count: 1
  slug: amazon-workspaces-accept-account-link-invitation-result
- name: AssociateVolumeRequest
  property_count: 3
  slug: amazon-workspaces-associate-volume-request
- name: CreateAccountLinkInvitationRequest
  property_count: 2
  slug: amazon-workspaces-create-account-link-invitation-request
- name: CreateAccountLinkInvitationResult
  property_count: 1
  slug: amazon-workspaces-create-account-link-invitation-result
- name: CreateEnvironmentRequest
  property_count: 11
  slug: amazon-workspaces-create-environment-request
- name: CreateVolumeRequest
  property_count: 10
  slug: amazon-workspaces-create-volume-request
- name: CreateWorkspaceInstanceRequest
  property_count: 4
  slug: amazon-workspaces-create-workspace-instance-request
- name: CreateWorkspacesPoolRequest
  property_count: 9
  slug: amazon-workspaces-create-workspaces-pool-request
- name: DeleteAccountLinkInvitationRequest
  property_count: 2
  slug: amazon-workspaces-delete-account-link-invitation-request
- name: DeleteDeviceRequest
  property_count: 2
  slug: amazon-workspaces-delete-device-request
- name: DeleteEnvironmentRequest
  property_count: 2
  slug: amazon-workspaces-delete-environment-request
- name: DeleteVolumeRequest
  property_count: 1
  slug: amazon-workspaces-delete-volume-request
- name: DeleteWorkspaceInstanceRequest
  property_count: 1
  slug: amazon-workspaces-delete-workspace-instance-request
- name: DeregisterDeviceRequest
  property_count: 3
  slug: amazon-workspaces-deregister-device-request
- name: DescribeApplicationAssociationsRequest
  property_count: 4
  slug: amazon-workspaces-describe-application-associations-request
- name: DescribeApplicationsRequest
  property_count: 7
  slug: amazon-workspaces-describe-applications-request
- name: DescribeCustomWorkspaceImageImportResult
  property_count: 10
  slug: amazon-workspaces-describe-custom-workspace-image-import-result
- name: DescribeWorkspacesPoolsRequest
  property_count: 4
  slug: amazon-workspaces-describe-workspaces-pools-request
- name: DescribeWorkspacesPoolsResult
  property_count: 2
  slug: amazon-workspaces-describe-workspaces-pools-result
- name: DisassociateVolumeRequest
  property_count: 4
  slug: amazon-workspaces-disassociate-volume-request
- name: GetDeviceRequest
  property_count: 1
  slug: amazon-workspaces-get-device-request
- name: GetEnvironmentRequest
  property_count: 1
  slug: amazon-workspaces-get-environment-request
- name: GetSoftwareSetRequest
  property_count: 1
  slug: amazon-workspaces-get-software-set-request
- name: GetSoftwareSetResponse
  property_count: 1
  slug: amazon-workspaces-get-software-set-response
- name: GetWorkspaceInstanceRequest
  property_count: 1
  slug: amazon-workspaces-get-workspace-instance-request
- name: GetWorkspaceInstanceResponse
  property_count: 6
  slug: amazon-workspaces-get-workspace-instance-response
- name: ImportCustomWorkspaceImageRequest
  property_count: 10
  slug: amazon-workspaces-import-custom-workspace-image-request
- name: ListAccountLinksRequest
  property_count: 3
  slug: amazon-workspaces-list-account-links-request
- name: ListDevicesRequest
  property_count: 2
  slug: amazon-workspaces-list-devices-request
- name: ListDevicesResponse
  property_count: 2
  slug: amazon-workspaces-list-devices-response
- name: ListEnvironmentsRequest
  property_count: 2
  slug: amazon-workspaces-list-environments-request
- name: ListEnvironmentsResponse
  property_count: 2
  slug: amazon-workspaces-list-environments-response
- name: ListSoftwareSetsRequest
  property_count: 2
  slug: amazon-workspaces-list-software-sets-request
- name: ListSoftwareSetsResponse
  property_count: 2
  slug: amazon-workspaces-list-software-sets-response
- name: ListWorkspaceInstancesRequest
  property_count: 3
  slug: amazon-workspaces-list-workspace-instances-request
- name: ListWorkspaceInstancesResponse
  property_count: 2
  slug: amazon-workspaces-list-workspace-instances-response
- name: ModifyVolumeRequest
  property_count: 6
  slug: amazon-workspaces-modify-volume-request
- name: ModifyVolumeResponse
  property_count: 5
  slug: amazon-workspaces-modify-volume-response
- name: RejectAccountLinkInvitationRequest
  property_count: 2
  slug: amazon-workspaces-reject-account-link-invitation-request
- name: StartWorkspacesPoolRequest
  property_count: 1
  slug: amazon-workspaces-start-workspaces-pool-request
- name: StopWorkspacesPoolRequest
  property_count: 1
  slug: amazon-workspaces-stop-workspaces-pool-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-workspaces-tag-resource-response
- name: ThinclientListTagsForResourceRequest
  property_count: 1
  slug: amazon-workspaces-thinclient-list-tags-for-resource-request
- name: ThinclientListTagsForResourceResponse
  property_count: 1
  slug: amazon-workspaces-thinclient-list-tags-for-resource-response
- name: ThinclientTagResourceRequest
  property_count: 2
  slug: amazon-workspaces-thinclient-tag-resource-request
- name: ThinclientUntagResourceRequest
  property_count: 2
  slug: amazon-workspaces-thinclient-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-workspaces-untag-resource-response
- name: UpdateDeviceRequest
  property_count: 4
  slug: amazon-workspaces-update-device-request
- name: UpdateDeviceResponse
  property_count: 1
  slug: amazon-workspaces-update-device-response
- name: UpdateEnvironmentRequest
  property_count: 9
  slug: amazon-workspaces-update-environment-request
- name: UpdateSoftwareSetRequest
  property_count: 2
  slug: amazon-workspaces-update-software-set-request
- name: UpdateSoftwareSetResponse
  property_count: 0
  slug: amazon-workspaces-update-software-set-response
- name: UpdateWorkspacesPoolRequest
  property_count: 8
  slug: amazon-workspaces-update-workspaces-pool-request
- name: AccessDeniedException
  property_count: 0
  slug: workspaces-access-denied-exception
- name: AccessPropertyValue
  property_count: 0
  slug: workspaces-access-property-value
- name: AccountModificationList
  property_count: 0
  slug: workspaces-account-modification-list
- name: AccountModification
  property_count: 6
  slug: workspaces-account-modification
- name: AddInName
  property_count: 0
  slug: workspaces-add-in-name
- name: AddInUrl
  property_count: 0
  slug: workspaces-add-in-url
- name: Alias
  property_count: 0
  slug: workspaces-alias
- name: AmazonUuid
  property_count: 0
  slug: workspaces-amazon-uuid
- name: ApplicationList
  property_count: 0
  slug: workspaces-application-list
- name: Application
  property_count: 0
  slug: workspaces-application
- name: ARN
  property_count: 0
  slug: workspaces-arn
- name: AssociateConnectionAliasRequest
  property_count: 2
  slug: workspaces-associate-connection-alias-request
- name: AssociateConnectionAliasResult
  property_count: 1
  slug: workspaces-associate-connection-alias-result
- name: AssociateIpGroupsRequest
  property_count: 2
  slug: workspaces-associate-ip-groups-request
- name: AssociateIpGroupsResult
  property_count: 0
  slug: workspaces-associate-ip-groups-result
- name: AssociationStatus
  property_count: 0
  slug: workspaces-association-status
- name: AuthorizeIpRulesRequest
  property_count: 2
  slug: workspaces-authorize-ip-rules-request
- name: AuthorizeIpRulesResult
  property_count: 0
  slug: workspaces-authorize-ip-rules-result
- name: AwsAccount
  property_count: 0
  slug: workspaces-aws-account
- name: BooleanObject
  property_count: 0
  slug: workspaces-boolean-object
- name: BundleIdList
  property_count: 0
  slug: workspaces-bundle-id-list
- name: BundleId
  property_count: 0
  slug: workspaces-bundle-id
- name: BundleList
  property_count: 0
  slug: workspaces-bundle-list
- name: BundleOwner
  property_count: 0
  slug: workspaces-bundle-owner
- name: BundleType
  property_count: 0
  slug: workspaces-bundle-type
- name: CertificateAuthorityArn
  property_count: 0
  slug: workspaces-certificate-authority-arn
- name: CertificateBasedAuthProperties
  property_count: 2
  slug: workspaces-certificate-based-auth-properties
- name: CertificateBasedAuthStatusEnum
  property_count: 0
  slug: workspaces-certificate-based-auth-status-enum
- name: ClientDeviceTypeList
  property_count: 0
  slug: workspaces-client-device-type-list
- name: ClientDeviceType
  property_count: 0
  slug: workspaces-client-device-type
- name: ClientEmail
  property_count: 0
  slug: workspaces-client-email
- name: ClientLocale
  property_count: 0
  slug: workspaces-client-locale
- name: ClientLoginMessage
  property_count: 0
  slug: workspaces-client-login-message
- name: ClientPropertiesList
  property_count: 0
  slug: workspaces-client-properties-list
- name: ClientPropertiesResult
  property_count: 2
  slug: workspaces-client-properties-result
- name: ClientProperties
  property_count: 2
  slug: workspaces-client-properties
- name: ClientUrl
  property_count: 0
  slug: workspaces-client-url
- name: Compute
  property_count: 0
  slug: workspaces-compute
- name: ComputeType
  property_count: 1
  slug: workspaces-compute-type
- name: ComputerName
  property_count: 0
  slug: workspaces-computer-name
- name: ConnectClientAddInList
  property_count: 0
  slug: workspaces-connect-client-add-in-list
- name: ConnectClientAddIn
  property_count: 4
  slug: workspaces-connect-client-add-in
- name: ConnectionAliasAssociationList
  property_count: 0
  slug: workspaces-connection-alias-association-list
- name: ConnectionAliasAssociation
  property_count: 4
  slug: workspaces-connection-alias-association
- name: ConnectionAliasIdList
  property_count: 0
  slug: workspaces-connection-alias-id-list
- name: ConnectionAliasId
  property_count: 0
  slug: workspaces-connection-alias-id
- name: ConnectionAliasList
  property_count: 0
  slug: workspaces-connection-alias-list
- name: ConnectionAliasPermission
  property_count: 2
  slug: workspaces-connection-alias-permission
- name: ConnectionAliasPermissions
  property_count: 0
  slug: workspaces-connection-alias-permissions
- name: ConnectionAlias
  property_count: 5
  slug: workspaces-connection-alias
- name: ConnectionAliasState
  property_count: 0
  slug: workspaces-connection-alias-state
- name: ConnectionIdentifier
  property_count: 0
  slug: workspaces-connection-identifier
- name: ConnectionState
  property_count: 0
  slug: workspaces-connection-state
- name: ConnectionString
  property_count: 0
  slug: workspaces-connection-string
- name: CopyWorkspaceImageRequest
  property_count: 5
  slug: workspaces-copy-workspace-image-request
- name: CopyWorkspaceImageResult
  property_count: 1
  slug: workspaces-copy-workspace-image-result
- name: CreateConnectClientAddInRequest
  property_count: 3
  slug: workspaces-create-connect-client-add-in-request
- name: CreateConnectClientAddInResult
  property_count: 1
  slug: workspaces-create-connect-client-add-in-result
- name: CreateConnectionAliasRequest
  property_count: 2
  slug: workspaces-create-connection-alias-request
- name: CreateConnectionAliasResult
  property_count: 1
  slug: workspaces-create-connection-alias-result
- name: CreateIpGroupRequest
  property_count: 4
  slug: workspaces-create-ip-group-request
- name: CreateIpGroupResult
  property_count: 1
  slug: workspaces-create-ip-group-result
- name: CreateStandbyWorkspacesRequest
  property_count: 2
  slug: workspaces-create-standby-workspaces-request
- name: CreateStandbyWorkspacesResult
  property_count: 2
  slug: workspaces-create-standby-workspaces-result
- name: CreateTagsRequest
  property_count: 2
  slug: workspaces-create-tags-request
- name: CreateTagsResult
  property_count: 0
  slug: workspaces-create-tags-result
- name: CreateUpdatedWorkspaceImageRequest
  property_count: 4
  slug: workspaces-create-updated-workspace-image-request
- name: CreateUpdatedWorkspaceImageResult
  property_count: 1
  slug: workspaces-create-updated-workspace-image-result
- name: CreateWorkspaceBundleRequest
  property_count: 7
  slug: workspaces-create-workspace-bundle-request
- name: CreateWorkspaceBundleResult
  property_count: 1
  slug: workspaces-create-workspace-bundle-result
- name: CreateWorkspaceImageRequest
  property_count: 4
  slug: workspaces-create-workspace-image-request
- name: CreateWorkspaceImageResult
  property_count: 8
  slug: workspaces-create-workspace-image-result
- name: CreateWorkspacesRequest
  property_count: 1
  slug: workspaces-create-workspaces-request
- name: CreateWorkspacesResult
  property_count: 2
  slug: workspaces-create-workspaces-result
- name: DedicatedTenancyCidrRangeList
  property_count: 0
  slug: workspaces-dedicated-tenancy-cidr-range-list
- name: DedicatedTenancyManagementCidrRange
  property_count: 0
  slug: workspaces-dedicated-tenancy-management-cidr-range
- name: DedicatedTenancyModificationStateEnum
  property_count: 0
  slug: workspaces-dedicated-tenancy-modification-state-enum
- name: DedicatedTenancySupportEnum
  property_count: 0
  slug: workspaces-dedicated-tenancy-support-enum
- name: DedicatedTenancySupportResultEnum
  property_count: 0
  slug: workspaces-dedicated-tenancy-support-result-enum
- name: DefaultClientBrandingAttributes
  property_count: 5
  slug: workspaces-default-client-branding-attributes
- name: DefaultImportClientBrandingAttributes
  property_count: 5
  slug: workspaces-default-import-client-branding-attributes
- name: DefaultLogo
  property_count: 0
  slug: workspaces-default-logo
- name: DefaultOu
  property_count: 0
  slug: workspaces-default-ou
- name: DefaultWorkspaceCreationProperties
  property_count: 6
  slug: workspaces-default-workspace-creation-properties
- name: DeletableCertificateBasedAuthPropertiesList
  property_count: 0
  slug: workspaces-deletable-certificate-based-auth-properties-list
- name: DeletableCertificateBasedAuthProperty
  property_count: 0
  slug: workspaces-deletable-certificate-based-auth-property
- name: DeletableSamlPropertiesList
  property_count: 0
  slug: workspaces-deletable-saml-properties-list
- name: DeletableSamlProperty
  property_count: 0
  slug: workspaces-deletable-saml-property
- name: DeleteClientBrandingRequest
  property_count: 2
  slug: workspaces-delete-client-branding-request
- name: DeleteClientBrandingResult
  property_count: 0
  slug: workspaces-delete-client-branding-result
- name: DeleteConnectClientAddInRequest
  property_count: 2
  slug: workspaces-delete-connect-client-add-in-request
- name: DeleteConnectClientAddInResult
  property_count: 0
  slug: workspaces-delete-connect-client-add-in-result
- name: DeleteConnectionAliasRequest
  property_count: 1
  slug: workspaces-delete-connection-alias-request
- name: DeleteConnectionAliasResult
  property_count: 0
  slug: workspaces-delete-connection-alias-result
- name: DeleteIpGroupRequest
  property_count: 1
  slug: workspaces-delete-ip-group-request
- name: DeleteIpGroupResult
  property_count: 0
  slug: workspaces-delete-ip-group-result
- name: DeleteTagsRequest
  property_count: 2
  slug: workspaces-delete-tags-request
- name: DeleteTagsResult
  property_count: 0
  slug: workspaces-delete-tags-result
- name: DeleteWorkspaceBundleRequest
  property_count: 1
  slug: workspaces-delete-workspace-bundle-request
- name: DeleteWorkspaceBundleResult
  property_count: 0
  slug: workspaces-delete-workspace-bundle-result
- name: DeleteWorkspaceImageRequest
  property_count: 1
  slug: workspaces-delete-workspace-image-request
- name: DeleteWorkspaceImageResult
  property_count: 0
  slug: workspaces-delete-workspace-image-result
- name: DeregisterWorkspaceDirectoryRequest
  property_count: 1
  slug: workspaces-deregister-workspace-directory-request
- name: DeregisterWorkspaceDirectoryResult
  property_count: 0
  slug: workspaces-deregister-workspace-directory-result
- name: DescribeAccountModificationsRequest
  property_count: 1
  slug: workspaces-describe-account-modifications-request
- name: DescribeAccountModificationsResult
  property_count: 2
  slug: workspaces-describe-account-modifications-result
- name: DescribeAccountRequest
  property_count: 0
  slug: workspaces-describe-account-request
- name: DescribeAccountResult
  property_count: 2
  slug: workspaces-describe-account-result
- name: DescribeClientBrandingRequest
  property_count: 1
  slug: workspaces-describe-client-branding-request
- name: DescribeClientBrandingResult
  property_count: 6
  slug: workspaces-describe-client-branding-result
- name: DescribeClientPropertiesRequest
  property_count: 1
  slug: workspaces-describe-client-properties-request
- name: DescribeClientPropertiesResult
  property_count: 1
  slug: workspaces-describe-client-properties-result
- name: DescribeConnectClientAddInsRequest
  property_count: 3
  slug: workspaces-describe-connect-client-add-ins-request
- name: DescribeConnectClientAddInsResult
  property_count: 2
  slug: workspaces-describe-connect-client-add-ins-result
- name: DescribeConnectionAliasPermissionsRequest
  property_count: 3
  slug: workspaces-describe-connection-alias-permissions-request
- name: DescribeConnectionAliasPermissionsResult
  property_count: 3
  slug: workspaces-describe-connection-alias-permissions-result
- name: DescribeConnectionAliasesRequest
  property_count: 4
  slug: workspaces-describe-connection-aliases-request
- name: DescribeConnectionAliasesResult
  property_count: 2
  slug: workspaces-describe-connection-aliases-result
- name: DescribeIpGroupsRequest
  property_count: 3
  slug: workspaces-describe-ip-groups-request
- name: DescribeIpGroupsResult
  property_count: 2
  slug: workspaces-describe-ip-groups-result
- name: DescribeTagsRequest
  property_count: 1
  slug: workspaces-describe-tags-request
- name: DescribeTagsResult
  property_count: 1
  slug: workspaces-describe-tags-result
- name: DescribeWorkspaceBundlesRequest
  property_count: 3
  slug: workspaces-describe-workspace-bundles-request
- name: DescribeWorkspaceBundlesResult
  property_count: 2
  slug: workspaces-describe-workspace-bundles-result
- name: DescribeWorkspaceDirectoriesRequest
  property_count: 3
  slug: workspaces-describe-workspace-directories-request
- name: DescribeWorkspaceDirectoriesResult
  property_count: 2
  slug: workspaces-describe-workspace-directories-result
- name: DescribeWorkspaceImagePermissionsRequest
  property_count: 3
  slug: workspaces-describe-workspace-image-permissions-request
- name: DescribeWorkspaceImagePermissionsResult
  property_count: 3
  slug: workspaces-describe-workspace-image-permissions-result
- name: DescribeWorkspaceImagesRequest
  property_count: 4
  slug: workspaces-describe-workspace-images-request
- name: DescribeWorkspaceImagesResult
  property_count: 2
  slug: workspaces-describe-workspace-images-result
- name: DescribeWorkspaceSnapshotsRequest
  property_count: 1
  slug: workspaces-describe-workspace-snapshots-request
- name: DescribeWorkspaceSnapshotsResult
  property_count: 2
  slug: workspaces-describe-workspace-snapshots-result
- name: DescribeWorkspacesConnectionStatusRequest
  property_count: 2
  slug: workspaces-describe-workspaces-connection-status-request
- name: DescribeWorkspacesConnectionStatusResult
  property_count: 2
  slug: workspaces-describe-workspaces-connection-status-result
- name: DescribeWorkspacesRequest
  property_count: 6
  slug: workspaces-describe-workspaces-request
- name: DescribeWorkspacesResult
  property_count: 2
  slug: workspaces-describe-workspaces-result
- name: Description
  property_count: 0
  slug: workspaces-description
- name: DirectoryIdList
  property_count: 0
  slug: workspaces-directory-id-list
- name: DirectoryId
  property_count: 0
  slug: workspaces-directory-id
- name: DirectoryList
  property_count: 0
  slug: workspaces-directory-list
- name: DirectoryName
  property_count: 0
  slug: workspaces-directory-name
- name: DisassociateConnectionAliasRequest
  property_count: 1
  slug: workspaces-disassociate-connection-alias-request
- name: DisassociateConnectionAliasResult
  property_count: 0
  slug: workspaces-disassociate-connection-alias-result
- name: DisassociateIpGroupsRequest
  property_count: 2
  slug: workspaces-disassociate-ip-groups-request
- name: DisassociateIpGroupsResult
  property_count: 0
  slug: workspaces-disassociate-ip-groups-result
- name: DnsIpAddresses
  property_count: 0
  slug: workspaces-dns-ip-addresses
- name: Ec2ImageId
  property_count: 0
  slug: workspaces-ec2-image-id
- name: ErrorType
  property_count: 0
  slug: workspaces-error-type
- name: FailedCreateStandbyWorkspacesRequestList
  property_count: 0
  slug: workspaces-failed-create-standby-workspaces-request-list
- name: FailedCreateStandbyWorkspacesRequest
  property_count: 3
  slug: workspaces-failed-create-standby-workspaces-request
- name: FailedCreateWorkspaceRequest
  property_count: 3
  slug: workspaces-failed-create-workspace-request
- name: FailedCreateWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-create-workspace-requests
- name: FailedRebootWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-reboot-workspace-requests
- name: FailedRebuildWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-rebuild-workspace-requests
- name: FailedStartWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-start-workspace-requests
- name: FailedStopWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-stop-workspace-requests
- name: FailedTerminateWorkspaceRequests
  property_count: 0
  slug: workspaces-failed-terminate-workspace-requests
- name: FailedWorkspaceChangeRequest
  property_count: 3
  slug: workspaces-failed-workspace-change-request
- name: ImagePermission
  property_count: 1
  slug: workspaces-image-permission
- name: ImagePermissions
  property_count: 0
  slug: workspaces-image-permissions
- name: ImageType
  property_count: 0
  slug: workspaces-image-type
- name: ImportClientBrandingRequest
  property_count: 7
  slug: workspaces-import-client-branding-request
- name: ImportClientBrandingResult
  property_count: 6
  slug: workspaces-import-client-branding-result
- name: ImportWorkspaceImageRequest
  property_count: 6
  slug: workspaces-import-workspace-image-request
- name: ImportWorkspaceImageResult
  property_count: 1
  slug: workspaces-import-workspace-image-result
- name: InvalidParameterValuesException
  property_count: 0
  slug: workspaces-invalid-parameter-values-exception
- name: InvalidResourceStateException
  property_count: 0
  slug: workspaces-invalid-resource-state-exception
- name: IosClientBrandingAttributes
  property_count: 7
  slug: workspaces-ios-client-branding-attributes
- name: IosImportClientBrandingAttributes
  property_count: 7
  slug: workspaces-ios-import-client-branding-attributes
- name: IosLogo
  property_count: 0
  slug: workspaces-ios-logo
- name: Ios2XLogo
  property_count: 0
  slug: workspaces-ios2-x-logo
- name: Ios3XLogo
  property_count: 0
  slug: workspaces-ios3-x-logo
- name: IpAddress
  property_count: 0
  slug: workspaces-ip-address
- name: IpGroupDesc
  property_count: 0
  slug: workspaces-ip-group-desc
- name: IpGroupIdList
  property_count: 0
  slug: workspaces-ip-group-id-list
- name: IpGroupId
  property_count: 0
  slug: workspaces-ip-group-id
- name: IpGroupName
  property_count: 0
  slug: workspaces-ip-group-name
- name: IpRevokedRuleList
  property_count: 0
  slug: workspaces-ip-revoked-rule-list
- name: IpRuleDesc
  property_count: 0
  slug: workspaces-ip-rule-desc
- name: IpRuleItem
  property_count: 2
  slug: workspaces-ip-rule-item
- name: IpRuleList
  property_count: 0
  slug: workspaces-ip-rule-list
- name: IpRule
  property_count: 0
  slug: workspaces-ip-rule
- name: Limit
  property_count: 0
  slug: workspaces-limit
- name: ListAvailableManagementCidrRangesRequest
  property_count: 3
  slug: workspaces-list-available-management-cidr-ranges-request
- name: ListAvailableManagementCidrRangesResult
  property_count: 2
  slug: workspaces-list-available-management-cidr-ranges-result
- name: LogUploadEnum
  property_count: 0
  slug: workspaces-log-upload-enum
- name: LoginMessage
  property_count: 0
  slug: workspaces-login-message
- name: ManagementCidrRangeConstraint
  property_count: 0
  slug: workspaces-management-cidr-range-constraint
- name: ManagementCidrRangeMaxResults
  property_count: 0
  slug: workspaces-management-cidr-range-max-results
- name: MigrateWorkspaceRequest
  property_count: 2
  slug: workspaces-migrate-workspace-request
- name: MigrateWorkspaceResult
  property_count: 2
  slug: workspaces-migrate-workspace-result
- name: ModificationResourceEnum
  property_count: 0
  slug: workspaces-modification-resource-enum
- name: ModificationStateEnum
  property_count: 0
  slug: workspaces-modification-state-enum
- name: ModificationStateList
  property_count: 0
  slug: workspaces-modification-state-list
- name: ModificationState
  property_count: 2
  slug: workspaces-modification-state
- name: ModifyAccountRequest
  property_count: 2
  slug: workspaces-modify-account-request
- name: ModifyAccountResult
  property_count: 0
  slug: workspaces-modify-account-result
- name: ModifyCertificateBasedAuthPropertiesRequest
  property_count: 3
  slug: workspaces-modify-certificate-based-auth-properties-request
- name: ModifyCertificateBasedAuthPropertiesResult
  property_count: 0
  slug: workspaces-modify-certificate-based-auth-properties-result
- name: ModifyClientPropertiesRequest
  property_count: 2
  slug: workspaces-modify-client-properties-request
- name: ModifyClientPropertiesResult
  property_count: 0
  slug: workspaces-modify-client-properties-result
- name: ModifySamlPropertiesRequest
  property_count: 3
  slug: workspaces-modify-saml-properties-request
- name: ModifySamlPropertiesResult
  property_count: 0
  slug: workspaces-modify-saml-properties-result
- name: ModifySelfservicePermissionsRequest
  property_count: 2
  slug: workspaces-modify-selfservice-permissions-request
- name: ModifySelfservicePermissionsResult
  property_count: 0
  slug: workspaces-modify-selfservice-permissions-result
- name: ModifyWorkspaceAccessPropertiesRequest
  property_count: 2
  slug: workspaces-modify-workspace-access-properties-request
- name: ModifyWorkspaceAccessPropertiesResult
  property_count: 0
  slug: workspaces-modify-workspace-access-properties-result
- name: ModifyWorkspaceCreationPropertiesRequest
  property_count: 2
  slug: workspaces-modify-workspace-creation-properties-request
- name: ModifyWorkspaceCreationPropertiesResult
  property_count: 0
  slug: workspaces-modify-workspace-creation-properties-result
- name: ModifyWorkspacePropertiesRequest
  property_count: 2
  slug: workspaces-modify-workspace-properties-request
- name: ModifyWorkspacePropertiesResult
  property_count: 0
  slug: workspaces-modify-workspace-properties-result
- name: ModifyWorkspaceStateRequest
  property_count: 2
  slug: workspaces-modify-workspace-state-request
- name: ModifyWorkspaceStateResult
  property_count: 0
  slug: workspaces-modify-workspace-state-result
- name: NonEmptyString
  property_count: 0
  slug: workspaces-non-empty-string
- name: OperatingSystem
  property_count: 1
  slug: workspaces-operating-system
- name: OperatingSystemType
  property_count: 0
  slug: workspaces-operating-system-type
- name: OperationInProgressException
  property_count: 0
  slug: workspaces-operation-in-progress-exception
- name: OperationNotSupportedException
  property_count: 0
  slug: workspaces-operation-not-supported-exception
- name: PaginationToken
  property_count: 0
  slug: workspaces-pagination-token
- name: PendingCreateStandbyWorkspacesRequestList
  property_count: 0
  slug: workspaces-pending-create-standby-workspaces-request-list
- name: PendingCreateStandbyWorkspacesRequest
  property_count: 4
  slug: workspaces-pending-create-standby-workspaces-request
- name: ProtocolList
  property_count: 0
  slug: workspaces-protocol-list
- name: Protocol
  property_count: 0
  slug: workspaces-protocol
- name: RebootRequest
  property_count: 1
  slug: workspaces-reboot-request
- name: RebootWorkspaceRequests
  property_count: 0
  slug: workspaces-reboot-workspace-requests
- name: RebootWorkspacesRequest
  property_count: 1
  slug: workspaces-reboot-workspaces-request
- name: RebootWorkspacesResult
  property_count: 1
  slug: workspaces-reboot-workspaces-result
- name: RebuildRequest
  property_count: 1
  slug: workspaces-rebuild-request
- name: RebuildWorkspaceRequests
  property_count: 0
  slug: workspaces-rebuild-workspace-requests
- name: RebuildWorkspacesRequest
  property_count: 1
  slug: workspaces-rebuild-workspaces-request
- name: RebuildWorkspacesResult
  property_count: 1
  slug: workspaces-rebuild-workspaces-result
- name: ReconnectEnum
  property_count: 0
  slug: workspaces-reconnect-enum
- name: Region
  property_count: 0
  slug: workspaces-region
- name: RegisterWorkspaceDirectoryRequest
  property_count: 6
  slug: workspaces-register-workspace-directory-request
- name: RegisterWorkspaceDirectoryResult
  property_count: 0
  slug: workspaces-register-workspace-directory-result
- name: RegistrationCode
  property_count: 0
  slug: workspaces-registration-code
- name: RelatedWorkspaceProperties
  property_count: 4
  slug: workspaces-related-workspace-properties
- name: RelatedWorkspaces
  property_count: 0
  slug: workspaces-related-workspaces
- name: ResourceAlreadyExistsException
  property_count: 0
  slug: workspaces-resource-already-exists-exception
- name: ResourceAssociatedException
  property_count: 0
  slug: workspaces-resource-associated-exception
- name: ResourceCreationFailedException
  property_count: 0
  slug: workspaces-resource-creation-failed-exception
- name: ResourceIdList
  property_count: 0
  slug: workspaces-resource-id-list
- name: ResourceLimitExceededException
  property_count: 0
  slug: workspaces-resource-limit-exceeded-exception
- name: ResourceNotFoundException
  property_count: 0
  slug: workspaces-resource-not-found-exception
- name: ResourceUnavailableException
  property_count: 0
  slug: workspaces-resource-unavailable-exception
- name: RestoreWorkspaceRequest
  property_count: 1
  slug: workspaces-restore-workspace-request
- name: RestoreWorkspaceResult
  property_count: 0
  slug: workspaces-restore-workspace-result
- name: RevokeIpRulesRequest
  property_count: 2
  slug: workspaces-revoke-ip-rules-request
- name: RevokeIpRulesResult
  property_count: 0
  slug: workspaces-revoke-ip-rules-result
- name: RootStorage
  property_count: 1
  slug: workspaces-root-storage
- name: RootVolumeSizeGib
  property_count: 0
  slug: workspaces-root-volume-size-gib
- name: RunningModeAutoStopTimeoutInMinutes
  property_count: 0
  slug: workspaces-running-mode-auto-stop-timeout-in-minutes
- name: RunningMode
  property_count: 0
  slug: workspaces-running-mode
- name: SamlProperties
  property_count: 3
  slug: workspaces-saml-properties
- name: SamlStatusEnum
  property_count: 0
  slug: workspaces-saml-status-enum
- name: SamlUserAccessUrl
  property_count: 0
  slug: workspaces-saml-user-access-url
- name: SecurityGroupId
  property_count: 0
  slug: workspaces-security-group-id
- name: SelfservicePermissions
  property_count: 5
  slug: workspaces-selfservice-permissions
- name: SnapshotList
  property_count: 0
  slug: workspaces-snapshot-list
- name: Snapshot
  property_count: 1
  slug: workspaces-snapshot
- name: StandbyWorkspaceRelationshipType
  property_count: 0
  slug: workspaces-standby-workspace-relationship-type
- name: StandbyWorkspace
  property_count: 4
  slug: workspaces-standby-workspace
- name: StandbyWorkspacesList
  property_count: 0
  slug: workspaces-standby-workspaces-list
- name: StartRequest
  property_count: 1
  slug: workspaces-start-request
- name: StartWorkspaceRequests
  property_count: 0
  slug: workspaces-start-workspace-requests
- name: StartWorkspacesRequest
  property_count: 1
  slug: workspaces-start-workspaces-request
- name: StartWorkspacesResult
  property_count: 1
  slug: workspaces-start-workspaces-result
- name: StopRequest
  property_count: 1
  slug: workspaces-stop-request
- name: StopWorkspaceRequests
  property_count: 0
  slug: workspaces-stop-workspace-requests
- name: StopWorkspacesRequest
  property_count: 1
  slug: workspaces-stop-workspaces-request
- name: StopWorkspacesResult
  property_count: 1
  slug: workspaces-stop-workspaces-result
- name: SubnetId
  property_count: 0
  slug: workspaces-subnet-id
- name: SubnetIds
  property_count: 0
  slug: workspaces-subnet-ids
- name: TagKeyList
  property_count: 0
  slug: workspaces-tag-key-list
- name: TagKey
  property_count: 0
  slug: workspaces-tag-key
- name: TagList
  property_count: 0
  slug: workspaces-tag-list
- name: Tag
  property_count: 2
  slug: workspaces-tag
- name: TagValue
  property_count: 0
  slug: workspaces-tag-value
- name: TargetWorkspaceState
  property_count: 0
  slug: workspaces-target-workspace-state
- name: Tenancy
  property_count: 0
  slug: workspaces-tenancy
- name: TerminateRequest
  property_count: 1
  slug: workspaces-terminate-request
- name: TerminateWorkspaceRequests
  property_count: 0
  slug: workspaces-terminate-workspace-requests
- name: TerminateWorkspacesRequest
  property_count: 1
  slug: workspaces-terminate-workspaces-request
- name: TerminateWorkspacesResult
  property_count: 1
  slug: workspaces-terminate-workspaces-result
- name: Timestamp
  property_count: 0
  slug: workspaces-timestamp
- name: UnsupportedNetworkConfigurationException
  property_count: 0
  slug: workspaces-unsupported-network-configuration-exception
- name: UnsupportedWorkspaceConfigurationException
  property_count: 0
  slug: workspaces-unsupported-workspace-configuration-exception
- name: UpdateConnectClientAddInRequest
  property_count: 4
  slug: workspaces-update-connect-client-add-in-request
- name: UpdateConnectClientAddInResult
  property_count: 0
  slug: workspaces-update-connect-client-add-in-result
- name: UpdateConnectionAliasPermissionRequest
  property_count: 2
  slug: workspaces-update-connection-alias-permission-request
- name: UpdateConnectionAliasPermissionResult
  property_count: 0
  slug: workspaces-update-connection-alias-permission-result
- name: UpdateDescription
  property_count: 0
  slug: workspaces-update-description
- name: UpdateResult
  property_count: 2
  slug: workspaces-update-result
- name: UpdateRulesOfIpGroupRequest
  property_count: 2
  slug: workspaces-update-rules-of-ip-group-request
- name: UpdateRulesOfIpGroupResult
  property_count: 0
  slug: workspaces-update-rules-of-ip-group-result
- name: UpdateWorkspaceBundleRequest
  property_count: 2
  slug: workspaces-update-workspace-bundle-request
- name: UpdateWorkspaceBundleResult
  property_count: 0
  slug: workspaces-update-workspace-bundle-result
- name: UpdateWorkspaceImagePermissionRequest
  property_count: 3
  slug: workspaces-update-workspace-image-permission-request
- name: UpdateWorkspaceImagePermissionResult
  property_count: 0
  slug: workspaces-update-workspace-image-permission-result
- name: UserName
  property_count: 0
  slug: workspaces-user-name
- name: UserStorage
  property_count: 1
  slug: workspaces-user-storage
- name: UserVolumeSizeGib
  property_count: 0
  slug: workspaces-user-volume-size-gib
- name: VolumeEncryptionKey
  property_count: 0
  slug: workspaces-volume-encryption-key
- name: WorkspaceAccessProperties
  property_count: 8
  slug: workspaces-workspace-access-properties
- name: WorkspaceBundleDescription
  property_count: 0
  slug: workspaces-workspace-bundle-description
- name: WorkspaceBundleName
  property_count: 0
  slug: workspaces-workspace-bundle-name
- name: WorkspaceBundle
  property_count: 12
  slug: workspaces-workspace-bundle
- name: WorkspaceBundleState
  property_count: 0
  slug: workspaces-workspace-bundle-state
- name: WorkspaceConnectionStatusList
  property_count: 0
  slug: workspaces-workspace-connection-status-list
- name: WorkspaceConnectionStatus
  property_count: 4
  slug: workspaces-workspace-connection-status
- name: WorkspaceCreationProperties
  property_count: 6
  slug: workspaces-workspace-creation-properties
- name: WorkspaceDirectory
  property_count: 18
  slug: workspaces-workspace-directory
- name: WorkspaceDirectoryState
  property_count: 0
  slug: workspaces-workspace-directory-state
- name: WorkspaceDirectoryType
  property_count: 0
  slug: workspaces-workspace-directory-type
- name: WorkspaceErrorCode
  property_count: 0
  slug: workspaces-workspace-error-code
- name: WorkspaceIdList
  property_count: 0
  slug: workspaces-workspace-id-list
- name: WorkspaceId
  property_count: 0
  slug: workspaces-workspace-id
- name: WorkspaceImageDescription
  property_count: 0
  slug: workspaces-workspace-image-description
- name: WorkspaceImageErrorCode
  property_count: 0
  slug: workspaces-workspace-image-error-code
- name: WorkspaceImageIdList
  property_count: 0
  slug: workspaces-workspace-image-id-list
- name: WorkspaceImageId
  property_count: 0
  slug: workspaces-workspace-image-id
- name: WorkspaceImageIngestionProcess
  property_count: 0
  slug: workspaces-workspace-image-ingestion-process
- name: WorkspaceImageList
  property_count: 0
  slug: workspaces-workspace-image-list
- name: WorkspaceImageName
  property_count: 0
  slug: workspaces-workspace-image-name
- name: WorkspaceImageRequiredTenancy
  property_count: 0
  slug: workspaces-workspace-image-required-tenancy
- name: WorkspaceImage
  property_count: 11
  slug: workspaces-workspace-image
- name: WorkspaceImageState
  property_count: 0
  slug: workspaces-workspace-image-state
- name: WorkspaceList
  property_count: 0
  slug: workspaces-workspace-list
- name: WorkspaceProperties
  property_count: 6
  slug: workspaces-workspace-properties
- name: WorkspaceRequestList
  property_count: 0
  slug: workspaces-workspace-request-list
- name: WorkspaceRequest
  property_count: 8
  slug: workspaces-workspace-request
- name: Workspace
  property_count: 16
  slug: workspaces-workspace
- name: WorkspaceState
  property_count: 0
  slug: workspaces-workspace-state
- name: WorkspacesDefaultRoleNotFoundException
  property_count: 0
  slug: workspaces-workspaces-default-role-not-found-exception
- name: WorkspacesIpGroup
  property_count: 4
  slug: workspaces-workspaces-ip-group
- name: WorkspacesIpGroupsList
  property_count: 0
  slug: workspaces-workspaces-ip-groups-list
json_structures:
- name: Workspaces Access Denied Exception Structure
  property_count: 0
  slug: workspaces-access-denied-exception-structure
- name: Workspaces Access Property Value Structure
  property_count: 0
  slug: workspaces-access-property-value-structure
- name: Workspaces Account Modification List Structure
  property_count: 0
  slug: workspaces-account-modification-list-structure
- name: Workspaces Account Modification Structure
  property_count: 6
  slug: workspaces-account-modification-structure
- name: Workspaces Add In Name Structure
  property_count: 0
  slug: workspaces-add-in-name-structure
- name: Workspaces Add In Url Structure
  property_count: 0
  slug: workspaces-add-in-url-structure
- name: Workspaces Alias Structure
  property_count: 0
  slug: workspaces-alias-structure
- name: Workspaces Amazon Uuid Structure
  property_count: 0
  slug: workspaces-amazon-uuid-structure
- name: Workspaces Application List Structure
  property_count: 0
  slug: workspaces-application-list-structure
- name: Workspaces Application Structure
  property_count: 0
  slug: workspaces-application-structure
- name: Workspaces Arn Structure
  property_count: 0
  slug: workspaces-arn-structure
- name: Workspaces Associate Connection Alias Request Structure
  property_count: 2
  slug: workspaces-associate-connection-alias-request-structure
- name: Workspaces Associate Connection Alias Result Structure
  property_count: 1
  slug: workspaces-associate-connection-alias-result-structure
- name: Workspaces Associate Ip Groups Request Structure
  property_count: 2
  slug: workspaces-associate-ip-groups-request-structure
- name: Workspaces Associate Ip Groups Result Structure
  property_count: 0
  slug: workspaces-associate-ip-groups-result-structure
- name: Workspaces Association Status Structure
  property_count: 0
  slug: workspaces-association-status-structure
- name: Workspaces Authorize Ip Rules Request Structure
  property_count: 2
  slug: workspaces-authorize-ip-rules-request-structure
- name: Workspaces Authorize Ip Rules Result Structure
  property_count: 0
  slug: workspaces-authorize-ip-rules-result-structure
- name: Workspaces Aws Account Structure
  property_count: 0
  slug: workspaces-aws-account-structure
- name: Workspaces Boolean Object Structure
  property_count: 0
  slug: workspaces-boolean-object-structure
- name: Workspaces Bundle Id List Structure
  property_count: 0
  slug: workspaces-bundle-id-list-structure
- name: Workspaces Bundle Id Structure
  property_count: 0
  slug: workspaces-bundle-id-structure
- name: Workspaces Bundle List Structure
  property_count: 0
  slug: workspaces-bundle-list-structure
- name: Workspaces Bundle Owner Structure
  property_count: 0
  slug: workspaces-bundle-owner-structure
- name: Workspaces Bundle Type Structure
  property_count: 0
  slug: workspaces-bundle-type-structure
- name: Workspaces Certificate Authority Arn Structure
  property_count: 0
  slug: workspaces-certificate-authority-arn-structure
- name: Workspaces Certificate Based Auth Properties Structure
  property_count: 2
  slug: workspaces-certificate-based-auth-properties-structure
- name: Workspaces Certificate Based Auth Status Enum Structure
  property_count: 0
  slug: workspaces-certificate-based-auth-status-enum-structure
- name: Workspaces Client Device Type List Structure
  property_count: 0
  slug: workspaces-client-device-type-list-structure
- name: Workspaces Client Device Type Structure
  property_count: 0
  slug: workspaces-client-device-type-structure
- name: Workspaces Client Email Structure
  property_count: 0
  slug: workspaces-client-email-structure
- name: Workspaces Client Locale Structure
  property_count: 0
  slug: workspaces-client-locale-structure
- name: Workspaces Client Login Message Structure
  property_count: 0
  slug: workspaces-client-login-message-structure
- name: Workspaces Client Properties List Structure
  property_count: 0
  slug: workspaces-client-properties-list-structure
- name: Workspaces Client Properties Result Structure
  property_count: 2
  slug: workspaces-client-properties-result-structure
- name: Workspaces Client Properties Structure
  property_count: 2
  slug: workspaces-client-properties-structure
- name: Workspaces Client Url Structure
  property_count: 0
  slug: workspaces-client-url-structure
- name: Workspaces Compute Structure
  property_count: 0
  slug: workspaces-compute-structure
- name: Workspaces Compute Type Structure
  property_count: 1
  slug: workspaces-compute-type-structure
- name: Workspaces Computer Name Structure
  property_count: 0
  slug: workspaces-computer-name-structure
- name: Workspaces Connect Client Add In List Structure
  property_count: 0
  slug: workspaces-connect-client-add-in-list-structure
- name: Workspaces Connect Client Add In Structure
  property_count: 4
  slug: workspaces-connect-client-add-in-structure
- name: Workspaces Connection Alias Association List Structure
  property_count: 0
  slug: workspaces-connection-alias-association-list-structure
- name: Workspaces Connection Alias Association Structure
  property_count: 4
  slug: workspaces-connection-alias-association-structure
- name: Workspaces Connection Alias Id List Structure
  property_count: 0
  slug: workspaces-connection-alias-id-list-structure
- name: Workspaces Connection Alias Id Structure
  property_count: 0
  slug: workspaces-connection-alias-id-structure
- name: Workspaces Connection Alias List Structure
  property_count: 0
  slug: workspaces-connection-alias-list-structure
- name: Workspaces Connection Alias Permission Structure
  property_count: 2
  slug: workspaces-connection-alias-permission-structure
- name: Workspaces Connection Alias Permissions Structure
  property_count: 0
  slug: workspaces-connection-alias-permissions-structure
- name: Workspaces Connection Alias State Structure
  property_count: 0
  slug: workspaces-connection-alias-state-structure
- name: Workspaces Connection Alias Structure
  property_count: 5
  slug: workspaces-connection-alias-structure
- name: Workspaces Connection Identifier Structure
  property_count: 0
  slug: workspaces-connection-identifier-structure
- name: Workspaces Connection State Structure
  property_count: 0
  slug: workspaces-connection-state-structure
- name: Workspaces Connection String Structure
  property_count: 0
  slug: workspaces-connection-string-structure
- name: Workspaces Copy Workspace Image Request Structure
  property_count: 5
  slug: workspaces-copy-workspace-image-request-structure
- name: Workspaces Copy Workspace Image Result Structure
  property_count: 1
  slug: workspaces-copy-workspace-image-result-structure
- name: Workspaces Create Connect Client Add In Request Structure
  property_count: 3
  slug: workspaces-create-connect-client-add-in-request-structure
- name: Workspaces Create Connect Client Add In Result Structure
  property_count: 1
  slug: workspaces-create-connect-client-add-in-result-structure
- name: Workspaces Create Connection Alias Request Structure
  property_count: 2
  slug: workspaces-create-connection-alias-request-structure
- name: Workspaces Create Connection Alias Result Structure
  property_count: 1
  slug: workspaces-create-connection-alias-result-structure
- name: Workspaces Create Ip Group Request Structure
  property_count: 4
  slug: workspaces-create-ip-group-request-structure
- name: Workspaces Create Ip Group Result Structure
  property_count: 1
  slug: workspaces-create-ip-group-result-structure
- name: Workspaces Create Standby Workspaces Request Structure
  property_count: 2
  slug: workspaces-create-standby-workspaces-request-structure
- name: Workspaces Create Standby Workspaces Result Structure
  property_count: 2
  slug: workspaces-create-standby-workspaces-result-structure
- name: Workspaces Create Tags Request Structure
  property_count: 2
  slug: workspaces-create-tags-request-structure
- name: Workspaces Create Tags Result Structure
  property_count: 0
  slug: workspaces-create-tags-result-structure
- name: Workspaces Create Updated Workspace Image Request Structure
  property_count: 4
  slug: workspaces-create-updated-workspace-image-request-structure
- name: Workspaces Create Updated Workspace Image Result Structure
  property_count: 1
  slug: workspaces-create-updated-workspace-image-result-structure
- name: Workspaces Create Workspace Bundle Request Structure
  property_count: 7
  slug: workspaces-create-workspace-bundle-request-structure
- name: Workspaces Create Workspace Bundle Result Structure
  property_count: 1
  slug: workspaces-create-workspace-bundle-result-structure
- name: Workspaces Create Workspace Image Request Structure
  property_count: 4
  slug: workspaces-create-workspace-image-request-structure
- name: Workspaces Create Workspace Image Result Structure
  property_count: 8
  slug: workspaces-create-workspace-image-result-structure
- name: Workspaces Create Workspaces Request Structure
  property_count: 1
  slug: workspaces-create-workspaces-request-structure
- name: Workspaces Create Workspaces Result Structure
  property_count: 2
  slug: workspaces-create-workspaces-result-structure
- name: Workspaces Dedicated Tenancy Cidr Range List Structure
  property_count: 0
  slug: workspaces-dedicated-tenancy-cidr-range-list-structure
- name: Workspaces Dedicated Tenancy Management Cidr Range Structure
  property_count: 0
  slug: workspaces-dedicated-tenancy-management-cidr-range-structure
- name: Workspaces Dedicated Tenancy Modification State Enum Structure
  property_count: 0
  slug: workspaces-dedicated-tenancy-modification-state-enum-structure
- name: Workspaces Dedicated Tenancy Support Enum Structure
  property_count: 0
  slug: workspaces-dedicated-tenancy-support-enum-structure
- name: Workspaces Dedicated Tenancy Support Result Enum Structure
  property_count: 0
  slug: workspaces-dedicated-tenancy-support-result-enum-structure
- name: Workspaces Default Client Branding Attributes Structure
  property_count: 5
  slug: workspaces-default-client-branding-attributes-structure
- name: Workspaces Default Import Client Branding Attributes Structure
  property_count: 5
  slug: workspaces-default-import-client-branding-attributes-structure
- name: Workspaces Default Logo Structure
  property_count: 0
  slug: workspaces-default-logo-structure
- name: Workspaces Default Ou Structure
  property_count: 0
  slug: workspaces-default-ou-structure
- name: Workspaces Default Workspace Creation Properties Structure
  property_count: 6
  slug: workspaces-default-workspace-creation-properties-structure
- name: Workspaces Deletable Certificate Based Auth Properties List Structure
  property_count: 0
  slug: workspaces-deletable-certificate-based-auth-properties-list-structure
- name: Workspaces Deletable Certificate Based Auth Property Structure
  property_count: 0
  slug: workspaces-deletable-certificate-based-auth-property-structure
- name: Workspaces Deletable Saml Properties List Structure
  property_count: 0
  slug: workspaces-deletable-saml-properties-list-structure
- name: Workspaces Deletable Saml Property Structure
  property_count: 0
  slug: workspaces-deletable-saml-property-structure
- name: Workspaces Delete Client Branding Request Structure
  property_count: 2
  slug: workspaces-delete-client-branding-request-structure
- name: Workspaces Delete Client Branding Result Structure
  property_count: 0
  slug: workspaces-delete-client-branding-result-structure
- name: Workspaces Delete Connect Client Add In Request Structure
  property_count: 2
  slug: workspaces-delete-connect-client-add-in-request-structure
- name: Workspaces Delete Connect Client Add In Result Structure
  property_count: 0
  slug: workspaces-delete-connect-client-add-in-result-structure
- name: Workspaces Delete Connection Alias Request Structure
  property_count: 1
  slug: workspaces-delete-connection-alias-request-structure
- name: Workspaces Delete Connection Alias Result Structure
  property_count: 0
  slug: workspaces-delete-connection-alias-result-structure
- name: Workspaces Delete Ip Group Request Structure
  property_count: 1
  slug: workspaces-delete-ip-group-request-structure
- name: Workspaces Delete Ip Group Result Structure
  property_count: 0
  slug: workspaces-delete-ip-group-result-structure
- name: Workspaces Delete Tags Request Structure
  property_count: 2
  slug: workspaces-delete-tags-request-structure
- name: Workspaces Delete Tags Result Structure
  property_count: 0
  slug: workspaces-delete-tags-result-structure
- name: Workspaces Delete Workspace Bundle Request Structure
  property_count: 1
  slug: workspaces-delete-workspace-bundle-request-structure
- name: Workspaces Delete Workspace Bundle Result Structure
  property_count: 0
  slug: workspaces-delete-workspace-bundle-result-structure
- name: Workspaces Delete Workspace Image Request Structure
  property_count: 1
  slug: workspaces-delete-workspace-image-request-structure
- name: Workspaces Delete Workspace Image Result Structure
  property_count: 0
  slug: workspaces-delete-workspace-image-result-structure
- name: Workspaces Deregister Workspace Directory Request Structure
  property_count: 1
  slug: workspaces-deregister-workspace-directory-request-structure
- name: Workspaces Deregister Workspace Directory Result Structure
  property_count: 0
  slug: workspaces-deregister-workspace-directory-result-structure
- name: Workspaces Describe Account Modifications Request Structure
  property_count: 1
  slug: workspaces-describe-account-modifications-request-structure
- name: Workspaces Describe Account Modifications Result Structure
  property_count: 2
  slug: workspaces-describe-account-modifications-result-structure
- name: Workspaces Describe Account Request Structure
  property_count: 0
  slug: workspaces-describe-account-request-structure
- name: Workspaces Describe Account Result Structure
  property_count: 2
  slug: workspaces-describe-account-result-structure
- name: Workspaces Describe Client Branding Request Structure
  property_count: 1
  slug: workspaces-describe-client-branding-request-structure
- name: Workspaces Describe Client Branding Result Structure
  property_count: 6
  slug: workspaces-describe-client-branding-result-structure
- name: Workspaces Describe Client Properties Request Structure
  property_count: 1
  slug: workspaces-describe-client-properties-request-structure
- name: Workspaces Describe Client Properties Result Structure
  property_count: 1
  slug: workspaces-describe-client-properties-result-structure
- name: Workspaces Describe Connect Client Add Ins Request Structure
  property_count: 3
  slug: workspaces-describe-connect-client-add-ins-request-structure
- name: Workspaces Describe Connect Client Add Ins Result Structure
  property_count: 2
  slug: workspaces-describe-connect-client-add-ins-result-structure
- name: Workspaces Describe Connection Alias Permissions Request Structure
  property_count: 3
  slug: workspaces-describe-connection-alias-permissions-request-structure
- name: Workspaces Describe Connection Alias Permissions Result Structure
  property_count: 3
  slug: workspaces-describe-connection-alias-permissions-result-structure
- name: Workspaces Describe Connection Aliases Request Structure
  property_count: 4
  slug: workspaces-describe-connection-aliases-request-structure
- name: Workspaces Describe Connection Aliases Result Structure
  property_count: 2
  slug: workspaces-describe-connection-aliases-result-structure
- name: Workspaces Describe Ip Groups Request Structure
  property_count: 3
  slug: workspaces-describe-ip-groups-request-structure
- name: Workspaces Describe Ip Groups Result Structure
  property_count: 2
  slug: workspaces-describe-ip-groups-result-structure
- name: Workspaces Describe Tags Request Structure
  property_count: 1
  slug: workspaces-describe-tags-request-structure
- name: Workspaces Describe Tags Result Structure
  property_count: 1
  slug: workspaces-describe-tags-result-structure
- name: Workspaces Describe Workspace Bundles Request Structure
  property_count: 3
  slug: workspaces-describe-workspace-bundles-request-structure
- name: Workspaces Describe Workspace Bundles Result Structure
  property_count: 2
  slug: workspaces-describe-workspace-bundles-result-structure
- name: Workspaces Describe Workspace Directories Request Structure
  property_count: 3
  slug: workspaces-describe-workspace-directories-request-structure
- name: Workspaces Describe Workspace Directories Result Structure
  property_count: 2
  slug: workspaces-describe-workspace-directories-result-structure
- name: Workspaces Describe Workspace Image Permissions Request Structure
  property_count: 3
  slug: workspaces-describe-workspace-image-permissions-request-structure
- name: Workspaces Describe Workspace Image Permissions Result Structure
  property_count: 3
  slug: workspaces-describe-workspace-image-permissions-result-structure
- name: Workspaces Describe Workspace Images Request Structure
  property_count: 4
  slug: workspaces-describe-workspace-images-request-structure
- name: Workspaces Describe Workspace Images Result Structure
  property_count: 2
  slug: workspaces-describe-workspace-images-result-structure
- name: Workspaces Describe Workspace Snapshots Request Structure
  property_count: 1
  slug: workspaces-describe-workspace-snapshots-request-structure
- name: Workspaces Describe Workspace Snapshots Result Structure
  property_count: 2
  slug: workspaces-describe-workspace-snapshots-result-structure
- name: Workspaces Describe Workspaces Connection Status Request Structure
  property_count: 2
  slug: workspaces-describe-workspaces-connection-status-request-structure
- name: Workspaces Describe Workspaces Connection Status Result Structure
  property_count: 2
  slug: workspaces-describe-workspaces-connection-status-result-structure
- name: Workspaces Describe Workspaces Request Structure
  property_count: 6
  slug: workspaces-describe-workspaces-request-structure
- name: Workspaces Describe Workspaces Result Structure
  property_count: 2
  slug: workspaces-describe-workspaces-result-structure
- name: Workspaces Description Structure
  property_count: 0
  slug: workspaces-description-structure
- name: Workspaces Directory Id List Structure
  property_count: 0
  slug: workspaces-directory-id-list-structure
- name: Workspaces Directory Id Structure
  property_count: 0
  slug: workspaces-directory-id-structure
- name: Workspaces Directory List Structure
  property_count: 0
  slug: workspaces-directory-list-structure
- name: Workspaces Directory Name Structure
  property_count: 0
  slug: workspaces-directory-name-structure
- name: Workspaces Disassociate Connection Alias Request Structure
  property_count: 1
  slug: workspaces-disassociate-connection-alias-request-structure
- name: Workspaces Disassociate Connection Alias Result Structure
  property_count: 0
  slug: workspaces-disassociate-connection-alias-result-structure
- name: Workspaces Disassociate Ip Groups Request Structure
  property_count: 2
  slug: workspaces-disassociate-ip-groups-request-structure
- name: Workspaces Disassociate Ip Groups Result Structure
  property_count: 0
  slug: workspaces-disassociate-ip-groups-result-structure
- name: Workspaces Dns Ip Addresses Structure
  property_count: 0
  slug: workspaces-dns-ip-addresses-structure
- name: Workspaces Ec2 Image Id Structure
  property_count: 0
  slug: workspaces-ec2-image-id-structure
- name: Workspaces Error Type Structure
  property_count: 0
  slug: workspaces-error-type-structure
- name: Workspaces Failed Create Standby Workspaces Request List Structure
  property_count: 0
  slug: workspaces-failed-create-standby-workspaces-request-list-structure
- name: Workspaces Failed Create Standby Workspaces Request Structure
  property_count: 3
  slug: workspaces-failed-create-standby-workspaces-request-structure
- name: Workspaces Failed Create Workspace Request Structure
  property_count: 3
  slug: workspaces-failed-create-workspace-request-structure
- name: Workspaces Failed Create Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-create-workspace-requests-structure
- name: Workspaces Failed Reboot Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-reboot-workspace-requests-structure
- name: Workspaces Failed Rebuild Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-rebuild-workspace-requests-structure
- name: Workspaces Failed Start Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-start-workspace-requests-structure
- name: Workspaces Failed Stop Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-stop-workspace-requests-structure
- name: Workspaces Failed Terminate Workspace Requests Structure
  property_count: 0
  slug: workspaces-failed-terminate-workspace-requests-structure
- name: Workspaces Failed Workspace Change Request Structure
  property_count: 3
  slug: workspaces-failed-workspace-change-request-structure
- name: Workspaces Image Permission Structure
  property_count: 1
  slug: workspaces-image-permission-structure
- name: Workspaces Image Permissions Structure
  property_count: 0
  slug: workspaces-image-permissions-structure
- name: Workspaces Image Type Structure
  property_count: 0
  slug: workspaces-image-type-structure
- name: Workspaces Import Client Branding Request Structure
  property_count: 7
  slug: workspaces-import-client-branding-request-structure
- name: Workspaces Import Client Branding Result Structure
  property_count: 6
  slug: workspaces-import-client-branding-result-structure
- name: Workspaces Import Workspace Image Request Structure
  property_count: 6
  slug: workspaces-import-workspace-image-request-structure
- name: Workspaces Import Workspace Image Result Structure
  property_count: 1
  slug: workspaces-import-workspace-image-result-structure
- name: Workspaces Invalid Parameter Values Exception Structure
  property_count: 0
  slug: workspaces-invalid-parameter-values-exception-structure
- name: Workspaces Invalid Resource State Exception Structure
  property_count: 0
  slug: workspaces-invalid-resource-state-exception-structure
- name: Workspaces Ios Client Branding Attributes Structure
  property_count: 7
  slug: workspaces-ios-client-branding-attributes-structure
- name: Workspaces Ios Import Client Branding Attributes Structure
  property_count: 7
  slug: workspaces-ios-import-client-branding-attributes-structure
- name: Workspaces Ios Logo Structure
  property_count: 0
  slug: workspaces-ios-logo-structure
- name: Workspaces Ios2 X Logo Structure
  property_count: 0
  slug: workspaces-ios2-x-logo-structure
- name: Workspaces Ios3 X Logo Structure
  property_count: 0
  slug: workspaces-ios3-x-logo-structure
- name: Workspaces Ip Address Structure
  property_count: 0
  slug: workspaces-ip-address-structure
- name: Workspaces Ip Group Desc Structure
  property_count: 0
  slug: workspaces-ip-group-desc-structure
- name: Workspaces Ip Group Id List Structure
  property_count: 0
  slug: workspaces-ip-group-id-list-structure
- name: Workspaces Ip Group Id Structure
  property_count: 0
  slug: workspaces-ip-group-id-structure
- name: Workspaces Ip Group Name Structure
  property_count: 0
  slug: workspaces-ip-group-name-structure
- name: Workspaces Ip Revoked Rule List Structure
  property_count: 0
  slug: workspaces-ip-revoked-rule-list-structure
- name: Workspaces Ip Rule Desc Structure
  property_count: 0
  slug: workspaces-ip-rule-desc-structure
- name: Workspaces Ip Rule Item Structure
  property_count: 2
  slug: workspaces-ip-rule-item-structure
- name: Workspaces Ip Rule List Structure
  property_count: 0
  slug: workspaces-ip-rule-list-structure
- name: Workspaces Ip Rule Structure
  property_count: 0
  slug: workspaces-ip-rule-structure
- name: Workspaces Limit Structure
  property_count: 0
  slug: workspaces-limit-structure
- name: Workspaces List Available Management Cidr Ranges Request Structure
  property_count: 3
  slug: workspaces-list-available-management-cidr-ranges-request-structure
- name: Workspaces List Available Management Cidr Ranges Result Structure
  property_count: 2
  slug: workspaces-list-available-management-cidr-ranges-result-structure
- name: Workspaces Log Upload Enum Structure
  property_count: 0
  slug: workspaces-log-upload-enum-structure
- name: Workspaces Login Message Structure
  property_count: 0
  slug: workspaces-login-message-structure
- name: Workspaces Management Cidr Range Constraint Structure
  property_count: 0
  slug: workspaces-management-cidr-range-constraint-structure
- name: Workspaces Management Cidr Range Max Results Structure
  property_count: 0
  slug: workspaces-management-cidr-range-max-results-structure
- name: Workspaces Migrate Workspace Request Structure
  property_count: 2
  slug: workspaces-migrate-workspace-request-structure
- name: Workspaces Migrate Workspace Result Structure
  property_count: 2
  slug: workspaces-migrate-workspace-result-structure
- name: Workspaces Modification Resource Enum Structure
  property_count: 0
  slug: workspaces-modification-resource-enum-structure
- name: Workspaces Modification State Enum Structure
  property_count: 0
  slug: workspaces-modification-state-enum-structure
- name: Workspaces Modification State List Structure
  property_count: 0
  slug: workspaces-modification-state-list-structure
- name: Workspaces Modification State Structure
  property_count: 2
  slug: workspaces-modification-state-structure
- name: Workspaces Modify Account Request Structure
  property_count: 2
  slug: workspaces-modify-account-request-structure
- name: Workspaces Modify Account Result Structure
  property_count: 0
  slug: workspaces-modify-account-result-structure
- name: Workspaces Modify Certificate Based Auth Properties Request Structure
  property_count: 3
  slug: workspaces-modify-certificate-based-auth-properties-request-structure
- name: Workspaces Modify Certificate Based Auth Properties Result Structure
  property_count: 0
  slug: workspaces-modify-certificate-based-auth-properties-result-structure
- name: Workspaces Modify Client Properties Request Structure
  property_count: 2
  slug: workspaces-modify-client-properties-request-structure
- name: Workspaces Modify Client Properties Result Structure
  property_count: 0
  slug: workspaces-modify-client-properties-result-structure
- name: Workspaces Modify Saml Properties Request Structure
  property_count: 3
  slug: workspaces-modify-saml-properties-request-structure
- name: Workspaces Modify Saml Properties Result Structure
  property_count: 0
  slug: workspaces-modify-saml-properties-result-structure
- name: Workspaces Modify Selfservice Permissions Request Structure
  property_count: 2
  slug: workspaces-modify-selfservice-permissions-request-structure
- name: Workspaces Modify Selfservice Permissions Result Structure
  property_count: 0
  slug: workspaces-modify-selfservice-permissions-result-structure
- name: Workspaces Modify Workspace Access Properties Request Structure
  property_count: 2
  slug: workspaces-modify-workspace-access-properties-request-structure
- name: Workspaces Modify Workspace Access Properties Result Structure
  property_count: 0
  slug: workspaces-modify-workspace-access-properties-result-structure
- name: Workspaces Modify Workspace Creation Properties Request Structure
  property_count: 2
  slug: workspaces-modify-workspace-creation-properties-request-structure
- name: Workspaces Modify Workspace Creation Properties Result Structure
  property_count: 0
  slug: workspaces-modify-workspace-creation-properties-result-structure
- name: Workspaces Modify Workspace Properties Request Structure
  property_count: 2
  slug: workspaces-modify-workspace-properties-request-structure
- name: Workspaces Modify Workspace Properties Result Structure
  property_count: 0
  slug: workspaces-modify-workspace-properties-result-structure
- name: Workspaces Modify Workspace State Request Structure
  property_count: 2
  slug: workspaces-modify-workspace-state-request-structure
- name: Workspaces Modify Workspace State Result Structure
  property_count: 0
  slug: workspaces-modify-workspace-state-result-structure
- name: Workspaces Non Empty String Structure
  property_count: 0
  slug: workspaces-non-empty-string-structure
- name: Workspaces Operating System Structure
  property_count: 1
  slug: workspaces-operating-system-structure
- name: Workspaces Operating System Type Structure
  property_count: 0
  slug: workspaces-operating-system-type-structure
- name: Workspaces Operation In Progress Exception Structure
  property_count: 0
  slug: workspaces-operation-in-progress-exception-structure
- name: Workspaces Operation Not Supported Exception Structure
  property_count: 0
  slug: workspaces-operation-not-supported-exception-structure
- name: Workspaces Pagination Token Structure
  property_count: 0
  slug: workspaces-pagination-token-structure
- name: Workspaces Pending Create Standby Workspaces Request List Structure
  property_count: 0
  slug: workspaces-pending-create-standby-workspaces-request-list-structure
- name: Workspaces Pending Create Standby Workspaces Request Structure
  property_count: 4
  slug: workspaces-pending-create-standby-workspaces-request-structure
- name: Workspaces Protocol List Structure
  property_count: 0
  slug: workspaces-protocol-list-structure
- name: Workspaces Protocol Structure
  property_count: 0
  slug: workspaces-protocol-structure
- name: Workspaces Reboot Request Structure
  property_count: 1
  slug: workspaces-reboot-request-structure
- name: Workspaces Reboot Workspace Requests Structure
  property_count: 0
  slug: workspaces-reboot-workspace-requests-structure
- name: Workspaces Reboot Workspaces Request Structure
  property_count: 1
  slug: workspaces-reboot-workspaces-request-structure
- name: Workspaces Reboot Workspaces Result Structure
  property_count: 1
  slug: workspaces-reboot-workspaces-result-structure
- name: Workspaces Rebuild Request Structure
  property_count: 1
  slug: workspaces-rebuild-request-structure
- name: Workspaces Rebuild Workspace Requests Structure
  property_count: 0
  slug: workspaces-rebuild-workspace-requests-structure
- name: Workspaces Rebuild Workspaces Request Structure
  property_count: 1
  slug: workspaces-rebuild-workspaces-request-structure
- name: Workspaces Rebuild Workspaces Result Structure
  property_count: 1
  slug: workspaces-rebuild-workspaces-result-structure
- name: Workspaces Reconnect Enum Structure
  property_count: 0
  slug: workspaces-reconnect-enum-structure
- name: Workspaces Region Structure
  property_count: 0
  slug: workspaces-region-structure
- name: Workspaces Register Workspace Directory Request Structure
  property_count: 6
  slug: workspaces-register-workspace-directory-request-structure
- name: Workspaces Register Workspace Directory Result Structure
  property_count: 0
  slug: workspaces-register-workspace-directory-result-structure
- name: Workspaces Registration Code Structure
  property_count: 0
  slug: workspaces-registration-code-structure
- name: Workspaces Related Workspace Properties Structure
  property_count: 4
  slug: workspaces-related-workspace-properties-structure
- name: Workspaces Related Workspaces Structure
  property_count: 0
  slug: workspaces-related-workspaces-structure
- name: Workspaces Resource Already Exists Exception Structure
  property_count: 0
  slug: workspaces-resource-already-exists-exception-structure
- name: Workspaces Resource Associated Exception Structure
  property_count: 0
  slug: workspaces-resource-associated-exception-structure
- name: Workspaces Resource Creation Failed Exception Structure
  property_count: 0
  slug: workspaces-resource-creation-failed-exception-structure
- name: Workspaces Resource Id List Structure
  property_count: 0
  slug: workspaces-resource-id-list-structure
- name: Workspaces Resource Limit Exceeded Exception Structure
  property_count: 0
  slug: workspaces-resource-limit-exceeded-exception-structure
- name: Workspaces Resource Not Found Exception Structure
  property_count: 0
  slug: workspaces-resource-not-found-exception-structure
- name: Workspaces Resource Unavailable Exception Structure
  property_count: 0
  slug: workspaces-resource-unavailable-exception-structure
- name: Workspaces Restore Workspace Request Structure
  property_count: 1
  slug: workspaces-restore-workspace-request-structure
- name: Workspaces Restore Workspace Result Structure
  property_count: 0
  slug: workspaces-restore-workspace-result-structure
- name: Workspaces Revoke Ip Rules Request Structure
  property_count: 2
  slug: workspaces-revoke-ip-rules-request-structure
- name: Workspaces Revoke Ip Rules Result Structure
  property_count: 0
  slug: workspaces-revoke-ip-rules-result-structure
- name: Workspaces Root Storage Structure
  property_count: 1
  slug: workspaces-root-storage-structure
- name: Workspaces Root Volume Size Gib Structure
  property_count: 0
  slug: workspaces-root-volume-size-gib-structure
- name: Workspaces Running Mode Auto Stop Timeout In Minutes Structure
  property_count: 0
  slug: workspaces-running-mode-auto-stop-timeout-in-minutes-structure
- name: Workspaces Running Mode Structure
  property_count: 0
  slug: workspaces-running-mode-structure
- name: Workspaces Saml Properties Structure
  property_count: 3
  slug: workspaces-saml-properties-structure
- name: Workspaces Saml Status Enum Structure
  property_count: 0
  slug: workspaces-saml-status-enum-structure
- name: Workspaces Saml User Access Url Structure
  property_count: 0
  slug: workspaces-saml-user-access-url-structure
- name: Workspaces Security Group Id Structure
  property_count: 0
  slug: workspaces-security-group-id-structure
- name: Workspaces Selfservice Permissions Structure
  property_count: 5
  slug: workspaces-selfservice-permissions-structure
- name: Workspaces Snapshot List Structure
  property_count: 0
  slug: workspaces-snapshot-list-structure
- name: Workspaces Snapshot Structure
  property_count: 1
  slug: workspaces-snapshot-structure
- name: Workspaces Standby Workspace Relationship Type Structure
  property_count: 0
  slug: workspaces-standby-workspace-relationship-type-structure
- name: Workspaces Standby Workspace Structure
  property_count: 4
  slug: workspaces-standby-workspace-structure
- name: Workspaces Standby Workspaces List Structure
  property_count: 0
  slug: workspaces-standby-workspaces-list-structure
- name: Workspaces Start Request Structure
  property_count: 1
  slug: workspaces-start-request-structure
- name: Workspaces Start Workspace Requests Structure
  property_count: 0
  slug: workspaces-start-workspace-requests-structure
- name: Workspaces Start Workspaces Request Structure
  property_count: 1
  slug: workspaces-start-workspaces-request-structure
- name: Workspaces Start Workspaces Result Structure
  property_count: 1
  slug: workspaces-start-workspaces-result-structure
- name: Workspaces Stop Request Structure
  property_count: 1
  slug: workspaces-stop-request-structure
- name: Workspaces Stop Workspace Requests Structure
  property_count: 0
  slug: workspaces-stop-workspace-requests-structure
- name: Workspaces Stop Workspaces Request Structure
  property_count: 1
  slug: workspaces-stop-workspaces-request-structure
- name: Workspaces Stop Workspaces Result Structure
  property_count: 1
  slug: workspaces-stop-workspaces-result-structure
- name: Workspaces Subnet Id Structure
  property_count: 0
  slug: workspaces-subnet-id-structure
- name: Workspaces Subnet Ids Structure
  property_count: 0
  slug: workspaces-subnet-ids-structure
- name: Workspaces Tag Key List Structure
  property_count: 0
  slug: workspaces-tag-key-list-structure
- name: Workspaces Tag Key Structure
  property_count: 0
  slug: workspaces-tag-key-structure
- name: Workspaces Tag List Structure
  property_count: 0
  slug: workspaces-tag-list-structure
- name: Workspaces Tag Structure
  property_count: 2
  slug: workspaces-tag-structure
- name: Workspaces Tag Value Structure
  property_count: 0
  slug: workspaces-tag-value-structure
- name: Workspaces Target Workspace State Structure
  property_count: 0
  slug: workspaces-target-workspace-state-structure
- name: Workspaces Tenancy Structure
  property_count: 0
  slug: workspaces-tenancy-structure
- name: Workspaces Terminate Request Structure
  property_count: 1
  slug: workspaces-terminate-request-structure
- name: Workspaces Terminate Workspace Requests Structure
  property_count: 0
  slug: workspaces-terminate-workspace-requests-structure
- name: Workspaces Terminate Workspaces Request Structure
  property_count: 1
  slug: workspaces-terminate-workspaces-request-structure
- name: Workspaces Terminate Workspaces Result Structure
  property_count: 1
  slug: workspaces-terminate-workspaces-result-structure
- name: Workspaces Timestamp Structure
  property_count: 0
  slug: workspaces-timestamp-structure
- name: Workspaces Unsupported Network Configuration Exception Structure
  property_count: 0
  slug: workspaces-unsupported-network-configuration-exception-structure
- name: Workspaces Unsupported Workspace Configuration Exception Structure
  property_count: 0
  slug: workspaces-unsupported-workspace-configuration-exception-structure
- name: Workspaces Update Connect Client Add In Request Structure
  property_count: 4
  slug: workspaces-update-connect-client-add-in-request-structure
- name: Workspaces Update Connect Client Add In Result Structure
  property_count: 0
  slug: workspaces-update-connect-client-add-in-result-structure
- name: Workspaces Update Connection Alias Permission Request Structure
  property_count: 2
  slug: workspaces-update-connection-alias-permission-request-structure
- name: Workspaces Update Connection Alias Permission Result Structure
  property_count: 0
  slug: workspaces-update-connection-alias-permission-result-structure
- name: Workspaces Update Description Structure
  property_count: 0
  slug: workspaces-update-description-structure
- name: Workspaces Update Result Structure
  property_count: 2
  slug: workspaces-update-result-structure
- name: Workspaces Update Rules Of Ip Group Request Structure
  property_count: 2
  slug: workspaces-update-rules-of-ip-group-request-structure
- name: Workspaces Update Rules Of Ip Group Result Structure
  property_count: 0
  slug: workspaces-update-rules-of-ip-group-result-structure
- name: Workspaces Update Workspace Bundle Request Structure
  property_count: 2
  slug: workspaces-update-workspace-bundle-request-structure
- name: Workspaces Update Workspace Bundle Result Structure
  property_count: 0
  slug: workspaces-update-workspace-bundle-result-structure
- name: Workspaces Update Workspace Image Permission Request Structure
  property_count: 3
  slug: workspaces-update-workspace-image-permission-request-structure
- name: Workspaces Update Workspace Image Permission Result Structure
  property_count: 0
  slug: workspaces-update-workspace-image-permission-result-structure
- name: Workspaces User Name Structure
  property_count: 0
  slug: workspaces-user-name-structure
- name: Workspaces User Storage Structure
  property_count: 1
  slug: workspaces-user-storage-structure
- name: Workspaces User Volume Size Gib Structure
  property_count: 0
  slug: workspaces-user-volume-size-gib-structure
- name: Workspaces Volume Encryption Key Structure
  property_count: 0
  slug: workspaces-volume-encryption-key-structure
- name: Workspaces Workspace Access Properties Structure
  property_count: 8
  slug: workspaces-workspace-access-properties-structure
- name: Workspaces Workspace Bundle Description Structure
  property_count: 0
  slug: workspaces-workspace-bundle-description-structure
- name: Workspaces Workspace Bundle Name Structure
  property_count: 0
  slug: workspaces-workspace-bundle-name-structure
- name: Workspaces Workspace Bundle State Structure
  property_count: 0
  slug: workspaces-workspace-bundle-state-structure
- name: Workspaces Workspace Bundle Structure
  property_count: 12
  slug: workspaces-workspace-bundle-structure
- name: Workspaces Workspace Connection Status List Structure
  property_count: 0
  slug: workspaces-workspace-connection-status-list-structure
- name: Workspaces Workspace Connection Status Structure
  property_count: 4
  slug: workspaces-workspace-connection-status-structure
- name: Workspaces Workspace Creation Properties Structure
  property_count: 6
  slug: workspaces-workspace-creation-properties-structure
- name: Workspaces Workspace Directory State Structure
  property_count: 0
  slug: workspaces-workspace-directory-state-structure
- name: Workspaces Workspace Directory Structure
  property_count: 18
  slug: workspaces-workspace-directory-structure
- name: Workspaces Workspace Directory Type Structure
  property_count: 0
  slug: workspaces-workspace-directory-type-structure
- name: Workspaces Workspace Error Code Structure
  property_count: 0
  slug: workspaces-workspace-error-code-structure
- name: Workspaces Workspace Id List Structure
  property_count: 0
  slug: workspaces-workspace-id-list-structure
- name: Workspaces Workspace Id Structure
  property_count: 0
  slug: workspaces-workspace-id-structure
- name: Workspaces Workspace Image Description Structure
  property_count: 0
  slug: workspaces-workspace-image-description-structure
- name: Workspaces Workspace Image Error Code Structure
  property_count: 0
  slug: workspaces-workspace-image-error-code-structure
- name: Workspaces Workspace Image Id List Structure
  property_count: 0
  slug: workspaces-workspace-image-id-list-structure
- name: Workspaces Workspace Image Id Structure
  property_count: 0
  slug: workspaces-workspace-image-id-structure
- name: Workspaces Workspace Image Ingestion Process Structure
  property_count: 0
  slug: workspaces-workspace-image-ingestion-process-structure
- name: Workspaces Workspace Image List Structure
  property_count: 0
  slug: workspaces-workspace-image-list-structure
- name: Workspaces Workspace Image Name Structure
  property_count: 0
  slug: workspaces-workspace-image-name-structure
- name: Workspaces Workspace Image Required Tenancy Structure
  property_count: 0
  slug: workspaces-workspace-image-required-tenancy-structure
- name: Workspaces Workspace Image State Structure
  property_count: 0
  slug: workspaces-workspace-image-state-structure
- name: Workspaces Workspace Image Structure
  property_count: 11
  slug: workspaces-workspace-image-structure
- name: Workspaces Workspace List Structure
  property_count: 0
  slug: workspaces-workspace-list-structure
- name: Workspaces Workspace Properties Structure
  property_count: 6
  slug: workspaces-workspace-properties-structure
- name: Workspaces Workspace Request List Structure
  property_count: 0
  slug: workspaces-workspace-request-list-structure
- name: Workspaces Workspace Request Structure
  property_count: 8
  slug: workspaces-workspace-request-structure
- name: Workspaces Workspace State Structure
  property_count: 0
  slug: workspaces-workspace-state-structure
- name: Workspaces Workspace Structure
  property_count: 16
  slug: workspaces-workspace-structure
- name: Workspaces Workspaces Default Role Not Found Exception Structure
  property_count: 0
  slug: workspaces-workspaces-default-role-not-found-exception-structure
- name: Workspaces Workspaces Ip Group Structure
  property_count: 4
  slug: workspaces-workspaces-ip-group-structure
- name: Workspaces Workspaces Ip Groups List Structure
  property_count: 0
  slug: workspaces-workspaces-ip-groups-list-structure
jsonld:
- class_count: 175
  name: Amazon Workspaces Context
  property_count: 173
  slug: amazon-workspaces-context
layout: provider
modified: '2026-05-19'
name: Amazon WorkSpaces
nav: Providers
network: true
overview: 'Amazon WorkSpaces is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Amazon WorkSpaces API, Workspaces Account Link Invitation API, Workspaces Operations API, and 7 more. Tagged areas include Amazon Web Services, Desktop, End User Computing, Virtual Desktop, and Desktop as a Service.


  The Amazon WorkSpaces catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon WorkSpaces'' developer surface includes sandbox, getting-started guide, authentication, engineering blog, developer portal, documentation, support, and 41 more developer resources.'
plans:
- name: Amazon WorkSpaces Plans Pricing
  plan_count: 0
  slug: amazon-workspaces-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Amazon WorkSpaces Rate Limits
  slug: amazon-workspaces-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon WorkSpaces — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-workspaces-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon WorkSpaces API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 3
  slug: amazon-workspaces-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Amazon WorkSpaces API Rules
  rule_count: 21
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 11
  slug: amazon-workspaces-spectral-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.79
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 81.0
    developer_ergonomics: 74.0
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-workspaces/amazon-workspaces-2026-06-20T171849.png
security:
- kind: authentication
  name: Amazon WorkSpaces Authentication
  slug: amazon-workspaces-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon WorkSpaces Domain Security
  slug: amazon-workspaces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon WorkSpaces Vulnerability Disclosure
  slug: amazon-workspaces-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon WorkSpaces Trust Center
  slug: amazon-workspaces-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-workspaces
tags:
- Amazon Web Services
- Desktop
- End User Computing
- Virtual Desktop
- Desktop as a Service
use_cases:
- description: Provide secure cloud desktops to remote and distributed employees without managing physical hardware.
  name: Remote Work Enablement
- description: Quickly provision and terminate secure desktops for contractors with time-limited access needs.
  name: Contractor and Temporary Worker Access
- description: Replace aging desktop hardware with cloud-based virtual desktops to reduce capital expenditure.
  name: Desktop Refresh and Modernization
- description: Enable personal device usage while keeping corporate data and applications in the secure cloud environment.
  name: BYOD Security
- description: Maintain data residency and security compliance in regulated industries like healthcare and finance.
  name: Regulated Industry Compliance
website: https://aws.amazon.com/workspaces/
---
