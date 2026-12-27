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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 3
  name: Amazon S3 Agentic Access
  operation_count: 185
  slug: amazon-s3-agentic-access
  summary_line: 185 operations · 103 acting · 3 human-in-the-loop
api_count: 43
apis:
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The abac API from Amazon S3 — 1 operation(s) for abac.
  name: Amazon S3 Abac API
  slug: amazon-s3-abac-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for managing bucket and object access control lists (ACLs)
  name: Amazon S3 Access Control API
  phrasing_intents:
  - id: GetBucketAcl
    intent: View a bucket's access control list
    question: Who has been granted access to my bucket through its ACL?
  - id: PutBucketAcl
    intent: Set a bucket's access control list
    question: How do I grant another account read access to a bucket with an ACL?
  phrasing_ops: 2
  slug: amazon-s3-access-control-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for S3 Access Grants management
  name: Amazon S3 Access Grants API
  phrasing_intents:
  - id: CreateAccessGrantsInstance
    intent: Create an Access Grants instance
    question: How do I start using S3 Access Grants in a region?
  - id: DeleteAccessGrantsInstance
    intent: Delete the Access Grants instance
    question: How do I tear down S3 Access Grants in a region?
  - id: GetAccessGrantsInstance
    intent: Get the Access Grants instance
    question: Does my account already have an S3 Access Grants instance in this region?
  phrasing_ops: 3
  slug: amazon-s3-access-grants-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing S3 access points
  name: Amazon S3 Access Points API
  phrasing_intents:
  - id: ListAccessPoints
    intent: List access points
    question: Which access points exist for a given bucket?
  phrasing_ops: 1
  slug: amazon-s3-access-points-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The acl API from Amazon S3 — 1 operation(s) for acl.
  name: Amazon S3 Acl API
  slug: amazon-s3-acl-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The annotation API from Amazon S3 — 1 operation(s) for annotation.
  name: Amazon S3 Annotation API
  slug: amazon-s3-annotation-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing S3 Batch Operations jobs
  name: Amazon S3 Batch Operations API
  phrasing_intents:
  - id: CreateJob
    intent: Create a Batch Operations job
    question: How do I run one action against millions of objects listed in a manifest?
  - id: ListJobs
    intent: List Batch Operations jobs
    question: Which S3 Batch Operations jobs are running in my account?
  phrasing_ops: 2
  slug: amazon-s3-batch-operations-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The bucket API from Amazon S3 — 1 operation(s) for bucket.
  name: Amazon S3 Bucket API
  phrasing_intents:
  - id: WriteGetObjectResponse
    intent: Return a transformed object from Object Lambda
    question: How does my Object Lambda function send the transformed object back to the caller?
  phrasing_ops: 1
  slug: amazon-s3-bucket-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for managing bucket-level configuration such as versioning, lifecycle, CORS, and encryption
  name: Amazon S3 Bucket Configuration API
  phrasing_intents:
  - id: DeleteBucketCors
    intent: Remove a bucket's CORS rules
    question: How do I remove all cross-origin access rules from a bucket?
  - id: GetBucketCors
    intent: View a bucket's CORS rules
    question: Which origins are allowed to make cross-origin requests to my bucket?
  - id: PutBucketCors
    intent: Set a bucket's CORS rules
    question: How do I let my web app's domain fetch files from a bucket in the browser?
  - id: DeleteBucketEncryption
    intent: Reset a bucket's default encryption to SSE-S3
    question: How do I remove a custom default encryption setting and go back to S3-managed keys?
  - id: GetBucketEncryption
    intent: View a bucket's default encryption
    question: What default encryption is applied to new objects in my bucket?
  - id: PutBucketEncryption
    intent: Set a bucket's default encryption
    question: How do I make every new object in a bucket encrypted with my KMS key by default?
  - id: DeleteBucketLifecycle
    intent: Remove all lifecycle rules from a bucket
    question: How do I stop all automatic expirations and transitions on a bucket?
  - id: GetBucketLifecycleConfiguration
    intent: View a bucket's lifecycle rules
    question: Which lifecycle rules are set up to transition or expire objects in my bucket?
  phrasing_ops: 11
  slug: amazon-s3-bucket-configuration-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, listing, and managing S3 buckets
  name: Amazon S3 Buckets API
  phrasing_intents:
  - id: CreateBucket
    intent: Create a bucket
    question: How do I create a new S3 bucket?
  - id: DeleteBucket
    intent: Delete a bucket
    question: How do I delete an S3 bucket?
  - id: HeadBucket
    intent: Check a bucket exists and is accessible
    question: How do I check whether a bucket exists and I have access to it?
  phrasing_ops: 3
  slug: amazon-s3-buckets-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for Multi-Region Access Points
  name: Amazon S3 Multi-Region Access Points API
  phrasing_intents:
  - id: CreateMultiRegionAccessPoint
    intent: Create a Multi-Region Access Point
    question: How do I put one global endpoint in front of buckets in several regions?
  - id: ListMultiRegionAccessPoints
    intent: List Multi-Region Access Points
    question: Which Multi-Region Access Points does my account have?
  phrasing_ops: 2
  slug: amazon-s3-multi-region-access-points-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for multipart upload of large objects
  name: Amazon S3 Multipart Upload API
  phrasing_intents:
  - id: CreateMultipartUpload
    intent: Start a multipart upload
    question: How do I begin uploading a very large file in parts?
  phrasing_ops: 1
  slug: amazon-s3-multipart-upload-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for uploading, downloading, copying, and deleting objects
  name: Amazon S3 Objects API
  phrasing_intents:
  - id: HeadObject
    intent: Check an object's metadata
    question: How can I check if a file exists in a bucket without downloading it?
  - id: DeleteObjects
    intent: Delete many objects in one request
    question: How do I delete a batch of files from a bucket at once?
  - id: ListObjectsV2
    intent: List objects in a bucket
    question: How do I see what files are stored in a bucket?
  phrasing_ops: 3
  slug: amazon-s3-objects-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for managing public access block settings
  name: Amazon S3 Public Access Block API
  slug: amazon-s3-public-access-block-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for S3 Storage Lens configurations
  name: Amazon S3 Storage Lens API
  phrasing_intents:
  - id: ListStorageLensConfigurations
    intent: List Storage Lens dashboards
    question: Which S3 Storage Lens configurations exist in my account?
  phrasing_ops: 1
  slug: amazon-s3-storage-lens-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: Operations for managing bucket and object tags
  name: Amazon S3 Tagging API
  phrasing_intents:
  - id: DeleteBucketTagging
    intent: Remove all tags from a bucket
    question: How do I clear every tag off a bucket?
  - id: GetBucketTagging
    intent: View a bucket's tags
    question: What tags are on my S3 bucket?
  - id: PutBucketTagging
    intent: Set a bucket's tags
    question: How do I tag a bucket so its costs show up by project on my bill?
  phrasing_ops: 3
  slug: amazon-s3-tagging-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Accessgrantsinstance API from Amazon S3 — 13 operation(s) for s3 accessgrantsinstance.
  name: Amazon S3 S3 Accessgrantsinstance API
  phrasing_intents:
  - id: AssociateAccessGrantsIdentityCenter
    intent: Associate an Identity Center with Access Grants
    question: How do I connect my S3 Access Grants instance to an IAM Identity Center?
  - id: DissociateAccessGrantsIdentityCenter
    intent: Dissociate the SSO Identity Center from S3 Access Grants
    question: How do I unlink the SSO Identity Center from my S3 Access Grants instance?
  - id: CreateAccessGrant
    intent: Grant a user or role access to S3 data
    question: How do I let an IAM user or role read or write data in a registered S3 location?
  - id: CreateAccessGrantsInstance
    intent: Create an S3 Access Grants instance
    question: How do I set up an Access Grants instance to group my access grants?
  - id: DeleteAccessGrantsInstance
    intent: Delete an S3 Access Grants instance
    question: How do I delete my S3 Access Grants instance?
  - id: GetAccessGrantsInstance
    intent: Get my S3 Access Grants instance
    question: Which S3 Access Grants instance do I have in this account?
  - id: CreateAccessGrantsLocation
    intent: Register an S3 data location with Access Grants
    question: How do I register a bucket so I can grant access to it?
  - id: DeleteAccessGrant
    intent: Delete an access grant
    question: How do I revoke a user's access to my S3 data?
  phrasing_ops: 21
  slug: amazon-s3-accessgrantsinstance-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Accesspointforobjectlambda API from Amazon S3 — 2 operation(s) for s3 accesspointforobjectlambda.
  name: Amazon S3 S3 Accesspointforobjectlambda API
  phrasing_intents:
  - id: CreateAccessPointForObjectLambda
    intent: Create an Object Lambda access point
    question: How do I create an access point that transforms objects on the fly?
  - id: DeleteAccessPointForObjectLambda
    intent: Delete an Object Lambda access point
    question: How do I remove an Object Lambda access point?
  - id: GetAccessPointForObjectLambda
    intent: Get an Object Lambda access point
    question: What configuration does an Object Lambda access point have?
  - id: ListAccessPointsForObjectLambda
    intent: List Object Lambda access points
    question: Which Object Lambda access points exist in my account?
  phrasing_ops: 4
  slug: amazon-s3-accesspointforobjectlambda-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Analytics API from Amazon S3 — 3 operation(s) for s3 analytics.
  name: Amazon S3 S3 Analytics API
  phrasing_intents:
  - id: DeleteBucketAnalyticsConfiguration
    intent: Delete an analytics configuration from a bucket
    question: How do I stop analytics on a bucket?
  - id: PutBucketAnalyticsConfiguration
    intent: Set an analytics configuration on a bucket
    question: How do I start analytics on a bucket to track storage usage?
  - id: GetBucketAnalyticsConfiguration
    intent: Get one analytics configuration
    question: What filter and storage class analysis does a specific analytics configuration use?
  - id: ListBucketAnalyticsConfigurations
    intent: List analytics configurations on a bucket
    question: Which analytics configurations are set on my bucket?
  phrasing_ops: 4
  slug: amazon-s3-analytics-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Async Requests API from Amazon S3 — 4 operation(s) for s3 async requests.
  name: Amazon S3 S3 Async Requests API
  phrasing_intents:
  - id: CreateMultiRegionAccessPoint
    intent: Create a Multi-Region Access Point
    question: How do I create a Multi-Region Access Point for my buckets?
  - id: DeleteMultiRegionAccessPoint
    intent: Delete a Multi-Region Access Point
    question: How do I remove a Multi-Region Access Point I no longer need?
  - id: DescribeMultiRegionAccessPointOperation
    intent: Check status of a Multi-Region Access Point request
    question: Has my multi-region access point change completed?
  - id: PutMultiRegionAccessPointPolicy
    intent: Set a policy on a Multi-Region Access Point
    question: How do I attach an access control policy to a Multi-Region Access Point?
  phrasing_ops: 4
  slug: amazon-s3-async-requests-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Encryption API from Amazon S3 — 2 operation(s) for s3 encryption.
  name: Amazon S3 S3 Encryption API
  phrasing_intents:
  - id: DeleteBucketEncryption
    intent: Reset a bucket's default encryption
    question: How do I remove default encryption from a bucket?
  - id: GetBucketEncryption
    intent: Get a bucket's default encryption
    question: What default encryption is set on my S3 bucket?
  - id: PutBucketEncryption
    intent: Set default encryption on a bucket
    question: How do I turn on server-side encryption for a whole bucket?
  - id: UpdateObjectEncryption
    intent: Change an object's server-side encryption
    question: Can I switch an existing object from SSE-S3 to SSE-KMS encryption?
  - id: DeleteTableBucketEncryption
    intent: Remove encryption from a table bucket
    question: How do I remove the encryption configuration from a table bucket?
  - id: GetTableBucketEncryption
    intent: Get encryption for a table bucket
    question: What encryption is configured on my S3 Tables table bucket?
  - id: PutTableBucketEncryption
    intent: Set encryption on a table bucket
    question: How do I enable SSE-KMS encryption on a table bucket?
  - id: GetTableEncryption
    intent: Get encryption for an S3 Tables table
    question: What encryption is set on a specific table in a table bucket?
  phrasing_ops: 8
  slug: amazon-s3-encryption-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Intelligent Tiering API from Amazon S3 — 3 operation(s) for s3 intelligent tiering.
  name: Amazon S3 S3 Intelligent Tiering API
  phrasing_intents:
  - id: DeleteBucketIntelligentTieringConfiguration
    intent: Delete an Intelligent-Tiering configuration
    question: How do I remove an Intelligent-Tiering configuration from a bucket?
  - id: PutBucketIntelligentTieringConfiguration
    intent: Set an Intelligent-Tiering configuration on a bucket
    question: How do I move infrequently accessed data in my bucket to cheaper storage tiers automatically?
  - id: GetBucketIntelligentTieringConfiguration
    intent: Get an Intelligent-Tiering configuration
    question: What tiering tiers are set on a specific Intelligent-Tiering configuration?
  - id: ListBucketIntelligentTieringConfigurations
    intent: List Intelligent-Tiering configurations on a bucket
    question: Which Intelligent-Tiering configurations are set on my bucket?
  phrasing_ops: 4
  slug: amazon-s3-intelligent-tiering-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Inventory API from Amazon S3 — 3 operation(s) for s3 inventory.
  name: Amazon S3 S3 Inventory API
  phrasing_intents:
  - id: DeleteBucketInventoryConfiguration
    intent: Delete an inventory configuration
    question: How do I stop inventory generation for a bucket?
  - id: PutBucketInventoryConfiguration
    intent: Add an inventory configuration to a bucket
    question: How do I generate daily or weekly inventories of my bucket's objects?
  - id: GetBucketInventoryConfiguration
    intent: Get one inventory configuration
    question: What schedule and filter does a specific inventory configuration use?
  - id: ListBucketInventoryConfigurations
    intent: List all inventory configurations
    question: Which inventory configurations exist on my bucket?
  phrasing_ops: 4
  slug: amazon-s3-inventory-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Maintenance API from Amazon S3 — 4 operation(s) for s3 maintenance.
  name: Amazon S3 S3 Maintenance API
  phrasing_intents:
  - id: GetTableBucketMaintenanceConfiguration
    intent: Get a table bucket's maintenance configuration
    question: What compaction and cleanup settings does a table bucket have?
  - id: PutTableBucketMaintenanceConfiguration
    intent: Set a table bucket's maintenance configuration
    question: How do I change the compaction and cleanup settings of a table bucket?
  - id: GetTableMaintenanceConfiguration
    intent: Get a table's maintenance configuration
    question: What maintenance settings does a specific table have?
  - id: PutTableMaintenanceConfiguration
    intent: Set a table's maintenance configuration
    question: How do I schedule compaction or repair on an S3 table?
  phrasing_ops: 4
  slug: amazon-s3-maintenance-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Metadataconfiguration API from Amazon S3 — 1 operation(s) for s3 metadataconfiguration.
  name: Amazon S3 S3 Metadataconfiguration API
  phrasing_intents:
  - id: CreateBucketMetadataConfiguration
    intent: Create a bucket's metadata configuration
    question: How do I enable metadata tables on a general purpose bucket?
  - id: DeleteBucketMetadataConfiguration
    intent: Delete a bucket's metadata configuration
    question: How do I remove metadata tables from a bucket?
  - id: GetBucketMetadataConfiguration
    intent: Get a bucket's metadata configuration
    question: How do I see the metadata configuration of a general purpose bucket?
  phrasing_ops: 3
  slug: amazon-s3-metadataconfiguration-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Metadatatable API from Amazon S3 — 1 operation(s) for s3 metadatatable.
  name: Amazon S3 S3 Metadatatable API
  phrasing_intents:
  - id: CreateBucketMetadataTableConfiguration
    intent: Create a bucket's metadata table configuration
    question: How do I set up metadata tables for a general purpose bucket?
  - id: DeleteBucketMetadataTableConfiguration
    intent: Delete a bucket's metadata table configuration
    question: How do I remove the metadata table configuration from a bucket?
  - id: GetBucketMetadataTableConfiguration
    intent: Get a bucket's metadata table configuration
    question: How do I see the metadata table configuration of a general purpose bucket?
  phrasing_ops: 3
  slug: amazon-s3-metadatatable-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Metrics API from Amazon S3 — 4 operation(s) for s3 metrics.
  name: Amazon S3 S3 Metrics API
  phrasing_intents:
  - id: DeleteBucketMetricsConfiguration
    intent: Delete a bucket's request metrics configuration
    question: How do I stop collecting request metrics for a bucket?
  - id: PutBucketMetricsConfiguration
    intent: Set a request metrics configuration on a bucket
    question: How do I turn on CloudWatch request metrics for a bucket?
  - id: GetBucketMetricsConfiguration
    intent: Get a bucket's request metrics configuration
    question: What filter does a bucket's request metrics configuration use?
  - id: ListBucketMetricsConfigurations
    intent: List a bucket's request metrics configurations
    question: Which request metrics configurations exist on my bucket?
  - id: DeleteTableBucketMetricsConfiguration
    intent: Delete a table bucket's metrics configuration
    question: How do I turn off request metrics for a table bucket?
  - id: GetTableBucketMetricsConfiguration
    intent: Get a table bucket's metrics configuration
    question: How do I read the metrics configuration of a table bucket?
  - id: PutTableBucketMetricsConfiguration
    intent: Set a table bucket's metrics configuration
    question: How do I enable request metrics on a table bucket?
  phrasing_ops: 7
  slug: amazon-s3-metrics-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Mount Targets API from Amazon S3 — 2 operation(s) for s3 mount targets.
  name: Amazon S3 S3 Mount Targets API
  phrasing_intents:
  - id: CreateMountTarget
    intent: Create a mount target for an S3 File System
    question: How do I mount an S3 File System from EC2 in a VPC?
  - id: ListMountTargets
    intent: List S3 File System mount targets
    question: Which mount targets exist for my S3 File System?
  - id: DeleteMountTarget
    intent: Delete an S3 File System mount target
    question: Can I delete a mount target I no longer use?
  - id: GetMountTarget
    intent: Get an S3 File System mount target
    question: What subnet and security groups does a mount target use?
  - id: UpdateMountTarget
    intent: Update a mount target's security groups
    question: How do I change the security groups on an existing mount target?
  phrasing_ops: 5
  slug: amazon-s3-mount-targets-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Namespaces API from Amazon S3 — 2 operation(s) for s3 namespaces.
  name: Amazon S3 S3 Namespaces API
  phrasing_intents:
  - id: CreateNamespace
    intent: Create a namespace in a table bucket
    question: How do I group my tables into a namespace?
  - id: ListNamespaces
    intent: List namespaces in a table bucket
    question: What namespaces exist in my S3 Tables table bucket?
  - id: DeleteNamespace
    intent: Delete a namespace
    question: How do I remove a namespace I no longer use?
  - id: GetNamespace
    intent: Get a namespace's details
    question: What tables are in a particular namespace?
  phrasing_ops: 4
  slug: amazon-s3-namespaces-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Operations API from Amazon S3 — 70 operation(s) for s3 operations.
  name: Amazon S3 S3 Operations API
  phrasing_intents:
  - id: AbortMultipartUpload
    intent: Abort an incomplete multipart upload
    question: How do I cancel a multipart upload that never finished?
  - id: CompleteMultipartUpload
    intent: Complete a multipart upload
    question: How do I finalize a multipart upload and make the parts a new object?
  - id: HeadObject
    intent: Get an object's metadata without downloading it
    question: How can I check an object's size and ETag without downloading it?
  - id: CopyObject
    intent: Copy an existing object to another location
    question: How do I copy an existing S3 object to a different key?
  - id: CreateBucket
    intent: Create a bucket
    question: How do I create a new S3 bucket?
  - id: DeleteBucket
    intent: Delete a bucket
    question: How do I delete a bucket that's no longer needed?
  - id: HeadBucket
    intent: Check whether a bucket exists and is accessible
    question: Does a bucket exist and can I access it?
  - id: ListObjects
    intent: List objects in a bucket
    question: Which objects are stored in my bucket?
  phrasing_ops: 86
  slug: amazon-s3-operations-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Ownershipcontrols API from Amazon S3 — 1 operation(s) for s3 ownershipcontrols.
  name: Amazon S3 S3 Ownershipcontrols API
  phrasing_intents:
  - id: DeleteBucketOwnershipControls
    intent: Remove a bucket's ownership controls
    question: How do I remove ownership controls from a bucket?
  - id: GetBucketOwnershipControls
    intent: Get a bucket's ownership controls
    question: What object ownership rules are set on my S3 bucket?
  - id: PutBucketOwnershipControls
    intent: Set a bucket's ownership controls
    question: How do I change who owns objects in my bucket?
  phrasing_ops: 3
  slug: amazon-s3-ownershipcontrols-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Policy API from Amazon S3 — 8 operation(s) for s3 policy.
  name: Amazon S3 S3 Policy API
  phrasing_intents:
  - id: DeleteBucketPolicy
    intent: Remove a bucket's public access policy
    question: How do I remove the public access policy from a bucket?
  - id: GetBucketPolicy
    intent: Get a bucket's public access policy
    question: How do I see the public access policy on a bucket?
  - id: PutBucketPolicy
    intent: Set a bucket policy
    question: How do I apply an access policy to a general purpose S3 bucket?
  - id: DeleteAccessPointPolicy
    intent: Remove an access point's policy
    question: How do I remove the policy from an access point?
  - id: GetAccessPointPolicy
    intent: Get an access point's policy
    question: How do I read the policy on an S3 access point?
  - id: PutAccessPointPolicy
    intent: Set an access point's policy
    question: How do I attach a policy to an access point?
  - id: DeleteAccessPointPolicyForObjectLambda
    intent: Remove an Object Lambda access point's policy
    question: How do I remove the policy from an Object Lambda access point?
  - id: GetAccessPointPolicyForObjectLambda
    intent: Get an Object Lambda access point's policy
    question: How do I read the policy on an Object Lambda access point?
  phrasing_ops: 22
  slug: amazon-s3-policy-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Policystatus API from Amazon S3 — 4 operation(s) for s3 policystatus.
  name: Amazon S3 S3 Policystatus API
  phrasing_intents:
  - id: GetBucketPolicyStatus
    intent: Check whether a bucket is public
    question: Is my S3 bucket public?
  - id: GetAccessPointPolicyStatus
    intent: Check whether an access point allows public access
    question: Does my S3 access point allow public access?
  - id: GetAccessPointPolicyStatusForObjectLambda
    intent: Check the policy status of an Object Lambda access point
    question: Is the resource policy on my Object Lambda access point public?
  - id: GetMultiRegionAccessPointPolicyStatus
    intent: Check if a Multi-Region Access Point is public
    question: Can I tell whether a Multi-Region Access Point allows public access?
  phrasing_ops: 4
  slug: amazon-s3-policystatus-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Replication API from Amazon S3 — 2 operation(s) for s3 replication.
  name: Amazon S3 S3 Replication API
  phrasing_intents:
  - id: DeleteBucketReplication
    intent: Delete a bucket's replication configuration
    question: How do I stop replicating a bucket's objects?
  - id: GetBucketReplication
    intent: Get a bucket's replication configuration
    question: How do I see what replication rules a bucket has?
  - id: PutBucketReplication
    intent: Set or replace a bucket's replication configuration
    question: How do I replicate objects from one bucket to another?
  - id: DeleteBucketReplication
    intent: Delete an S3 on Outposts bucket's replication config
    question: How do I turn off replication for an Outposts bucket?
  - id: GetBucketReplication
    intent: Get an S3 on Outposts bucket's replication config
    question: How do I read the replication settings of an S3 on Outposts bucket?
  - id: PutBucketReplication
    intent: Set or replace an S3 on Outposts bucket's replication config
    question: How do I replicate objects to an Outposts bucket?
  phrasing_ops: 6
  slug: amazon-s3-replication-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Scope API from Amazon S3 — 1 operation(s) for s3 scope.
  name: Amazon S3 S3 Scope API
  phrasing_intents:
  - id: DeleteAccessPointScope
    intent: Delete a directory access point's scope
    question: What happens to an access point when its scope is deleted?
  - id: GetAccessPointScope
    intent: Get a directory access point's scope
    question: What prefixes and operations does a directory access point currently restrict?
  - id: PutAccessPointScope
    intent: Set a directory access point's scope
    question: How do I restrict a directory access point to certain prefixes?
  phrasing_ops: 3
  slug: amazon-s3-scope-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Storage Class API from Amazon S3 — 2 operation(s) for s3 storage class.
  name: Amazon S3 S3 Storage Class API
  phrasing_intents:
  - id: GetTableBucketStorageClass
    intent: Get a table bucket's storage class
    question: What storage class is set on a table bucket?
  - id: PutTableBucketStorageClass
    intent: Set a table bucket's storage class
    question: How do I make new tables in a bucket use a different storage class?
  - id: GetTableStorageClass
    intent: Get a table's storage class
    question: What storage class is a specific table using?
  phrasing_ops: 3
  slug: amazon-s3-storage-class-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Storagelensgroup API from Amazon S3 — 2 operation(s) for s3 storagelensgroup.
  name: Amazon S3 S3 Storagelensgroup API
  phrasing_intents:
  - id: CreateStorageLensGroup
    intent: Create a Storage Lens group
    question: How do I group objects by prefix, suffix or age for Storage Lens?
  - id: ListStorageLensGroups
    intent: List Storage Lens groups
    question: Which Storage Lens groups are defined for my account?
  - id: DeleteStorageLensGroup
    intent: Delete a Storage Lens group
    question: How do I remove a Storage Lens group?
  - id: GetStorageLensGroup
    intent: Get a Storage Lens group
    question: What filters does a Storage Lens group use?
  - id: UpdateStorageLensGroup
    intent: Update a Storage Lens group
    question: Can I change the filters on an existing Storage Lens group?
  phrasing_ops: 5
  slug: amazon-s3-storagelensgroup-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Table Bucket Replication API from Amazon S3 — 1 operation(s) for s3 table bucket replication.
  name: Amazon S3 S3 Table Bucket Replication API
  phrasing_intents:
  - id: DeleteTableBucketReplication
    intent: Delete a table bucket's replication config
    question: How do I stop replicating a table bucket?
  - id: GetTableBucketReplication
    intent: Get a table bucket's replication config
    question: What IAM role and replication rules are set on my table bucket?
  - id: PutTableBucketReplication
    intent: Set or update table bucket replication
    question: How do I replicate my table bucket to another region?
  phrasing_ops: 3
  slug: amazon-s3-table-bucket-replication-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Table Replication API from Amazon S3 — 1 operation(s) for s3 table replication.
  name: Amazon S3 S3 Table Replication API
  phrasing_intents:
  - id: DeleteTableReplication
    intent: Stop replicating a table
    question: How do I stop replicating a table without deleting its data?
  - id: GetTableReplication
    intent: Get a table's replication configuration
    question: What replication rules are set on a DynamoDB table?
  - id: PutTableReplication
    intent: Set or update a table's replication config
    question: How do I replicate a DynamoDB table to another region?
  phrasing_ops: 3
  slug: amazon-s3-table-replication-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Tables API from Amazon S3 — 3 operation(s) for s3 tables.
  name: Amazon S3 S3 Tables API
  phrasing_intents:
  - id: CreateTable
    intent: Create an S3 Tables table
    question: How do I create a new table in an S3 Tables bucket?
  - id: DeleteTable
    intent: Delete an S3 Tables table
    question: How do I delete a table from an S3 Tables bucket?
  - id: ListTables
    intent: List tables in an S3 Tables bucket
    question: Which tables exist in my S3 Tables bucket?
  phrasing_ops: 3
  slug: amazon-s3-tables-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Tags API from Amazon S3 — 3 operation(s) for s3 tags.
  name: Amazon S3 S3 Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an S3 resource
    question: What tags are applied to a general purpose bucket or access point?
  - id: TagResource
    intent: Add tags to an S3 resource
    question: How do I tag a general purpose bucket so I can track its costs?
  - id: UntagResource
    intent: Remove tags from an S3 resource
    question: Can I remove cost-center tags from a general purpose bucket?
  - id: ListTagsForResource
    intent: List tags on an S3 Tables resource
    question: Which tags are on an S3 Tables table?
  - id: TagResource
    intent: Tag an S3 Tables resource
    question: How do I tag an S3 Tables table for cost allocation?
  - id: UntagResource
    intent: Remove tags from an S3 Tables resource
    question: How do I remove a tag key from an S3 Tables table?
  - id: ListTagsForResource
    intent: List tags on an S3 Vectors resource
    question: Which tags are on a vector index?
  - id: TagResource
    intent: Tag an S3 Vectors resource
    question: How do I tag a vector index for cost tracking?
  phrasing_ops: 9
  slug: amazon-s3-tags-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The S3 Website API from Amazon S3 — 1 operation(s) for s3 website.
  name: Amazon S3 S3 Website API
  phrasing_intents:
  - id: DeleteBucketWebsite
    intent: Remove a bucket's website configuration
    question: How do I stop hosting a website on a bucket?
  - id: GetBucketWebsite
    intent: Get a bucket's website configuration
    question: How do I see the index and error documents configured for a bucket's website?
  - id: PutBucketWebsite
    intent: Set a bucket's website configuration
    question: How do I host a static website on a bucket by setting an index document?
  phrasing_ops: 3
  slug: amazon-s3-website-api
