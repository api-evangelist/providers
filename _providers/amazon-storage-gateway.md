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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: partial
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
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 4
  name: Amazon Storage Gateway Agentic Access
  operation_count: 109
  slug: amazon-storage-gateway-agentic-access
  summary_line: 109 operations · 92 acting · 4 human-in-the-loop
api_count: 4
apis:
- baseURL: https://storagegateway.amazonaws.com
  baseurl_source: declared
  description: The Amazon Storage Gateway REST API API from Amazon Storage Gateway — 1 operation(s) for amazon storage gateway rest api.
  name: Amazon Storage Gateway Amazon Storage Gateway REST API
  phrasing_intents:
  - id: ActivateGateway
    intent: Activate a storage gateway
    question: How do I activate a gateway I deployed on my host?
  - id: ListVolumes
    intent: List iSCSI volumes of a gateway
    question: Which iSCSI volumes does my gateway have?
  - id: CreateNFSFileShare
    intent: Create an NFS file share on an S3 File Gateway
    question: How do I create an NFS file share on an S3 File Gateway?
  - id: ListGateways
    intent: List gateways in an account
    question: What gateways does my account own in this region?
  - id: DescribeGatewayInformation
    intent: Get a gateway's metadata
    question: What is the status, timezone and software version of my gateway?
  phrasing_ops: 5
  slug: amazon-storage-gateway-amazon-storage-gateway-rest-api-api
- baseURL: https://storagegateway.amazonaws.com
  baseurl_source: declared
  description: The AWS Storage Gateway API from Amazon Storage Gateway — 90 operation(s) for aws storage gateway.
  name: Amazon Storage Gateway AWS Storage Gateway API
  phrasing_intents:
  - id: ActivateGateway
    intent: Activate a storage gateway
    question: How do I activate a gateway I deployed on my host?
  - id: AssignTapePool
    intent: Archive a tape to a tape pool
    question: How do I archive a virtual tape to a tape pool for long-term storage?
  - id: JoinDomain
    intent: Join a file gateway to an Active Directory domain
    question: How do I add a file gateway to my Active Directory domain?
  - id: NotifyWhenUploaded
    intent: Notify me when file share uploads complete
    question: How do I get an EventBridge notification when all files on a file share have been uploaded?
  - id: RefreshCache
    intent: Refresh a file share's cached inventory
    question: How do I refresh the cached object inventory of a file share?
  - id: RetrieveTapeArchive
    intent: Retrieve an archived tape to a gateway
    question: How do I retrieve a virtual tape from the virtual tape shelf to a gateway?
  - id: RetrieveTapeRecoveryPoint
    intent: Retrieve a virtual tape's recovery point
    question: How do I recover a virtual tape to a gateway from its recovery point?
  - id: ShutdownGateway
    intent: Shut down a gateway
    question: How do I shut down a tape or volume gateway?
  phrasing_ops: 90
  slug: amazon-storage-gateway-aws-storage-gateway-api
- baseURL: https://storagegateway.amazonaws.com
  baseurl_source: declared
  description: The Storage Gateway Cache Report API from Amazon Storage Gateway — 5 operation(s) for storage gateway cache report.
  name: Amazon Storage Gateway Storage Gateway Cache Report API
  phrasing_intents:
  - id: CancelCacheReport
    intent: Cancel a cache report in progress
    question: How do I stop a cache report that's still generating?
  - id: DeleteCacheReport
    intent: Delete a completed cache report
    question: How do I remove a cache report from Storage Gateway?
  - id: DescribeCacheReport
    intent: Describe a cache report
    question: What is the status and progress of a cache report?
  - id: ListCacheReports
    intent: List cache reports
    question: Which cache reports exist for my file shares?
  - id: StartCacheReport
    intent: Start a cache report for a file share
    question: How do I generate a report of files cached by my S3 File Gateway?
  phrasing_ops: 5
  slug: amazon-storage-gateway-cache-report-api
- baseURL: https://storagegateway.amazonaws.com
  baseurl_source: declared
  description: The Storage Gateway Operations API from Amazon Storage Gateway — 1 operation(s) for storage gateway operations.
  name: Amazon Storage Gateway Storage Gateway Operations API
  phrasing_intents:
  - id: ActivateGateway
    intent: Activate a Storage Gateway
    question: How do I activate a gateway I deployed on my host?
  - id: AssignTapePool
    intent: Archive a tape to a pool
    question: How do I archive a tape to a tape pool so it goes into S3?
  - id: EvictFilesFailingUpload
    intent: Clean the cache of files failing upload
    question: How do I clear cached file entries that are failing to upload to S3?
  - id: JoinDomain
    intent: Add a file gateway to an Active Directory domain
    question: How do I add my SMB file gateway to a domain?
  - id: NotifyWhenUploaded
    intent: Notify when file share uploads finish
    question: How do I get notified through EventBridge when all files on a file share have been uploaded?
  - id: RefreshCache
    intent: Refresh a file share's cached object inventory
    question: How do I refresh the cached inventory of objects on a file share?
  - id: RetrieveTapeArchive
    intent: Retrieve an archived tape to a gateway
    question: How do I retrieve an archived virtual tape from the virtual tape shelf to a gateway?
  - id: RetrieveTapeRecoveryPoint
    intent: Retrieve a tape recovery point
    question: How do I recover a virtual tape to a gateway from a recovery point?
  phrasing_ops: 9
  slug: amazon-storage-gateway-operations-api
artifact_total: 887
collections:
- collection_type: postman
  name: Amazon Storage Gateway REST Amazon Storage Gateway REST API API
  slug: postman-amazon-storage-gateway-amazon-storage-gateway-rest-api-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #CreateNFSFileShare API'
  slug: postman-amazon-storage-gateway-createnfsfileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #DescribeGatewayInformation API'
  slug: postman-amazon-storage-gateway-describegatewayinformation-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #ListGateways API'
  slug: postman-amazon-storage-gateway-listgateways-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #ListVolumes API'
  slug: postman-amazon-storage-gateway-listvolumes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ActivateGateway API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-activategateway-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddCache API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addcache-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddTagsToResource API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addtagstoresource-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddUploadBuffer API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-adduploadbuffer-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddWorkingStorage API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addworkingstorage-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AssignTapePool API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-assigntapepool-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AssociateFileSystem API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-associatefilesystem-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AttachVolume API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-attachvolume-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CancelArchival API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-cancelarchival-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CancelRetrieval API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-cancelretrieval-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateCachediSCSIVolume API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createcachediscsivolume-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateNFSFileShare API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createnfsfileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSMBFileShare API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsmbfileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSnapshot API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsnapshot-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSnapshotFromVolumeRecoveryPoint API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsnapshotfromvolumerecoverypoint-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateStorediSCSIVolume API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createstorediscsivolume-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapePool API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapepool-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapeWithBarcode API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapewithbarcode-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteAutomaticTapeCreationPolicy API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deleteautomatictapecreationpolicy-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteBandwidthRateLimit API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletebandwidthratelimit-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteChapCredentials API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletechapcredentials-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteFileShare API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletefileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteGateway API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletegateway-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteSnapshotSchedule API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletesnapshotschedule-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTape API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetape-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTapeArchive API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetapearchive-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTapePool API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetapepool-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteVolume API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletevolume-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeAvailabilityMonitorTest API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeavailabilitymonitortest-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeBandwidthRateLimit API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describebandwidthratelimit-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeBandwidthRateLimitSchedule API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describebandwidthratelimitschedule-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeCache API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describecache-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeCachediSCSIVolumes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describecachediscsivolumes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeChapCredentials API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describechapcredentials-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeFileSystemAssociations API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describefilesystemassociations-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeGatewayInformation API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describegatewayinformation-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeMaintenanceStartTime API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describemaintenancestarttime-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeNFSFileShares API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describenfsfileshares-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSMBFileShares API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesmbfileshares-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSMBSettings API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesmbsettings-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSnapshotSchedule API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesnapshotschedule-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeStorediSCSIVolumes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describestorediscsivolumes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapeArchives API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetapearchives-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapeRecoveryPoints API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetaperecoverypoints-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetapes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeUploadBuffer API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeuploadbuffer-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeVTLDevices API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describevtldevices-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeWorkingStorage API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeworkingstorage-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DetachVolume API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-detachvolume-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DisableGateway API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-disablegateway-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DisassociateFileSystem API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-disassociatefilesystem-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.JoinDomain API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-joindomain-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListAutomaticTapeCreationPolicies API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listautomatictapecreationpolicies-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListFileShares API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listfileshares-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListFileSystemAssociations API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listfilesystemassociations-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListGateways API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listgateways-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListLocalDisks API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listlocaldisks-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTagsForResource API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtagsforresource-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTapePools API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtapepools-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTapes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtapes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumeInitiators API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumeinitiators-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumeRecoveryPoints API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumerecoverypoints-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumes API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumes-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.NotifyWhenUploaded API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-notifywhenuploaded-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RefreshCache API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-refreshcache-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RemoveTagsFromResource API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-removetagsfromresource-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ResetCache API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-resetcache-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RetrieveTapeArchive API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-retrievetapearchive-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RetrieveTapeRecoveryPoint API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-retrievetaperecoverypoint-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.SetLocalConsolePassword API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-setlocalconsolepassword-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.SetSMBGuestPassword API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-setsmbguestpassword-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ShutdownGateway API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-shutdowngateway-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.StartAvailabilityMonitorTest API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-startavailabilitymonitortest-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.StartGateway API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-startgateway-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateAutomaticTapeCreationPolicy API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updateautomatictapecreationpolicy-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateBandwidthRateLimit API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatebandwidthratelimit-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateBandwidthRateLimitSchedule API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatebandwidthratelimitschedule-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateChapCredentials API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatechapcredentials-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateFileSystemAssociation API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatefilesystemassociation-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateGatewayInformation API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updategatewayinformation-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateGatewaySoftwareNow API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updategatewaysoftwarenow-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateMaintenanceStartTime API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatemaintenancestarttime-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateNFSFileShare API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatenfsfileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBFileShare API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbfileshare-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBFileShareVisibility API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbfilesharevisibility-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBLocalGroups API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmblocalgroups-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBSecurityStrategy API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbsecuritystrategy-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSnapshotSchedule API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesnapshotschedule-api
- collection_type: postman
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateVTLDeviceType API'
  slug: postman-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatevtldevicetype-api
- collection_type: open
  name: Amazon Storage Gateway REST Amazon Storage Gateway REST API API
  slug: open-amazon-storage-gateway-amazon-storage-gateway-rest-api-api
- collection_type: open
  name: Amazon Storage Gateway REST API
  slug: open-amazon-storage-gateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #CreateNFSFileShare API'
  slug: open-amazon-storage-gateway-createnfsfileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #DescribeGatewayInformation API'
  slug: open-amazon-storage-gateway-describegatewayinformation-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #ListGateways API'
  slug: open-amazon-storage-gateway-listgateways-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #ListVolumes API'
  slug: open-amazon-storage-gateway-listvolumes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ActivateGateway API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-activategateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddCache API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addcache-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddTagsToResource API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addtagstoresource-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddUploadBuffer API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-adduploadbuffer-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AddWorkingStorage API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-addworkingstorage-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AssignTapePool API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-assigntapepool-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AssociateFileSystem API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-associatefilesystem-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.AttachVolume API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-attachvolume-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CancelArchival API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-cancelarchival-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CancelRetrieval API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-cancelretrieval-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateCachediSCSIVolume API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createcachediscsivolume-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateNFSFileShare API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createnfsfileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSMBFileShare API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsmbfileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSnapshot API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsnapshot-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateSnapshotFromVolumeRecoveryPoint API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createsnapshotfromvolumerecoverypoint-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateStorediSCSIVolume API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createstorediscsivolume-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapePool API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapepool-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.CreateTapeWithBarcode API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-createtapewithbarcode-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteAutomaticTapeCreationPolicy API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deleteautomatictapecreationpolicy-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteBandwidthRateLimit API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletebandwidthratelimit-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteChapCredentials API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletechapcredentials-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteFileShare API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletefileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteGateway API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletegateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteSnapshotSchedule API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletesnapshotschedule-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTape API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetape-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTapeArchive API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetapearchive-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteTapePool API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletetapepool-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DeleteVolume API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-deletevolume-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeAvailabilityMonitorTest API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeavailabilitymonitortest-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeBandwidthRateLimit API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describebandwidthratelimit-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeBandwidthRateLimitSchedule API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describebandwidthratelimitschedule-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeCache API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describecache-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeCachediSCSIVolumes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describecachediscsivolumes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeChapCredentials API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describechapcredentials-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeFileSystemAssociations API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describefilesystemassociations-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeGatewayInformation API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describegatewayinformation-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeMaintenanceStartTime API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describemaintenancestarttime-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeNFSFileShares API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describenfsfileshares-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSMBFileShares API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesmbfileshares-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSMBSettings API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesmbsettings-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeSnapshotSchedule API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describesnapshotschedule-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeStorediSCSIVolumes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describestorediscsivolumes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapeArchives API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetapearchives-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapeRecoveryPoints API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetaperecoverypoints-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeTapes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describetapes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeUploadBuffer API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeuploadbuffer-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeVTLDevices API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describevtldevices-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DescribeWorkingStorage API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-describeworkingstorage-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DetachVolume API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-detachvolume-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DisableGateway API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-disablegateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.DisassociateFileSystem API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-disassociatefilesystem-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.JoinDomain API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-joindomain-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListAutomaticTapeCreationPolicies API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listautomatictapecreationpolicies-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListFileShares API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listfileshares-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListFileSystemAssociations API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listfilesystemassociations-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListGateways API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listgateways-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListLocalDisks API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listlocaldisks-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTagsForResource API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtagsforresource-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTapePools API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtapepools-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListTapes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listtapes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumeInitiators API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumeinitiators-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumeRecoveryPoints API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumerecoverypoints-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ListVolumes API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-listvolumes-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.NotifyWhenUploaded API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-notifywhenuploaded-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RefreshCache API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-refreshcache-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RemoveTagsFromResource API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-removetagsfromresource-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ResetCache API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-resetcache-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RetrieveTapeArchive API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-retrievetapearchive-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.RetrieveTapeRecoveryPoint API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-retrievetaperecoverypoint-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.SetLocalConsolePassword API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-setlocalconsolepassword-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.SetSMBGuestPassword API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-setsmbguestpassword-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.ShutdownGateway API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-shutdowngateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.StartAvailabilityMonitorTest API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-startavailabilitymonitortest-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.StartGateway API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-startgateway-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateAutomaticTapeCreationPolicy API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updateautomatictapecreationpolicy-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateBandwidthRateLimit API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatebandwidthratelimit-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateBandwidthRateLimitSchedule API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatebandwidthratelimitschedule-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateChapCredentials API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatechapcredentials-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateFileSystemAssociation API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatefilesystemassociation-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateGatewayInformation API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updategatewayinformation-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateGatewaySoftwareNow API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updategatewaysoftwarenow-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateMaintenanceStartTime API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatemaintenancestarttime-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateNFSFileShare API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatenfsfileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBFileShare API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbfileshare-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBFileShareVisibility API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbfilesharevisibility-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBLocalGroups API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmblocalgroups-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSMBSecurityStrategy API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesmbsecuritystrategy-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateSnapshotSchedule API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatesnapshotschedule-api
