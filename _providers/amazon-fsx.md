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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Amazon FSx Agentic Access
  operation_count: 48
  slug: amazon-fsx-agentic-access
  summary_line: 48 operations · 47 acting
api_count: 10
apis:
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing file systems
  name: Amazon FSx Filesystems API
  phrasing_intents:
  - id: CreateFileSystem
    intent: Create an empty FSx file system
    question: How do I create a brand-new empty FSx file system?
  - id: CreateFileSystemFromBackup
    intent: Create a file system from a backup
    question: How do I recreate an existing file system from a backup?
  - id: DeleteFileSystem
    intent: Delete an FSx file system
    question: How do I delete an FSx file system and its data?
  - id: DescribeFileSystems
    intent: Describe FSx file systems
    question: What is the configuration of my FSx file systems?
  - id: UpdateFileSystem
    intent: Update an FSx file system
    question: How do I increase the storage capacity of an existing file system?
  phrasing_ops: 5
  slug: amazon-fsx-filesystems-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Backup API from Amazon FSx — 3 operation(s) for fsx backup.
  name: Amazon FSx Fsx Backup API
  phrasing_intents:
  - id: CreateBackup
    intent: Create a backup of a file system or volume
    question: How do I back up my FSx for Windows or Lustre file system?
  - id: DeleteBackup
    intent: Delete a backup
    question: How do I delete a backup I no longer need?
  - id: DescribeBackups
    intent: Describe file system and volume backups
    question: What backups do I have of my file systems?
  phrasing_ops: 3
  slug: amazon-fsx-backup-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Data Repository Association API from Amazon FSx — 4 operation(s) for fsx data repository association.
  name: Amazon FSx Fsx Data Repository Association API
  phrasing_intents:
  - id: CreateDataRepositoryAssociation
    intent: Link a file system directory to an S3 bucket
    question: How do I import data from an S3 bucket into my FSx for Lustre file system?
  - id: DeleteDataRepositoryAssociation
    intent: Unlink a data repository association
    question: How do I unlink an S3 bucket from my file system?
  - id: DescribeDataRepositoryAssociations
    intent: Describe data repository associations
    question: Which data repository associations exist on my file system?
  - id: UpdateDataRepositoryAssociation
    intent: Update a data repository association
    question: How do I change the chunk size for files imported from a data repository?
  phrasing_ops: 4
  slug: amazon-fsx-data-repository-association-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Data Repository Task API from Amazon FSx — 3 operation(s) for fsx data repository task.
  name: Amazon FSx Fsx Data Repository Task API
  phrasing_intents:
  - id: CancelDataRepositoryTask
    intent: Cancel a data repository task
    question: How do I stop an export or import task that's still running?
  - id: CreateDataRepositoryTask
    intent: Create a data repository task
    question: How do I export my FSx for Lustre file system to a linked data repository?
  - id: DescribeDataRepositoryTasks
    intent: Describe data repository tasks
    question: What is the status of my data repository tasks?
  phrasing_ops: 3
  slug: amazon-fsx-data-repository-task-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx File Cache API from Amazon FSx — 4 operation(s) for fsx file cache.
  name: Amazon FSx Fsx File Cache API
  phrasing_intents:
  - id: CreateFileCache
    intent: Create an Amazon File Cache
    question: How do I create a Lustre file cache for my data repositories?
  - id: DeleteFileCache
    intent: Delete a file cache
    question: Can I permanently delete a file cache and all its data?
  - id: DescribeFileCaches
    intent: Describe file caches
    question: How do I see the details of one or more file caches?
  - id: UpdateFileCache
    intent: Update an Amazon File Cache
    question: How do I change the Lustre configuration of an existing cache?
  phrasing_ops: 4
  slug: amazon-fsx-file-cache-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx File System Aliase API from Amazon FSx — 3 operation(s) for fsx file system aliase.
  name: Amazon FSx Fsx File System Aliase API
  phrasing_intents:
  - id: AssociateFileSystemAliases
    intent: Associate DNS aliases with a Windows File Server file system
    question: How do I give my FSx for Windows File Server a DNS alias so users can reach it by name?
  - id: DescribeFileSystemAliases
    intent: List DNS aliases of a Windows File Server file system
    question: Which DNS aliases are currently attached to my Windows File Server file system?
  - id: DisassociateFileSystemAliases
    intent: Remove DNS aliases from a Windows File Server file system
    question: How do I stop a DNS alias from pointing at my Windows File Server file system?
  phrasing_ops: 3
  slug: amazon-fsx-file-system-aliase-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Operations API from Amazon FSx — 12 operation(s) for fsx operations.
  name: Amazon FSx Fsx Operations API
  phrasing_intents:
  - id: CopyBackup
    intent: Copy a backup to another region
    question: How do I copy an FSx backup from one AWS Region to another?
  - id: CopySnapshotAndUpdateVolume
    intent: Update a volume from a snapshot
    question: How do I update an existing volume by copying a snapshot from another OpenZFS file system?
  - id: CreateAndAttachS3AccessPoint
    intent: Create and attach an S3 access point
    question: How do I create an S3 access point and attach it to an OpenZFS volume?
  - id: DetachAndDeleteS3AccessPoint
    intent: Detach and delete an S3 access point
    question: How do I detach an S3 access point from a volume and delete it?
  - id: ReleaseFileSystemNfsV3Locks
    intent: Release an OpenZFS NFSv3 lock
    question: How do I release the file system lock on an OpenZFS file system?
  - id: DescribeS3AccessPointAttachments
    intent: Describe S3 access point attachments
    question: Which S3 access points are attached to my FSx volumes?
  - id: DescribeSharedVpcConfiguration
    intent: Check shared VPC settings for ONTAP
    question: Are participant accounts in my organization currently allowed to create ONTAP Multi-AZ file systems in shared VPC subnets?
  - id: UpdateSharedVpcConfiguration
    intent: Update shared VPC settings for ONTAP
    question: How do I allow participant accounts to create ONTAP Multi-AZ file systems in shared subnets?
  phrasing_ops: 12
  slug: amazon-fsx-operations-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Snapshot API from Amazon FSx — 4 operation(s) for fsx snapshot.
  name: Amazon FSx Fsx Snapshot API
  phrasing_intents:
  - id: CreateSnapshot
    intent: Take a snapshot of an OpenZFS volume
    question: How do I back up an OpenZFS volume by taking a snapshot?
  - id: DeleteSnapshot
    intent: Delete an OpenZFS snapshot
    question: How do I delete an OpenZFS snapshot?
  - id: DescribeSnapshots
    intent: List or describe OpenZFS snapshots
    question: Which snapshots exist for my OpenZFS volume?
  - id: UpdateSnapshot
    intent: Rename an OpenZFS snapshot
    question: How do I rename an existing OpenZFS snapshot?
  phrasing_ops: 4
  slug: amazon-fsx-snapshot-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Storage Virtual Machine API from Amazon FSx — 4 operation(s) for fsx storage virtual machine.
  name: Amazon FSx Fsx Storage Virtual Machine API
  phrasing_intents:
  - id: CreateStorageVirtualMachine
    intent: Create an ONTAP storage virtual machine
    question: How do I create a storage virtual machine on an FSx for ONTAP file system?
  - id: DeleteStorageVirtualMachine
    intent: Delete an ONTAP storage virtual machine
    question: How do I delete a storage virtual machine in FSx for ONTAP?
  - id: DescribeStorageVirtualMachines
    intent: Describe ONTAP storage virtual machines
    question: Which storage virtual machines exist on my ONTAP file system?
  - id: UpdateStorageVirtualMachine
    intent: Update an ONTAP storage virtual machine
    question: How do I change the admin password of an existing SVM?
  phrasing_ops: 4
  slug: amazon-fsx-storage-virtual-machine-api
