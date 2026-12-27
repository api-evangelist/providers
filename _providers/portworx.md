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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 8
  name: Portworx Agentic Access
  operation_count: 131
  slug: portworx-agentic-access
  summary_line: 131 operations · 82 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageAlerts API from Portworx — 2 operation(s) for openstoragealerts.
  name: Portworx OpenStorageAlerts API
  phrasing_intents:
  - id: OpenStorageAlerts_Delete
    intent: Delete storage alerts
    question: How do I clear out old storage alerts?
  - id: OpenStorageAlerts_EnumerateWithFilters
    intent: List storage alerts
    question: Which storage alerts are currently active?
  phrasing_ops: 2
  slug: portworx-openstoragealerts-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageBucket API from Portworx — 4 operation(s) for openstoragebucket.
  name: Portworx OpenStorageBucket API
  phrasing_intents:
  - id: OpenStorageBucket_Create
    intent: Create an object storage bucket
    question: How do I create a Portworx bucket for object storage?
  - id: OpenStorageBucket_GrantAccess
    intent: Grant access to an object storage bucket
    question: How do I give a user access to an existing object bucket?
  - id: OpenStorageBucket_RevokeAccess
    intent: Revoke access to an object storage bucket
    question: How do I remove a user's access to an object bucket?
  - id: OpenStorageBucket_Delete
    intent: Delete an object storage bucket
    question: How do I delete an object storage bucket?
  phrasing_ops: 4
  slug: portworx-openstoragebucket-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageCloudBackup API from Portworx — 13 operation(s) for openstoragecloudbackup.
  name: Portworx OpenStorageCloudBackup API
  phrasing_intents:
  - id: OpenStorageCloudBackup_Create
    intent: Start a cloud backup of a volume
    question: How do I back up a volume to the cloud?
  - id: OpenStorageCloudBackup_Delete
    intent: Delete a cloud backup
    question: How do I delete a backup stored in the cloud?
  - id: OpenStorageCloudBackup_Catalog
    intent: List the contents of a cloud backup
    question: What files are in a cloud backup?
  - id: OpenStorageCloudBackup_DeleteAll
    intent: Delete all cloud backups of a volume
    question: How do I wipe every cloud backup of a volume?
  - id: OpenStorageCloudBackup_EnumerateWithFilters
    intent: List cloud backups of a volume
    question: Which cloud backups exist for a volume?
  - id: OpenStorageCloudBackup_GroupCreate
    intent: Start a group backup of several volumes
    question: How do I back up a group of volumes in one request?
  - id: OpenStorageCloudBackup_History
    intent: List the cloud backup history of a volume
    question: What cloud backups have been taken of a volume?
  - id: OpenStorageCloudBackup_Restore
    intent: Restore a volume from a cloud backup
    question: How do I restore a volume from a cloud backup?
  phrasing_ops: 15
  slug: portworx-openstoragecloudbackup-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageCluster API from Portworx — 1 operation(s) for openstoragecluster.
  name: Portworx OpenStorageCluster API
  phrasing_intents:
  - id: OpenStorageCluster_InspectCurrent
    intent: Get information about the current cluster
    question: What is the current cluster's status and configuration?
  phrasing_ops: 1
  slug: portworx-openstoragecluster-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageClusterDomains API from Portworx — 4 operation(s) for openstorageclusterdomains.
  name: Portworx OpenStorageClusterDomains API
  phrasing_intents:
  - id: OpenStorageClusterDomains_Enumerate
    intent: List cluster domains
    question: Which cluster domains exist in my Portworx cluster?
  - id: OpenStorageClusterDomains_Activate
    intent: Activate a cluster domain
    question: How do I activate a cluster domain so it can be used?
  - id: OpenStorageClusterDomains_Deactivate
    intent: Deactivate a cluster domain
    question: How do I deactivate a cluster domain I no longer need?
  - id: OpenStorageClusterDomains_Inspect
    intent: Inspect a cluster domain
    question: What status and information does a cluster domain have?
  phrasing_ops: 4
  slug: portworx-openstorageclusterdomains-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageClusterPair API from Portworx — 4 operation(s) for openstorageclusterpair.
  name: Portworx OpenStorageClusterPair API
  phrasing_intents:
  - id: OpenStorageClusterPair_Enumerate
    intent: List cluster pairs
    question: Which clusters are paired together?
  - id: OpenStorageClusterPair_Create
    intent: Pair this cluster with a remote cluster
    question: How do I connect my cluster to a remote cluster?
  - id: OpenStorageClusterPair_Inspect
    intent: Inspect a cluster pair
    question: What is the status of a specific cluster pair?
  - id: OpenStorageClusterPair_GetToken
    intent: Get a cluster pair auth token
    question: Where do I get the auth token for a cluster pair?
  - id: OpenStorageClusterPair_ResetToken
    intent: Rotate a cluster pair auth token
    question: How do I rotate the auth token for a cluster pair?
  - id: OpenStorageClusterPair_Delete
    intent: Delete a cluster pair
    question: How do I unpair two clusters?
  phrasing_ops: 6
  slug: portworx-openstorageclusterpair-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageCredentials API from Portworx — 5 operation(s) for openstoragecredentials.
  name: Portworx OpenStorageCredentials API
  phrasing_intents:
  - id: OpenStorageCredentials_Enumerate
    intent: List cloud credentials
    question: Which cloud credentials are configured on my storage cluster?
  - id: OpenStorageCredentials_Create
    intent: Create a cloud credential
    question: How do I add AWS credentials so storage can access S3?
  - id: OpenStorageCredentials_Inspect
    intent: Inspect a credential
    question: What type and region does a given credential use?
  - id: OpenStorageCredentials_DeleteReferences
    intent: Remove references to a credential
    question: How do I detach a credential from its storage references?
  - id: OpenStorageCredentials_Validate
    intent: Validate a credential
    question: Is a stored credential still valid?
  - id: OpenStorageCredentials_Delete
    intent: Delete a credential
    question: How do I permanently remove a credential?
  - id: OpenStorageCredentials_Update
    intent: Update a credential
    question: How do I rotate the access key on an existing credential?
  phrasing_ops: 7
  slug: portworx-openstoragecredentials-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageDiags API from Portworx — 1 operation(s) for openstoragediags.
  name: Portworx OpenStorageDiags API
  phrasing_intents:
  - id: OpenStorageDiags_Collect
    intent: Collect diagnostics from nodes
    question: How do I collect diagnostics from a set of nodes?
  phrasing_ops: 1
  slug: portworx-openstoragediags-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageFilesystemCheck API from Portworx — 6 operation(s) for openstoragefilesystemcheck.
  name: Portworx OpenStorageFilesystemCheck API
  phrasing_intents:
  - id: OpenStorageFilesystemCheck_DeleteSnapshots
    intent: Delete fsck snapshots from a volume
    question: How do I clean up filesystem check snapshots left on a volume?
  - id: OpenStorageFilesystemCheck_ListSnapshots
    intent: List fsck snapshots on a volume
    question: Which filesystem check snapshots exist on a volume?
  - id: OpenStorageFilesystemCheck_ListVolumes
    intent: List volumes needing fsck check or fix
    question: Which volumes need a filesystem check or fix run?
  - id: OpenStorageFilesystemCheck_Start
    intent: Start a background fsck on an unmounted volume
    question: How do I run a filesystem check in the background on an unmounted volume?
  - id: OpenStorageFilesystemCheck_Status
    intent: Check a background fsck status
    question: Has the filesystem check on a volume finished?
  - id: OpenStorageFilesystemCheck_Stop
    intent: Stop a background fsck
    question: How do I stop a filesystem check that is still running?
  phrasing_ops: 6
  slug: portworx-openstoragefilesystemcheck-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageFilesystemDefrag API from Portworx — 4 operation(s) for openstoragefilesystemdefrag.
  name: Portworx OpenStorageFilesystemDefrag API
  phrasing_intents:
  - id: OpenStorageFilesystemDefrag_CreateSchedule
    intent: Schedule periodic filesystem defragmentation
    question: How do I schedule defragmentation to run on a recurring schedule?
  - id: OpenStorageFilesystemDefrag_CleanUpSchedules
    intent: Stop and clear all defrag schedules
    question: How do I stop all defragmentation schedules and operations?
  - id: OpenStorageFilesystemDefrag_EnumerateNodeStatus
    intent: Get defrag status across the cluster
    question: Is defragmentation running on any node in the cluster?
  - id: OpenStorageFilesystemDefrag_GetNodeStatus
    intent: Get defrag status for one node
    question: How far along is defragmentation on a specific node?
  phrasing_ops: 4
  slug: portworx-openstoragefilesystemdefrag-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageFilesystemTrim API from Portworx — 7 operation(s) for openstoragefilesystemtrim.
  name: Portworx OpenStorageFilesystemTrim API
  phrasing_intents:
  - id: OpenStorageFilesystemTrim_AutoFSTrimPop
    intent: Pop a queued auto filesystem trim job
    question: How do I take a filesystem trim job off the auto trim queue?
  - id: OpenStorageFilesystemTrim_AutoFSTrimPush
    intent: Queue a filesystem trim job
    question: How do I queue a filesystem trim job for a volume?
  - id: OpenStorageFilesystemTrim_AutoFSTrimStatus
    intent: Get the auto filesystem trim queue status
    question: Is the auto filesystem trim queue empty?
  - id: OpenStorageFilesystemTrim_AutoFSTrimUsage
    intent: Get filesystem trim background usage
    question: How much filesystem trim background work is running?
  - id: OpenStorageFilesystemTrim_Start
    intent: Start a filesystem trim on a volume
    question: How do I start a filesystem trim on a mounted volume?
  - id: OpenStorageFilesystemTrim_Status
    intent: Check a filesystem trim background operation
    question: Is a filesystem trim background operation running on a volume?
  - id: OpenStorageFilesystemTrim_Stop
    intent: Stop a filesystem trim background operation
    question: How do I stop a filesystem trim background operation?
  phrasing_ops: 7
  slug: portworx-openstoragefilesystemtrim-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageIdentity API from Portworx — 2 operation(s) for openstorageidentity.
  name: Portworx OpenStorageIdentity API
  phrasing_intents:
  - id: OpenStorageIdentity_Capabilities
    intent: List the cluster's supported services
    question: Which services does the storage cluster support?
  - id: OpenStorageIdentity_Version
    intent: Get version information about the cluster
    question: Which version of the cluster software is running?
  phrasing_ops: 2
  slug: portworx-openstorageidentity-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageJob API from Portworx — 2 operation(s) for openstoragejob.
  name: Portworx OpenStorageJob API
  phrasing_intents:
  - id: OpenStorageJob_Enumerate
    intent: List storage jobs
    question: Which storage jobs are running or pending on my cluster?
  - id: OpenStorageJob_GetStatus
    intent: Get a storage job's status
    question: Has my storage job finished yet?
  - id: OpenStorageJob_Update
    intent: Update a storage job's state
    question: How do I mark a storage job as completed?
  phrasing_ops: 3
  slug: portworx-openstoragejob-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageMigrate API from Portworx — 2 operation(s) for openstoragemigrate.
  name: Portworx OpenStorageMigrate API
  phrasing_intents:
  - id: OpenStorageMigrate_Status
    intent: Check a volume migration task
    question: Has my volume migration finished?
  - id: OpenStorageMigrate_Start
    intent: Start a volume migration
    question: How do I migrate a volume to another cluster?
  - id: OpenStorageMigrate_Cancel
    intent: Cancel a volume migration
    question: Can I stop a volume migration that is in progress?
  phrasing_ops: 3
  slug: portworx-openstoragemigrate-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageMountAttach API from Portworx — 4 operation(s) for openstoragemountattach.
  name: Portworx OpenStorageMountAttach API
  phrasing_intents:
  - id: OpenStorageMountAttach_Attach
    intent: Attach a volume to the host
    question: How do I attach a volume to the host I'm talking to?
  - id: OpenStorageMountAttach_Detach
    intent: Detach a volume from the host
    question: How do I detach a volume from the host?
  - id: OpenStorageMountAttach_Mount
    intent: Mount an attached volume
    question: How do I mount an attached volume on the host?
  - id: OpenStorageMountAttach_Unmount
    intent: Unmount a mounted volume
    question: How do I unmount a volume I mounted?
  phrasing_ops: 4
  slug: portworx-openstoragemountattach-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageNode API from Portworx — 9 operation(s) for openstoragenode.
  name: Portworx OpenStorageNode API
  phrasing_intents:
  - id: OpenStorageNode_Enumerate
    intent: List storage nodes in the cluster
    question: Which storage nodes exist in my OpenStorage cluster?
  - id: OpenStorageNode_CordonAttachments
    intent: Cordon a node against new volume attachments
    question: How do I stop new volumes from attaching to a node?
  - id: OpenStorageNode_DrainAttachments
    intent: Drain volume attachments from a node
    question: How do I move volume attachments off a node before draining it?
  - id: OpenStorageNode_UncordonAttachments
    intent: Uncordon a node for volume attachments
    question: How do I re-enable volume attachments on a cordon-ed node?
  - id: OpenStorageNode_VolumeBytesUsedByNode
    intent: Get bytes used by volumes on a node
    question: How many bytes are my volumes using on a given node?
  - id: OpenStorageNode_EnumerateWithFilters
    intent: Enumerate cluster nodes using the filters endpoint
    question: Is there a nodes endpoint with filters that returns the full set of cluster nodes?
  - id: OpenStorageNode_Inspect
    intent: Inspect a storage node
    question: What is the status and details of a specific storage node?
  - id: OpenStorageNode_InspectCurrent
    intent: Inspect the node I am connected to
    question: Which storage node is my client connected to right now?
  phrasing_ops: 9
  slug: portworx-openstoragenode-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageObjectstore API from Portworx — 3 operation(s) for openstorageobjectstore.
  name: Portworx OpenStorageObjectstore API
  phrasing_intents:
  - id: OpenStorageObjectstore_Create
    intent: Create an object store endpoint on a volume
    question: How do I expose a volume as an object store endpoint?
  - id: OpenStorageObjectstore_Inspect
    intent: Inspect an object store endpoint
    question: Is an object store endpoint enabled and what does it report?
  - id: OpenStorageObjectstore_Delete
    intent: Delete an object store endpoint
    question: How do I remove an object store endpoint from a volume?
  - id: OpenStorageObjectstore_Update
    intent: Enable or disable an object store endpoint
    question: Can I turn an object store endpoint on or off?
  phrasing_ops: 4
  slug: portworx-openstorageobjectstore-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStoragePolicy API from Portworx — 6 operation(s) for openstoragepolicy.
  name: Portworx OpenStoragePolicy API
  phrasing_intents:
  - id: OpenStoragePolicy_Enumerate
    intent: List storage policies
    question: What storage policies are defined for my volumes?
  - id: OpenStoragePolicy_Create
    intent: Create a storage policy
    question: How do I define a new storage policy for volumes?
  - id: OpenStoragePolicy_Update
    intent: Update a storage policy
    question: How do I change an existing storage policy?
  - id: OpenStoragePolicy_DefaultInspect
    intent: Get the default storage policy
    question: What is the default storage policy for volume creation?
  - id: OpenStoragePolicy_SetDefault
    intent: Set a storage policy as default
    question: How do I make a storage policy the default for new volumes?
  - id: OpenStoragePolicy_Inspect
    intent: Inspect a storage policy
    question: What settings does a particular storage policy have?
  - id: OpenStoragePolicy_Release
    intent: Release the storage policy constraint
    question: How do I remove the storage policy constraint for volume creation?
  - id: OpenStoragePolicy_Delete
    intent: Delete a storage policy
    question: How do I remove a storage policy I no longer use?
  phrasing_ops: 8
  slug: portworx-openstoragepolicy-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStoragePool API from Portworx — 5 operation(s) for openstoragepool.
  name: Portworx OpenStoragePool API
  phrasing_intents:
  - id: OpenStoragePool_Rebalance
    intent: Start a storage pool rebalance
    question: How do I rebalance a storage pool?
  - id: OpenStoragePool_EnumerateRebalanceJobs
    intent: List rebalance jobs
    question: What rebalance jobs are running on my storage pools?
  - id: OpenStoragePool_GetRebalanceJobStatus
    intent: Get a rebalance job's status
    question: Is my storage pool rebalance job done?
  - id: OpenStoragePool_UpdateRebalanceJobState
    intent: Update a rebalance job's state
    question: Can I change the state of an existing rebalance task?
  - id: OpenStoragePool_DeleteRebalanceSchedule
    intent: Delete the rebalance schedule
    question: Can I remove the rebalance schedule?
  - id: OpenStoragePool_GetRebalanceSchedule
    intent: Get the rebalance schedule
    question: When are storage pool rebalances scheduled?
  - id: OpenStoragePool_CreateRebalanceSchedule
    intent: Create a rebalance schedule
    question: How do I schedule regular rebalances for my storage pools?
  - id: OpenStoragePool_Resize
    intent: Resize a storage pool
    question: How do I expand a storage pool?
  phrasing_ops: 8
  slug: portworx-openstoragepool-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageRole API from Portworx — 3 operation(s) for openstoragerole.
  name: Portworx OpenStorageRole API
  phrasing_intents:
  - id: OpenStorageRole_Enumerate
    intent: List user roles
    question: Which roles exist in the OpenStorage system?
  - id: OpenStorageRole_Create
    intent: Create a role for users
    question: How do I create a new role for users in the system?
  - id: OpenStorageRole_Update
    intent: Update an existing role
    question: How do I change the permissions of a role that already exists?
  - id: OpenStorageRole_Inspect
    intent: Get information about a role
    question: What permissions does a particular role grant?
  - id: OpenStorageRole_Delete
    intent: Delete an existing role
    question: How do I remove a role that is no longer needed?
  phrasing_ops: 5
  slug: portworx-openstoragerole-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageSchedule API from Portworx — 2 operation(s) for openstorageschedule.
  name: Portworx OpenStorageSchedule API
  phrasing_intents:
  - id: OpenStorageSchedule_Enumerate
    intent: List backup schedules
    question: What backup schedules are configured on my cluster?
  - id: OpenStorageSchedule_Delete
    intent: Delete a backup schedule
    question: How do I remove a backup schedule I no longer need?
  - id: OpenStorageSchedule_Inspect
    intent: Get a backup schedule
    question: How do I view one backup schedule's details?
  phrasing_ops: 3
  slug: portworx-openstorageschedule-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageSchedulePolicy API from Portworx — 3 operation(s) for openstorageschedulepolicy.
  name: Portworx OpenStorageSchedulePolicy API
  phrasing_intents:
  - id: OpenStorageSchedulePolicy_Enumerate
    intent: List snapshot schedules
    question: Which snapshot schedules are configured on my cluster?
  - id: OpenStorageSchedulePolicy_Create
    intent: Create a snapshot schedule
    question: How do I create a new snapshot schedule?
  - id: OpenStorageSchedulePolicy_Update
    intent: Update a snapshot schedule
    question: How do I change an existing snapshot schedule?
  - id: OpenStorageSchedulePolicy_Inspect
    intent: Inspect a snapshot schedule
    question: What intervals and retention does a specific schedule policy use?
  - id: OpenStorageSchedulePolicy_Delete
    intent: Delete a snapshot schedule
    question: How do I remove a snapshot schedule I no longer need?
  phrasing_ops: 5
  slug: portworx-openstorageschedulepolicy-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageVerifyChecksum API from Portworx — 3 operation(s) for openstorageverifychecksum.
  name: Portworx OpenStorageVerifyChecksum API
  phrasing_intents:
  - id: OpenStorageVerifyChecksum_Start
    intent: Start a background checksum verification on a volume
    question: How do I start a background checksum verification on a volume?
  - id: OpenStorageVerifyChecksum_Status
    intent: Check the status of a background checksum verification
    question: Is the background checksum verification on my volume finished?
  - id: OpenStorageVerifyChecksum_Stop
    intent: Stop a background checksum verification on a volume
    question: How do I stop a background checksum verification on a volume?
  phrasing_ops: 3
  slug: portworx-openstorageverifychecksum-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageVolume API from Portworx — 13 operation(s) for openstoragevolume.
  name: Portworx OpenStorageVolume API
  phrasing_intents:
  - id: OpenStorageVolume_VolumeCatalog
    intent: Get the catalog of a mounted volume
    question: What files and directories does a mounted volume contain?
  - id: OpenStorageVolume_Enumerate
    intent: List all volume IDs
    question: Which volume IDs exist in my storage cluster?
  - id: OpenStorageVolume_Create
    intent: Create a volume
    question: How do I create a new volume with a given size?
  - id: OpenStorageVolume_Clone
    intent: Clone a volume
    question: How do I create a writable copy of an existing volume?
  - id: OpenStorageVolume_EnumerateWithFilters
    intent: List volumes matching labels
    question: Which volumes belong to a particular group or namespace?
  - id: OpenStorageVolume_Inspect
    intent: Get information about a volume
    question: What size and state is a given volume in?
  - id: OpenStorageVolume_InspectWithFilters
    intent: Get information about volumes matching a filter
    question: Can I inspect several volumes that match a label filter at once?
  - id: OpenStorageVolume_SnapshotScheduleUpdate
    intent: Set snapshot schedules for a volume
    question: How do I schedule regular snapshots for a volume?
  phrasing_ops: 16
  slug: portworx-openstoragevolume-api