- collection_type: open
  name: 'Amazon Storage Gateway REST Amazon Storage Gateway REST API #X Amz Target=StorageGateway 20130630.UpdateVTLDeviceType API'
  slug: open-amazon-storage-gateway-x-amz-target-storagegateway-20130630-updatevtldevicetype-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/rules/amazon-storage-gateway-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-storage-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/rules/amazon-storage-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-storage-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/rules/amazon-storage-gateway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-storage-gateway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/json-ld/amazon-storage-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-storage-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/vocabulary/amazon-storage-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-storage-gateway-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/data-model/amazon-storage-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-storage-gateway-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-storage-gateway/cli/amazon-storage-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-storage-gateway-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/conventions/amazon-storage-gateway-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-storage-gateway-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/conventions/amazon-storage-gateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-storage-gateway-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/lifecycle/amazon-storage-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-storage-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/errors/amazon-storage-gateway-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-storage-gateway-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/errors/amazon-storage-gateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-storage-gateway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/conformance/amazon-storage-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-storage-gateway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-storage-gateway/llms/amazon-storage-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-storage-gateway-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-storage-gateway/well-known/amazon-storage-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-storage-gateway-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-storage-gateway/well-known/amazon-storage-gateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-storage-gateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/hosts/amazon-storage-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-storage-gateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/vendors/amazon-storage-gateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-storage-gateway-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-storage-gateway/packages/amazon-storage-gateway-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-storage-gateway-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-storage-gateway/packages/amazon-storage-gateway-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-storage-gateway-packages.yml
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
  href: https://artifacts.apis.io/amazon-storage-gateway/rate-limits/amazon-storage-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-storage-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-storage-gateway/finops/amazon-storage-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-storage-gateway-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/storagegateway/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-storage-gateway/plans/amazon-storage-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-storage-gateway-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/storagegateway/
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/capabilities/amazon-storage-gateway-capability-edges.yml
  title: Amazon Storage Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-storage-gateway-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-storage-gateway/overview
- group: agent
  href: https://artifacts.apis.io/amazon-storage-gateway/agentic-access/amazon-storage-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-storage-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-storage-gateway/security/amazon-storage-gateway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-storage-gateway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-storage-gateway/security/amazon-storage-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-storage-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-storage-gateway/security/amazon-storage-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-storage-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-storage-gateway/authentication/amazon-storage-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-storage-gateway-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/storagegateway/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/storagegateway/latest/APIReference/Welcome.html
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/storage/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/storagegateway/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/rules/amazon-storage-gateway-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-storage-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-storage-gateway/vocabulary/amazon-storage-gateway-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-storage-gateway-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-storage-gateway/terms/amazon-storage-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-storage-gateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/privacy/amazon-storage-gateway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-storage-gateway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/compliance/amazon-storage-gateway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-storage-gateway-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-storage-gateway/eligibility/amazon-storage-gateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-storage-gateway-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-storage-gateway/ai-preferences/amazon-storage-gateway-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-storage-gateway-ai-preferences.yml
created: '2024-01-15'
description: AWS Storage Gateway is a hybrid cloud storage service that provides on-premises access to virtually unlimited cloud storage. It seamlessly connects on-premises environments to AWS cloud storage, providing low-latency data access with local caching.
examples:
- key_count: 8
  name: Amazon Storage Gateway Activate Gateway Input Example
  slug: amazon-storage-gateway-activate-gateway-input-example
- key_count: 1
  name: Amazon Storage Gateway Activate Gateway Output Example
  slug: amazon-storage-gateway-activate-gateway-output-example
- key_count: 2
  name: Amazon Storage Gateway Add Cache Input Example
  slug: amazon-storage-gateway-add-cache-input-example
- key_count: 1
  name: Amazon Storage Gateway Add Cache Output Example
  slug: amazon-storage-gateway-add-cache-output-example
- key_count: 2
  name: Amazon Storage Gateway Add Tags To Resource Input Example
  slug: amazon-storage-gateway-add-tags-to-resource-input-example
- key_count: 1
  name: Amazon Storage Gateway Add Tags To Resource Output Example
  slug: amazon-storage-gateway-add-tags-to-resource-output-example
- key_count: 2
  name: Amazon Storage Gateway Add Upload Buffer Input Example
  slug: amazon-storage-gateway-add-upload-buffer-input-example
- key_count: 1
  name: Amazon Storage Gateway Add Upload Buffer Output Example
  slug: amazon-storage-gateway-add-upload-buffer-output-example
- key_count: 2
  name: Amazon Storage Gateway Add Working Storage Input Example
  slug: amazon-storage-gateway-add-working-storage-input-example
- key_count: 1
  name: Amazon Storage Gateway Add Working Storage Output Example
  slug: amazon-storage-gateway-add-working-storage-output-example
- key_count: 3
  name: Amazon Storage Gateway Assign Tape Pool Input Example
  slug: amazon-storage-gateway-assign-tape-pool-input-example
- key_count: 1
  name: Amazon Storage Gateway Assign Tape Pool Output Example
  slug: amazon-storage-gateway-assign-tape-pool-output-example
- key_count: 9
  name: Amazon Storage Gateway Associate File System Input Example
  slug: amazon-storage-gateway-associate-file-system-input-example
- key_count: 1
  name: Amazon Storage Gateway Associate File System Output Example
  slug: amazon-storage-gateway-associate-file-system-output-example
- key_count: 5
  name: Amazon Storage Gateway Attach Volume Input Example
  slug: amazon-storage-gateway-attach-volume-input-example
- key_count: 2
  name: Amazon Storage Gateway Attach Volume Output Example
  slug: amazon-storage-gateway-attach-volume-output-example
- key_count: 2
  name: Amazon Storage Gateway Automatic Tape Creation Policy Info Example
  slug: amazon-storage-gateway-automatic-tape-creation-policy-info-example
- key_count: 5
  name: Amazon Storage Gateway Automatic Tape Creation Rule Example
  slug: amazon-storage-gateway-automatic-tape-creation-rule-example
- key_count: 7
  name: Amazon Storage Gateway Bandwidth Rate Limit Interval Example
  slug: amazon-storage-gateway-bandwidth-rate-limit-interval-example
- key_count: 1
  name: Amazon Storage Gateway Cache Attributes Example
  slug: amazon-storage-gateway-cache-attributes-example
- key_count: 13
  name: Amazon Storage Gateway Cachedi Scsi Volume Example
  slug: amazon-storage-gateway-cachedi-scsi-volume-example
- key_count: 2
  name: Amazon Storage Gateway Cancel Archival Input Example
  slug: amazon-storage-gateway-cancel-archival-input-example
- key_count: 1
  name: Amazon Storage Gateway Cancel Archival Output Example
  slug: amazon-storage-gateway-cancel-archival-output-example
- key_count: 2
  name: Amazon Storage Gateway Cancel Retrieval Input Example
  slug: amazon-storage-gateway-cancel-retrieval-input-example
- key_count: 1
  name: Amazon Storage Gateway Cancel Retrieval Output Example
  slug: amazon-storage-gateway-cancel-retrieval-output-example
- key_count: 4
  name: Amazon Storage Gateway Chap Info Example
  slug: amazon-storage-gateway-chap-info-example
- key_count: 10
  name: Amazon Storage Gateway Create Cachedi Scsi Volume Input Example
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-input-example
- key_count: 2
  name: Amazon Storage Gateway Create Cachedi Scsi Volume Output Example
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-output-example
- key_count: 21
  name: Amazon Storage Gateway Create Nfs File Share Input Example
  slug: amazon-storage-gateway-create-nfs-file-share-input-example
- key_count: 1
  name: Amazon Storage Gateway Create Nfs File Share Output Example
  slug: amazon-storage-gateway-create-nfs-file-share-output-example
- key_count: 26
  name: Amazon Storage Gateway Create Smb File Share Input Example
  slug: amazon-storage-gateway-create-smb-file-share-input-example
- key_count: 1
  name: Amazon Storage Gateway Create Smb File Share Output Example
  slug: amazon-storage-gateway-create-smb-file-share-output-example
- key_count: 3
  name: Amazon Storage Gateway Create Snapshot From Volume Recovery Point Input Example
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-input-example
- key_count: 3
  name: Amazon Storage Gateway Create Snapshot From Volume Recovery Point Output Example
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-output-example
- key_count: 3
  name: Amazon Storage Gateway Create Snapshot Input Example
  slug: amazon-storage-gateway-create-snapshot-input-example
- key_count: 2
  name: Amazon Storage Gateway Create Snapshot Output Example
  slug: amazon-storage-gateway-create-snapshot-output-example
- key_count: 9
  name: Amazon Storage Gateway Create Storedi Scsi Volume Input Example
  slug: amazon-storage-gateway-create-storedi-scsi-volume-input-example
- key_count: 3
  name: Amazon Storage Gateway Create Storedi Scsi Volume Output Example
  slug: amazon-storage-gateway-create-storedi-scsi-volume-output-example
- key_count: 5
  name: Amazon Storage Gateway Create Tape Pool Input Example
  slug: amazon-storage-gateway-create-tape-pool-input-example
- key_count: 1
  name: Amazon Storage Gateway Create Tape Pool Output Example
  slug: amazon-storage-gateway-create-tape-pool-output-example
- key_count: 8
  name: Amazon Storage Gateway Create Tape With Barcode Input Example
  slug: amazon-storage-gateway-create-tape-with-barcode-input-example
- key_count: 1
  name: Amazon Storage Gateway Create Tape With Barcode Output Example
  slug: amazon-storage-gateway-create-tape-with-barcode-output-example
- key_count: 10
  name: Amazon Storage Gateway Create Tapes Input Example
  slug: amazon-storage-gateway-create-tapes-input-example
- key_count: 1
  name: Amazon Storage Gateway Create Tapes Output Example
  slug: amazon-storage-gateway-create-tapes-output-example
- key_count: 1
  name: Amazon Storage Gateway Delete Automatic Tape Creation Policy Input Example
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Automatic Tape Creation Policy Output Example
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-output-example
- key_count: 2
  name: Amazon Storage Gateway Delete Bandwidth Rate Limit Input Example
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Bandwidth Rate Limit Output Example
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-output-example
- key_count: 2
  name: Amazon Storage Gateway Delete Chap Credentials Input Example
  slug: amazon-storage-gateway-delete-chap-credentials-input-example
- key_count: 2
  name: Amazon Storage Gateway Delete Chap Credentials Output Example
  slug: amazon-storage-gateway-delete-chap-credentials-output-example
- key_count: 2
  name: Amazon Storage Gateway Delete File Share Input Example
  slug: amazon-storage-gateway-delete-file-share-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete File Share Output Example
  slug: amazon-storage-gateway-delete-file-share-output-example
- key_count: 1
  name: Amazon Storage Gateway Delete Gateway Input Example
  slug: amazon-storage-gateway-delete-gateway-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Gateway Output Example
  slug: amazon-storage-gateway-delete-gateway-output-example
- key_count: 1
  name: Amazon Storage Gateway Delete Snapshot Schedule Input Example
  slug: amazon-storage-gateway-delete-snapshot-schedule-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Snapshot Schedule Output Example
  slug: amazon-storage-gateway-delete-snapshot-schedule-output-example
- key_count: 2
  name: Amazon Storage Gateway Delete Tape Archive Input Example
  slug: amazon-storage-gateway-delete-tape-archive-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Tape Archive Output Example
  slug: amazon-storage-gateway-delete-tape-archive-output-example