- baseURL: https://fsx.amazonaws.com
  baseurl_source: declared
  description: The Fsx Volume API from Amazon FSx — 6 operation(s) for fsx volume.
  name: Amazon FSx Fsx Volume API
  phrasing_intents:
  - id: CreateVolume
    intent: Create an ONTAP or OpenZFS volume
    question: How do I create a new ONTAP volume in FSx?
  - id: CreateVolumeFromBackup
    intent: Create a volume from an ONTAP backup
    question: How do I restore a volume from an existing ONTAP backup?
  - id: DeleteVolume
    intent: Delete an ONTAP or OpenZFS volume
    question: How do I delete an ONTAP volume?
  - id: DescribeVolumes
    intent: Describe ONTAP or OpenZFS volumes
    question: What are the details of my ONTAP volumes?
  - id: RestoreVolumeFromSnapshot
    intent: Restore an OpenZFS volume from a snapshot
    question: How do I roll back an OpenZFS volume to a snapshot?
  - id: UpdateVolume
    intent: Update an ONTAP or OpenZFS volume
    question: How do I rename an existing ONTAP volume?
  phrasing_ops: 6
  slug: amazon-fsx-volume-api
artifact_total: 116
collections:
- collection_type: postman
  name: Amazon FSx File Systems API
  slug: postman-amazon-fsx-file-systems-api