- baseURL: https://s3.amazonaws.com
  baseurl_source: declared
  description: The Filesystems API from Amazon S3 — 2 operation(s) for filesystems.
  name: Amazon S3 Filesystems API
  phrasing_intents:
  - id: CreateFileSystem
    intent: Create an S3 File System
    question: How do I mount an S3 bucket as a file system?
  - id: ListFileSystems
    intent: List S3 File Systems
    question: Which S3 File Systems exist in my account?
  - id: DeleteFileSystem
    intent: Delete an S3 File System
    question: How do I delete a file system?
  - id: GetFileSystem
    intent: Get an S3 File System
    question: What is the status and configuration of a file system?
  phrasing_ops: 4
  slug: amazon-s3-filesystems-api
arazzos:
- description: Initiate a multipart upload then abort it to release any staged storage.
  name: Amazon S3 Start and Abort a Multipart Upload
  slug: amazon-s3-abort-multipart-upload-workflow
- description: Copy an object into an archival storage class then delete the hot original.
  name: Amazon S3 Archive an Object to a Cold Storage Class
  slug: amazon-s3-archive-object-workflow
- description: HEAD an object to read its ETag, then GET it only when it is present.
  name: Amazon S3 Conditional Download of an Object
  slug: amazon-s3-conditional-download-object-workflow