- key_count: 3
  name: Amazon Storage Gateway Delete Tape Input Example
  slug: amazon-storage-gateway-delete-tape-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Tape Output Example
  slug: amazon-storage-gateway-delete-tape-output-example
- key_count: 1
  name: Amazon Storage Gateway Delete Tape Pool Input Example
  slug: amazon-storage-gateway-delete-tape-pool-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Tape Pool Output Example
  slug: amazon-storage-gateway-delete-tape-pool-output-example
- key_count: 1
  name: Amazon Storage Gateway Delete Volume Input Example
  slug: amazon-storage-gateway-delete-volume-input-example
- key_count: 1
  name: Amazon Storage Gateway Delete Volume Output Example
  slug: amazon-storage-gateway-delete-volume-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Availability Monitor Test Input Example
  slug: amazon-storage-gateway-describe-availability-monitor-test-input-example
- key_count: 3
  name: Amazon Storage Gateway Describe Availability Monitor Test Output Example
  slug: amazon-storage-gateway-describe-availability-monitor-test-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Bandwidth Rate Limit Input Example
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-input-example
- key_count: 3
  name: Amazon Storage Gateway Describe Bandwidth Rate Limit Output Example
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Bandwidth Rate Limit Schedule Input Example
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-input-example
- key_count: 2
  name: Amazon Storage Gateway Describe Bandwidth Rate Limit Schedule Output Example
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Cache Input Example
  slug: amazon-storage-gateway-describe-cache-input-example
- key_count: 7
  name: Amazon Storage Gateway Describe Cache Output Example
  slug: amazon-storage-gateway-describe-cache-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Cachedi Scsi Volumes Input Example
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe Cachedi Scsi Volumes Output Example
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Chap Credentials Input Example
  slug: amazon-storage-gateway-describe-chap-credentials-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe Chap Credentials Output Example
  slug: amazon-storage-gateway-describe-chap-credentials-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe File System Associations Input Example
  slug: amazon-storage-gateway-describe-file-system-associations-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe File System Associations Output Example
  slug: amazon-storage-gateway-describe-file-system-associations-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Gateway Information Input Example
  slug: amazon-storage-gateway-describe-gateway-information-input-example
- key_count: 21
  name: Amazon Storage Gateway Describe Gateway Information Output Example
  slug: amazon-storage-gateway-describe-gateway-information-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Maintenance Start Time Input Example
  slug: amazon-storage-gateway-describe-maintenance-start-time-input-example
- key_count: 6
  name: Amazon Storage Gateway Describe Maintenance Start Time Output Example
  slug: amazon-storage-gateway-describe-maintenance-start-time-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Nfs File Shares Input Example
  slug: amazon-storage-gateway-describe-nfs-file-shares-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe Nfs File Shares Output Example
  slug: amazon-storage-gateway-describe-nfs-file-shares-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Smb File Shares Input Example
  slug: amazon-storage-gateway-describe-smb-file-shares-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe Smb File Shares Output Example
  slug: amazon-storage-gateway-describe-smb-file-shares-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Smb Settings Input Example
  slug: amazon-storage-gateway-describe-smb-settings-input-example
- key_count: 7
  name: Amazon Storage Gateway Describe Smb Settings Output Example
  slug: amazon-storage-gateway-describe-smb-settings-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Snapshot Schedule Input Example
  slug: amazon-storage-gateway-describe-snapshot-schedule-input-example
- key_count: 6
  name: Amazon Storage Gateway Describe Snapshot Schedule Output Example
  slug: amazon-storage-gateway-describe-snapshot-schedule-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Storedi Scsi Volumes Input Example
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-input-example
- key_count: 1
  name: Amazon Storage Gateway Describe Storedi Scsi Volumes Output Example
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-output-example
- key_count: 3
  name: Amazon Storage Gateway Describe Tape Archives Input Example
  slug: amazon-storage-gateway-describe-tape-archives-input-example
- key_count: 2
  name: Amazon Storage Gateway Describe Tape Archives Output Example
  slug: amazon-storage-gateway-describe-tape-archives-output-example
- key_count: 3
  name: Amazon Storage Gateway Describe Tape Recovery Points Input Example
  slug: amazon-storage-gateway-describe-tape-recovery-points-input-example
- key_count: 3
  name: Amazon Storage Gateway Describe Tape Recovery Points Output Example
  slug: amazon-storage-gateway-describe-tape-recovery-points-output-example
- key_count: 4
  name: Amazon Storage Gateway Describe Tapes Input Example
  slug: amazon-storage-gateway-describe-tapes-input-example
- key_count: 2
  name: Amazon Storage Gateway Describe Tapes Output Example
  slug: amazon-storage-gateway-describe-tapes-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Upload Buffer Input Example
  slug: amazon-storage-gateway-describe-upload-buffer-input-example
- key_count: 4
  name: Amazon Storage Gateway Describe Upload Buffer Output Example
  slug: amazon-storage-gateway-describe-upload-buffer-output-example
- key_count: 4
  name: Amazon Storage Gateway Describe Vtl Devices Input Example
  slug: amazon-storage-gateway-describe-vtl-devices-input-example
- key_count: 3
  name: Amazon Storage Gateway Describe Vtl Devices Output Example
  slug: amazon-storage-gateway-describe-vtl-devices-output-example
- key_count: 1
  name: Amazon Storage Gateway Describe Working Storage Input Example
  slug: amazon-storage-gateway-describe-working-storage-input-example
- key_count: 4
  name: Amazon Storage Gateway Describe Working Storage Output Example
  slug: amazon-storage-gateway-describe-working-storage-output-example
- key_count: 2
  name: Amazon Storage Gateway Detach Volume Input Example
  slug: amazon-storage-gateway-detach-volume-input-example
- key_count: 1
  name: Amazon Storage Gateway Detach Volume Output Example
  slug: amazon-storage-gateway-detach-volume-output-example
- key_count: 4
  name: Amazon Storage Gateway Devicei Scsi Attributes Example
  slug: amazon-storage-gateway-devicei-scsi-attributes-example
- key_count: 1
  name: Amazon Storage Gateway Disable Gateway Input Example
  slug: amazon-storage-gateway-disable-gateway-input-example
- key_count: 1
  name: Amazon Storage Gateway Disable Gateway Output Example
  slug: amazon-storage-gateway-disable-gateway-output-example
- key_count: 2
  name: Amazon Storage Gateway Disassociate File System Input Example
  slug: amazon-storage-gateway-disassociate-file-system-input-example
- key_count: 1
  name: Amazon Storage Gateway Disassociate File System Output Example
  slug: amazon-storage-gateway-disassociate-file-system-output-example
- key_count: 8
  name: Amazon Storage Gateway Disk Example
  slug: amazon-storage-gateway-disk-example
- key_count: 1
  name: Amazon Storage Gateway Endpoint Network Configuration Example
  slug: amazon-storage-gateway-endpoint-network-configuration-example
- key_count: 13
  name: Amazon Storage Gateway Example
  slug: amazon-storage-gateway-example
- key_count: 5
  name: Amazon Storage Gateway File Share Info Example
  slug: amazon-storage-gateway-file-share-info-example
- key_count: 9
  name: Amazon Storage Gateway File System Association Info Example
  slug: amazon-storage-gateway-file-system-association-info-example
- key_count: 1
  name: Amazon Storage Gateway File System Association Status Detail Example
  slug: amazon-storage-gateway-file-system-association-status-detail-example
- key_count: 4
  name: Amazon Storage Gateway File System Association Summary Example
  slug: amazon-storage-gateway-file-system-association-summary-example
- key_count: 9
  name: Amazon Storage Gateway Gateway Info Example
  slug: amazon-storage-gateway-gateway-info-example
- key_count: 7
  name: Amazon Storage Gateway Join Domain Input Example
  slug: amazon-storage-gateway-join-domain-input-example
- key_count: 2
  name: Amazon Storage Gateway Join Domain Output Example
  slug: amazon-storage-gateway-join-domain-output-example
- key_count: 1
  name: Amazon Storage Gateway List Automatic Tape Creation Policies Input Example
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-input-example
- key_count: 1
  name: Amazon Storage Gateway List Automatic Tape Creation Policies Output Example
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-output-example
- key_count: 3
  name: Amazon Storage Gateway List File Shares Input Example
  slug: amazon-storage-gateway-list-file-shares-input-example
- key_count: 3
  name: Amazon Storage Gateway List File Shares Output Example
  slug: amazon-storage-gateway-list-file-shares-output-example
- key_count: 3
  name: Amazon Storage Gateway List File System Associations Input Example
  slug: amazon-storage-gateway-list-file-system-associations-input-example
- key_count: 3
  name: Amazon Storage Gateway List File System Associations Output Example
  slug: amazon-storage-gateway-list-file-system-associations-output-example
- key_count: 2
  name: Amazon Storage Gateway List Gateways Input Example
  slug: amazon-storage-gateway-list-gateways-input-example
- key_count: 2
  name: Amazon Storage Gateway List Gateways Output Example
  slug: amazon-storage-gateway-list-gateways-output-example
- key_count: 1
  name: Amazon Storage Gateway List Local Disks Input Example
  slug: amazon-storage-gateway-list-local-disks-input-example
- key_count: 2
  name: Amazon Storage Gateway List Local Disks Output Example
  slug: amazon-storage-gateway-list-local-disks-output-example
- key_count: 3
  name: Amazon Storage Gateway List Tags For Resource Input Example
  slug: amazon-storage-gateway-list-tags-for-resource-input-example
- key_count: 3
  name: Amazon Storage Gateway List Tags For Resource Output Example
  slug: amazon-storage-gateway-list-tags-for-resource-output-example
- key_count: 3
  name: Amazon Storage Gateway List Tape Pools Input Example
  slug: amazon-storage-gateway-list-tape-pools-input-example
- key_count: 2
  name: Amazon Storage Gateway List Tape Pools Output Example
  slug: amazon-storage-gateway-list-tape-pools-output-example
- key_count: 3
  name: Amazon Storage Gateway List Tapes Input Example
  slug: amazon-storage-gateway-list-tapes-input-example
- key_count: 2
  name: Amazon Storage Gateway List Tapes Output Example
  slug: amazon-storage-gateway-list-tapes-output-example
- key_count: 1
  name: Amazon Storage Gateway List Volume Initiators Input Example
  slug: amazon-storage-gateway-list-volume-initiators-input-example
- key_count: 1
  name: Amazon Storage Gateway List Volume Initiators Output Example
  slug: amazon-storage-gateway-list-volume-initiators-output-example
- key_count: 1
  name: Amazon Storage Gateway List Volume Recovery Points Input Example
  slug: amazon-storage-gateway-list-volume-recovery-points-input-example
- key_count: 2
  name: Amazon Storage Gateway List Volume Recovery Points Output Example
  slug: amazon-storage-gateway-list-volume-recovery-points-output-example
- key_count: 3
  name: Amazon Storage Gateway List Volumes Input Example
  slug: amazon-storage-gateway-list-volumes-input-example
- key_count: 3
  name: Amazon Storage Gateway List Volumes Output Example
  slug: amazon-storage-gateway-list-volumes-output-example
- key_count: 3
  name: Amazon Storage Gateway Network Interface Example
  slug: amazon-storage-gateway-network-interface-example
- key_count: 4
  name: Amazon Storage Gateway Nfs File Share Defaults Example
  slug: amazon-storage-gateway-nfs-file-share-defaults-example
- key_count: 24
  name: Amazon Storage Gateway Nfs File Share Info Example
  slug: amazon-storage-gateway-nfs-file-share-info-example
- key_count: 1
  name: Amazon Storage Gateway Notify When Uploaded Input Example
  slug: amazon-storage-gateway-notify-when-uploaded-input-example
- key_count: 2
  name: Amazon Storage Gateway Notify When Uploaded Output Example
  slug: amazon-storage-gateway-notify-when-uploaded-output-example
- key_count: 6
  name: Amazon Storage Gateway Pool Info Example
  slug: amazon-storage-gateway-pool-info-example
- key_count: 3
  name: Amazon Storage Gateway Refresh Cache Input Example
  slug: amazon-storage-gateway-refresh-cache-input-example
- key_count: 2
  name: Amazon Storage Gateway Refresh Cache Output Example
  slug: amazon-storage-gateway-refresh-cache-output-example
- key_count: 2
  name: Amazon Storage Gateway Remove Tags From Resource Input Example
  slug: amazon-storage-gateway-remove-tags-from-resource-input-example
- key_count: 1
  name: Amazon Storage Gateway Remove Tags From Resource Output Example
  slug: amazon-storage-gateway-remove-tags-from-resource-output-example
- key_count: 1
  name: Amazon Storage Gateway Reset Cache Input Example
  slug: amazon-storage-gateway-reset-cache-input-example
- key_count: 1
  name: Amazon Storage Gateway Reset Cache Output Example
  slug: amazon-storage-gateway-reset-cache-output-example
- key_count: 2
  name: Amazon Storage Gateway Retrieve Tape Archive Input Example
  slug: amazon-storage-gateway-retrieve-tape-archive-input-example
- key_count: 1
  name: Amazon Storage Gateway Retrieve Tape Archive Output Example
  slug: amazon-storage-gateway-retrieve-tape-archive-output-example