- collection_type: open
  name: Amazon FSx File Systems API
  slug: open-amazon-fsx-file-systems-api
- collection_type: open
  name: Amazon FSx API
  slug: open-amazon-fsx
common:
- group: design
  href: https://artifacts.apis.io/amazon-fsx/rules/amazon-fsx-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fsx-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/rules/amazon-fsx-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fsx-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/rules/amazon-fsx-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fsx-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/vocabulary/amazon-fsx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fsx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/data-model/amazon-fsx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-fsx-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-fsx/cli/amazon-fsx-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-fsx-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/conventions/amazon-fsx-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-fsx-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/conventions/amazon-fsx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-fsx-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-fsx/lifecycle/amazon-fsx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-fsx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/errors/amazon-fsx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-fsx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/conformance/amazon-fsx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-fsx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fsx/llms/amazon-fsx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-fsx-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-fsx/well-known/amazon-fsx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-fsx-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-fsx/well-known/amazon-fsx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-fsx-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-fsx/hosts/amazon-fsx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-fsx-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-fsx/vendors/amazon-fsx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-fsx-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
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
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: auth
  href: https://artifacts.apis.io/amazon-fsx/authentication/amazon-fsx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-fsx-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-fsx/plans/amazon-fsx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-fsx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-fsx/rate-limits/amazon-fsx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-fsx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-fsx/finops/amazon-fsx-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-fsx-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-fsx/capabilities/amazon-fsx-capability-edges.yml
  title: Amazon FSx Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-fsx-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-fsx/overview
- group: agent
  href: https://artifacts.apis.io/amazon-fsx/agentic-access/amazon-fsx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-fsx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fsx/security/amazon-fsx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-fsx-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fsx/security/amazon-fsx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-fsx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fsx/security/amazon-fsx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-fsx-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/fsx/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/fsx/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/fsx/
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
  url: https://aws.amazon.com/blogs/storage/category/storage/amazon-fsx/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/fsx/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-fsx
- group: design
  href: https://artifacts.apis.io/amazon-fsx/rules/amazon-fsx-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-fsx-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/vocabulary/amazon-fsx-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fsx-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-fsx/json-ld/amazon-fsx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-fsx-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-fsx/terms/amazon-fsx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-fsx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-fsx/compliance/amazon-fsx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-fsx-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-fsx/eligibility/amazon-fsx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-fsx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-fsx/ai-preferences/amazon-fsx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-fsx-ai-preferences.yml
created: '2024-01-15'
description: Amazon FSx provides fully managed file systems with the native compatibility and feature sets for workloads that require shared file storage. FSx supports four widely-used file systems including NetApp ONTAP, OpenZFS, Windows File Server, and Lustre, delivering high performance and low latency access to data.
examples:
- key_count: 7
  name: Amazon FSx Backup Example
  slug: amazon-fsx-backup-example
- key_count: 12
  name: Amazon FSx File System Example
  slug: amazon-fsx-file-system-example
- key_count: 7
  name: Amazon FSx Snapshot Example
  slug: amazon-fsx-snapshot-example
- key_count: 9
  name: Amazon FSx Storage Virtual Machine Example
  slug: amazon-fsx-storage-virtual-machine-example