- description: Confirm a source object exists, copy it to a destination, and verify the copy.
  name: Amazon S3 Copy Object Between Keys
  slug: amazon-s3-copy-object-workflow
- description: Create a bucket, confirm it exists, upload an object, and read it back.
  name: Amazon S3 Create Bucket and Store an Object
  slug: amazon-s3-create-bucket-put-object-workflow
- description: Delete an object then HEAD it to confirm it is gone.
  name: Amazon S3 Delete Object and Confirm Removal
  slug: amazon-s3-delete-object-workflow
- description: List the bucket, batch-delete its objects, then delete the empty bucket.
  name: Amazon S3 Empty and Delete a Bucket
  slug: amazon-s3-empty-and-delete-bucket-workflow
- description: Turn on bucket versioning, confirm it, then write a versioned object.
  name: Amazon S3 Enable Versioning Then Store an Object
  slug: amazon-s3-enable-versioning-put-object-workflow
- description: Check whether an object exists with HEAD and upload it only if missing.
  name: Amazon S3 Get Object or Create It
  slug: amazon-s3-get-or-create-object-workflow
- description: List objects under a prefix then delete a batch of keys in one request.
  name: Amazon S3 List and Batch Delete Objects
  slug: amazon-s3-list-and-batch-delete-objects-workflow