- baseURL: https://libopenstorage.github.io/
  baseurl_source: declared
  description: The OpenStorageWatch API from Portworx — 1 operation(s) for openstoragewatch.
  name: Portworx OpenStorageWatch API
  phrasing_intents:
  - id: OpenStorageWatch_Watch
    intent: Watch resources for events
    question: How do I stream events for volumes managed by the driver?
  phrasing_ops: 1
  slug: portworx-openstoragewatch-api
artifact_total: 181
collections:
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts API
  slug: open-portworx-openstoragealerts-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageBucket API
  slug: open-portworx-openstoragebucket-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageCloudBackup API
  slug: open-portworx-openstoragecloudbackup-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageCluster API
  slug: open-portworx-openstoragecluster-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageClusterDomains API
  slug: open-portworx-openstorageclusterdomains-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageClusterPair API
  slug: open-portworx-openstorageclusterpair-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageCredentials API
  slug: open-portworx-openstoragecredentials-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageDiags API
  slug: open-portworx-openstoragediags-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageFilesystemCheck API
  slug: open-portworx-openstoragefilesystemcheck-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageFilesystemDefrag API
  slug: open-portworx-openstoragefilesystemdefrag-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageFilesystemTrim API
  slug: open-portworx-openstoragefilesystemtrim-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageIdentity API
  slug: open-portworx-openstorageidentity-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageJob API
  slug: open-portworx-openstoragejob-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageMigrate API
  slug: open-portworx-openstoragemigrate-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageMountAttach API
  slug: open-portworx-openstoragemountattach-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageNode API
  slug: open-portworx-openstoragenode-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageObjectstore API
  slug: open-portworx-openstorageobjectstore-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStoragePolicy API
  slug: open-portworx-openstoragepolicy-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStoragePool API
  slug: open-portworx-openstoragepool-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageRole API
  slug: open-portworx-openstoragerole-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageSchedule API
  slug: open-portworx-openstorageschedule-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageSchedulePolicy API
  slug: open-portworx-openstorageschedulepolicy-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageVerifyChecksum API
  slug: open-portworx-openstorageverifychecksum-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageVolume API
  slug: open-portworx-openstoragevolume-api