- key_count: 2
  name: Amazon Storage Gateway Retrieve Tape Recovery Point Input Example
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-input-example
- key_count: 1
  name: Amazon Storage Gateway Retrieve Tape Recovery Point Output Example
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-output-example
- key_count: 2
  name: Amazon Storage Gateway Set Local Console Password Input Example
  slug: amazon-storage-gateway-set-local-console-password-input-example
- key_count: 1
  name: Amazon Storage Gateway Set Local Console Password Output Example
  slug: amazon-storage-gateway-set-local-console-password-output-example
- key_count: 2
  name: Amazon Storage Gateway Set Smb Guest Password Input Example
  slug: amazon-storage-gateway-set-smb-guest-password-input-example
- key_count: 1
  name: Amazon Storage Gateway Set Smb Guest Password Output Example
  slug: amazon-storage-gateway-set-smb-guest-password-output-example
- key_count: 1
  name: Amazon Storage Gateway Shutdown Gateway Input Example
  slug: amazon-storage-gateway-shutdown-gateway-input-example
- key_count: 1
  name: Amazon Storage Gateway Shutdown Gateway Output Example
  slug: amazon-storage-gateway-shutdown-gateway-output-example
- key_count: 29
  name: Amazon Storage Gateway Smb File Share Info Example
  slug: amazon-storage-gateway-smb-file-share-info-example
- key_count: 1
  name: Amazon Storage Gateway Smb Local Groups Example
  slug: amazon-storage-gateway-smb-local-groups-example
- key_count: 1
  name: Amazon Storage Gateway Start Availability Monitor Test Input Example
  slug: amazon-storage-gateway-start-availability-monitor-test-input-example
- key_count: 1
  name: Amazon Storage Gateway Start Availability Monitor Test Output Example
  slug: amazon-storage-gateway-start-availability-monitor-test-output-example
- key_count: 1
  name: Amazon Storage Gateway Start Gateway Input Example
  slug: amazon-storage-gateway-start-gateway-input-example
- key_count: 1
  name: Amazon Storage Gateway Start Gateway Output Example
  slug: amazon-storage-gateway-start-gateway-output-example
- key_count: 15
  name: Amazon Storage Gateway Storedi Scsi Volume Example
  slug: amazon-storage-gateway-storedi-scsi-volume-example
- key_count: 2
  name: Amazon Storage Gateway Tag Example
  slug: amazon-storage-gateway-tag-example
- key_count: 13
  name: Amazon Storage Gateway Tape Archive Example
  slug: amazon-storage-gateway-tape-archive-example
- key_count: 13
  name: Amazon Storage Gateway Tape Example
  slug: amazon-storage-gateway-tape-example
- key_count: 8
  name: Amazon Storage Gateway Tape Info Example
  slug: amazon-storage-gateway-tape-info-example
- key_count: 4
  name: Amazon Storage Gateway Tape Recovery Point Info Example
  slug: amazon-storage-gateway-tape-recovery-point-info-example
- key_count: 2
  name: Amazon Storage Gateway Update Automatic Tape Creation Policy Input Example
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Automatic Tape Creation Policy Output Example
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-output-example
- key_count: 3
  name: Amazon Storage Gateway Update Bandwidth Rate Limit Input Example
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Bandwidth Rate Limit Output Example
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-output-example
- key_count: 2
  name: Amazon Storage Gateway Update Bandwidth Rate Limit Schedule Input Example
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Bandwidth Rate Limit Schedule Output Example
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-output-example
- key_count: 4
  name: Amazon Storage Gateway Update Chap Credentials Input Example
  slug: amazon-storage-gateway-update-chap-credentials-input-example
- key_count: 2
  name: Amazon Storage Gateway Update Chap Credentials Output Example
  slug: amazon-storage-gateway-update-chap-credentials-output-example
- key_count: 5
  name: Amazon Storage Gateway Update File System Association Input Example
  slug: amazon-storage-gateway-update-file-system-association-input-example
- key_count: 1
  name: Amazon Storage Gateway Update File System Association Output Example
  slug: amazon-storage-gateway-update-file-system-association-output-example
- key_count: 5
  name: Amazon Storage Gateway Update Gateway Information Input Example
  slug: amazon-storage-gateway-update-gateway-information-input-example
- key_count: 2
  name: Amazon Storage Gateway Update Gateway Information Output Example
  slug: amazon-storage-gateway-update-gateway-information-output-example
- key_count: 1
  name: Amazon Storage Gateway Update Gateway Software Now Input Example
  slug: amazon-storage-gateway-update-gateway-software-now-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Gateway Software Now Output Example
  slug: amazon-storage-gateway-update-gateway-software-now-output-example
- key_count: 5
  name: Amazon Storage Gateway Update Maintenance Start Time Input Example
  slug: amazon-storage-gateway-update-maintenance-start-time-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Maintenance Start Time Output Example
  slug: amazon-storage-gateway-update-maintenance-start-time-output-example
- key_count: 15
  name: Amazon Storage Gateway Update Nfs File Share Input Example
  slug: amazon-storage-gateway-update-nfs-file-share-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Nfs File Share Output Example
  slug: amazon-storage-gateway-update-nfs-file-share-output-example
- key_count: 19
  name: Amazon Storage Gateway Update Smb File Share Input Example
  slug: amazon-storage-gateway-update-smb-file-share-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Smb File Share Output Example
  slug: amazon-storage-gateway-update-smb-file-share-output-example
- key_count: 2
  name: Amazon Storage Gateway Update Smb File Share Visibility Input Example
  slug: amazon-storage-gateway-update-smb-file-share-visibility-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Smb File Share Visibility Output Example
  slug: amazon-storage-gateway-update-smb-file-share-visibility-output-example
- key_count: 2
  name: Amazon Storage Gateway Update Smb Local Groups Input Example
  slug: amazon-storage-gateway-update-smb-local-groups-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Smb Local Groups Output Example
  slug: amazon-storage-gateway-update-smb-local-groups-output-example
- key_count: 2
  name: Amazon Storage Gateway Update Smb Security Strategy Input Example
  slug: amazon-storage-gateway-update-smb-security-strategy-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Smb Security Strategy Output Example
  slug: amazon-storage-gateway-update-smb-security-strategy-output-example
- key_count: 5
  name: Amazon Storage Gateway Update Snapshot Schedule Input Example
  slug: amazon-storage-gateway-update-snapshot-schedule-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Snapshot Schedule Output Example
  slug: amazon-storage-gateway-update-snapshot-schedule-output-example
- key_count: 2
  name: Amazon Storage Gateway Update Vtl Device Type Input Example
  slug: amazon-storage-gateway-update-vtl-device-type-input-example
- key_count: 1
  name: Amazon Storage Gateway Update Vtl Device Type Output Example
  slug: amazon-storage-gateway-update-vtl-device-type-output-example
- key_count: 7
  name: Amazon Storage Gateway Volume Info Example
  slug: amazon-storage-gateway-volume-info-example
- key_count: 4
  name: Amazon Storage Gateway Volume Recovery Point Info Example
  slug: amazon-storage-gateway-volume-recovery-point-info-example
- key_count: 5
  name: Amazon Storage Gateway Volumei Scsi Attributes Example
  slug: amazon-storage-gateway-volumei-scsi-attributes-example
- key_count: 5
  name: Amazon Storage Gateway Vtl Device Example
  slug: amazon-storage-gateway-vtl-device-example
features:
- description: Provides NFS and SMB access to objects stored in Amazon S3.
  name: File Gateway
- description: Provides iSCSI block storage backed by Amazon S3 and Glacier.
  name: Volume Gateway
- description: Virtual tape library backed by S3 and Glacier for backup.
  name: Tape Gateway
- description: Seamlessly integrate on-premises environments with AWS storage.
  name: Hybrid Storage
- description: Cache frequently accessed data locally for low-latency access.
  name: Local Caching
finops:
- has_sources: true
  method: derived
  name: Amazon Storage Gateway Finops
  primary_unit: gateway
  service_category: ''
  slug: amazon-storage-gateway-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Store all gateway data in S3 with intelligent tiering.
  name: Amazon S3
- description: Archive tape data to Glacier for long-term retention.
  name: Amazon Glacier
- description: Centralized backup of Storage Gateway volumes and file shares.
  name: AWS Backup
- description: Monitor gateway metrics and set alarms via CloudWatch.
  name: Amazon CloudWatch
- description: Audit all Storage Gateway API calls for compliance.
  name: AWS CloudTrail
json_schemas:
- name: ActivateGatewayInput
  property_count: 8
  slug: amazon-storage-gateway-activate-gateway-input
- name: ActivateGatewayOutput
  property_count: 1
  slug: amazon-storage-gateway-activate-gateway-output
- name: ActiveDirectoryStatus
  property_count: 0
  slug: amazon-storage-gateway-active-directory-status
- name: AddCacheInput
  property_count: 2
  slug: amazon-storage-gateway-add-cache-input
- name: AddCacheOutput
  property_count: 1
  slug: amazon-storage-gateway-add-cache-output
- name: AddTagsToResourceInput
  property_count: 2
  slug: amazon-storage-gateway-add-tags-to-resource-input
- name: AddTagsToResourceOutput
  property_count: 1
  slug: amazon-storage-gateway-add-tags-to-resource-output
- name: AddUploadBufferInput
  property_count: 2
  slug: amazon-storage-gateway-add-upload-buffer-input
- name: AddUploadBufferOutput
  property_count: 1
  slug: amazon-storage-gateway-add-upload-buffer-output
- name: AddWorkingStorageInput
  property_count: 2
  slug: amazon-storage-gateway-add-working-storage-input
- name: AddWorkingStorageOutput
  property_count: 1
  slug: amazon-storage-gateway-add-working-storage-output
- name: AssignTapePoolInput
  property_count: 3
  slug: amazon-storage-gateway-assign-tape-pool-input
- name: AssignTapePoolOutput
  property_count: 1
  slug: amazon-storage-gateway-assign-tape-pool-output
- name: AssociateFileSystemInput
  property_count: 9
  slug: amazon-storage-gateway-associate-file-system-input
- name: AssociateFileSystemOutput
  property_count: 1
  slug: amazon-storage-gateway-associate-file-system-output
- name: AttachVolumeInput
  property_count: 5
  slug: amazon-storage-gateway-attach-volume-input
- name: AttachVolumeOutput
  property_count: 2
  slug: amazon-storage-gateway-attach-volume-output
- name: AutomaticTapeCreationPolicyInfo
  property_count: 2
  slug: amazon-storage-gateway-automatic-tape-creation-policy-info
- name: AutomaticTapeCreationRule
  property_count: 5
  slug: amazon-storage-gateway-automatic-tape-creation-rule
- name: AvailabilityMonitorTestStatus
  property_count: 0
  slug: amazon-storage-gateway-availability-monitor-test-status
- name: BandwidthRateLimitInterval
  property_count: 7
  slug: amazon-storage-gateway-bandwidth-rate-limit-interval
- name: CacheAttributes
  property_count: 1
  slug: amazon-storage-gateway-cache-attributes
- name: CachediSCSIVolume
  property_count: 13
  slug: amazon-storage-gateway-cachedi-scsi-volume
- name: CancelArchivalInput
  property_count: 2
  slug: amazon-storage-gateway-cancel-archival-input
- name: CancelArchivalOutput
  property_count: 1
  slug: amazon-storage-gateway-cancel-archival-output
- name: CancelCacheReportInput
  property_count: 1
  slug: amazon-storage-gateway-cancel-cache-report-input
- name: CancelRetrievalInput
  property_count: 2
  slug: amazon-storage-gateway-cancel-retrieval-input
- name: CancelRetrievalOutput
  property_count: 1
  slug: amazon-storage-gateway-cancel-retrieval-output
- name: CaseSensitivity
  property_count: 0
  slug: amazon-storage-gateway-case-sensitivity
- name: ChapInfo
  property_count: 4
  slug: amazon-storage-gateway-chap-info
- name: CreateCachediSCSIVolumeInput
  property_count: 10
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-input
- name: CreateCachediSCSIVolumeOutput
  property_count: 2
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-output
- name: CreateNFSFileShareInput
  property_count: 21
  slug: amazon-storage-gateway-create-nfs-file-share-input
- name: CreateNFSFileShareOutput
  property_count: 1
  slug: amazon-storage-gateway-create-nfs-file-share-output
- name: CreateNFSFileShareInput
  property_count: 22
  slug: amazon-storage-gateway-create-nfsfile-share-input
- name: CreateSMBFileShareInput
  property_count: 26
  slug: amazon-storage-gateway-create-smb-file-share-input
- name: CreateSMBFileShareOutput
  property_count: 1
  slug: amazon-storage-gateway-create-smb-file-share-output
- name: CreateSMBFileShareInput
  property_count: 27
  slug: amazon-storage-gateway-create-smbfile-share-input
- name: CreateSnapshotFromVolumeRecoveryPointInput
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-input
- name: CreateSnapshotFromVolumeRecoveryPointOutput
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-output
- name: CreateSnapshotInput
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-input
- name: CreateSnapshotOutput
  property_count: 2
  slug: amazon-storage-gateway-create-snapshot-output
- name: CreateStorediSCSIVolumeInput
  property_count: 9
  slug: amazon-storage-gateway-create-storedi-scsi-volume-input
- name: CreateStorediSCSIVolumeOutput
  property_count: 3
  slug: amazon-storage-gateway-create-storedi-scsi-volume-output
- name: CreateTapePoolInput
  property_count: 5
  slug: amazon-storage-gateway-create-tape-pool-input
- name: CreateTapePoolOutput
  property_count: 1
  slug: amazon-storage-gateway-create-tape-pool-output