- description: Copy an object to a new key, verify it, then delete the original.
  name: Amazon S3 Move an Object
  slug: amazon-s3-move-object-workflow
- description: Initiate a multipart upload, upload a part, and complete the upload.
  name: Amazon S3 Multipart Upload a Large Object
  slug: amazon-s3-multipart-upload-workflow
- description: List a first page of objects then fetch the next page by continuation token.
  name: Amazon S3 Paginate Through Bucket Objects
  slug: amazon-s3-paginate-list-objects-workflow
- description: Create a bucket, enable versioning, and apply default encryption.
  name: Amazon S3 Provision a Secure Bucket
  slug: amazon-s3-provision-secure-bucket-workflow
- description: Upload an object then list the bucket contents to confirm it appears.
  name: Amazon S3 Upload and List Objects
  slug: amazon-s3-put-object-list-objects-workflow
- description: Set a bucket access control policy then read it back to confirm.
  name: Amazon S3 Apply and Verify a Bucket ACL
  slug: amazon-s3-set-bucket-acl-workflow
- description: Put a bucket CORS configuration then read it back to confirm.
  name: Amazon S3 Configure and Verify Bucket CORS
  slug: amazon-s3-set-bucket-cors-workflow
- description: Put a bucket default-encryption configuration then read it back.
  name: Amazon S3 Configure and Verify Default Encryption
  slug: amazon-s3-set-bucket-encryption-workflow
- description: Put a bucket lifecycle configuration then read it back to confirm.
  name: Amazon S3 Apply and Verify a Lifecycle Configuration
  slug: amazon-s3-set-bucket-lifecycle-workflow
- description: Write a bucket tag set then read it back to confirm it was stored.
  name: Amazon S3 Set and Verify Bucket Tags
  slug: amazon-s3-set-bucket-tagging-workflow
artifact_total: 436
collections:
- collection_type: postman
  name: Amazon S3 Control API
  slug: postman-amazon-s3-control-api
- collection_type: postman
  name: Amazon S3 REST API
  slug: postman-amazon-s3-rest-api
- collection_type: postman
  name: Amazon S3 Tables API
  slug: postman-amazon-s3-tables-api
- collection_type: open
  name: Amazon S3 Control Access Control API
  slug: open-amazon-s3-access-control-api
- collection_type: open
  name: Amazon S3 Control Access Control Access Grants API
  slug: open-amazon-s3-access-grants-api
- collection_type: open
  name: Amazon S3 Control Access Control Access Points API
  slug: open-amazon-s3-access-points-api
- collection_type: open
  name: Amazon S3 Control Access Control Batch Operations API
  slug: open-amazon-s3-batch-operations-api
- collection_type: open
  name: Amazon S3 Control Access Control Bucket Configuration API
  slug: open-amazon-s3-bucket-configuration-api
- collection_type: open
  name: Amazon S3 Control Access Control Buckets API
  slug: open-amazon-s3-buckets-api
- collection_type: open
  name: Amazon S3 Control API
  slug: open-amazon-s3-control-api
- collection_type: open
  name: Amazon S3 Control Access Control Multi-Region Access Points API
  slug: open-amazon-s3-multi-region-access-points-api
- collection_type: open
  name: Amazon S3 Control Access Control Multipart Upload API
  slug: open-amazon-s3-multipart-upload-api
- collection_type: open
  name: Amazon S3 Control Access Control Namespaces API
  slug: open-amazon-s3-namespaces-api
- collection_type: open
  name: Amazon S3 Control Access Control Objects API
  slug: open-amazon-s3-objects-api
- collection_type: open
  name: Amazon S3 Control Access Control Public Access Block API
  slug: open-amazon-s3-public-access-block-api
- collection_type: open
  name: Amazon S3 REST API
  slug: open-amazon-s3-rest-api
- collection_type: open
  name: Amazon S3 Control Access Control Storage Lens API
  slug: open-amazon-s3-storage-lens-api
- collection_type: open
  name: Amazon S3 Control Access Control Table Buckets API
  slug: open-amazon-s3-table-buckets-api
- collection_type: open
  name: Amazon S3 Control Access Control Table Maintenance API
  slug: open-amazon-s3-table-maintenance-api
- collection_type: open
  name: Amazon S3 Control Access Control Table Policy API
  slug: open-amazon-s3-table-policy-api
- collection_type: open
  name: Amazon S3 Control Access Control Tables API
  slug: open-amazon-s3-tables-api
- collection_type: open
  name: Amazon S3 Control Access Control Tagging API
  slug: open-amazon-s3-tagging-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-s3/rules/amazon-s3-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/rules/amazon-s3-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/rules/amazon-s3-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/json-ld/amazon-s3-tables-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-tables-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3/json-ld/amazon-s3-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3/json-ld/amazon-s3-control-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-control-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3/vocabulary/amazon-s3-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-s3-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/conventions/amazon-s3-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-s3-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/AmazonS3/latest/API/WhatsNew.html
- group: agent
  href: https://artifacts.apis.io/amazon-s3/mcp/amazon-s3-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-s3-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/hosts/amazon-s3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-s3-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3/integrations/amazon-s3-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-s3-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/vendors/amazon-s3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-s3-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: operate
  href: https://artifacts.apis.io/amazon-s3/rate-limits/amazon-s3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-s3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-s3/finops/amazon-s3-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-s3-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/s3/pricing/
- group: commercial
  href: https://artifacts.apis.io/amazon-s3/plans/amazon-s3-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-s3-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/overlays/amazon-s3-tables-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-s3-tables-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-s3/capabilities/amazon-s3-capability-edges.yml
  title: Amazon S3 Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-s3-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3/agentic-access/amazon-s3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-s3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3/security/amazon-s3-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-s3-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3/security/amazon-s3-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-s3-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3/security/amazon-s3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-s3-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3/authentication/amazon-s3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-s3-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3/packages/amazon-s3-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-s3-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3/well-known/amazon-s3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-s3-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3/well-known/amazon-s3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-s3-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-s3/mcp/amazon-s3-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-s3-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3/llms/amazon-s3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-s3-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-s3/conformance/amazon-s3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-s3-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/errors/amazon-s3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-s3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/lifecycle/amazon-s3-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-s3-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/conventions/amazon-s3-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-s3-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-s3/changelog/amazon-s3-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-s3-changelog.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3/cli/amazon-s3-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-s3-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/data-model/amazon-s3-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-s3-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-s3/overview
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-abort-multipart-upload-workflow.yml
  title: Amazon S3 Start and Abort a Multipart Upload
  type: Arazzo
  url: arazzo/amazon-s3-abort-multipart-upload-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-archive-object-workflow.yml
  title: Amazon S3 Archive an Object to a Cold Storage Class
  type: Arazzo
  url: arazzo/amazon-s3-archive-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-conditional-download-object-workflow.yml
  title: Amazon S3 Conditional Download of an Object
  type: Arazzo
  url: arazzo/amazon-s3-conditional-download-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-copy-object-workflow.yml
  title: Amazon S3 Copy Object Between Keys
  type: Arazzo
  url: arazzo/amazon-s3-copy-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-create-bucket-put-object-workflow.yml
  title: Amazon S3 Create Bucket and Store an Object
  type: Arazzo
  url: arazzo/amazon-s3-create-bucket-put-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-delete-object-workflow.yml
  title: Amazon S3 Delete Object and Confirm Removal
  type: Arazzo
  url: arazzo/amazon-s3-delete-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-empty-and-delete-bucket-workflow.yml
  title: Amazon S3 Empty and Delete a Bucket
  type: Arazzo
  url: arazzo/amazon-s3-empty-and-delete-bucket-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-enable-versioning-put-object-workflow.yml
  title: Amazon S3 Enable Versioning Then Store an Object
  type: Arazzo
  url: arazzo/amazon-s3-enable-versioning-put-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-get-or-create-object-workflow.yml
  title: Amazon S3 Get Object or Create It
  type: Arazzo
  url: arazzo/amazon-s3-get-or-create-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-list-and-batch-delete-objects-workflow.yml
  title: Amazon S3 List and Batch Delete Objects
  type: Arazzo
  url: arazzo/amazon-s3-list-and-batch-delete-objects-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-move-object-workflow.yml
  title: Amazon S3 Move an Object
  type: Arazzo
  url: arazzo/amazon-s3-move-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-multipart-upload-workflow.yml
  title: Amazon S3 Multipart Upload a Large Object
  type: Arazzo
  url: arazzo/amazon-s3-multipart-upload-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-paginate-list-objects-workflow.yml
  title: Amazon S3 Paginate Through Bucket Objects
  type: Arazzo
  url: arazzo/amazon-s3-paginate-list-objects-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-provision-secure-bucket-workflow.yml
  title: Amazon S3 Provision a Secure Bucket
  type: Arazzo
  url: arazzo/amazon-s3-provision-secure-bucket-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-put-object-list-objects-workflow.yml
  title: Amazon S3 Upload and List Objects
  type: Arazzo
  url: arazzo/amazon-s3-put-object-list-objects-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-set-bucket-acl-workflow.yml
  title: Amazon S3 Apply and Verify a Bucket ACL
  type: Arazzo
  url: arazzo/amazon-s3-set-bucket-acl-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-set-bucket-cors-workflow.yml
  title: Amazon S3 Configure and Verify Bucket CORS
  type: Arazzo
  url: arazzo/amazon-s3-set-bucket-cors-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-set-bucket-encryption-workflow.yml
  title: Amazon S3 Configure and Verify Default Encryption
  type: Arazzo
  url: arazzo/amazon-s3-set-bucket-encryption-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-set-bucket-lifecycle-workflow.yml
  title: Amazon S3 Apply and Verify a Lifecycle Configuration
  type: Arazzo
  url: arazzo/amazon-s3-set-bucket-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3/arazzo/amazon-s3-set-bucket-tagging-workflow.yml
  title: Amazon S3 Set and Verify Bucket Tags
  type: Arazzo
  url: arazzo/amazon-s3-set-bucket-tagging-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/s3/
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
  url: https://console.aws.amazon.com/s3/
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
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-s3
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://docs.aws.amazon.com/AmazonS3/latest/userguide/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-compliance.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/AmazonS3/latest/API/WhatsNew.html
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/s3/
- group: commercial
  href: https://artifacts.apis.io/amazon-s3/terms/amazon-s3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-s3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/privacy/amazon-s3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-s3-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/compliance/amazon-s3-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-s3-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3/eligibility/amazon-s3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-s3-eligibility.yml
created: '2024-01-15'
description: Amazon Simple Storage Service (S3) is an object storage service offering industry-leading scalability, data availability, security, and performance.
examples:
- key_count: 4
  name: Amazon S3 Control Access Grants Instance Example
  slug: amazon-s3-control-access-grants-instance-example