- collection_type: open
  name: OpenStorage SDK OpenStorageAlerts OpenStorageWatch API
  slug: open-portworx-openstoragewatch-api
- collection_type: open
  name: OpenStorage SDK
  slug: open-portworx
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://portworx.com/pricing-and-features/
- group: design
  href: https://artifacts.apis.io/portworx/rules/portworx-rules.yml
  title: ''
  type: Spectral
  url: rules/portworx-rules.yml
- group: design
  href: https://artifacts.apis.io/portworx/json-ld/portworx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portworx-context.jsonld
- group: design
  href: https://artifacts.apis.io/portworx/vocabulary/portworx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portworx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portworx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portworx/data-model/portworx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portworx-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portworx/changelog/portworx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portworx-changelog.yml
- group: design
  href: https://artifacts.apis.io/portworx/errors/portworx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portworx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portworx/conformance/portworx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portworx-conformance.yml
- group: other
  href: https://artifacts.apis.io/portworx/overlays/portworx-openstoragealerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/portworx-openstoragealerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/portworx/llms/portworx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portworx-llms.txt
- group: other
  href: https://artifacts.apis.io/portworx/hosts/portworx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portworx-hosts.yml
- group: build
  href: https://artifacts.apis.io/portworx/integrations/portworx-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/portworx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/portworx/vendors/portworx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portworx-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://central.portworx.com/landing/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.portworx.com/px-cli/release-notes/