- key_count: 2
  name: Amazon FSx Tag Example
  slug: amazon-fsx-tag-example
features:
- description: Choose from Lustre, Windows File Server, NetApp ONTAP, and OpenZFS based on workload requirements.
  name: Multiple File System Types
- description: FSx for Lustre delivers hundreds of GB/s throughput and millions of IOPS for HPC and ML workloads.
  name: High Performance
- description: Fully compatible with each file system protocol — SMB for Windows, NFS for Linux, POSIX for Lustre.
  name: Native Compatibility
- description: Daily automatic backups stored in Amazon S3 with user-initiated backup support for disaster recovery.
  name: Automatic Backups
- description: FSx for Windows File Server and ONTAP support Multi-AZ configurations for high availability.
  name: Multi-AZ Deployment
- description: FSx for Lustre integrates natively with Amazon S3 for transparent data import, export, and auto-release.
  name: Data Repository Integration
- description: All file systems are encrypted at rest using AWS KMS with customer-managed key support.
  name: Encryption at Rest
finops:
- has_sources: true
  method: derived
  name: Amazon FSx Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-fsx-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: FSx for Lustre integrates with S3 as a data repository for transparent file import and export.
  name: Amazon S3
- description: Use FSx for Lustre as shared scratch storage for parallel AWS Batch compute jobs.
  name: AWS Batch
- description: Mount FSx for Lustre directly to SageMaker training instances for fast ML dataset access.
  name: Amazon SageMaker
- description: Mount FSx volumes as persistent volumes in containerized workloads.
  name: Amazon ECS and EKS
- description: Integrate FSx for Windows File Server and ONTAP with Active Directory for user authentication.
  name: AWS Directory Service
- description: Centrally manage FSx backup policies across file systems using AWS Backup.
  name: AWS Backup
- description: Encrypt all FSx file systems with customer-managed keys stored in AWS KMS.
  name: AWS KMS
- description: Monitor FSx throughput, IOPS, and latency metrics with CloudWatch dashboards and alarms.
  name: Amazon CloudWatch
json_schemas:
- name: AssociateFileSystemAliasesRequest
  property_count: 3
  slug: amazon-fsx-associate-file-system-aliases-request
- name: AssociateFileSystemAliasesResponse
  property_count: 1
  slug: amazon-fsx-associate-file-system-aliases-response
- name: Backup
  property_count: 10
  slug: amazon-fsx-backup
- name: CancelDataRepositoryTaskRequest
  property_count: 1
  slug: amazon-fsx-cancel-data-repository-task-request
- name: CancelDataRepositoryTaskResponse
  property_count: 2
  slug: amazon-fsx-cancel-data-repository-task-response
- name: CopyBackupRequest
  property_count: 6
  slug: amazon-fsx-copy-backup-request
- name: CopySnapshotAndUpdateVolumeRequest
  property_count: 5
  slug: amazon-fsx-copy-snapshot-and-update-volume-request
- name: CopySnapshotAndUpdateVolumeResponse
  property_count: 3
  slug: amazon-fsx-copy-snapshot-and-update-volume-response
- name: CreateAndAttachS3AccessPointRequest
  property_count: 6
  slug: amazon-fsx-create-and-attach-s3-access-point-request
- name: CreateBackupRequest
  property_count: 4
  slug: amazon-fsx-create-backup-request
- name: CreateBackupResponse
  property_count: 1
  slug: amazon-fsx-create-backup-response
- name: CreateDataRepositoryAssociationRequest
  property_count: 8
  slug: amazon-fsx-create-data-repository-association-request
- name: CreateDataRepositoryTaskRequest
  property_count: 8
  slug: amazon-fsx-create-data-repository-task-request
- name: CreateDataRepositoryTaskResponse
  property_count: 1
  slug: amazon-fsx-create-data-repository-task-response
- name: CreateFileCacheRequest
  property_count: 11
  slug: amazon-fsx-create-file-cache-request
- name: CreateSnapshotRequest
  property_count: 4
  slug: amazon-fsx-create-snapshot-request
- name: CreateStorageVirtualMachineRequest
  property_count: 7
  slug: amazon-fsx-create-storage-virtual-machine-request