- key_count: 3
  name: Amazon S3 Control Create Access Point Request Example
  slug: amazon-s3-control-create-access-point-request-example
- key_count: 8
  name: Amazon S3 Control Create Job Request Example
  slug: amazon-s3-control-create-job-request-example
- key_count: 2
  name: Amazon S3 Control Create Multi Region Access Point Request Example
  slug: amazon-s3-control-create-multi-region-access-point-request-example
- key_count: 4
  name: Amazon S3 Control Error Example
  slug: amazon-s3-control-error-example
- key_count: 9
  name: Amazon S3 Control Get Access Point Result Example
  slug: amazon-s3-control-get-access-point-result-example
- key_count: 16
  name: Amazon S3 Control Job Descriptor Example
  slug: amazon-s3-control-job-descriptor-example
- key_count: 2
  name: Amazon S3 Control List Access Points Result Example
  slug: amazon-s3-control-list-access-points-result-example
- key_count: 2
  name: Amazon S3 Control List Jobs Result Example
  slug: amazon-s3-control-list-jobs-result-example
- key_count: 2
  name: Amazon S3 Control List Multi Region Access Points Result Example
  slug: amazon-s3-control-list-multi-region-access-points-result-example
- key_count: 2
  name: Amazon S3 Control List Storage Lens Configurations Result Example
  slug: amazon-s3-control-list-storage-lens-configurations-result-example
- key_count: 5
  name: Amazon S3 Control Multi Region Access Point Report Example
  slug: amazon-s3-control-multi-region-access-point-report-example
- key_count: 4
  name: Amazon S3 Control Public Access Block Configuration Example
  slug: amazon-s3-control-public-access-block-configuration-example
- key_count: 2
  name: Amazon S3 Control S3 Tag Example
  slug: amazon-s3-control-s3-tag-example
- key_count: 8
  name: Amazon S3 Control Storage Lens Configuration Example
  slug: amazon-s3-control-storage-lens-configuration-example
- key_count: 1
  name: Amazon S3 Rest Access Control Policy Example
  slug: amazon-s3-rest-access-control-policy-example
- key_count: 2
  name: Amazon S3 Rest Bucket Example
  slug: amazon-s3-rest-bucket-example
- key_count: 1
  name: Amazon S3 Rest Bucket Lifecycle Configuration Example
  slug: amazon-s3-rest-bucket-lifecycle-configuration-example
- key_count: 1
  name: Amazon S3 Rest Common Prefix Example
  slug: amazon-s3-rest-common-prefix-example
- key_count: 1
  name: Amazon S3 Rest Complete Multipart Upload Example
  slug: amazon-s3-rest-complete-multipart-upload-example
- key_count: 8
  name: Amazon S3 Rest Complete Multipart Upload Result Example
  slug: amazon-s3-rest-complete-multipart-upload-result-example
- key_count: 6
  name: Amazon S3 Rest Copy Object Result Example
  slug: amazon-s3-rest-copy-object-result-example
- key_count: 1
  name: Amazon S3 Rest Cors Configuration Example
  slug: amazon-s3-rest-cors-configuration-example
- key_count: 3
  name: Amazon S3 Rest Create Bucket Configuration Example
  slug: amazon-s3-rest-create-bucket-configuration-example
- key_count: 2
  name: Amazon S3 Rest Delete Example
  slug: amazon-s3-rest-delete-example
- key_count: 2
  name: Amazon S3 Rest Delete Result Example
  slug: amazon-s3-rest-delete-result-example
- key_count: 5
  name: Amazon S3 Rest Error Example
  slug: amazon-s3-rest-error-example
- key_count: 2
  name: Amazon S3 Rest Grant Example
  slug: amazon-s3-rest-grant-example
- key_count: 3
  name: Amazon S3 Rest Initiate Multipart Upload Result Example
  slug: amazon-s3-rest-initiate-multipart-upload-result-example
- key_count: 8
  name: Amazon S3 Rest Lifecycle Rule Example
  slug: amazon-s3-rest-lifecycle-rule-example
- key_count: 1
  name: Amazon S3 Rest List All My Buckets Result Example
  slug: amazon-s3-rest-list-all-my-buckets-result-example
- key_count: 12
  name: Amazon S3 Rest List Bucket Result Example
  slug: amazon-s3-rest-list-bucket-result-example
- key_count: 7
  name: Amazon S3 Rest Object Example
  slug: amazon-s3-rest-object-example
- key_count: 2
  name: Amazon S3 Rest Owner Example
  slug: amazon-s3-rest-owner-example
- key_count: 1
  name: Amazon S3 Rest Server Side Encryption Configuration Example
  slug: amazon-s3-rest-server-side-encryption-configuration-example
- key_count: 2
  name: Amazon S3 Rest Tag Example
  slug: amazon-s3-rest-tag-example
- key_count: 1
  name: Amazon S3 Rest Tagging Example
  slug: amazon-s3-rest-tagging-example
- key_count: 2
  name: Amazon S3 Rest Versioning Configuration Example
  slug: amazon-s3-rest-versioning-configuration-example
- key_count: 1
  name: Amazon S3 Tables Create Table Bucket Request Example
  slug: amazon-s3-tables-create-table-bucket-request-example
- key_count: 2
  name: Amazon S3 Tables Create Table Request Example
  slug: amazon-s3-tables-create-table-request-example
- key_count: 2
  name: Amazon S3 Tables Error Example
  slug: amazon-s3-tables-error-example
- key_count: 2
  name: Amazon S3 Tables List Namespaces Response Example
  slug: amazon-s3-tables-list-namespaces-response-example
- key_count: 2
  name: Amazon S3 Tables List Table Buckets Response Example
  slug: amazon-s3-tables-list-table-buckets-response-example
- key_count: 2
  name: Amazon S3 Tables List Tables Response Example
  slug: amazon-s3-tables-list-tables-response-example
- key_count: 5
  name: Amazon S3 Tables Namespace Detail Example
  slug: amazon-s3-tables-namespace-detail-example
- key_count: 2
  name: Amazon S3 Tables Put Table Bucket Maintenance Configuration Request Example
  slug: amazon-s3-tables-put-table-bucket-maintenance-configuration-request-example
- key_count: 2
  name: Amazon S3 Tables Put Table Maintenance Configuration Request Example
  slug: amazon-s3-tables-put-table-maintenance-configuration-request-example
- key_count: 5
  name: Amazon S3 Tables Table Bucket Example
  slug: amazon-s3-tables-table-bucket-example
- key_count: 2
  name: Amazon S3 Tables Table Bucket Maintenance Configuration Example
  slug: amazon-s3-tables-table-bucket-maintenance-configuration-example
- key_count: 4
  name: Amazon S3 Tables Table Bucket Summary Example
  slug: amazon-s3-tables-table-bucket-summary-example
- key_count: 14
  name: Amazon S3 Tables Table Detail Example
  slug: amazon-s3-tables-table-detail-example
- key_count: 2
  name: Amazon S3 Tables Table Maintenance Configuration Example
  slug: amazon-s3-tables-table-maintenance-configuration-example
- key_count: 2
  name: Amazon S3 Tables Table Maintenance Job Status Example
  slug: amazon-s3-tables-table-maintenance-job-status-example
- key_count: 6
  name: Amazon S3 Tables Table Summary Example
  slug: amazon-s3-tables-table-summary-example
features:
- Industry-leading scalability and 99.999999999% durability
- Multiple storage classes for cost optimization
- Object versioning and lifecycle management
- Server-side encryption and access control
- S3 Object Lock for WORM compliance
- Cross-region and same-region replication
- S3 Tables for Apache Iceberg tabular data
- S3 Access Grants for identity-based access
- Storage Lens analytics and insights
- Batch Operations for large-scale object processing
finops:
- has_sources: true
  method: derived
  name: Amazon S3 Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-s3-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- AWS Lambda
- Amazon CloudFront
- Amazon Athena
- AWS Glue
- Amazon EMR
- Amazon Redshift
- AWS CloudTrail
- Amazon EventBridge
json_schemas:
- name: Amazon S3 Bucket
  property_count: 16
  slug: amazon-s3-bucket
- name: CompleteMultipartUploadRequest
  property_count: 23
  slug: amazon-s3-complete-multipart-upload-request
- name: AccessGrantsInstance
  property_count: 4
  slug: amazon-s3-control-access-grants-instance
- name: CreateAccessPointRequest
  property_count: 3
  slug: amazon-s3-control-create-access-point-request
- name: CreateJobRequest
  property_count: 8
  slug: amazon-s3-control-create-job-request
- name: CreateMultiRegionAccessPointRequest
  property_count: 2
  slug: amazon-s3-control-create-multi-region-access-point-request
- name: Error
  property_count: 4
  slug: amazon-s3-control-error
- name: GetAccessPointResult
  property_count: 9
  slug: amazon-s3-control-get-access-point-result
- name: JobDescriptor
  property_count: 16
  slug: amazon-s3-control-job-descriptor
- name: ListAccessPointsResult
  property_count: 2
  slug: amazon-s3-control-list-access-points-result
- name: ListJobsResult
  property_count: 2
  slug: amazon-s3-control-list-jobs-result
- name: ListMultiRegionAccessPointsResult
  property_count: 2
  slug: amazon-s3-control-list-multi-region-access-points-result
- name: ListStorageLensConfigurationsResult
  property_count: 2
  slug: amazon-s3-control-list-storage-lens-configurations-result
- name: MultiRegionAccessPointReport
  property_count: 5
  slug: amazon-s3-control-multi-region-access-point-report
- name: PublicAccessBlockConfiguration
  property_count: 4
  slug: amazon-s3-control-public-access-block-configuration
- name: S3Tag
  property_count: 2
  slug: amazon-s3-control-s3-tag
- name: StorageLensConfiguration
  property_count: 8
  slug: amazon-s3-control-storage-lens-configuration
- name: CopyObjectRequest
  property_count: 47
  slug: amazon-s3-copy-object-request
- name: CreateAccessGrantRequest
  property_count: 8
  slug: amazon-s3-create-access-grant-request
- name: CreateAccessGrantResult
  property_count: 9
  slug: amazon-s3-create-access-grant-result
- name: CreateAccessGrantsInstanceResult
  property_count: 6
  slug: amazon-s3-create-access-grants-instance-result
- name: CreateAccessPointForObjectLambdaRequest
  property_count: 3
  slug: amazon-s3-create-access-point-for-object-lambda-request
- name: CreateBucketMetadataConfigurationRequest
  property_count: 5
  slug: amazon-s3-create-bucket-metadata-configuration-request