- group: commercial
  href: https://artifacts.apis.io/portworx/plans/portworx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portworx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/portworx/rate-limits/portworx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portworx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portworx/finops/portworx-finops.yml
  title: ''
  type: FinOps
  url: finops/portworx-finops.yml
- group: other
  href: https://artifacts.apis.io/portworx/capabilities/portworx-capability-edges.yml
  title: Portworx Business Capability Map
  type: X-CapabilityMap
  url: capabilities/portworx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portworx/agentic-access/portworx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portworx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/portworx/security/portworx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portworx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/portworx/authentication/portworx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portworx-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portworx
- group: company
  title: ''
  type: Website
  url: https://portworx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.portworx.com/
- group: company
  title: ''
  type: Blog
  url: https://portworx.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portworx
- group: start
  title: ''
  type: Signup
  url: https://central.portworx.com/
- group: build
  title: ''
  type: Integrations
  url: https://portworx.com/partners
created: '2026-03-26'
description: Portworx by Pure Storage is a Kubernetes data services platform that provides persistent storage, data protection, disaster recovery, and security for containerized applications running in production.
finops:
- has_sources: false
  method: generated
  name: Portworx Finops
  primary_unit: request
  service_category: API
  slug: portworx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portworx.png
json_schemas:
- name: apiBucketCreateRequest
  property_count: 4
  slug: portworx-api-bucket-create-request