- name: CreateTapeWithBarcodeInput
  property_count: 8
  slug: amazon-storage-gateway-create-tape-with-barcode-input
- name: CreateTapeWithBarcodeOutput
  property_count: 1
  slug: amazon-storage-gateway-create-tape-with-barcode-output
- name: CreateTapesInput
  property_count: 10
  slug: amazon-storage-gateway-create-tapes-input
- name: CreateTapesOutput
  property_count: 1
  slug: amazon-storage-gateway-create-tapes-output
- name: DeleteAutomaticTapeCreationPolicyInput
  property_count: 1
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-input
- name: DeleteAutomaticTapeCreationPolicyOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-output
- name: DeleteBandwidthRateLimitInput
  property_count: 2
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-input
- name: DeleteBandwidthRateLimitOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-output
- name: DeleteCacheReportInput
  property_count: 1
  slug: amazon-storage-gateway-delete-cache-report-input
- name: DeleteChapCredentialsInput
  property_count: 2
  slug: amazon-storage-gateway-delete-chap-credentials-input
- name: DeleteChapCredentialsOutput
  property_count: 2
  slug: amazon-storage-gateway-delete-chap-credentials-output
- name: DeleteFileShareInput
  property_count: 2
  slug: amazon-storage-gateway-delete-file-share-input
- name: DeleteFileShareOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-file-share-output
- name: DeleteGatewayInput
  property_count: 1
  slug: amazon-storage-gateway-delete-gateway-input
- name: DeleteGatewayOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-gateway-output
- name: DeleteSnapshotScheduleInput
  property_count: 1
  slug: amazon-storage-gateway-delete-snapshot-schedule-input
- name: DeleteSnapshotScheduleOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-snapshot-schedule-output
- name: DeleteTapeArchiveInput
  property_count: 2
  slug: amazon-storage-gateway-delete-tape-archive-input
- name: DeleteTapeArchiveOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-archive-output
- name: DeleteTapeInput
  property_count: 3
  slug: amazon-storage-gateway-delete-tape-input
- name: DeleteTapeOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-output
- name: DeleteTapePoolInput
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-pool-input
- name: DeleteTapePoolOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-pool-output
- name: DeleteVolumeInput
  property_count: 1
  slug: amazon-storage-gateway-delete-volume-input
- name: DeleteVolumeOutput
  property_count: 1
  slug: amazon-storage-gateway-delete-volume-output
- name: DescribeAvailabilityMonitorTestInput
  property_count: 1
  slug: amazon-storage-gateway-describe-availability-monitor-test-input
- name: DescribeAvailabilityMonitorTestOutput
  property_count: 3
  slug: amazon-storage-gateway-describe-availability-monitor-test-output
- name: DescribeBandwidthRateLimitInput
  property_count: 1
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-input
- name: DescribeBandwidthRateLimitOutput
  property_count: 3
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-output
- name: DescribeBandwidthRateLimitScheduleInput
  property_count: 1
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-input
- name: DescribeBandwidthRateLimitScheduleOutput
  property_count: 2
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-output
- name: DescribeCacheInput
  property_count: 1
  slug: amazon-storage-gateway-describe-cache-input
- name: DescribeCacheOutput
  property_count: 7
  slug: amazon-storage-gateway-describe-cache-output
- name: DescribeCacheReportInput
  property_count: 1
  slug: amazon-storage-gateway-describe-cache-report-input
- name: DescribeCachediSCSIVolumesInput
  property_count: 1
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-input
- name: DescribeCachediSCSIVolumesOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-output
- name: DescribeChapCredentialsInput
  property_count: 1
  slug: amazon-storage-gateway-describe-chap-credentials-input
- name: DescribeChapCredentialsOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-chap-credentials-output
- name: DescribeFileSystemAssociationsInput
  property_count: 1
  slug: amazon-storage-gateway-describe-file-system-associations-input
- name: DescribeFileSystemAssociationsOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-file-system-associations-output
- name: DescribeGatewayInformationInput
  property_count: 1
  slug: amazon-storage-gateway-describe-gateway-information-input
- name: DescribeGatewayInformationOutput
  property_count: 21
  slug: amazon-storage-gateway-describe-gateway-information-output
- name: DescribeMaintenanceStartTimeInput
  property_count: 1
  slug: amazon-storage-gateway-describe-maintenance-start-time-input
- name: DescribeMaintenanceStartTimeOutput
  property_count: 6
  slug: amazon-storage-gateway-describe-maintenance-start-time-output
- name: DescribeNFSFileSharesInput
  property_count: 1
  slug: amazon-storage-gateway-describe-nfs-file-shares-input
- name: DescribeNFSFileSharesOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-nfs-file-shares-output
- name: DescribeSMBFileSharesInput
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-file-shares-input
- name: DescribeSMBFileSharesOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-file-shares-output
- name: DescribeSMBSettingsInput
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-settings-input
- name: DescribeSMBSettingsOutput
  property_count: 7
  slug: amazon-storage-gateway-describe-smb-settings-output
- name: DescribeSnapshotScheduleInput
  property_count: 1
  slug: amazon-storage-gateway-describe-snapshot-schedule-input
- name: DescribeSnapshotScheduleOutput
  property_count: 6
  slug: amazon-storage-gateway-describe-snapshot-schedule-output
- name: DescribeStorediSCSIVolumesInput
  property_count: 1
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-input
- name: DescribeStorediSCSIVolumesOutput
  property_count: 1
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-output
- name: DescribeTapeArchivesInput
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-archives-input
- name: DescribeTapeArchivesOutput
  property_count: 2
  slug: amazon-storage-gateway-describe-tape-archives-output
- name: DescribeTapeRecoveryPointsInput
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-recovery-points-input
- name: DescribeTapeRecoveryPointsOutput
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-recovery-points-output
- name: DescribeTapesInput
  property_count: 4
  slug: amazon-storage-gateway-describe-tapes-input
- name: DescribeTapesOutput
  property_count: 2
  slug: amazon-storage-gateway-describe-tapes-output
- name: DescribeUploadBufferInput
  property_count: 1
  slug: amazon-storage-gateway-describe-upload-buffer-input
- name: DescribeUploadBufferOutput
  property_count: 4
  slug: amazon-storage-gateway-describe-upload-buffer-output
- name: DescribeVTLDevicesInput
  property_count: 4
  slug: amazon-storage-gateway-describe-vtl-devices-input
- name: DescribeVTLDevicesOutput
  property_count: 3
  slug: amazon-storage-gateway-describe-vtl-devices-output
- name: DescribeWorkingStorageInput
  property_count: 1
  slug: amazon-storage-gateway-describe-working-storage-input
- name: DescribeWorkingStorageOutput
  property_count: 4
  slug: amazon-storage-gateway-describe-working-storage-output
- name: DetachVolumeInput
  property_count: 2
  slug: amazon-storage-gateway-detach-volume-input
- name: DetachVolumeOutput
  property_count: 1
  slug: amazon-storage-gateway-detach-volume-output
- name: DeviceiSCSIAttributes
  property_count: 4
  slug: amazon-storage-gateway-devicei-scsi-attributes
- name: DisableGatewayInput
  property_count: 1
  slug: amazon-storage-gateway-disable-gateway-input
- name: DisableGatewayOutput
  property_count: 1
  slug: amazon-storage-gateway-disable-gateway-output
- name: DisassociateFileSystemInput
  property_count: 2
  slug: amazon-storage-gateway-disassociate-file-system-input
- name: DisassociateFileSystemOutput
  property_count: 1
  slug: amazon-storage-gateway-disassociate-file-system-output
- name: Disk
  property_count: 8
  slug: amazon-storage-gateway-disk
- name: EndpointNetworkConfiguration
  property_count: 1
  slug: amazon-storage-gateway-endpoint-network-configuration
- name: EvictFilesFailingUploadInput
  property_count: 2
  slug: amazon-storage-gateway-evict-files-failing-upload-input
- name: FileShareInfo
  property_count: 5
  slug: amazon-storage-gateway-file-share-info
- name: FileShareType
  property_count: 0
  slug: amazon-storage-gateway-file-share-type
- name: FileSystemAssociationInfo
  property_count: 9
  slug: amazon-storage-gateway-file-system-association-info
- name: FileSystemAssociationStatusDetail
  property_count: 1
  slug: amazon-storage-gateway-file-system-association-status-detail
- name: FileSystemAssociationSummary
  property_count: 4
  slug: amazon-storage-gateway-file-system-association-summary
- name: GatewayCapacity
  property_count: 0
  slug: amazon-storage-gateway-gateway-capacity
- name: GatewayInfo
  property_count: 9
  slug: amazon-storage-gateway-gateway-info
- name: HostEnvironment
  property_count: 0
  slug: amazon-storage-gateway-host-environment
- name: JoinDomainInput
  property_count: 7
  slug: amazon-storage-gateway-join-domain-input
- name: JoinDomainOutput
  property_count: 2
  slug: amazon-storage-gateway-join-domain-output
- name: ListAutomaticTapeCreationPoliciesInput
  property_count: 1
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-input
- name: ListAutomaticTapeCreationPoliciesOutput
  property_count: 1
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-output
- name: ListCacheReportsInput
  property_count: 1
  slug: amazon-storage-gateway-list-cache-reports-input
- name: ListCacheReportsOutput
  property_count: 2
  slug: amazon-storage-gateway-list-cache-reports-output
- name: ListFileSharesInput
  property_count: 3
  slug: amazon-storage-gateway-list-file-shares-input
- name: ListFileSharesOutput
  property_count: 3
  slug: amazon-storage-gateway-list-file-shares-output
- name: ListFileSystemAssociationsInput
  property_count: 3
  slug: amazon-storage-gateway-list-file-system-associations-input
- name: ListFileSystemAssociationsOutput
  property_count: 3
  slug: amazon-storage-gateway-list-file-system-associations-output
- name: ListGatewaysInput
  property_count: 2
  slug: amazon-storage-gateway-list-gateways-input
- name: ListGatewaysOutput
  property_count: 2
  slug: amazon-storage-gateway-list-gateways-output
- name: ListLocalDisksInput
  property_count: 1
  slug: amazon-storage-gateway-list-local-disks-input
- name: ListLocalDisksOutput
  property_count: 2
  slug: amazon-storage-gateway-list-local-disks-output
- name: ListTagsForResourceInput
  property_count: 3
  slug: amazon-storage-gateway-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 3
  slug: amazon-storage-gateway-list-tags-for-resource-output
- name: ListTapePoolsInput
  property_count: 3
  slug: amazon-storage-gateway-list-tape-pools-input
- name: ListTapePoolsOutput
  property_count: 2
  slug: amazon-storage-gateway-list-tape-pools-output
- name: ListTapesInput
  property_count: 3
  slug: amazon-storage-gateway-list-tapes-input
- name: ListTapesOutput
  property_count: 2
  slug: amazon-storage-gateway-list-tapes-output
- name: ListVolumeInitiatorsInput
  property_count: 1
  slug: amazon-storage-gateway-list-volume-initiators-input
- name: ListVolumeInitiatorsOutput
  property_count: 1
  slug: amazon-storage-gateway-list-volume-initiators-output
- name: ListVolumeRecoveryPointsInput
  property_count: 1
  slug: amazon-storage-gateway-list-volume-recovery-points-input
- name: ListVolumeRecoveryPointsOutput
  property_count: 2
  slug: amazon-storage-gateway-list-volume-recovery-points-output
- name: ListVolumesInput
  property_count: 3
  slug: amazon-storage-gateway-list-volumes-input
- name: ListVolumesOutput
  property_count: 3
  slug: amazon-storage-gateway-list-volumes-output
- name: NetworkInterface
  property_count: 3
  slug: amazon-storage-gateway-network-interface
- name: NFSFileShareDefaults
  property_count: 4
  slug: amazon-storage-gateway-nfs-file-share-defaults
- name: NFSFileShareInfo
  property_count: 24
  slug: amazon-storage-gateway-nfs-file-share-info
- name: NotifyWhenUploadedInput
  property_count: 1
  slug: amazon-storage-gateway-notify-when-uploaded-input
- name: NotifyWhenUploadedOutput
  property_count: 2
  slug: amazon-storage-gateway-notify-when-uploaded-output
- name: ObjectACL
  property_count: 0
  slug: amazon-storage-gateway-object-acl
- name: PoolInfo
  property_count: 6
  slug: amazon-storage-gateway-pool-info
- name: PoolStatus
  property_count: 0
  slug: amazon-storage-gateway-pool-status
- name: RefreshCacheInput
  property_count: 3
  slug: amazon-storage-gateway-refresh-cache-input
- name: RefreshCacheOutput
  property_count: 2
  slug: amazon-storage-gateway-refresh-cache-output
- name: RemoveTagsFromResourceInput
  property_count: 2
  slug: amazon-storage-gateway-remove-tags-from-resource-input
- name: RemoveTagsFromResourceOutput
  property_count: 1
  slug: amazon-storage-gateway-remove-tags-from-resource-output
- name: ResetCacheInput
  property_count: 1
  slug: amazon-storage-gateway-reset-cache-input
- name: ResetCacheOutput
  property_count: 1
  slug: amazon-storage-gateway-reset-cache-output
- name: RetentionLockType
  property_count: 0
  slug: amazon-storage-gateway-retention-lock-type
- name: RetrieveTapeArchiveInput
  property_count: 2
  slug: amazon-storage-gateway-retrieve-tape-archive-input