- name: CreateBucketMetadataTableConfigurationRequest
  property_count: 5
  slug: amazon-s3-create-bucket-metadata-table-configuration-request
- name: CreateFileSystemRequest
  property_count: 7
  slug: amazon-s3-create-file-system-request
- name: CreateFileSystemResponse
  property_count: 13
  slug: amazon-s3-create-file-system-response
- name: CreateMountTargetRequest
  property_count: 6
  slug: amazon-s3-create-mount-target-request
- name: CreateMountTargetResponse
  property_count: 12
  slug: amazon-s3-create-mount-target-response
- name: CreateMultiRegionAccessPointRequest
  property_count: 3
  slug: amazon-s3-create-multi-region-access-point-request
- name: CreateMultiRegionAccessPointResult
  property_count: 1
  slug: amazon-s3-create-multi-region-access-point-result
- name: CreateNamespaceRequest
  property_count: 2
  slug: amazon-s3-create-namespace-request
- name: CreateNamespaceResponse
  property_count: 2
  slug: amazon-s3-create-namespace-response
- name: CreateStorageLensGroupRequest
  property_count: 3
  slug: amazon-s3-create-storage-lens-group-request
- name: CreateTableRequest
  property_count: 8
  slug: amazon-s3-create-table-request
- name: CreateTableResponse
  property_count: 2
  slug: amazon-s3-create-table-response
- name: DeleteAccessPointForObjectLambdaRequest
  property_count: 2
  slug: amazon-s3-delete-access-point-for-object-lambda-request
- name: DeleteAccessPointPolicyRequest
  property_count: 2
  slug: amazon-s3-delete-access-point-policy-request
- name: DeleteAccessPointScopeRequest
  property_count: 2
  slug: amazon-s3-delete-access-point-scope-request
- name: DeleteBucketAnalyticsConfigurationRequest
  property_count: 3
  slug: amazon-s3-delete-bucket-analytics-configuration-request
- name: DeleteBucketIntelligentTieringConfigurationRequest
  property_count: 3
  slug: amazon-s3-delete-bucket-intelligent-tiering-configuration-request
- name: DeleteBucketInventoryConfigurationRequest
  property_count: 3
  slug: amazon-s3-delete-bucket-inventory-configuration-request
- name: DeleteBucketMetadataConfigurationRequest
  property_count: 2
  slug: amazon-s3-delete-bucket-metadata-configuration-request
- name: DeleteBucketMetricsConfigurationRequest
  property_count: 3
  slug: amazon-s3-delete-bucket-metrics-configuration-request
- name: DeleteBucketOwnershipControlsRequest
  property_count: 2
  slug: amazon-s3-delete-bucket-ownership-controls-request
- name: DeleteBucketPolicyRequest
  property_count: 2
  slug: amazon-s3-delete-bucket-policy-request
- name: DeleteBucketReplicationRequest
  property_count: 2
  slug: amazon-s3-delete-bucket-replication-request
- name: DeleteBucketWebsiteRequest
  property_count: 2
  slug: amazon-s3-delete-bucket-website-request
- name: DeleteFileSystemRequest
  property_count: 2
  slug: amazon-s3-delete-file-system-request
- name: DeleteMultiRegionAccessPointRequest
  property_count: 3
  slug: amazon-s3-delete-multi-region-access-point-request
- name: DeleteMultiRegionAccessPointResult
  property_count: 1
  slug: amazon-s3-delete-multi-region-access-point-result
- name: DeleteNamespaceRequest
  property_count: 2
  slug: amazon-s3-delete-namespace-request
- name: DeleteStorageLensGroupRequest
  property_count: 2
  slug: amazon-s3-delete-storage-lens-group-request
- name: DeleteTableBucketEncryptionRequest
  property_count: 1
  slug: amazon-s3-delete-table-bucket-encryption-request
- name: DeleteTableBucketReplicationRequest
  property_count: 2
  slug: amazon-s3-delete-table-bucket-replication-request
- name: DeleteTableReplicationRequest
  property_count: 2
  slug: amazon-s3-delete-table-replication-request
- name: DeleteTableRequest
  property_count: 4
  slug: amazon-s3-delete-table-request
- name: DescribeMultiRegionAccessPointOperationRequest
  property_count: 2
  slug: amazon-s3-describe-multi-region-access-point-operation-request
- name: GetAccessGrantsInstanceResult
  property_count: 6
  slug: amazon-s3-get-access-grants-instance-result
- name: GetAccessPointForObjectLambdaRequest
  property_count: 2
  slug: amazon-s3-get-access-point-for-object-lambda-request
- name: GetAccessPointForObjectLambdaResult
  property_count: 4
  slug: amazon-s3-get-access-point-for-object-lambda-result
- name: GetAccessPointPolicyStatusForObjectLambdaRequest
  property_count: 2
  slug: amazon-s3-get-access-point-policy-status-for-object-lambda-request
- name: GetAccessPointPolicyStatusForObjectLambdaResult
  property_count: 1
  slug: amazon-s3-get-access-point-policy-status-for-object-lambda-result
- name: GetAccessPointPolicyStatusRequest
  property_count: 2
  slug: amazon-s3-get-access-point-policy-status-request
- name: GetAccessPointPolicyStatusResult
  property_count: 1
  slug: amazon-s3-get-access-point-policy-status-result
- name: GetAccessPointScopeRequest
  property_count: 2
  slug: amazon-s3-get-access-point-scope-request
- name: GetAccessPointScopeResult
  property_count: 1
  slug: amazon-s3-get-access-point-scope-result
- name: GetBucketAnalyticsConfigurationOutput
  property_count: 1
  slug: amazon-s3-get-bucket-analytics-configuration-output
- name: GetBucketAnalyticsConfigurationRequest
  property_count: 3
  slug: amazon-s3-get-bucket-analytics-configuration-request
- name: GetBucketIntelligentTieringConfigurationOutput
  property_count: 1
  slug: amazon-s3-get-bucket-intelligent-tiering-configuration-output
- name: GetBucketIntelligentTieringConfigurationRequest
  property_count: 3
  slug: amazon-s3-get-bucket-intelligent-tiering-configuration-request
- name: GetBucketInventoryConfigurationOutput
  property_count: 1
  slug: amazon-s3-get-bucket-inventory-configuration-output
- name: GetBucketInventoryConfigurationRequest
  property_count: 3
  slug: amazon-s3-get-bucket-inventory-configuration-request
- name: GetBucketMetadataConfigurationOutput
  property_count: 1
  slug: amazon-s3-get-bucket-metadata-configuration-output
- name: GetBucketMetadataConfigurationRequest
  property_count: 2
  slug: amazon-s3-get-bucket-metadata-configuration-request
- name: GetBucketMetadataTableConfigurationRequest
  property_count: 2
  slug: amazon-s3-get-bucket-metadata-table-configuration-request
- name: GetBucketMetricsConfigurationRequest
  property_count: 3
  slug: amazon-s3-get-bucket-metrics-configuration-request
- name: GetBucketOwnershipControlsOutput
  property_count: 1
  slug: amazon-s3-get-bucket-ownership-controls-output
- name: GetBucketOwnershipControlsRequest
  property_count: 2
  slug: amazon-s3-get-bucket-ownership-controls-request
- name: GetBucketPolicyRequest
  property_count: 2
  slug: amazon-s3-get-bucket-policy-request
- name: GetBucketPolicyStatusRequest
  property_count: 2
  slug: amazon-s3-get-bucket-policy-status-request
- name: GetBucketReplicationRequest
  property_count: 2
  slug: amazon-s3-get-bucket-replication-request
- name: GetBucketWebsiteOutput
  property_count: 4
  slug: amazon-s3-get-bucket-website-output
- name: GetBucketWebsiteRequest
  property_count: 2
  slug: amazon-s3-get-bucket-website-request
- name: GetDataAccessRequest
  property_count: 8
  slug: amazon-s3-get-data-access-request
- name: GetFileSystemResponse
  property_count: 13
  slug: amazon-s3-get-file-system-response
- name: GetMountTargetResponse
  property_count: 12
  slug: amazon-s3-get-mount-target-response
- name: GetMultiRegionAccessPointPolicyStatusRequest
  property_count: 2
  slug: amazon-s3-get-multi-region-access-point-policy-status-request
- name: GetNamespaceResponse
  property_count: 6
  slug: amazon-s3-get-namespace-response
- name: GetObjectOutput
  property_count: 46
  slug: amazon-s3-get-object-output
- name: GetStorageLensGroupRequest
  property_count: 2
  slug: amazon-s3-get-storage-lens-group-request
- name: GetTableBucketEncryptionRequest
  property_count: 1
  slug: amazon-s3-get-table-bucket-encryption-request
- name: GetTableBucketEncryptionResponse
  property_count: 1
  slug: amazon-s3-get-table-bucket-encryption-response
- name: GetTableBucketMaintenanceConfigurationRequest
  property_count: 1
  slug: amazon-s3-get-table-bucket-maintenance-configuration-request
- name: GetTableBucketMaintenanceConfigurationResponse
  property_count: 2
  slug: amazon-s3-get-table-bucket-maintenance-configuration-response
- name: GetTableBucketMetricsConfigurationResponse
  property_count: 2
  slug: amazon-s3-get-table-bucket-metrics-configuration-response
- name: GetTableBucketReplicationRequest
  property_count: 1
  slug: amazon-s3-get-table-bucket-replication-request
- name: GetTableBucketReplicationResponse
  property_count: 2
  slug: amazon-s3-get-table-bucket-replication-response
- name: GetTableBucketStorageClassRequest
  property_count: 1
  slug: amazon-s3-get-table-bucket-storage-class-request
- name: GetTableBucketStorageClassResponse
  property_count: 1
  slug: amazon-s3-get-table-bucket-storage-class-response
- name: GetTableEncryptionRequest
  property_count: 3
  slug: amazon-s3-get-table-encryption-request
- name: GetTableEncryptionResponse
  property_count: 1
  slug: amazon-s3-get-table-encryption-response
- name: GetTableMaintenanceConfigurationRequest
  property_count: 3
  slug: amazon-s3-get-table-maintenance-configuration-request
- name: GetTableMaintenanceConfigurationResponse
  property_count: 2
  slug: amazon-s3-get-table-maintenance-configuration-response
- name: GetTableReplicationRequest
  property_count: 1
  slug: amazon-s3-get-table-replication-request
- name: GetTableReplicationResponse
  property_count: 2
  slug: amazon-s3-get-table-replication-response
- name: GetTableStorageClassRequest
  property_count: 3
  slug: amazon-s3-get-table-storage-class-request
- name: GetTableStorageClassResponse
  property_count: 1
  slug: amazon-s3-get-table-storage-class-response
- name: ListAccessGrantsRequest
  property_count: 8
  slug: amazon-s3-list-access-grants-request