- name: Defines a response to the creation of a bucket
  property_count: 1
  slug: portworx-api-bucket-create-response
- name: Empty response
  property_count: 0
  slug: portworx-api-bucket-delete-response
- name: Defines a request to grant access to the bucket
  property_count: 3
  slug: portworx-api-bucket-grant-access-request
- name: Defines a response to the creation of a bucket
  property_count: 2
  slug: portworx-api-bucket-grant-access-response
- name: Defines the request to revoke access to the bucket
  property_count: 2
  slug: portworx-api-bucket-revoke-access-request
- name: apiSdkAlertsDeleteRequest
  property_count: 1
  slug: portworx-api-sdk-alerts-delete-request
- name: apiSdkAlertsDeleteResponse
  property_count: 0
  slug: portworx-api-sdk-alerts-delete-response
- name: apiSdkAlertsEnumerateWithFiltersRequest
  property_count: 1
  slug: portworx-api-sdk-alerts-enumerate-with-filters-request
- name: apiSdkAlertsEnumerateWithFiltersResponse
  property_count: 1
  slug: portworx-api-sdk-alerts-enumerate-with-filters-response
- name: apiSdkAutoFSTrimStatusResponse
  property_count: 2
  slug: portworx-api-sdk-auto-fstrim-status-response
- name: apiSdkAutoFSTrimUsageResponse
  property_count: 2
  slug: portworx-api-sdk-auto-fstrim-usage-response
