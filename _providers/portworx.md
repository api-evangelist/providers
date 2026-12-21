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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-20'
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
artifact_total: 58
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
  type: CapabilityMap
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
- group: commercial
  title: ''
  type: Pricing
  url: https://portworx.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://central.portworx.com/
- group: operate
  title: ''
  type: Support
  url: https://portworx.com/support/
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
layout: provider
modified: '2026-05-19'
name: Portworx
nav: Providers
network: true
overview: 'Portworx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including OpenStorageAlerts API, OpenStorageBucket API, OpenStorageCloudBackup API, and 22 more. Tagged areas include Cloud-Native, Containers, Data Management, Kubernetes, and Storage.


  The Portworx catalog on APIs.io includes 1 Spectral governance ruleset.


  Portworx''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 10 more developer resources.'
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
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 31.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.52
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.6
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
slug: portworx
tags:
- Cloud-Native
- Containers
- Data Management
- Kubernetes
- Storage
website: https://portworx.com/
---