- name: ListAccessPointsForObjectLambdaRequest
  property_count: 3
  slug: amazon-s3-list-access-points-for-object-lambda-request
- name: ListAccessPointsForObjectLambdaResult
  property_count: 2
  slug: amazon-s3-list-access-points-for-object-lambda-result
- name: ListBucketAnalyticsConfigurationsOutput
  property_count: 4
  slug: amazon-s3-list-bucket-analytics-configurations-output
- name: ListBucketAnalyticsConfigurationsRequest
  property_count: 3
  slug: amazon-s3-list-bucket-analytics-configurations-request
- name: ListBucketIntelligentTieringConfigurationsOutput
  property_count: 4
  slug: amazon-s3-list-bucket-intelligent-tiering-configurations-output
- name: ListBucketIntelligentTieringConfigurationsRequest
  property_count: 3
  slug: amazon-s3-list-bucket-intelligent-tiering-configurations-request
- name: ListBucketInventoryConfigurationsOutput
  property_count: 4
  slug: amazon-s3-list-bucket-inventory-configurations-output
- name: ListBucketInventoryConfigurationsRequest
  property_count: 3
  slug: amazon-s3-list-bucket-inventory-configurations-request
- name: ListBucketMetricsConfigurationsOutput
  property_count: 4
  slug: amazon-s3-list-bucket-metrics-configurations-output
- name: ListBucketMetricsConfigurationsRequest
  property_count: 3
  slug: amazon-s3-list-bucket-metrics-configurations-request
- name: ListFileSystemsRequest
  property_count: 3
  slug: amazon-s3-list-file-systems-request
- name: ListFileSystemsResponse
  property_count: 2
  slug: amazon-s3-list-file-systems-response
- name: ListMountTargetsRequest
  property_count: 4
  slug: amazon-s3-list-mount-targets-request
- name: ListNamespacesRequest
  property_count: 4
  slug: amazon-s3-list-namespaces-request
- name: ListNamespacesResponse
  property_count: 2
  slug: amazon-s3-list-namespaces-response
- name: ListStorageLensGroupsResult
  property_count: 2
  slug: amazon-s3-list-storage-lens-groups-result
- name: ListTablesRequest
  property_count: 5
  slug: amazon-s3-list-tables-request
- name: ListTablesResponse
  property_count: 2
  slug: amazon-s3-list-tables-response
- name: Amazon S3 Object
  property_count: 39
  slug: amazon-s3-object
- name: PutAccessPointPolicyRequest
  property_count: 3
  slug: amazon-s3-put-access-point-policy-request
- name: PutAccessPointScopeRequest
  property_count: 3
  slug: amazon-s3-put-access-point-scope-request
- name: PutBucketAnalyticsConfigurationRequest
  property_count: 4
  slug: amazon-s3-put-bucket-analytics-configuration-request
- name: PutBucketIntelligentTieringConfigurationRequest
  property_count: 4
  slug: amazon-s3-put-bucket-intelligent-tiering-configuration-request
- name: PutBucketInventoryConfigurationRequest
  property_count: 4
  slug: amazon-s3-put-bucket-inventory-configuration-request
- name: PutBucketMetricsConfigurationRequest
  property_count: 4
  slug: amazon-s3-put-bucket-metrics-configuration-request
- name: PutBucketOwnershipControlsRequest
  property_count: 5
  slug: amazon-s3-put-bucket-ownership-controls-request
- name: PutBucketPolicyRequest
  property_count: 6
  slug: amazon-s3-put-bucket-policy-request
- name: PutBucketReplicationRequest
  property_count: 6
  slug: amazon-s3-put-bucket-replication-request
- name: PutBucketWebsiteRequest
  property_count: 5
  slug: amazon-s3-put-bucket-website-request
- name: PutMultiRegionAccessPointPolicyRequest
  property_count: 3
  slug: amazon-s3-put-multi-region-access-point-policy-request
- name: PutObjectOutput
  property_count: 22
  slug: amazon-s3-put-object-output
- name: PutObjectRequest
  property_count: 49
  slug: amazon-s3-put-object-request
- name: PutTableBucketEncryptionRequest
  property_count: 2
  slug: amazon-s3-put-table-bucket-encryption-request
- name: PutTableBucketMaintenanceConfigurationRequest
  property_count: 3
  slug: amazon-s3-put-table-bucket-maintenance-configuration-request
- name: PutTableBucketReplicationRequest
  property_count: 3
  slug: amazon-s3-put-table-bucket-replication-request
- name: PutTableBucketReplicationResponse
  property_count: 2
  slug: amazon-s3-put-table-bucket-replication-response
- name: PutTableBucketStorageClassRequest
  property_count: 2
  slug: amazon-s3-put-table-bucket-storage-class-request
- name: PutTableMaintenanceConfigurationRequest
  property_count: 5
  slug: amazon-s3-put-table-maintenance-configuration-request
- name: PutTableReplicationRequest
  property_count: 3
  slug: amazon-s3-put-table-replication-request
- name: PutTableReplicationResponse
  property_count: 2
  slug: amazon-s3-put-table-replication-response
- name: AccessControlPolicy
  property_count: 1
  slug: amazon-s3-rest-access-control-policy
- name: BucketLifecycleConfiguration
  property_count: 1
  slug: amazon-s3-rest-bucket-lifecycle-configuration
- name: Bucket
  property_count: 2
  slug: amazon-s3-rest-bucket
- name: CommonPrefix
  property_count: 1
  slug: amazon-s3-rest-common-prefix
- name: CompleteMultipartUploadResult
  property_count: 8
  slug: amazon-s3-rest-complete-multipart-upload-result
- name: CompleteMultipartUpload
  property_count: 1
  slug: amazon-s3-rest-complete-multipart-upload
- name: CopyObjectResult
  property_count: 6
  slug: amazon-s3-rest-copy-object-result
- name: CORSConfiguration
  property_count: 1
  slug: amazon-s3-rest-cors-configuration
- name: CreateBucketConfiguration
  property_count: 3
  slug: amazon-s3-rest-create-bucket-configuration
- name: DeleteResult
  property_count: 2
  slug: amazon-s3-rest-delete-result
- name: Delete
  property_count: 2
  slug: amazon-s3-rest-delete
- name: Error
  property_count: 5
  slug: amazon-s3-rest-error
- name: Grant
  property_count: 2
  slug: amazon-s3-rest-grant
- name: InitiateMultipartUploadResult
  property_count: 3
  slug: amazon-s3-rest-initiate-multipart-upload-result
- name: LifecycleRule
  property_count: 8
  slug: amazon-s3-rest-lifecycle-rule
- name: ListAllMyBucketsResult
  property_count: 1
  slug: amazon-s3-rest-list-all-my-buckets-result
- name: ListBucketResult
  property_count: 12
  slug: amazon-s3-rest-list-bucket-result
- name: Object
  property_count: 7
  slug: amazon-s3-rest-object
- name: Owner
  property_count: 2
  slug: amazon-s3-rest-owner
- name: ServerSideEncryptionConfiguration
  property_count: 1
  slug: amazon-s3-rest-server-side-encryption-configuration
- name: Tag
  property_count: 2
  slug: amazon-s3-rest-tag
- name: Tagging
  property_count: 1
  slug: amazon-s3-rest-tagging
- name: VersioningConfiguration
  property_count: 2
  slug: amazon-s3-rest-versioning-configuration
- name: S3ControlDeleteBucketReplicationRequest
  property_count: 2
  slug: amazon-s3-s3-control-delete-bucket-replication-request
- name: S3ControlGetBucketReplicationRequest
  property_count: 2
  slug: amazon-s3-s3-control-get-bucket-replication-request
- name: S3ControlPutBucketPolicyRequest
  property_count: 4
  slug: amazon-s3-s3-control-put-bucket-policy-request
- name: S3ControlPutBucketReplicationRequest
  property_count: 3
  slug: amazon-s3-s3-control-put-bucket-replication-request
- name: S3TablesTagResourceRequest
  property_count: 2
  slug: amazon-s3-s3-tables-tag-resource-request
- name: S3TablesUntagResourceRequest
  property_count: 2
  slug: amazon-s3-s3-tables-untag-resource-request
- name: CreateTableBucketRequest
  property_count: 1
  slug: amazon-s3-tables-create-table-bucket-request
- name: CreateTableRequest
  property_count: 2
  slug: amazon-s3-tables-create-table-request
- name: Error
  property_count: 2
  slug: amazon-s3-tables-error
- name: ListNamespacesResponse
  property_count: 2
  slug: amazon-s3-tables-list-namespaces-response
- name: ListTableBucketsResponse
  property_count: 2
  slug: amazon-s3-tables-list-table-buckets-response
- name: ListTablesResponse
  property_count: 2
  slug: amazon-s3-tables-list-tables-response
- name: NamespaceDetail
  property_count: 5
  slug: amazon-s3-tables-namespace-detail
- name: PutTableBucketMaintenanceConfigurationRequest
  property_count: 2
  slug: amazon-s3-tables-put-table-bucket-maintenance-configuration-request
- name: PutTableMaintenanceConfigurationRequest
  property_count: 2
  slug: amazon-s3-tables-put-table-maintenance-configuration-request
- name: TableBucketMaintenanceConfiguration
  property_count: 2
  slug: amazon-s3-tables-table-bucket-maintenance-configuration
- name: TableBucket
  property_count: 5
  slug: amazon-s3-tables-table-bucket
- name: TableBucketSummary
  property_count: 4
  slug: amazon-s3-tables-table-bucket-summary
- name: TableDetail
  property_count: 14
  slug: amazon-s3-tables-table-detail
- name: TableMaintenanceConfiguration
  property_count: 2
  slug: amazon-s3-tables-table-maintenance-configuration
- name: TableMaintenanceJobStatus
  property_count: 2
  slug: amazon-s3-tables-table-maintenance-job-status
- name: TableSummary
  property_count: 6
  slug: amazon-s3-tables-table-summary
- name: TagResourceInput
  property_count: 2
  slug: amazon-s3-tag-resource-input
- name: TagResourceRequest
  property_count: 3
  slug: amazon-s3-tag-resource-request
- name: UntagResourceInput
  property_count: 2
  slug: amazon-s3-untag-resource-input
- name: UntagResourceRequest
  property_count: 3
  slug: amazon-s3-untag-resource-request
- name: UpdateMountTargetRequest
  property_count: 2
  slug: amazon-s3-update-mount-target-request
- name: UpdateMountTargetResponse
  property_count: 12
  slug: amazon-s3-update-mount-target-response
- name: UpdateStorageLensGroupRequest
  property_count: 3
  slug: amazon-s3-update-storage-lens-group-request