- name: Defines a response of defrag schedules clean-up
  property_count: 0
  slug: portworx-api-sdk-clean-up-defrag-schedules-response
- name: Defines a request to create a backup of a volume to the cloud
  property_count: 8
  slug: portworx-api-sdk-cloud-backup-create-request
- name: 'Defines a request to list the backups stored by a cloud provider.

    The following combinations can be used to get cloud backup information:'
  property_count: 10
  slug: portworx-api-sdk-cloud-backup-enumerate-with-filters-request
- name: Defines a request to create a group backup of a group to the cloud
  property_count: 6
  slug: portworx-api-sdk-cloud-backup-group-create-request
- name: 'Defines a request to restore a volume from an existing backup stored by

    a cloud provider'
  property_count: 7
  slug: portworx-api-sdk-cloud-backup-restore-request
- name: Defines a response containing the size of the volume
  property_count: 4
  slug: portworx-api-sdk-cloud-backup-size-response
- name: 'Defines a request to retrieve the status of a backup or restore for a

    specified volume'
  property_count: 4
  slug: portworx-api-sdk-cloud-backup-status-request
- name: Defines a migration request
  property_count: 5
  slug: portworx-api-sdk-cloud-migrate-start-request
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-cluster-domain-activate-response
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-cluster-domain-deactivate-response
- name: Defines a response to inspecting a cluster domain
  property_count: 2
  slug: portworx-api-sdk-cluster-domain-inspect-response
- name: Defines a response when enumerating cluster domains
  property_count: 1
  slug: portworx-api-sdk-cluster-domains-enumerate-response
- name: Defines a response when inspecting the current cluster
  property_count: 1
  slug: portworx-api-sdk-cluster-inspect-current-response
- name: Defines a request for creating a cluster pair
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-create-request
- name: Defines a result of the cluster pair
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-create-response
- name: Defines a list of cluster pair
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-enumerate-response
- name: Defines a response for the token request
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-get-token-response
- name: Defines a cluster pair inspect response
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-inspect-response
- name: Defines a response for the token request
  property_count: 1
  slug: portworx-api-sdk-cluster-pair-reset-token-response
- name: Defines a request to create a defrag schedule
  property_count: 2
  slug: portworx-api-sdk-create-defrag-schedule-request
- name: Defines a response of defrag schedule creation
  property_count: 1
  slug: portworx-api-sdk-create-defrag-schedule-response
- name: apiSdkCreateRebalanceScheduleResponse
  property_count: 1
  slug: portworx-api-sdk-create-rebalance-schedule-response
- name: Defines a request to create credentials
  property_count: 11
  slug: portworx-api-sdk-credential-create-request
- name: Defines a response from creating a credential
  property_count: 1
  slug: portworx-api-sdk-credential-create-response
- name: Defines response for a enumeration of credentials
  property_count: 1
  slug: portworx-api-sdk-credential-enumerate-response
- name: apiSdkCredentialInspectResponse
  property_count: 10
  slug: portworx-api-sdk-credential-inspect-response
- name: Defines request for credential update
  property_count: 2
  slug: portworx-api-sdk-credential-update-request
- name: Defines response for credential update
  property_count: 0
  slug: portworx-api-sdk-credential-update-response
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-delete-schedule-response
- name: 'SdkDiagsCollectRequest is the request object that specifies what should be part of the diags that are collected

    User can specify both Node and Volume or just one of them. If both are provided, the implementation will select

    nodes based on both and also handle overlaps'
  property_count: 7
  slug: portworx-api-sdk-diags-collect-request
- name: SdkDiagsCollectResponse defines a response for an SDK request to collect diags
  property_count: 1
  slug: portworx-api-sdk-diags-collect-response
- name: Defines a response of defrag status of the entire cluster
  property_count: 1
  slug: portworx-api-sdk-enumerate-defrag-status-response
- name: Defines a response will all the known jobs
  property_count: 1
  slug: portworx-api-sdk-enumerate-jobs-response
- name: apiSdkEnumerateRebalanceJobsResponse
  property_count: 1
  slug: portworx-api-sdk-enumerate-rebalance-jobs-response
- name: Defines a response containing list of schedules
  property_count: 1
  slug: portworx-api-sdk-enumerate-schedules-response
- name: 'SdkFilesystemCheckDeleteSnapshotsRequest defines a request to delete

    snapshots created by fsck for a volume'
  property_count: 2
  slug: portworx-api-sdk-filesystem-check-delete-snapshots-request