- name: RetrieveTapeArchiveOutput
  property_count: 1
  slug: amazon-storage-gateway-retrieve-tape-archive-output
- name: RetrieveTapeRecoveryPointInput
  property_count: 2
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-input
- name: RetrieveTapeRecoveryPointOutput
  property_count: 1
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-output
- name: Amazon Storage Gateway
  property_count: 13
  slug: amazon-storage-gateway
- name: SetLocalConsolePasswordInput
  property_count: 2
  slug: amazon-storage-gateway-set-local-console-password-input
- name: SetLocalConsolePasswordOutput
  property_count: 1
  slug: amazon-storage-gateway-set-local-console-password-output
- name: SetSMBGuestPasswordInput
  property_count: 2
  slug: amazon-storage-gateway-set-smb-guest-password-input
- name: SetSMBGuestPasswordOutput
  property_count: 1
  slug: amazon-storage-gateway-set-smb-guest-password-output
- name: ShutdownGatewayInput
  property_count: 1
  slug: amazon-storage-gateway-shutdown-gateway-input
- name: ShutdownGatewayOutput
  property_count: 1
  slug: amazon-storage-gateway-shutdown-gateway-output
- name: SMBFileShareInfo
  property_count: 29
  slug: amazon-storage-gateway-smb-file-share-info
- name: SMBLocalGroups
  property_count: 1
  slug: amazon-storage-gateway-smb-local-groups
- name: SMBSecurityStrategy
  property_count: 0
  slug: amazon-storage-gateway-smb-security-strategy
- name: StartAvailabilityMonitorTestInput
  property_count: 1
  slug: amazon-storage-gateway-start-availability-monitor-test-input
- name: StartAvailabilityMonitorTestOutput
  property_count: 1
  slug: amazon-storage-gateway-start-availability-monitor-test-output
- name: StartCacheReportInput
  property_count: 9
  slug: amazon-storage-gateway-start-cache-report-input
- name: StartGatewayInput
  property_count: 1
  slug: amazon-storage-gateway-start-gateway-input
- name: StartGatewayOutput
  property_count: 1
  slug: amazon-storage-gateway-start-gateway-output
- name: StorediSCSIVolume
  property_count: 15
  slug: amazon-storage-gateway-storedi-scsi-volume
- name: Tag
  property_count: 2
  slug: amazon-storage-gateway-tag
- name: TapeArchive
  property_count: 13
  slug: amazon-storage-gateway-tape-archive
- name: TapeInfo
  property_count: 8
  slug: amazon-storage-gateway-tape-info
- name: TapeRecoveryPointInfo
  property_count: 4
  slug: amazon-storage-gateway-tape-recovery-point-info
- name: Tape
  property_count: 13
  slug: amazon-storage-gateway-tape
- name: TapeStorageClass
  property_count: 0
  slug: amazon-storage-gateway-tape-storage-class
- name: UpdateAutomaticTapeCreationPolicyInput
  property_count: 2
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-input
- name: UpdateAutomaticTapeCreationPolicyOutput
  property_count: 1
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-output
- name: UpdateBandwidthRateLimitInput
  property_count: 3
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-input
- name: UpdateBandwidthRateLimitOutput
  property_count: 1
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-output
- name: UpdateBandwidthRateLimitScheduleInput
  property_count: 2
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-input
- name: UpdateBandwidthRateLimitScheduleOutput
  property_count: 1
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-output
- name: UpdateChapCredentialsInput
  property_count: 4
  slug: amazon-storage-gateway-update-chap-credentials-input
- name: UpdateChapCredentialsOutput
  property_count: 2
  slug: amazon-storage-gateway-update-chap-credentials-output
- name: UpdateFileSystemAssociationInput
  property_count: 5
  slug: amazon-storage-gateway-update-file-system-association-input
- name: UpdateFileSystemAssociationOutput
  property_count: 1
  slug: amazon-storage-gateway-update-file-system-association-output
- name: UpdateGatewayInformationInput
  property_count: 5
  slug: amazon-storage-gateway-update-gateway-information-input
- name: UpdateGatewayInformationOutput
  property_count: 2
  slug: amazon-storage-gateway-update-gateway-information-output
- name: UpdateGatewaySoftwareNowInput
  property_count: 1
  slug: amazon-storage-gateway-update-gateway-software-now-input
- name: UpdateGatewaySoftwareNowOutput
  property_count: 1
  slug: amazon-storage-gateway-update-gateway-software-now-output
- name: UpdateMaintenanceStartTimeInput
  property_count: 5
  slug: amazon-storage-gateway-update-maintenance-start-time-input
- name: UpdateMaintenanceStartTimeOutput
  property_count: 1
  slug: amazon-storage-gateway-update-maintenance-start-time-output
- name: UpdateNFSFileShareInput
  property_count: 15
  slug: amazon-storage-gateway-update-nfs-file-share-input
- name: UpdateNFSFileShareOutput
  property_count: 1
  slug: amazon-storage-gateway-update-nfs-file-share-output
- name: UpdateNFSFileShareInput
  property_count: 16
  slug: amazon-storage-gateway-update-nfsfile-share-input
- name: UpdateSMBFileShareInput
  property_count: 19
  slug: amazon-storage-gateway-update-smb-file-share-input
- name: UpdateSMBFileShareOutput
  property_count: 1
  slug: amazon-storage-gateway-update-smb-file-share-output
- name: UpdateSMBFileShareVisibilityInput
  property_count: 2
  slug: amazon-storage-gateway-update-smb-file-share-visibility-input
- name: UpdateSMBFileShareVisibilityOutput
  property_count: 1
  slug: amazon-storage-gateway-update-smb-file-share-visibility-output
- name: UpdateSMBLocalGroupsInput
  property_count: 2
  slug: amazon-storage-gateway-update-smb-local-groups-input
- name: UpdateSMBLocalGroupsOutput
  property_count: 1
  slug: amazon-storage-gateway-update-smb-local-groups-output
- name: UpdateSMBSecurityStrategyInput
  property_count: 2
  slug: amazon-storage-gateway-update-smb-security-strategy-input
- name: UpdateSMBSecurityStrategyOutput
  property_count: 1
  slug: amazon-storage-gateway-update-smb-security-strategy-output
- name: UpdateSMBFileShareInput
  property_count: 20
  slug: amazon-storage-gateway-update-smbfile-share-input
- name: UpdateSnapshotScheduleInput
  property_count: 5
  slug: amazon-storage-gateway-update-snapshot-schedule-input
- name: UpdateSnapshotScheduleOutput
  property_count: 1
  slug: amazon-storage-gateway-update-snapshot-schedule-output
- name: UpdateVTLDeviceTypeInput
  property_count: 2
  slug: amazon-storage-gateway-update-vtl-device-type-input
- name: UpdateVTLDeviceTypeOutput
  property_count: 1
  slug: amazon-storage-gateway-update-vtl-device-type-output
- name: VolumeInfo
  property_count: 7
  slug: amazon-storage-gateway-volume-info
- name: VolumeRecoveryPointInfo
  property_count: 4
  slug: amazon-storage-gateway-volume-recovery-point-info
- name: VolumeiSCSIAttributes
  property_count: 5
  slug: amazon-storage-gateway-volumei-scsi-attributes
- name: VTLDevice
  property_count: 5
  slug: amazon-storage-gateway-vtl-device
json_structures:
- name: Amazon Storage Gateway Activate Gateway Input Structure
  property_count: 8
  slug: amazon-storage-gateway-activate-gateway-input-structure
- name: Amazon Storage Gateway Activate Gateway Output Structure
  property_count: 1
  slug: amazon-storage-gateway-activate-gateway-output-structure
- name: Amazon Storage Gateway Active Directory Status Structure
  property_count: 0
  slug: amazon-storage-gateway-active-directory-status-structure
- name: Amazon Storage Gateway Add Cache Input Structure
  property_count: 2
  slug: amazon-storage-gateway-add-cache-input-structure
- name: Amazon Storage Gateway Add Cache Output Structure
  property_count: 1
  slug: amazon-storage-gateway-add-cache-output-structure
- name: Amazon Storage Gateway Add Tags To Resource Input Structure
  property_count: 2
  slug: amazon-storage-gateway-add-tags-to-resource-input-structure
- name: Amazon Storage Gateway Add Tags To Resource Output Structure
  property_count: 1
  slug: amazon-storage-gateway-add-tags-to-resource-output-structure
- name: Amazon Storage Gateway Add Upload Buffer Input Structure
  property_count: 2
  slug: amazon-storage-gateway-add-upload-buffer-input-structure
- name: Amazon Storage Gateway Add Upload Buffer Output Structure
  property_count: 1
  slug: amazon-storage-gateway-add-upload-buffer-output-structure
- name: Amazon Storage Gateway Add Working Storage Input Structure
  property_count: 2
  slug: amazon-storage-gateway-add-working-storage-input-structure
- name: Amazon Storage Gateway Add Working Storage Output Structure
  property_count: 1
  slug: amazon-storage-gateway-add-working-storage-output-structure
- name: Amazon Storage Gateway Assign Tape Pool Input Structure
  property_count: 3
  slug: amazon-storage-gateway-assign-tape-pool-input-structure
- name: Amazon Storage Gateway Assign Tape Pool Output Structure
  property_count: 1
  slug: amazon-storage-gateway-assign-tape-pool-output-structure
- name: Amazon Storage Gateway Associate File System Input Structure
  property_count: 9
  slug: amazon-storage-gateway-associate-file-system-input-structure
- name: Amazon Storage Gateway Associate File System Output Structure
  property_count: 1
  slug: amazon-storage-gateway-associate-file-system-output-structure
- name: Amazon Storage Gateway Attach Volume Input Structure
  property_count: 5
  slug: amazon-storage-gateway-attach-volume-input-structure
- name: Amazon Storage Gateway Attach Volume Output Structure
  property_count: 2
  slug: amazon-storage-gateway-attach-volume-output-structure
- name: Amazon Storage Gateway Automatic Tape Creation Policy Info Structure
  property_count: 2
  slug: amazon-storage-gateway-automatic-tape-creation-policy-info-structure
- name: Amazon Storage Gateway Automatic Tape Creation Rule Structure
  property_count: 5
  slug: amazon-storage-gateway-automatic-tape-creation-rule-structure
- name: Amazon Storage Gateway Availability Monitor Test Status Structure
  property_count: 0
  slug: amazon-storage-gateway-availability-monitor-test-status-structure
- name: Amazon Storage Gateway Bandwidth Rate Limit Interval Structure
  property_count: 7
  slug: amazon-storage-gateway-bandwidth-rate-limit-interval-structure
- name: Amazon Storage Gateway Cache Attributes Structure
  property_count: 1
  slug: amazon-storage-gateway-cache-attributes-structure
- name: Amazon Storage Gateway Cachedi Scsi Volume Structure
  property_count: 13
  slug: amazon-storage-gateway-cachedi-scsi-volume-structure
- name: Amazon Storage Gateway Cancel Archival Input Structure
  property_count: 2
  slug: amazon-storage-gateway-cancel-archival-input-structure
- name: Amazon Storage Gateway Cancel Archival Output Structure
  property_count: 1
  slug: amazon-storage-gateway-cancel-archival-output-structure
- name: Amazon Storage Gateway Cancel Retrieval Input Structure
  property_count: 2
  slug: amazon-storage-gateway-cancel-retrieval-input-structure
- name: Amazon Storage Gateway Cancel Retrieval Output Structure
  property_count: 1
  slug: amazon-storage-gateway-cancel-retrieval-output-structure
- name: Amazon Storage Gateway Case Sensitivity Structure
  property_count: 0
  slug: amazon-storage-gateway-case-sensitivity-structure
- name: Amazon Storage Gateway Chap Info Structure
  property_count: 4
  slug: amazon-storage-gateway-chap-info-structure
- name: Amazon Storage Gateway Create Cachedi Scsi Volume Input Structure
  property_count: 10
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-input-structure
- name: Amazon Storage Gateway Create Cachedi Scsi Volume Output Structure
  property_count: 2
  slug: amazon-storage-gateway-create-cachedi-scsi-volume-output-structure
- name: Amazon Storage Gateway Create Nfs File Share Input Structure
  property_count: 21
  slug: amazon-storage-gateway-create-nfs-file-share-input-structure
- name: Amazon Storage Gateway Create Nfs File Share Output Structure
  property_count: 1
  slug: amazon-storage-gateway-create-nfs-file-share-output-structure
- name: Amazon Storage Gateway Create Smb File Share Input Structure
  property_count: 26
  slug: amazon-storage-gateway-create-smb-file-share-input-structure
- name: Amazon Storage Gateway Create Smb File Share Output Structure
  property_count: 1
  slug: amazon-storage-gateway-create-smb-file-share-output-structure
- name: Amazon Storage Gateway Create Snapshot From Volume Recovery Point Input Structure
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-input-structure
- name: Amazon Storage Gateway Create Snapshot From Volume Recovery Point Output Structure
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-from-volume-recovery-point-output-structure
- name: Amazon Storage Gateway Create Snapshot Input Structure
  property_count: 3
  slug: amazon-storage-gateway-create-snapshot-input-structure
- name: Amazon Storage Gateway Create Snapshot Output Structure
  property_count: 2
  slug: amazon-storage-gateway-create-snapshot-output-structure