- name: UploadPartRequest
  property_count: 23
  slug: amazon-s3-upload-part-request
json_structures:
- name: Amazon S3 Control Access Grants Instance Structure
  property_count: 4
  slug: amazon-s3-control-access-grants-instance-structure
- name: Amazon S3 Control Create Access Point Request Structure
  property_count: 3
  slug: amazon-s3-control-create-access-point-request-structure
- name: Amazon S3 Control Create Job Request Structure
  property_count: 8
  slug: amazon-s3-control-create-job-request-structure
- name: Amazon S3 Control Create Multi Region Access Point Request Structure
  property_count: 2
  slug: amazon-s3-control-create-multi-region-access-point-request-structure
- name: Amazon S3 Control Error Structure
  property_count: 4
  slug: amazon-s3-control-error-structure
- name: Amazon S3 Control Get Access Point Result Structure
  property_count: 9
  slug: amazon-s3-control-get-access-point-result-structure
- name: Amazon S3 Control Job Descriptor Structure
  property_count: 16
  slug: amazon-s3-control-job-descriptor-structure
- name: Amazon S3 Control List Access Points Result Structure
  property_count: 2
  slug: amazon-s3-control-list-access-points-result-structure
- name: Amazon S3 Control List Jobs Result Structure
  property_count: 2
  slug: amazon-s3-control-list-jobs-result-structure
- name: Amazon S3 Control List Multi Region Access Points Result Structure
  property_count: 2
  slug: amazon-s3-control-list-multi-region-access-points-result-structure
- name: Amazon S3 Control List Storage Lens Configurations Result Structure
  property_count: 2
  slug: amazon-s3-control-list-storage-lens-configurations-result-structure
- name: Amazon S3 Control Multi Region Access Point Report Structure
  property_count: 5
  slug: amazon-s3-control-multi-region-access-point-report-structure
- name: Amazon S3 Control Public Access Block Configuration Structure
  property_count: 4
  slug: amazon-s3-control-public-access-block-configuration-structure
- name: Amazon S3 Control S3 Tag Structure
  property_count: 2
  slug: amazon-s3-control-s3-tag-structure
- name: Amazon S3 Control Storage Lens Configuration Structure
  property_count: 8
  slug: amazon-s3-control-storage-lens-configuration-structure
- name: Amazon S3 Rest Access Control Policy Structure
  property_count: 1
  slug: amazon-s3-rest-access-control-policy-structure
- name: Amazon S3 Rest Bucket Lifecycle Configuration Structure
  property_count: 1
  slug: amazon-s3-rest-bucket-lifecycle-configuration-structure
- name: Amazon S3 Rest Bucket Structure
  property_count: 2
  slug: amazon-s3-rest-bucket-structure
- name: Amazon S3 Rest Common Prefix Structure
  property_count: 1
  slug: amazon-s3-rest-common-prefix-structure
- name: Amazon S3 Rest Complete Multipart Upload Result Structure
  property_count: 8
  slug: amazon-s3-rest-complete-multipart-upload-result-structure
- name: Amazon S3 Rest Complete Multipart Upload Structure
  property_count: 1
  slug: amazon-s3-rest-complete-multipart-upload-structure
- name: Amazon S3 Rest Copy Object Result Structure
  property_count: 6
  slug: amazon-s3-rest-copy-object-result-structure
- name: Amazon S3 Rest Cors Configuration Structure
  property_count: 1
  slug: amazon-s3-rest-cors-configuration-structure
- name: Amazon S3 Rest Create Bucket Configuration Structure
  property_count: 3
  slug: amazon-s3-rest-create-bucket-configuration-structure
- name: Amazon S3 Rest Delete Result Structure
  property_count: 2
  slug: amazon-s3-rest-delete-result-structure
- name: Amazon S3 Rest Delete Structure
  property_count: 2
  slug: amazon-s3-rest-delete-structure
- name: Amazon S3 Rest Error Structure
  property_count: 5
  slug: amazon-s3-rest-error-structure
- name: Amazon S3 Rest Grant Structure
  property_count: 2
  slug: amazon-s3-rest-grant-structure
- name: Amazon S3 Rest Initiate Multipart Upload Result Structure
  property_count: 3
  slug: amazon-s3-rest-initiate-multipart-upload-result-structure
- name: Amazon S3 Rest Lifecycle Rule Structure
  property_count: 8
  slug: amazon-s3-rest-lifecycle-rule-structure
- name: Amazon S3 Rest List All My Buckets Result Structure
  property_count: 1
  slug: amazon-s3-rest-list-all-my-buckets-result-structure
- name: Amazon S3 Rest List Bucket Result Structure
  property_count: 12
  slug: amazon-s3-rest-list-bucket-result-structure
- name: Amazon S3 Rest Object Structure
  property_count: 7
  slug: amazon-s3-rest-object-structure
- name: Amazon S3 Rest Owner Structure
  property_count: 2
  slug: amazon-s3-rest-owner-structure
- name: Amazon S3 Rest Server Side Encryption Configuration Structure
  property_count: 1
  slug: amazon-s3-rest-server-side-encryption-configuration-structure
- name: Amazon S3 Rest Tag Structure
  property_count: 2
  slug: amazon-s3-rest-tag-structure
- name: Amazon S3 Rest Tagging Structure
  property_count: 1
  slug: amazon-s3-rest-tagging-structure
- name: Amazon S3 Rest Versioning Configuration Structure
  property_count: 2
  slug: amazon-s3-rest-versioning-configuration-structure
- name: Amazon S3 Tables Create Table Bucket Request Structure
  property_count: 1
  slug: amazon-s3-tables-create-table-bucket-request-structure
- name: Amazon S3 Tables Create Table Request Structure
  property_count: 2
  slug: amazon-s3-tables-create-table-request-structure
- name: Amazon S3 Tables Error Structure
  property_count: 2
  slug: amazon-s3-tables-error-structure
- name: Amazon S3 Tables List Namespaces Response Structure
  property_count: 2
  slug: amazon-s3-tables-list-namespaces-response-structure
- name: Amazon S3 Tables List Table Buckets Response Structure
  property_count: 2
  slug: amazon-s3-tables-list-table-buckets-response-structure
- name: Amazon S3 Tables List Tables Response Structure
  property_count: 2
  slug: amazon-s3-tables-list-tables-response-structure
- name: Amazon S3 Tables Namespace Detail Structure
  property_count: 5
  slug: amazon-s3-tables-namespace-detail-structure
- name: Amazon S3 Tables Put Table Bucket Maintenance Configuration Request Structure
  property_count: 2
  slug: amazon-s3-tables-put-table-bucket-maintenance-configuration-request-structure
- name: Amazon S3 Tables Put Table Maintenance Configuration Request Structure
  property_count: 2
  slug: amazon-s3-tables-put-table-maintenance-configuration-request-structure
- name: Amazon S3 Tables Table Bucket Maintenance Configuration Structure
  property_count: 2
  slug: amazon-s3-tables-table-bucket-maintenance-configuration-structure
- name: Amazon S3 Tables Table Bucket Structure
  property_count: 5
  slug: amazon-s3-tables-table-bucket-structure
- name: Amazon S3 Tables Table Bucket Summary Structure
  property_count: 4
  slug: amazon-s3-tables-table-bucket-summary-structure
- name: Amazon S3 Tables Table Detail Structure
  property_count: 14
  slug: amazon-s3-tables-table-detail-structure
- name: Amazon S3 Tables Table Maintenance Configuration Structure
  property_count: 2
  slug: amazon-s3-tables-table-maintenance-configuration-structure
- name: Amazon S3 Tables Table Maintenance Job Status Structure
  property_count: 2
  slug: amazon-s3-tables-table-maintenance-job-status-structure
- name: Amazon S3 Tables Table Summary Structure
  property_count: 6
  slug: amazon-s3-tables-table-summary-structure
jsonld:
- class_count: 10
  name: Amazon S3 Context
  property_count: 11
  slug: amazon-s3-context
- class_count: 0
  name: Amazon S3 Control Context
  property_count: 0
  slug: amazon-s3-control-context
- class_count: 0
  name: Amazon S3 Rest Context
  property_count: 0
  slug: amazon-s3-rest-context
- class_count: 0
  name: Amazon S3 Tables Context
  property_count: 0
  slug: amazon-s3-tables-context
layout: provider
mcp_servers:
- description: AWS Labs publishes an official Model Context Protocol server for the Amazon S3 Tables surface (awslabs.s3-tables-mcp-server), distributed on PyPI and run locally over stdio via uvx. It exposes S3 Tabl
  name: Amazon S3 MCP Server
  slug: amazon-s3-mcp-yml
modified: '2026-09-16'
name: Amazon S3
nav: Providers
network: true
overview: 'Amazon S3 is listed with 43 APIs on the [APIs.io](https://apis.io/) network, including Abac API, Access Control API, Access Grants API, and 40 more. Tagged areas include Archives, Amazon Web Services, Backup, Cloud Storage, and Data Storage.


  The Amazon S3 catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon S3''s developer surface includes getting-started guide, pricing, authentication, changelog, CLI, developer portal, documentation, and 77 more developer resources.'
plans:
- name: Amazon S3 Plans Pricing
  plan_count: 10
  slug: amazon-s3-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Amazon S3 Rate Limits
  slug: amazon-s3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon S3 — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amazon-s3-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon S3 API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: amazon-s3-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amazon S3 API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 5
  slug: amazon-s3-spectral-rules
score:
  band: exemplar
  composite: 78.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 74.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.21
  coverage:
    artifact_dirs: 50
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 83.8
    developer_ergonomics: 82.0
    discoverability: 70.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-s3/amazon-s3-2026-06-20T171813.png
security:
- kind: authentication
  name: Amazon S3 Authentication
  slug: amazon-s3-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon S3 Domain Security
  slug: amazon-s3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon S3 Vulnerability Disclosure
  slug: amazon-s3-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon S3 Trust Center
  slug: amazon-s3-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-s3-bucket-object-basics
  slug: amazon-s3-bucket-object-basics
  url: https://artifacts.apis.io/amazon-s3/skills/amazon-s3-bucket-object-basics.md
- name: amazon-s3-multipart-upload
  slug: amazon-s3-multipart-upload
  url: https://artifacts.apis.io/amazon-s3/skills/amazon-s3-multipart-upload.md
slug: amazon-s3
tags:
- Archives
- Amazon Web Services
- Backup
- Cloud Storage
- Data Storage
- Object Storage
- Scalable Storage
- Storage
use_cases:
- Storing and serving static website content
- Data lake foundation for analytics workloads
- Backup and disaster recovery storage
- Archive storage with Glacier integration
- Hosting machine learning training datasets
- Storing application logs and audit trails
website: https://aws.amazon.com/s3/
---