- name: 'SdkFilesystemCheckListSnapshotsResponse defines a response to list

    snapshots created by fsck for a volume'
  property_count: 1
  slug: portworx-api-sdk-filesystem-check-list-snapshots-response
- name: 'SdkFilesystemCheckListVolumesResponse defines a response to list

    all volumes needing fsck check/fix'
  property_count: 1
  slug: portworx-api-sdk-filesystem-check-list-volumes-response
- name: 'SdkFilesystemCheckStartRequest defines a request to start a background

    filesystem consistency check operation'
  property_count: 2
  slug: portworx-api-sdk-filesystem-check-start-request
- name: apiSdkFilesystemCheckStartResponse
  property_count: 2
  slug: portworx-api-sdk-filesystem-check-start-response
- name: apiSdkFilesystemCheckStatusResponse
  property_count: 4
  slug: portworx-api-sdk-filesystem-check-status-response
- name: SdkFilesystemTrimStartRequest defines a request to start a background filesystem trim operation
  property_count: 2
  slug: portworx-api-sdk-filesystem-trim-start-request
- name: apiSdkFilesystemTrimStartResponse
  property_count: 2
  slug: portworx-api-sdk-filesystem-trim-start-response
- name: apiSdkFilesystemTrimStatusResponse
  property_count: 2
  slug: portworx-api-sdk-filesystem-trim-status-response
- name: 'SdkFilesystemTrimStopRequest defines a request to stop a background

    filesystem trim operation'
  property_count: 2
  slug: portworx-api-sdk-filesystem-trim-stop-request
- name: Defines a response of defrag node status
  property_count: 4
  slug: portworx-api-sdk-get-defrag-node-status-response
- name: Defines the status of an existing job
  property_count: 2
  slug: portworx-api-sdk-get-job-status-response
- name: apiSdkGetRebalanceJobStatusResponse
  property_count: 3
  slug: portworx-api-sdk-get-rebalance-job-status-response
- name: apiSdkGetRebalanceScheduleResponse
  property_count: 1
  slug: portworx-api-sdk-get-rebalance-schedule-response
- name: Defines a response containing the capabilities of the cluster
  property_count: 1
  slug: portworx-api-sdk-identity-capabilities-response
- name: Defines a response containing version information
  property_count: 2
  slug: portworx-api-sdk-identity-version-response
- name: Defines a response of schedule information
  property_count: 1
  slug: portworx-api-sdk-inspect-schedule-response
- name: 'SdkNodeCordonAttachmentsRequest request for disabling new volume

    attachments from a node'
  property_count: 1
  slug: portworx-api-sdk-node-cordon-attachments-request
- name: Defines a node drain volume attachments request
  property_count: 4
  slug: portworx-api-sdk-node-drain-attachments-request
- name: Defines a response with a list of nodes
  property_count: 1
  slug: portworx-api-sdk-node-enumerate-with-filters-response
- name: 'SdkNodeUncordonAttachmentsRequest request for re-enabling volume

    attachments for a node'
  property_count: 1
  slug: portworx-api-sdk-node-uncordon-attachments-request
- name: Defines a request to create an object store
  property_count: 1
  slug: portworx-api-sdk-objectstore-create-request
- name: 'Defines a response when an object store has been created for a

    specified volume'
  property_count: 1
  slug: portworx-api-sdk-objectstore-create-response
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-objectstore-delete-response
- name: Defines a response when inspecting an object store endpoint
  property_count: 1
  slug: portworx-api-sdk-objectstore-inspect-response
- name: Defines a request to update an object store
  property_count: 2
  slug: portworx-api-sdk-objectstore-update-request
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-objectstore-update-response
- name: Define a request to create storage policy
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-create-request
- name: Define default storage policy response
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-default-inspect-response
- name: Define a storage policy enumerate response
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-enumerate-response
- name: Define a storage policy inspect response
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-inspect-response
- name: Define a request to set default storage policy
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-set-default-request
- name: Define a request to update storage policy
  property_count: 1
  slug: portworx-api-sdk-open-storage-policy-update-request
- name: Defines a request for creating a role
  property_count: 1
  slug: portworx-api-sdk-role-create-request
- name: Response contains informaiton about the creation of the role
  property_count: 1
  slug: portworx-api-sdk-role-create-response
- name: Respose to enumerate all roles
  property_count: 1
  slug: portworx-api-sdk-role-enumerate-response
- name: Response to inspection request
  property_count: 1
  slug: portworx-api-sdk-role-inspect-response
- name: Defines a request to update an existing role
  property_count: 1
  slug: portworx-api-sdk-role-update-request
- name: Response contains information about the updated role
  property_count: 1
  slug: portworx-api-sdk-role-update-response
- name: Define a schedule policy request
  property_count: 1
  slug: portworx-api-sdk-schedule-policy-create-request
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-schedule-policy-create-response
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-schedule-policy-delete-response
- name: Defines a schedule policy enumerate response
  property_count: 1
  slug: portworx-api-sdk-schedule-policy-enumerate-response
- name: Defines a schedule policy inspection response
  property_count: 1
  slug: portworx-api-sdk-schedule-policy-inspect-response
- name: Define a request to update a schedule policy
  property_count: 1
  slug: portworx-api-sdk-schedule-policy-update-request
- name: Defines a response when resizing a storage pool
  property_count: 0
  slug: portworx-api-sdk-storage-pool-resize-response