- name: Amazon Storage Gateway Create Storedi Scsi Volume Input Structure
  property_count: 9
  slug: amazon-storage-gateway-create-storedi-scsi-volume-input-structure
- name: Amazon Storage Gateway Create Storedi Scsi Volume Output Structure
  property_count: 3
  slug: amazon-storage-gateway-create-storedi-scsi-volume-output-structure
- name: Amazon Storage Gateway Create Tape Pool Input Structure
  property_count: 5
  slug: amazon-storage-gateway-create-tape-pool-input-structure
- name: Amazon Storage Gateway Create Tape Pool Output Structure
  property_count: 1
  slug: amazon-storage-gateway-create-tape-pool-output-structure
- name: Amazon Storage Gateway Create Tape With Barcode Input Structure
  property_count: 8
  slug: amazon-storage-gateway-create-tape-with-barcode-input-structure
- name: Amazon Storage Gateway Create Tape With Barcode Output Structure
  property_count: 1
  slug: amazon-storage-gateway-create-tape-with-barcode-output-structure
- name: Amazon Storage Gateway Create Tapes Input Structure
  property_count: 10
  slug: amazon-storage-gateway-create-tapes-input-structure
- name: Amazon Storage Gateway Create Tapes Output Structure
  property_count: 1
  slug: amazon-storage-gateway-create-tapes-output-structure
- name: Amazon Storage Gateway Delete Automatic Tape Creation Policy Input Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-input-structure
- name: Amazon Storage Gateway Delete Automatic Tape Creation Policy Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-automatic-tape-creation-policy-output-structure
- name: Amazon Storage Gateway Delete Bandwidth Rate Limit Input Structure
  property_count: 2
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-input-structure
- name: Amazon Storage Gateway Delete Bandwidth Rate Limit Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-bandwidth-rate-limit-output-structure
- name: Amazon Storage Gateway Delete Chap Credentials Input Structure
  property_count: 2
  slug: amazon-storage-gateway-delete-chap-credentials-input-structure
- name: Amazon Storage Gateway Delete Chap Credentials Output Structure
  property_count: 2
  slug: amazon-storage-gateway-delete-chap-credentials-output-structure
- name: Amazon Storage Gateway Delete File Share Input Structure
  property_count: 2
  slug: amazon-storage-gateway-delete-file-share-input-structure
- name: Amazon Storage Gateway Delete File Share Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-file-share-output-structure
- name: Amazon Storage Gateway Delete Gateway Input Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-gateway-input-structure
- name: Amazon Storage Gateway Delete Gateway Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-gateway-output-structure
- name: Amazon Storage Gateway Delete Snapshot Schedule Input Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-snapshot-schedule-input-structure
- name: Amazon Storage Gateway Delete Snapshot Schedule Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-snapshot-schedule-output-structure
- name: Amazon Storage Gateway Delete Tape Archive Input Structure
  property_count: 2
  slug: amazon-storage-gateway-delete-tape-archive-input-structure
- name: Amazon Storage Gateway Delete Tape Archive Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-archive-output-structure
- name: Amazon Storage Gateway Delete Tape Input Structure
  property_count: 3
  slug: amazon-storage-gateway-delete-tape-input-structure
- name: Amazon Storage Gateway Delete Tape Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-output-structure
- name: Amazon Storage Gateway Delete Tape Pool Input Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-pool-input-structure
- name: Amazon Storage Gateway Delete Tape Pool Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-tape-pool-output-structure
- name: Amazon Storage Gateway Delete Volume Input Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-volume-input-structure
- name: Amazon Storage Gateway Delete Volume Output Structure
  property_count: 1
  slug: amazon-storage-gateway-delete-volume-output-structure
- name: Amazon Storage Gateway Describe Availability Monitor Test Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-availability-monitor-test-input-structure
- name: Amazon Storage Gateway Describe Availability Monitor Test Output Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-availability-monitor-test-output-structure
- name: Amazon Storage Gateway Describe Bandwidth Rate Limit Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-input-structure
- name: Amazon Storage Gateway Describe Bandwidth Rate Limit Output Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-output-structure
- name: Amazon Storage Gateway Describe Bandwidth Rate Limit Schedule Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-input-structure
- name: Amazon Storage Gateway Describe Bandwidth Rate Limit Schedule Output Structure
  property_count: 2
  slug: amazon-storage-gateway-describe-bandwidth-rate-limit-schedule-output-structure
- name: Amazon Storage Gateway Describe Cache Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-cache-input-structure
- name: Amazon Storage Gateway Describe Cache Output Structure
  property_count: 7
  slug: amazon-storage-gateway-describe-cache-output-structure
- name: Amazon Storage Gateway Describe Cachedi Scsi Volumes Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-input-structure
- name: Amazon Storage Gateway Describe Cachedi Scsi Volumes Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-cachedi-scsi-volumes-output-structure
- name: Amazon Storage Gateway Describe Chap Credentials Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-chap-credentials-input-structure
- name: Amazon Storage Gateway Describe Chap Credentials Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-chap-credentials-output-structure
- name: Amazon Storage Gateway Describe File System Associations Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-file-system-associations-input-structure
- name: Amazon Storage Gateway Describe File System Associations Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-file-system-associations-output-structure
- name: Amazon Storage Gateway Describe Gateway Information Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-gateway-information-input-structure
- name: Amazon Storage Gateway Describe Gateway Information Output Structure
  property_count: 21
  slug: amazon-storage-gateway-describe-gateway-information-output-structure
- name: Amazon Storage Gateway Describe Maintenance Start Time Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-maintenance-start-time-input-structure
- name: Amazon Storage Gateway Describe Maintenance Start Time Output Structure
  property_count: 6
  slug: amazon-storage-gateway-describe-maintenance-start-time-output-structure
- name: Amazon Storage Gateway Describe Nfs File Shares Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-nfs-file-shares-input-structure
- name: Amazon Storage Gateway Describe Nfs File Shares Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-nfs-file-shares-output-structure
- name: Amazon Storage Gateway Describe Smb File Shares Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-file-shares-input-structure
- name: Amazon Storage Gateway Describe Smb File Shares Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-file-shares-output-structure
- name: Amazon Storage Gateway Describe Smb Settings Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-smb-settings-input-structure
- name: Amazon Storage Gateway Describe Smb Settings Output Structure
  property_count: 7
  slug: amazon-storage-gateway-describe-smb-settings-output-structure
- name: Amazon Storage Gateway Describe Snapshot Schedule Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-snapshot-schedule-input-structure
- name: Amazon Storage Gateway Describe Snapshot Schedule Output Structure
  property_count: 6
  slug: amazon-storage-gateway-describe-snapshot-schedule-output-structure
- name: Amazon Storage Gateway Describe Storedi Scsi Volumes Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-input-structure
- name: Amazon Storage Gateway Describe Storedi Scsi Volumes Output Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-storedi-scsi-volumes-output-structure
- name: Amazon Storage Gateway Describe Tape Archives Input Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-archives-input-structure
- name: Amazon Storage Gateway Describe Tape Archives Output Structure
  property_count: 2
  slug: amazon-storage-gateway-describe-tape-archives-output-structure
- name: Amazon Storage Gateway Describe Tape Recovery Points Input Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-recovery-points-input-structure
- name: Amazon Storage Gateway Describe Tape Recovery Points Output Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-tape-recovery-points-output-structure
- name: Amazon Storage Gateway Describe Tapes Input Structure
  property_count: 4
  slug: amazon-storage-gateway-describe-tapes-input-structure
- name: Amazon Storage Gateway Describe Tapes Output Structure
  property_count: 2
  slug: amazon-storage-gateway-describe-tapes-output-structure
- name: Amazon Storage Gateway Describe Upload Buffer Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-upload-buffer-input-structure
- name: Amazon Storage Gateway Describe Upload Buffer Output Structure
  property_count: 4
  slug: amazon-storage-gateway-describe-upload-buffer-output-structure
- name: Amazon Storage Gateway Describe Vtl Devices Input Structure
  property_count: 4
  slug: amazon-storage-gateway-describe-vtl-devices-input-structure
- name: Amazon Storage Gateway Describe Vtl Devices Output Structure
  property_count: 3
  slug: amazon-storage-gateway-describe-vtl-devices-output-structure
- name: Amazon Storage Gateway Describe Working Storage Input Structure
  property_count: 1
  slug: amazon-storage-gateway-describe-working-storage-input-structure
- name: Amazon Storage Gateway Describe Working Storage Output Structure
  property_count: 4
  slug: amazon-storage-gateway-describe-working-storage-output-structure
- name: Amazon Storage Gateway Detach Volume Input Structure
  property_count: 2
  slug: amazon-storage-gateway-detach-volume-input-structure
- name: Amazon Storage Gateway Detach Volume Output Structure
  property_count: 1
  slug: amazon-storage-gateway-detach-volume-output-structure
- name: Amazon Storage Gateway Devicei Scsi Attributes Structure
  property_count: 4
  slug: amazon-storage-gateway-devicei-scsi-attributes-structure
- name: Amazon Storage Gateway Disable Gateway Input Structure
  property_count: 1
  slug: amazon-storage-gateway-disable-gateway-input-structure
- name: Amazon Storage Gateway Disable Gateway Output Structure
  property_count: 1
  slug: amazon-storage-gateway-disable-gateway-output-structure
- name: Amazon Storage Gateway Disassociate File System Input Structure
  property_count: 2
  slug: amazon-storage-gateway-disassociate-file-system-input-structure
- name: Amazon Storage Gateway Disassociate File System Output Structure
  property_count: 1
  slug: amazon-storage-gateway-disassociate-file-system-output-structure
- name: Amazon Storage Gateway Disk Structure
  property_count: 8
  slug: amazon-storage-gateway-disk-structure
- name: Amazon Storage Gateway Endpoint Network Configuration Structure
  property_count: 1
  slug: amazon-storage-gateway-endpoint-network-configuration-structure
- name: Amazon Storage Gateway File Share Info Structure
  property_count: 5
  slug: amazon-storage-gateway-file-share-info-structure
- name: Amazon Storage Gateway File Share Type Structure
  property_count: 0
  slug: amazon-storage-gateway-file-share-type-structure
- name: Amazon Storage Gateway File System Association Info Structure
  property_count: 9
  slug: amazon-storage-gateway-file-system-association-info-structure
- name: Amazon Storage Gateway File System Association Status Detail Structure
  property_count: 1
  slug: amazon-storage-gateway-file-system-association-status-detail-structure
- name: Amazon Storage Gateway File System Association Summary Structure
  property_count: 4
  slug: amazon-storage-gateway-file-system-association-summary-structure
- name: Amazon Storage Gateway Gateway Capacity Structure
  property_count: 0
  slug: amazon-storage-gateway-gateway-capacity-structure
- name: Amazon Storage Gateway Gateway Info Structure
  property_count: 9
  slug: amazon-storage-gateway-gateway-info-structure
- name: Amazon Storage Gateway Host Environment Structure
  property_count: 0
  slug: amazon-storage-gateway-host-environment-structure
- name: Amazon Storage Gateway Join Domain Input Structure
  property_count: 7
  slug: amazon-storage-gateway-join-domain-input-structure
- name: Amazon Storage Gateway Join Domain Output Structure
  property_count: 2
  slug: amazon-storage-gateway-join-domain-output-structure
- name: Amazon Storage Gateway List Automatic Tape Creation Policies Input Structure
  property_count: 1
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-input-structure
- name: Amazon Storage Gateway List Automatic Tape Creation Policies Output Structure
  property_count: 1
  slug: amazon-storage-gateway-list-automatic-tape-creation-policies-output-structure
- name: Amazon Storage Gateway List File Shares Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-file-shares-input-structure
- name: Amazon Storage Gateway List File Shares Output Structure
  property_count: 3
  slug: amazon-storage-gateway-list-file-shares-output-structure
- name: Amazon Storage Gateway List File System Associations Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-file-system-associations-input-structure
- name: Amazon Storage Gateway List File System Associations Output Structure
  property_count: 3
  slug: amazon-storage-gateway-list-file-system-associations-output-structure
- name: Amazon Storage Gateway List Gateways Input Structure
  property_count: 2
  slug: amazon-storage-gateway-list-gateways-input-structure
- name: Amazon Storage Gateway List Gateways Output Structure
  property_count: 2
  slug: amazon-storage-gateway-list-gateways-output-structure
- name: Amazon Storage Gateway List Local Disks Input Structure
  property_count: 1
  slug: amazon-storage-gateway-list-local-disks-input-structure
- name: Amazon Storage Gateway List Local Disks Output Structure
  property_count: 2
  slug: amazon-storage-gateway-list-local-disks-output-structure
- name: Amazon Storage Gateway List Tags For Resource Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-tags-for-resource-input-structure
- name: Amazon Storage Gateway List Tags For Resource Output Structure
  property_count: 3
  slug: amazon-storage-gateway-list-tags-for-resource-output-structure
- name: Amazon Storage Gateway List Tape Pools Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-tape-pools-input-structure
- name: Amazon Storage Gateway List Tape Pools Output Structure
  property_count: 2
  slug: amazon-storage-gateway-list-tape-pools-output-structure
- name: Amazon Storage Gateway List Tapes Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-tapes-input-structure
- name: Amazon Storage Gateway List Tapes Output Structure
  property_count: 2
  slug: amazon-storage-gateway-list-tapes-output-structure
- name: Amazon Storage Gateway List Volume Initiators Input Structure
  property_count: 1
  slug: amazon-storage-gateway-list-volume-initiators-input-structure
- name: Amazon Storage Gateway List Volume Initiators Output Structure
  property_count: 1
  slug: amazon-storage-gateway-list-volume-initiators-output-structure