- name: CreateVolumeRequest
  property_count: 6
  slug: amazon-fsx-create-volume-request
- name: DeleteBackupRequest
  property_count: 2
  slug: amazon-fsx-delete-backup-request
- name: DeleteBackupResponse
  property_count: 2
  slug: amazon-fsx-delete-backup-response
- name: DeleteDataRepositoryAssociationRequest
  property_count: 3
  slug: amazon-fsx-delete-data-repository-association-request
- name: DeleteDataRepositoryAssociationResponse
  property_count: 3
  slug: amazon-fsx-delete-data-repository-association-response
- name: DeleteFileCacheRequest
  property_count: 2
  slug: amazon-fsx-delete-file-cache-request
- name: DeleteFileCacheResponse
  property_count: 2
  slug: amazon-fsx-delete-file-cache-response
- name: DeleteSnapshotRequest
  property_count: 2
  slug: amazon-fsx-delete-snapshot-request
- name: DeleteSnapshotResponse
  property_count: 2
  slug: amazon-fsx-delete-snapshot-response
- name: DeleteStorageVirtualMachineRequest
  property_count: 2
  slug: amazon-fsx-delete-storage-virtual-machine-request
- name: DeleteStorageVirtualMachineResponse
  property_count: 2
  slug: amazon-fsx-delete-storage-virtual-machine-response
- name: DeleteVolumeResponse
  property_count: 3
  slug: amazon-fsx-delete-volume-response
- name: DescribeBackupsRequest
  property_count: 4
  slug: amazon-fsx-describe-backups-request
- name: DescribeBackupsResponse
  property_count: 2
  slug: amazon-fsx-describe-backups-response
- name: DescribeDataRepositoryAssociationsRequest
  property_count: 4
  slug: amazon-fsx-describe-data-repository-associations-request
- name: DescribeDataRepositoryAssociationsResponse
  property_count: 2
  slug: amazon-fsx-describe-data-repository-associations-response
- name: DescribeDataRepositoryTasksRequest
  property_count: 4
  slug: amazon-fsx-describe-data-repository-tasks-request
- name: DescribeDataRepositoryTasksResponse
  property_count: 2
  slug: amazon-fsx-describe-data-repository-tasks-response
- name: DescribeFileCachesRequest
  property_count: 3
  slug: amazon-fsx-describe-file-caches-request
- name: DescribeFileCachesResponse
  property_count: 2
  slug: amazon-fsx-describe-file-caches-response
- name: DescribeFileSystemAliasesRequest
  property_count: 4
  slug: amazon-fsx-describe-file-system-aliases-request
- name: DescribeFileSystemAliasesResponse
  property_count: 2
  slug: amazon-fsx-describe-file-system-aliases-response
- name: DescribeS3AccessPointAttachmentsRequest
  property_count: 4
  slug: amazon-fsx-describe-s3-access-point-attachments-request
- name: DescribeSnapshotsRequest
  property_count: 5
  slug: amazon-fsx-describe-snapshots-request
- name: DescribeSnapshotsResponse
  property_count: 2
  slug: amazon-fsx-describe-snapshots-response
- name: DescribeStorageVirtualMachinesRequest
  property_count: 4
  slug: amazon-fsx-describe-storage-virtual-machines-request
- name: DescribeStorageVirtualMachinesResponse
  property_count: 2
  slug: amazon-fsx-describe-storage-virtual-machines-response
- name: DescribeVolumesRequest
  property_count: 4
  slug: amazon-fsx-describe-volumes-request
- name: DisassociateFileSystemAliasesRequest
  property_count: 3
  slug: amazon-fsx-disassociate-file-system-aliases-request
- name: DisassociateFileSystemAliasesResponse
  property_count: 1
  slug: amazon-fsx-disassociate-file-system-aliases-response
- name: FileSystem
  property_count: 13
  slug: amazon-fsx-file-system
- name: ListTagsForResourceRequest
  property_count: 3
  slug: amazon-fsx-list-tags-for-resource-request
- name: RestoreVolumeFromSnapshotRequest
  property_count: 4
  slug: amazon-fsx-restore-volume-from-snapshot-request