- name: SdkStorageRebalanceResponse is the response to a storage rebalance request
  property_count: 3
  slug: portworx-api-sdk-storage-rebalance-response
- name: Defines a request to update an existing job
  property_count: 3
  slug: portworx-api-sdk-update-job-request
- name: Defines the response for an update to an existing job
  property_count: 0
  slug: portworx-api-sdk-update-job-response
- name: SdkVerifyChecksumStartRequest defines a request to start a background verify checksum operation
  property_count: 2
  slug: portworx-api-sdk-verify-checksum-start-request
- name: apiSdkVerifyChecksumStartResponse
  property_count: 2
  slug: portworx-api-sdk-verify-checksum-start-response
- name: apiSdkVerifyChecksumStatusResponse
  property_count: 2
  slug: portworx-api-sdk-verify-checksum-status-response
- name: 'SdkVerifyChecksumStopRequest defines a request to stop a background

    filesystem check operation'
  property_count: 1
  slug: portworx-api-sdk-verify-checksum-stop-request
- name: apiSdkVerifyChecksumStopResponse
  property_count: 1
  slug: portworx-api-sdk-verify-checksum-stop-response
- name: Defines a request to attach a volume to the node receiving this request
  property_count: 3
  slug: portworx-api-sdk-volume-attach-request
- name: Defines a response from the node which received the request to attach
  property_count: 1
  slug: portworx-api-sdk-volume-attach-response
- name: 'SdkVolumeBytesUsedRequest defines a request for fetching per volume utilization

    from multiple volume in a given node'
  property_count: 2
  slug: portworx-api-sdk-volume-bytes-used-request
- name: SdkVolumeBytesUsedResponse defines a response to fetch multiple volume util from a given node
  property_count: 1
  slug: portworx-api-sdk-volume-bytes-used-response
- name: Request message to get the volume catalog
  property_count: 3
  slug: portworx-api-sdk-volume-catalog-request
- name: Defines a request to clone a volume or create a volume from a snapshot
  property_count: 3
  slug: portworx-api-sdk-volume-clone-request
- name: apiSdkVolumeCreateRequest
  property_count: 3
  slug: portworx-api-sdk-volume-create-request
- name: Defines a request to detach a volume
  property_count: 3
  slug: portworx-api-sdk-volume-detach-request
- name: Empty response
  property_count: 0
  slug: portworx-api-sdk-volume-detach-response
- name: Defines the request to inspect volumes using a filter
  property_count: 5
  slug: portworx-api-sdk-volume-inspect-with-filters-request
- name: Defines a request to mount a volume to the node receiving this request
  property_count: 4
  slug: portworx-api-sdk-volume-mount-request
- name: apiSdkVolumeSnapshotCreateRequest
  property_count: 3
  slug: portworx-api-sdk-volume-snapshot-create-request
- name: Defines a request to unmount a volume on the node receiving this request
  property_count: 4
  slug: portworx-api-sdk-volume-unmount-request
- name: This request is used to adjust or set new values in the volume
  property_count: 3
  slug: portworx-api-sdk-volume-update-request
- name: Defines the request to watch an openstorage event. An event can be a volume, a node, a disk, etc
  property_count: 1
  slug: portworx-api-sdk-watch-request
- name: Defines the response to watch an openstorage event. An event can be a volume, a node, a disk, etc
  property_count: 1
  slug: portworx-api-sdk-watch-response
- name: runtimeStreamError
  property_count: 5
  slug: portworx-runtime-stream-error
jsonld:
- class_count: 120
  name: Portworx Context
  property_count: 228
  slug: portworx-context
layout: provider
modified: '2026-05-19'
name: Portworx
nav: Providers
network: true
overview: 'Portworx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including OpenStorageAlerts API, OpenStorageBucket API, OpenStorageCloudBackup API, and 22 more. Tagged areas include Cloud-Native, Containers, Data Management, Kubernetes, and Storage.


  The Portworx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portworx''s developer surface includes pricing, changelog, authentication, documentation, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: Portworx Plans Pricing
  plan_count: 3
  slug: portworx-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Portworx Rate Limits
  slug: portworx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Portworx API Rules
  rule_count: 47
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 9
  slug: portworx-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 39.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.85
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.3
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/portworx/portworx-2026-06-20T191941.png
security:
- kind: authentication
  name: Portworx Authentication
  slug: portworx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Portworx Domain Security
  slug: portworx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: portworx-create-and-inspect-volume
  slug: portworx-create-and-inspect-volume
  url: https://artifacts.apis.io/portworx/skills/portworx-create-and-inspect-volume.md
- name: portworx-open-storage-alerts-cleanup
  slug: portworx-open-storage-alerts-cleanup
  url: https://artifacts.apis.io/portworx/skills/portworx-open-storage-alerts-cleanup.md
- name: portworx-open-storage-cloud-backup-create-and-monitor
  slug: portworx-open-storage-cloud-backup-create-and-monitor
  url: https://artifacts.apis.io/portworx/skills/portworx-open-storage-cloud-backup-create-and-monitor.md
- name: portworx-openstoragemountattach-attach-and-mount
  slug: portworx-openstoragemountattach-attach-and-mount
  url: https://artifacts.apis.io/portworx/skills/portworx-openstoragemountattach-attach-and-mount.md
slug: portworx
tags:
- Cloud-Native
- Containers
- Data Management
- Kubernetes
- Storage
website: https://portworx.com/
---