- name: Amazon Storage Gateway List Volume Recovery Points Input Structure
  property_count: 1
  slug: amazon-storage-gateway-list-volume-recovery-points-input-structure
- name: Amazon Storage Gateway List Volume Recovery Points Output Structure
  property_count: 2
  slug: amazon-storage-gateway-list-volume-recovery-points-output-structure
- name: Amazon Storage Gateway List Volumes Input Structure
  property_count: 3
  slug: amazon-storage-gateway-list-volumes-input-structure
- name: Amazon Storage Gateway List Volumes Output Structure
  property_count: 3
  slug: amazon-storage-gateway-list-volumes-output-structure
- name: Amazon Storage Gateway Network Interface Structure
  property_count: 3
  slug: amazon-storage-gateway-network-interface-structure
- name: Amazon Storage Gateway Nfs File Share Defaults Structure
  property_count: 4
  slug: amazon-storage-gateway-nfs-file-share-defaults-structure
- name: Amazon Storage Gateway Nfs File Share Info Structure
  property_count: 24
  slug: amazon-storage-gateway-nfs-file-share-info-structure
- name: Amazon Storage Gateway Notify When Uploaded Input Structure
  property_count: 1
  slug: amazon-storage-gateway-notify-when-uploaded-input-structure
- name: Amazon Storage Gateway Notify When Uploaded Output Structure
  property_count: 2
  slug: amazon-storage-gateway-notify-when-uploaded-output-structure
- name: Amazon Storage Gateway Object Acl Structure
  property_count: 0
  slug: amazon-storage-gateway-object-acl-structure
- name: Amazon Storage Gateway Pool Info Structure
  property_count: 6
  slug: amazon-storage-gateway-pool-info-structure
- name: Amazon Storage Gateway Pool Status Structure
  property_count: 0
  slug: amazon-storage-gateway-pool-status-structure
- name: Amazon Storage Gateway Refresh Cache Input Structure
  property_count: 3
  slug: amazon-storage-gateway-refresh-cache-input-structure
- name: Amazon Storage Gateway Refresh Cache Output Structure
  property_count: 2
  slug: amazon-storage-gateway-refresh-cache-output-structure
- name: Amazon Storage Gateway Remove Tags From Resource Input Structure
  property_count: 2
  slug: amazon-storage-gateway-remove-tags-from-resource-input-structure
- name: Amazon Storage Gateway Remove Tags From Resource Output Structure
  property_count: 1
  slug: amazon-storage-gateway-remove-tags-from-resource-output-structure
- name: Amazon Storage Gateway Reset Cache Input Structure
  property_count: 1
  slug: amazon-storage-gateway-reset-cache-input-structure
- name: Amazon Storage Gateway Reset Cache Output Structure
  property_count: 1
  slug: amazon-storage-gateway-reset-cache-output-structure
- name: Amazon Storage Gateway Retention Lock Type Structure
  property_count: 0
  slug: amazon-storage-gateway-retention-lock-type-structure
- name: Amazon Storage Gateway Retrieve Tape Archive Input Structure
  property_count: 2
  slug: amazon-storage-gateway-retrieve-tape-archive-input-structure
- name: Amazon Storage Gateway Retrieve Tape Archive Output Structure
  property_count: 1
  slug: amazon-storage-gateway-retrieve-tape-archive-output-structure
- name: Amazon Storage Gateway Retrieve Tape Recovery Point Input Structure
  property_count: 2
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-input-structure
- name: Amazon Storage Gateway Retrieve Tape Recovery Point Output Structure
  property_count: 1
  slug: amazon-storage-gateway-retrieve-tape-recovery-point-output-structure
- name: Amazon Storage Gateway Set Local Console Password Input Structure
  property_count: 2
  slug: amazon-storage-gateway-set-local-console-password-input-structure
- name: Amazon Storage Gateway Set Local Console Password Output Structure
  property_count: 1
  slug: amazon-storage-gateway-set-local-console-password-output-structure
- name: Amazon Storage Gateway Set Smb Guest Password Input Structure
  property_count: 2
  slug: amazon-storage-gateway-set-smb-guest-password-input-structure
- name: Amazon Storage Gateway Set Smb Guest Password Output Structure
  property_count: 1
  slug: amazon-storage-gateway-set-smb-guest-password-output-structure
- name: Amazon Storage Gateway Shutdown Gateway Input Structure
  property_count: 1
  slug: amazon-storage-gateway-shutdown-gateway-input-structure
- name: Amazon Storage Gateway Shutdown Gateway Output Structure
  property_count: 1
  slug: amazon-storage-gateway-shutdown-gateway-output-structure
- name: Amazon Storage Gateway Smb File Share Info Structure
  property_count: 29
  slug: amazon-storage-gateway-smb-file-share-info-structure
- name: Amazon Storage Gateway Smb Local Groups Structure
  property_count: 1
  slug: amazon-storage-gateway-smb-local-groups-structure
- name: Amazon Storage Gateway Smb Security Strategy Structure
  property_count: 0
  slug: amazon-storage-gateway-smb-security-strategy-structure
- name: Amazon Storage Gateway Start Availability Monitor Test Input Structure
  property_count: 1
  slug: amazon-storage-gateway-start-availability-monitor-test-input-structure
- name: Amazon Storage Gateway Start Availability Monitor Test Output Structure
  property_count: 1
  slug: amazon-storage-gateway-start-availability-monitor-test-output-structure
- name: Amazon Storage Gateway Start Gateway Input Structure
  property_count: 1
  slug: amazon-storage-gateway-start-gateway-input-structure
- name: Amazon Storage Gateway Start Gateway Output Structure
  property_count: 1
  slug: amazon-storage-gateway-start-gateway-output-structure
- name: Amazon Storage Gateway Storedi Scsi Volume Structure
  property_count: 15
  slug: amazon-storage-gateway-storedi-scsi-volume-structure
- name: Amazon Storage Gateway Structure
  property_count: 13
  slug: amazon-storage-gateway-structure
- name: Amazon Storage Gateway Tag Structure
  property_count: 2
  slug: amazon-storage-gateway-tag-structure
- name: Amazon Storage Gateway Tape Archive Structure
  property_count: 13
  slug: amazon-storage-gateway-tape-archive-structure
- name: Amazon Storage Gateway Tape Info Structure
  property_count: 8
  slug: amazon-storage-gateway-tape-info-structure
- name: Amazon Storage Gateway Tape Recovery Point Info Structure
  property_count: 4
  slug: amazon-storage-gateway-tape-recovery-point-info-structure
- name: Amazon Storage Gateway Tape Storage Class Structure
  property_count: 0
  slug: amazon-storage-gateway-tape-storage-class-structure
- name: Amazon Storage Gateway Tape Structure
  property_count: 13
  slug: amazon-storage-gateway-tape-structure
- name: Amazon Storage Gateway Update Automatic Tape Creation Policy Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-input-structure
- name: Amazon Storage Gateway Update Automatic Tape Creation Policy Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-automatic-tape-creation-policy-output-structure
- name: Amazon Storage Gateway Update Bandwidth Rate Limit Input Structure
  property_count: 3
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-input-structure
- name: Amazon Storage Gateway Update Bandwidth Rate Limit Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-output-structure
- name: Amazon Storage Gateway Update Bandwidth Rate Limit Schedule Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-input-structure
- name: Amazon Storage Gateway Update Bandwidth Rate Limit Schedule Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-bandwidth-rate-limit-schedule-output-structure
- name: Amazon Storage Gateway Update Chap Credentials Input Structure
  property_count: 4
  slug: amazon-storage-gateway-update-chap-credentials-input-structure
- name: Amazon Storage Gateway Update Chap Credentials Output Structure
  property_count: 2
  slug: amazon-storage-gateway-update-chap-credentials-output-structure
- name: Amazon Storage Gateway Update File System Association Input Structure
  property_count: 5
  slug: amazon-storage-gateway-update-file-system-association-input-structure
- name: Amazon Storage Gateway Update File System Association Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-file-system-association-output-structure
- name: Amazon Storage Gateway Update Gateway Information Input Structure
  property_count: 5
  slug: amazon-storage-gateway-update-gateway-information-input-structure
- name: Amazon Storage Gateway Update Gateway Information Output Structure
  property_count: 2
  slug: amazon-storage-gateway-update-gateway-information-output-structure
- name: Amazon Storage Gateway Update Gateway Software Now Input Structure
  property_count: 1
  slug: amazon-storage-gateway-update-gateway-software-now-input-structure
- name: Amazon Storage Gateway Update Gateway Software Now Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-gateway-software-now-output-structure
- name: Amazon Storage Gateway Update Maintenance Start Time Input Structure
  property_count: 5
  slug: amazon-storage-gateway-update-maintenance-start-time-input-structure
- name: Amazon Storage Gateway Update Maintenance Start Time Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-maintenance-start-time-output-structure
- name: Amazon Storage Gateway Update Nfs File Share Input Structure
  property_count: 15
  slug: amazon-storage-gateway-update-nfs-file-share-input-structure
- name: Amazon Storage Gateway Update Nfs File Share Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-nfs-file-share-output-structure
- name: Amazon Storage Gateway Update Smb File Share Input Structure
  property_count: 19
  slug: amazon-storage-gateway-update-smb-file-share-input-structure
- name: Amazon Storage Gateway Update Smb File Share Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-smb-file-share-output-structure
- name: Amazon Storage Gateway Update Smb File Share Visibility Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-smb-file-share-visibility-input-structure
- name: Amazon Storage Gateway Update Smb File Share Visibility Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-smb-file-share-visibility-output-structure
- name: Amazon Storage Gateway Update Smb Local Groups Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-smb-local-groups-input-structure
- name: Amazon Storage Gateway Update Smb Local Groups Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-smb-local-groups-output-structure
- name: Amazon Storage Gateway Update Smb Security Strategy Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-smb-security-strategy-input-structure
- name: Amazon Storage Gateway Update Smb Security Strategy Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-smb-security-strategy-output-structure
- name: Amazon Storage Gateway Update Snapshot Schedule Input Structure
  property_count: 5
  slug: amazon-storage-gateway-update-snapshot-schedule-input-structure
- name: Amazon Storage Gateway Update Snapshot Schedule Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-snapshot-schedule-output-structure
- name: Amazon Storage Gateway Update Vtl Device Type Input Structure
  property_count: 2
  slug: amazon-storage-gateway-update-vtl-device-type-input-structure
- name: Amazon Storage Gateway Update Vtl Device Type Output Structure
  property_count: 1
  slug: amazon-storage-gateway-update-vtl-device-type-output-structure
- name: Amazon Storage Gateway Volume Info Structure
  property_count: 7
  slug: amazon-storage-gateway-volume-info-structure
- name: Amazon Storage Gateway Volume Recovery Point Info Structure
  property_count: 4
  slug: amazon-storage-gateway-volume-recovery-point-info-structure
- name: Amazon Storage Gateway Volumei Scsi Attributes Structure
  property_count: 5
  slug: amazon-storage-gateway-volumei-scsi-attributes-structure
- name: Amazon Storage Gateway Vtl Device Structure
  property_count: 5
  slug: amazon-storage-gateway-vtl-device-structure
jsonld:
- class_count: 205
  name: Amazon Storage Gateway Context
  property_count: 220
  slug: amazon-storage-gateway-context
layout: provider
modified: '2026-09-16'
name: Amazon Storage Gateway
nav: Providers
network: true
overview: 'Amazon Storage Gateway is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Amazon Storage Gateway REST API, AWS Storage Gateway API, Storage Gateway Cache Report API, and 1 more. Tagged areas include Amazon Web Services, Backup, File Storage, Gateways, and Hybrid Cloud.


  The Amazon Storage Gateway catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Storage Gateway''s developer surface includes CLI, getting-started guide, pricing, authentication, developer portal, documentation, support, and 49 more developer resources.'
plans:
- name: Amazon Storage Gateway Plans Pricing
  plan_count: 2
  slug: amazon-storage-gateway-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Amazon Storage Gateway Rate Limits
  slug: amazon-storage-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Storage Gateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-storage-gateway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Storage Gateway API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-storage-gateway-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Storage Gateway API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: amazon-storage-gateway-spectral-rules
score:
  band: exemplar
  composite: 73.3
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
    base: 70.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.34
  coverage:
    artifact_dirs: 46
    catalog_earned: 83.0
    catalog_earned_first_party: 8.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 82.8
    developer_ergonomics: 73.3
    discoverability: 91.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/amazon-storage-gateway/amazon-storage-gateway-2026-06-20T171833.png
security:
- kind: authentication
  name: Amazon Storage Gateway Authentication
  slug: amazon-storage-gateway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Storage Gateway Domain Security
  slug: amazon-storage-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Storage Gateway Vulnerability Disclosure
  slug: amazon-storage-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Storage Gateway Trust Center
  slug: amazon-storage-gateway-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-storage-gateway
tags:
- Amazon Web Services
- Backup
- File Storage
- Gateways
- Hybrid Cloud
- Storage
use_cases:
- description: Back up on-premises data to AWS using existing backup workflows.
  name: Cloud Backup
- description: Store data in AWS for disaster recovery with low RTO.
  name: Disaster Recovery
- description: Archive cold data to Amazon Glacier through virtual tape library.
  name: Data Archiving
- description: Share files between on-premises and cloud with NFS/SMB access.
  name: Hybrid File Storage
website: https://aws.amazon.com/storagegateway/
---