- name: RestoreVolumeFromSnapshotResponse
  property_count: 3
  slug: amazon-fsx-restore-volume-from-snapshot-response
- name: Amazon FSx File System
  property_count: 11
  slug: amazon-fsx
- name: Snapshot
  property_count: 8
  slug: amazon-fsx-snapshot
- name: StorageVirtualMachine
  property_count: 11
  slug: amazon-fsx-storage-virtual-machine
- name: Tag
  property_count: 2
  slug: amazon-fsx-tag
- name: UpdateDataRepositoryAssociationRequest
  property_count: 4
  slug: amazon-fsx-update-data-repository-association-request
- name: UpdateFileCacheRequest
  property_count: 3
  slug: amazon-fsx-update-file-cache-request
- name: UpdateSnapshotRequest
  property_count: 3
  slug: amazon-fsx-update-snapshot-request
- name: UpdateStorageVirtualMachineRequest
  property_count: 4
  slug: amazon-fsx-update-storage-virtual-machine-request
- name: UpdateVolumeRequest
  property_count: 5
  slug: amazon-fsx-update-volume-request
json_structures:
- name: Amazon FSx Backup Structure
  property_count: 0
  slug: amazon-fsx-backup-structure
- name: Amazon FSx File System Structure
  property_count: 0
  slug: amazon-fsx-file-system-structure
- name: Amazon FSx Snapshot Structure
  property_count: 0
  slug: amazon-fsx-snapshot-structure
- name: Amazon FSx Storage Virtual Machine Structure
  property_count: 0
  slug: amazon-fsx-storage-virtual-machine-structure
- name: Amazon FSx Tag Structure
  property_count: 0
  slug: amazon-fsx-tag-structure
jsonld:
- class_count: 0
  name: Amazon Fsx Context
  property_count: 2
  slug: amazon-fsx-context
layout: provider
modified: '2026-05-19'
name: Amazon FSx
nav: Providers
network: true
overview: 'Amazon FSx is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Filesystems API, Fsx Backup API, Fsx Data Repository Association API, and 7 more. Tagged areas include Amazon Web Services, Filesystem, Lustre, NetApp, and OpenZFS.


  The Amazon FSx catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon FSx''s developer surface includes CLI, signup flow, getting-started guide, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon FSx Plans Pricing
  plan_count: 0
  slug: amazon-fsx-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Amazon FSx Rate Limits
  slug: amazon-fsx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon FSx — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-fsx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon FSx API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-fsx-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Amazon FSx API Rules
  rule_count: 28
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 18
  slug: amazon-fsx-spectral-rules
score:
  band: exemplar
  composite: 67.3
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
    base: 64.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.28
  coverage:
    artifact_dirs: 45
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 80.7
    developer_ergonomics: 73.3
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 67.3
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
screenshot: https://apis.io/screenshots/amazon-fsx/amazon-fsx-2026-06-20T171653.png
security:
- kind: authentication
  name: Amazon FSx Authentication
  slug: amazon-fsx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon FSx Domain Security
  slug: amazon-fsx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon FSx Vulnerability Disclosure
  slug: amazon-fsx-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon FSx Trust Center
  slug: amazon-fsx-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-fsx
tags:
- Amazon Web Services
- Filesystem
- Lustre
- NetApp
- OpenZFS
- Storage
- Windows
use_cases:
- description: Use FSx for Lustre for fast scratch storage in high-performance computing and distributed ML training jobs.
  name: HPC and ML Training
- description: Migrate on-premises Windows file shares to FSx for Windows File Server with Active Directory integration.
  name: Windows Workloads
- description: Use FSx for NetApp ONTAP for enterprise NAS with SnapMirror replication, FlexClone, and multi-protocol access.
  name: Enterprise NAS
- description: Use FSx for OpenZFS for fast NFS shared storage in development, testing, and containerized workflows.
  name: DevOps and CI/CD
- description: Process high-resolution video and media assets using FSx for Lustre with S3 data repository tiering.
  name: Media Processing
- description: Use FSx for Windows File Server or ONTAP as high-performance backup targets for Oracle, SQL Server, and SAP.
  name: Database Backup Storage
website: https://aws.amazon.com/fsx/
---
