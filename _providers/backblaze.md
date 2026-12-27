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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Backblaze Agentic Access
  operation_count: 27
  slug: backblaze-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 7
apis:
- description: The Backblaze S3-Compatible API allows existing applications built for Amazon S3 to work with Backblaze B2 Cloud Storage with minimal code changes. Supports S3 authentication (AWS Signature V4) and S3
  name: Backblaze S3-Compatible API
  slug: backblaze-s3-compatible-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: Create and manage application keys for access control
  name: Backblaze Application Keys API
  phrasing_intents:
  - id: createKey
    intent: Create an application key
    question: How do I create an application key limited to one bucket?
  - id: deleteKey
    intent: Delete an application key
    question: How do I revoke an application key I no longer need?
  - id: listKeys
    intent: List application keys
    question: Which application keys exist on my account?
  phrasing_ops: 3
  slug: backblaze-application-keys-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: Account authorization and token management
  name: Backblaze Authorization API
  phrasing_intents:
  - id: authorizeAccount
    intent: Authorize an account for the B2 API
    question: How do I get an authorization token to call the B2 API?
  - id: getDownloadAuthorization
    intent: Generate a download token for a private bucket
    question: How do I let someone download files from a private bucket without giving them my key?
  phrasing_ops: 2
  slug: backblaze-authorization-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: Bucket creation, management, and configuration
  name: Backblaze Buckets API
  phrasing_intents:
  - id: createBucket
    intent: Create a B2 bucket
    question: How do I create a new bucket for my account?
  - id: deleteBucket
    intent: Delete a bucket
    question: How do I delete a bucket?
  - id: listBuckets
    intent: List buckets
    question: Which buckets do I have?
  - id: updateBucket
    intent: Update a bucket's settings
    question: How do I change a bucket's privacy setting?
  phrasing_ops: 4
  slug: backblaze-buckets-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: File upload, download, listing, deletion, and metadata
  name: Backblaze Files API
  phrasing_intents:
  - id: getUploadUrl
    intent: Get an upload URL for a bucket
    question: How do I get a URL to upload a single file to a bucket?
  - id: uploadFile
    intent: Upload a file to B2
    question: How do I upload a file to B2 and get its file ID?
  - id: downloadFileById
    intent: Download a file by its ID
    question: How do I download a file when I only have its file ID?
  - id: downloadFileByName
    intent: Download a file by name from a bucket
    question: How do I download a file from a bucket by its name?
  - id: getFileInfo
    intent: Get information about a stored file
    question: What are the details of a file stored in B2?
  - id: deleteFileVersion
    intent: Delete one version of a file
    question: How do I delete an old version of a file?
  - id: listFileNames
    intent: List file names in a bucket
    question: Which files are in a bucket, without their full versions?
  - id: listFileVersions
    intent: List all versions of files in a bucket
    question: How do I see every version of every file in a bucket?
  phrasing_ops: 10
  slug: backblaze-files-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: Multi-part upload for large files
  name: Backblaze Large Files API
  phrasing_intents:
  - id: startLargeFile
    intent: Start a large file upload
    question: How do I upload a file over 100MB in B2?
  - id: getUploadPartUrl
    intent: Get an upload URL for a large file part
    question: Where do I upload the parts of a large file?
  - id: finishLargeFile
    intent: Finish a large file upload
    question: How do I turn uploaded parts into a file?
  - id: cancelLargeFile
    intent: Cancel a large file upload
    question: Can I cancel a large file upload and delete its parts?
  - id: listParts
    intent: List parts of a large file
    question: Which parts of a large file have been uploaded?
  - id: listUnfinishedLargeFiles
    intent: List unfinished large file uploads
    question: What large file uploads are still in progress?
  phrasing_ops: 6
  slug: backblaze-large-files-api
- baseURL: https://api.backblazeb2.com
  baseurl_source: spec
  description: Bucket event notification configuration
  name: Backblaze Notifications API
  phrasing_intents:
  - id: getBucketNotificationRules
    intent: Get a bucket's notification rules
    question: What notification rules are set on my B2 bucket?
  - id: setBucketNotificationRules
    intent: Set a bucket's notification rules
    question: How do I set which events trigger notifications on a bucket?
  phrasing_ops: 2
  slug: backblaze-notifications-api
arazzos:
- description: Authorize the account, then create a new private bucket using the returned account context.
  name: Backblaze Authorize and Provision Bucket
  slug: backblaze-authorize-and-provision-bucket-workflow
- description: Authorize, list buckets, list the file names in a bucket, then fetch full info for the first file.
  name: Backblaze Browse Bucket Files
  slug: backblaze-browse-bucket-files-workflow
- description: Authorize, list unfinished large files in a bucket, then cancel the first stalled upload found.
  name: Backblaze Clean Up Unfinished Large Files
  slug: backblaze-cleanup-unfinished-large-files-workflow
- description: Authorize, set a webhook notification rule on a bucket, then read the rules back to confirm.
  name: Backblaze Configure Bucket Event Notifications
  slug: backblaze-configure-bucket-notifications-workflow
- description: Authorize, locate a source file by listing, then server-side copy it into a destination bucket.
  name: Backblaze Copy a File Into Another Bucket
  slug: backblaze-copy-file-into-bucket-workflow
- description: Authorize, create a capability-scoped application key, then confirm it appears in the key list.
  name: Backblaze Create Scoped Application Key
  slug: backblaze-create-application-key-workflow
- description: Authorize, start a large file, get a part upload URL, then finish the large file from its parts.
  name: Backblaze Large File Multi-Part Upload
  slug: backblaze-large-file-upload-workflow
- description: Authorize, create a bucket, get its upload URL, and upload the first file end to end.
  name: Backblaze Provision Bucket and Upload First File
  slug: backblaze-provision-bucket-and-upload-workflow
- description: Authorize, list a file's versions by prefix, then delete the most recent version found.
  name: Backblaze Purge a File's Versions
  slug: backblaze-purge-file-versions-workflow
- description: Authorize, create a replacement application key, then delete the old key it supersedes.
  name: Backblaze Rotate Application Key
  slug: backblaze-rotate-application-key-workflow
- description: Authorize, mint a prefix-scoped download authorization token, then download a private file by name.
  name: Backblaze Share Private Files
  slug: backblaze-share-private-files-workflow
- description: Authorize, list a bucket's file names, delete the first file version, then delete the empty bucket.
  name: Backblaze Tear Down a Bucket
  slug: backblaze-teardown-bucket-workflow
- description: Authorize, request a bucket upload URL, then upload a single file to that bucket.
  name: Backblaze Upload a File
  slug: backblaze-upload-file-workflow
artifact_total: 219
collections:
- collection_type: postman
  name: Backblaze B2 Native API
  slug: postman-backblaze-b2-native-api
- collection_type: open
  name: Backblaze B2 Native Application Keys API
  slug: open-backblaze-application-keys-api
- collection_type: open
  name: Backblaze B2 Native Application Keys Authorization API
  slug: open-backblaze-authorization-api
- collection_type: open
  name: Backblaze B2 Native Application Keys Buckets API
  slug: open-backblaze-buckets-api
- collection_type: open
  name: Backblaze B2 Native Application Keys Files API
  slug: open-backblaze-files-api
- collection_type: open
  name: Backblaze B2 Native Application Keys Large Files API
  slug: open-backblaze-large-files-api
- collection_type: open
  name: Backblaze B2 Native Application Keys Notifications API
  slug: open-backblaze-notifications-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backblaze.com/company/policy/terms-of-service
- group: design
  href: https://artifacts.apis.io/backblaze/rules/backblaze-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/backblaze-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/backblaze/rules/backblaze-rules.yml
  title: ''
  type: Spectral
  url: rules/backblaze-rules.yml
- group: design
  href: https://artifacts.apis.io/backblaze/rules/backblaze-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/backblaze-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/backblaze/json-ld/backblaze-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/backblaze-context.jsonld
- group: design
  href: https://artifacts.apis.io/backblaze/json-ld/backblaze-b2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/backblaze-b2-context.jsonld
- group: design
  href: https://artifacts.apis.io/backblaze/vocabulary/backblaze-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/backblaze-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/backblaze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.backblaze.com/cloud-storage/compliance
- group: operate
  title: ''
  type: Deprecation
  url: https://www.backblaze.com/docs/cloud-storage-native-api-versions
- group: other
  href: https://artifacts.apis.io/backblaze/hosts/backblaze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backblaze-hosts.yml
- group: build
  href: https://artifacts.apis.io/backblaze/integrations/backblaze-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/backblaze-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/backblaze/vendors/backblaze-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backblaze-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.backblaze.com/cloud-backup/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.backblaze.com/company/news
- group: docs
  title: ''
  type: APIReference
  url: https://www.backblaze.com/apidocs
- group: start
  title: ''
  type: SignUp
  url: https://www.backblaze.com/sign-up/cloud-storage
- group: other
  href: https://artifacts.apis.io/backblaze/capabilities/backblaze-capability-edges.yml
  title: Backblaze Business Capability Map
  type: CapabilityMap
  url: capabilities/backblaze-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/backblaze/plans/backblaze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backblaze-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/backblaze/rate-limits/backblaze-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backblaze-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backblaze/finops/backblaze-finops.yml
  title: ''
  type: FinOps
  url: finops/backblaze-finops.yml
- group: agent
  href: https://artifacts.apis.io/backblaze/mcp/backblaze-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/backblaze-mcp.yml
- group: other
  href: https://artifacts.apis.io/backblaze/overlays/backblaze-b2-native-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/backblaze-b2-native-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Backblaze/b2-sdk-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Backblaze/b2-sdk-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Backblaze/b2-sdk-python/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/backblaze/agentic-access/backblaze-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backblaze-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/backblaze/security/backblaze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backblaze-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/backblaze/authentication/backblaze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backblaze-authentication.yml
- group: build
  href: https://artifacts.apis.io/backblaze/packages/backblaze-packages.yml
  title: ''
  type: Packages
  url: packages/backblaze-packages.yml
- group: agent
  href: https://artifacts.apis.io/backblaze/well-known/backblaze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backblaze-well-known.yml
- group: agent
  href: https://artifacts.apis.io/backblaze/llms/backblaze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backblaze-llms.txt
- group: design
  href: https://artifacts.apis.io/backblaze/conformance/backblaze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backblaze-conformance.yml
- group: design
  href: https://artifacts.apis.io/backblaze/lifecycle/backblaze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/backblaze-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/backblaze/changelog/backblaze-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/backblaze-changelog.yml
- group: design
  href: https://artifacts.apis.io/backblaze/conventions/backblaze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/backblaze-conventions.yml
- group: build
  href: https://artifacts.apis.io/backblaze/cli/backblaze-cli.yml
  title: ''
  type: CLI
  url: cli/backblaze-cli.yml
- group: auth
  href: https://artifacts.apis.io/backblaze/security/backblaze-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/backblaze-trust-center.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/backblaze/overview
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-authorize-and-provision-bucket-workflow.yml
  title: Backblaze Authorize and Provision Bucket
  type: Arazzo
  url: arazzo/backblaze-authorize-and-provision-bucket-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-browse-bucket-files-workflow.yml
  title: Backblaze Browse Bucket Files
  type: Arazzo
  url: arazzo/backblaze-browse-bucket-files-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-cleanup-unfinished-large-files-workflow.yml
  title: Backblaze Clean Up Unfinished Large Files
  type: Arazzo
  url: arazzo/backblaze-cleanup-unfinished-large-files-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-configure-bucket-notifications-workflow.yml
  title: Backblaze Configure Bucket Event Notifications
  type: Arazzo
  url: arazzo/backblaze-configure-bucket-notifications-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-copy-file-into-bucket-workflow.yml
  title: Backblaze Copy a File Into Another Bucket
  type: Arazzo
  url: arazzo/backblaze-copy-file-into-bucket-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-create-application-key-workflow.yml
  title: Backblaze Create Scoped Application Key
  type: Arazzo
  url: arazzo/backblaze-create-application-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-large-file-upload-workflow.yml
  title: Backblaze Large File Multi-Part Upload
  type: Arazzo
  url: arazzo/backblaze-large-file-upload-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-provision-bucket-and-upload-workflow.yml
  title: Backblaze Provision Bucket and Upload First File
  type: Arazzo
  url: arazzo/backblaze-provision-bucket-and-upload-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-purge-file-versions-workflow.yml
  title: Backblaze Purge a File's Versions
  type: Arazzo
  url: arazzo/backblaze-purge-file-versions-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-rotate-application-key-workflow.yml
  title: Backblaze Rotate Application Key
  type: Arazzo
  url: arazzo/backblaze-rotate-application-key-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-share-private-files-workflow.yml
  title: Backblaze Share Private Files
  type: Arazzo
  url: arazzo/backblaze-share-private-files-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-teardown-bucket-workflow.yml
  title: Backblaze Tear Down a Bucket
  type: Arazzo
  url: arazzo/backblaze-teardown-bucket-workflow.yml
- group: design
  href: https://artifacts.apis.io/backblaze/arazzo/backblaze-upload-file-workflow.yml
  title: Backblaze Upload a File
  type: Arazzo
  url: arazzo/backblaze-upload-file-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/backblaze
- group: company
  title: ''
  type: Website
  url: https://www.backblaze.com
- group: start
  title: ''
  type: Portal
  url: https://www.backblaze.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.backblaze.com/apidocs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.backblaze.com/docs/cloud-storage-native-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.backblaze.com/cloud-storage/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.backblaze.com/b2/sign-up.html
- group: company
  title: ''
  type: Blog
  url: https://www.backblaze.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.backblaze.com
- group: operate
  title: ''
  type: Support
  url: https://help.backblaze.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backblaze.com/company/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Backblaze
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Backblaze/b2-sdk-python
- group: build
  title: Python SDK (B2 CLI & SDK)
  type: SDKs
  url: https://pypi.org/project/b2/
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/Backblaze/b2-sdk-java
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/Backblaze/blazer
- group: build
  title: B2 Command Line Tool
  type: CLI
  url: https://github.com/Backblaze/B2_Command_Line_Tool
- group: build
  title: Terraform Provider
  type: Tools
  url: https://github.com/Backblaze/terraform-provider-b2
- group: design
  href: https://artifacts.apis.io/backblaze/rules/backblaze-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/backblaze-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/backblaze/vocabulary/backblaze-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/backblaze-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.backblaze.com/cloud-backup/personal/landing/podcast/marketplace
- group: agent
  title: MCP Server Source
  type: MCPServer
  url: https://github.com/backblaze-labs/b2-mcp
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://www.backblaze.com/blog/introducing-the-backblaze-b2-mcp-server/
- group: other
  href: https://artifacts.apis.io/backblaze/privacy/backblaze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backblaze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backblaze/compliance/backblaze-compliance.yml
  title: ''
  type: Attestations
  url: compliance/backblaze-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/backblaze-labs/claude-skill-b2-cloud-storage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/backblaze-labs/genblaze
created: '2025-03-01'
description: Backblaze is a cloud storage and data backup provider offering B2 Cloud Storage - a low-cost, S3-compatible object storage service. Backblaze provides both a native B2 API and an S3-compatible API, enabling developers to build applications that store unlimited data at a fraction of major cloud provider costs. Features include file versioning, lifecycle rules, event notifications, object lock, cross-region replication, and a Cloudflare bandwidth alliance for zero-egress CDN delivery.
examples:
- key_count: 4
  name: B2 Native Api Allowed Capabilities Example
  slug: b2-native-api-allowed-capabilities-example
- key_count: 1
  name: B2 Native Api Api Info Example
  slug: b2-native-api-api-info-example
- key_count: 8
  name: B2 Native Api Application Key Example
  slug: b2-native-api-application-key-example
- key_count: 4
  name: B2 Native Api Authorize Account Response Example
  slug: b2-native-api-authorize-account-response-example
- key_count: 8
  name: B2 Native Api Bucket Example
  slug: b2-native-api-bucket-example
- key_count: 2
  name: B2 Native Api Bucket Notification Rules Response Example
  slug: b2-native-api-bucket-notification-rules-response-example
- key_count: 1
  name: B2 Native Api Cancel Large File Request Example
  slug: b2-native-api-cancel-large-file-request-example
- key_count: 4
  name: B2 Native Api Cancel Large File Response Example
  slug: b2-native-api-cancel-large-file-response-example
- key_count: 5
  name: B2 Native Api Copy File Request Example
  slug: b2-native-api-copy-file-request-example
- key_count: 6
  name: B2 Native Api Create Bucket Request Example
  slug: b2-native-api-create-bucket-request-example
- key_count: 6
  name: B2 Native Api Create Key Request Example
  slug: b2-native-api-create-key-request-example
- key_count: 2
  name: B2 Native Api Delete Bucket Request Example
  slug: b2-native-api-delete-bucket-request-example
- key_count: 3
  name: B2 Native Api Delete File Version Request Example
  slug: b2-native-api-delete-file-version-request-example
- key_count: 2
  name: B2 Native Api Delete File Version Response Example
  slug: b2-native-api-delete-file-version-response-example
- key_count: 1
  name: B2 Native Api Delete Key Request Example
  slug: b2-native-api-delete-key-request-example
- key_count: 10
  name: B2 Native Api File Info Example
  slug: b2-native-api-file-info-example
- key_count: 2
  name: B2 Native Api Finish Large File Request Example
  slug: b2-native-api-finish-large-file-request-example
- key_count: 1
  name: B2 Native Api Get Bucket Notification Rules Request Example
  slug: b2-native-api-get-bucket-notification-rules-request-example
- key_count: 3
  name: B2 Native Api Get Download Authorization Request Example
  slug: b2-native-api-get-download-authorization-request-example
- key_count: 3
  name: B2 Native Api Get Download Authorization Response Example
  slug: b2-native-api-get-download-authorization-response-example
- key_count: 1
  name: B2 Native Api Get File Info Request Example
  slug: b2-native-api-get-file-info-request-example
- key_count: 1
  name: B2 Native Api Get Upload Part Url Request Example
  slug: b2-native-api-get-upload-part-url-request-example
- key_count: 3
  name: B2 Native Api Get Upload Part Url Response Example
  slug: b2-native-api-get-upload-part-url-response-example
- key_count: 1
  name: B2 Native Api Get Upload Url Request Example
  slug: b2-native-api-get-upload-url-request-example
- key_count: 3
  name: B2 Native Api Get Upload Url Response Example
  slug: b2-native-api-get-upload-url-response-example
- key_count: 2
  name: B2 Native Api Hide File Request Example
  slug: b2-native-api-hide-file-request-example
- key_count: 4
  name: B2 Native Api List Buckets Request Example
  slug: b2-native-api-list-buckets-request-example
- key_count: 1
  name: B2 Native Api List Buckets Response Example
  slug: b2-native-api-list-buckets-response-example
- key_count: 5
  name: B2 Native Api List File Names Request Example
  slug: b2-native-api-list-file-names-request-example
- key_count: 2
  name: B2 Native Api List File Names Response Example
  slug: b2-native-api-list-file-names-response-example
- key_count: 6
  name: B2 Native Api List File Versions Request Example
  slug: b2-native-api-list-file-versions-request-example
- key_count: 3
  name: B2 Native Api List File Versions Response Example
  slug: b2-native-api-list-file-versions-response-example
- key_count: 3
  name: B2 Native Api List Keys Request Example
  slug: b2-native-api-list-keys-request-example
- key_count: 2
  name: B2 Native Api List Keys Response Example
  slug: b2-native-api-list-keys-response-example
- key_count: 3
  name: B2 Native Api List Parts Request Example
  slug: b2-native-api-list-parts-request-example
- key_count: 2
  name: B2 Native Api List Parts Response Example
  slug: b2-native-api-list-parts-response-example
- key_count: 4
  name: B2 Native Api List Unfinished Large Files Request Example
  slug: b2-native-api-list-unfinished-large-files-request-example
- key_count: 2
  name: B2 Native Api List Unfinished Large Files Response Example
  slug: b2-native-api-list-unfinished-large-files-response-example
- key_count: 4
  name: B2 Native Api Notification Rule Example
  slug: b2-native-api-notification-rule-example
- key_count: 2
  name: B2 Native Api Set Bucket Notification Rules Request Example
  slug: b2-native-api-set-bucket-notification-rules-request-example
- key_count: 5
  name: B2 Native Api Start Large File Request Example
  slug: b2-native-api-start-large-file-request-example
- key_count: 7
  name: B2 Native Api Update Bucket Request Example
  slug: b2-native-api-update-bucket-request-example
features:
- description: Store and retrieve any amount of data with a simple flat namespace and unique file IDs.
  name: Object Storage
- description: Use existing S3 tools and libraries without modification via the S3-compatible API endpoint.
  name: S3-Compatible API
- description: Upload files larger than 5GB using the multi-part upload API (b2_start_large_file / b2_upload_part / b2_finish_large_file).
  name: Large File Multi-Part Upload
- description: Create and manage scoped application keys with per-bucket and per-prefix restrictions.
  name: Application Key Management
- description: Automatically delete or hide files after a specified number of days using lifecycle rules.
  name: Lifecycle Rules
- description: Keep multiple versions of files; older versions are preserved and accessible by file ID.
  name: File Versioning
- description: Configure webhook-based event notifications when objects are created, modified, or deleted.
  name: Event Notifications
- description: Protect files from deletion or modification for a specified retention period using object lock.
  name: Object Lock
- description: Replicate buckets to other regions or accounts for disaster recovery and data locality.
  name: Cross-Region Replication
- description: Encrypt data at rest using Backblaze-managed or customer-managed keys.
  name: Server-Side Encryption
- description: Zero egress fees when serving B2 data through Cloudflare CDN.
  name: Cloudflare Bandwidth Alliance
finops:
- has_sources: true
  method: derived
  name: Backblaze Finops
  primary_unit: tb
  service_category: ''
  slug: backblaze-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/backblaze.png
integrations:
- description: Zero egress bandwidth alliance for CDN delivery of B2 content.
  name: Cloudflare
- description: Popular Mac and Windows backup application with native B2 support.
  name: Arq Backup
- description: Synology NAS Hyper Backup integration for cloud backup.
  name: Synology
- description: Enterprise backup and replication solution with B2 support.
  name: Veeam
- description: Managed backup service with native B2 storage support.
  name: MSP360
- description: Infrastructure as code support via the official Terraform provider.
  name: Terraform
- description: Command-line sync tool with native B2 Native and S3-compatible API support.
  name: rclone
json_schemas:
- name: AllowedCapabilities
  property_count: 4
  slug: b2-native-api-allowed-capabilities
- name: ApiInfo
  property_count: 1
  slug: b2-native-api-api-info
- name: ApplicationKey
  property_count: 8
  slug: b2-native-api-application-key
- name: AuthorizeAccountResponse
  property_count: 4
  slug: b2-native-api-authorize-account-response
- name: BucketNotificationRulesResponse
  property_count: 2
  slug: b2-native-api-bucket-notification-rules-response
- name: Bucket
  property_count: 8
  slug: b2-native-api-bucket
- name: CancelLargeFileRequest
  property_count: 1
  slug: b2-native-api-cancel-large-file-request
- name: CancelLargeFileResponse
  property_count: 4
  slug: b2-native-api-cancel-large-file-response
- name: CopyFileRequest
  property_count: 5
  slug: b2-native-api-copy-file-request
- name: CreateBucketRequest
  property_count: 6
  slug: b2-native-api-create-bucket-request
- name: CreateKeyRequest
  property_count: 6
  slug: b2-native-api-create-key-request
- name: DeleteBucketRequest
  property_count: 2
  slug: b2-native-api-delete-bucket-request
- name: DeleteFileVersionRequest
  property_count: 3
  slug: b2-native-api-delete-file-version-request
- name: DeleteFileVersionResponse
  property_count: 2
  slug: b2-native-api-delete-file-version-response
- name: DeleteKeyRequest
  property_count: 1
  slug: b2-native-api-delete-key-request
- name: FileInfo
  property_count: 10
  slug: b2-native-api-file-info
- name: FinishLargeFileRequest
  property_count: 2
  slug: b2-native-api-finish-large-file-request
- name: GetBucketNotificationRulesRequest
  property_count: 1
  slug: b2-native-api-get-bucket-notification-rules-request
- name: GetDownloadAuthorizationRequest
  property_count: 3
  slug: b2-native-api-get-download-authorization-request
- name: GetDownloadAuthorizationResponse
  property_count: 3
  slug: b2-native-api-get-download-authorization-response
- name: GetFileInfoRequest
  property_count: 1
  slug: b2-native-api-get-file-info-request
- name: GetUploadPartUrlRequest
  property_count: 1
  slug: b2-native-api-get-upload-part-url-request
- name: GetUploadPartUrlResponse
  property_count: 3
  slug: b2-native-api-get-upload-part-url-response
- name: GetUploadUrlRequest
  property_count: 1
  slug: b2-native-api-get-upload-url-request
- name: GetUploadUrlResponse
  property_count: 3
  slug: b2-native-api-get-upload-url-response
- name: HideFileRequest
  property_count: 2
  slug: b2-native-api-hide-file-request
- name: ListBucketsRequest
  property_count: 4
  slug: b2-native-api-list-buckets-request
- name: ListBucketsResponse
  property_count: 1
  slug: b2-native-api-list-buckets-response
- name: ListFileNamesRequest
  property_count: 5
  slug: b2-native-api-list-file-names-request
- name: ListFileNamesResponse
  property_count: 2
  slug: b2-native-api-list-file-names-response
- name: ListFileVersionsRequest
  property_count: 6
  slug: b2-native-api-list-file-versions-request
- name: ListFileVersionsResponse
  property_count: 3
  slug: b2-native-api-list-file-versions-response
- name: ListKeysRequest
  property_count: 3
  slug: b2-native-api-list-keys-request
- name: ListKeysResponse
  property_count: 2
  slug: b2-native-api-list-keys-response
- name: ListPartsRequest
  property_count: 3
  slug: b2-native-api-list-parts-request
- name: ListPartsResponse
  property_count: 2
  slug: b2-native-api-list-parts-response
- name: ListUnfinishedLargeFilesRequest
  property_count: 4
  slug: b2-native-api-list-unfinished-large-files-request
- name: ListUnfinishedLargeFilesResponse
  property_count: 2
  slug: b2-native-api-list-unfinished-large-files-response
- name: NotificationRule
  property_count: 4
  slug: b2-native-api-notification-rule
- name: SetBucketNotificationRulesRequest
  property_count: 2
  slug: b2-native-api-set-bucket-notification-rules-request
- name: StartLargeFileRequest
  property_count: 5
  slug: b2-native-api-start-large-file-request
- name: UpdateBucketRequest
  property_count: 7
  slug: b2-native-api-update-bucket-request
- name: ApplicationKey
  property_count: 8
  slug: backblaze-application-key
- name: AuthorizeAccountResponse
  property_count: 4
  slug: backblaze-authorize-account-response
- name: BucketNotificationRulesResponse
  property_count: 2
  slug: backblaze-bucket-notification-rules-response
- name: Bucket
  property_count: 8
  slug: backblaze-bucket
- name: CopyFileRequest
  property_count: 5
  slug: backblaze-copy-file-request
- name: CreateBucketRequest
  property_count: 6
  slug: backblaze-create-bucket-request
- name: CreateKeyRequest
  property_count: 6
  slug: backblaze-create-key-request
- name: DeleteBucketRequest
  property_count: 2
  slug: backblaze-delete-bucket-request
- name: DeleteFileVersionRequest
  property_count: 3
  slug: backblaze-delete-file-version-request
- name: DeleteKeyRequest
  property_count: 1
  slug: backblaze-delete-key-request
- name: FileInfo
  property_count: 10
  slug: backblaze-file-info
- name: FinishLargeFileRequest
  property_count: 2
  slug: backblaze-finish-large-file-request
- name: GetBucketNotificationRulesRequest
  property_count: 1
  slug: backblaze-get-bucket-notification-rules-request
- name: GetDownloadAuthorizationRequest
  property_count: 3
  slug: backblaze-get-download-authorization-request
- name: GetDownloadAuthorizationResponse
  property_count: 3
  slug: backblaze-get-download-authorization-response
- name: GetUploadPartUrlResponse
  property_count: 3
  slug: backblaze-get-upload-part-url-response
- name: GetUploadUrlResponse
  property_count: 3
  slug: backblaze-get-upload-url-response
- name: ListBucketsRequest
  property_count: 4
  slug: backblaze-list-buckets-request
- name: ListBucketsResponse
  property_count: 1
  slug: backblaze-list-buckets-response
- name: ListFileNamesRequest
  property_count: 5
  slug: backblaze-list-file-names-request
- name: ListFileVersionsRequest
  property_count: 6
  slug: backblaze-list-file-versions-request
- name: ListKeysRequest
  property_count: 3
  slug: backblaze-list-keys-request
- name: ListKeysResponse
  property_count: 2
  slug: backblaze-list-keys-response
- name: ListPartsRequest
  property_count: 3
  slug: backblaze-list-parts-request
- name: ListPartsResponse
  property_count: 2
  slug: backblaze-list-parts-response
- name: SetBucketNotificationRulesRequest
  property_count: 2
  slug: backblaze-set-bucket-notification-rules-request
- name: StartLargeFileRequest
  property_count: 5
  slug: backblaze-start-large-file-request
- name: UpdateBucketRequest
  property_count: 7
  slug: backblaze-update-bucket-request
json_structures:
- name: B2 Native Api Allowed Capabilities Structure
  property_count: 4
  slug: b2-native-api-allowed-capabilities-structure
- name: B2 Native Api Api Info Structure
  property_count: 1
  slug: b2-native-api-api-info-structure
- name: B2 Native Api Application Key Structure
  property_count: 8
  slug: b2-native-api-application-key-structure
- name: B2 Native Api Authorize Account Response Structure
  property_count: 4
  slug: b2-native-api-authorize-account-response-structure
- name: B2 Native Api Bucket Notification Rules Response Structure
  property_count: 2
  slug: b2-native-api-bucket-notification-rules-response-structure
- name: B2 Native Api Bucket Structure
  property_count: 8
  slug: b2-native-api-bucket-structure
- name: B2 Native Api Cancel Large File Request Structure
  property_count: 1
  slug: b2-native-api-cancel-large-file-request-structure
- name: B2 Native Api Cancel Large File Response Structure
  property_count: 4
  slug: b2-native-api-cancel-large-file-response-structure
- name: B2 Native Api Copy File Request Structure
  property_count: 5
  slug: b2-native-api-copy-file-request-structure
- name: B2 Native Api Create Bucket Request Structure
  property_count: 6
  slug: b2-native-api-create-bucket-request-structure
- name: B2 Native Api Create Key Request Structure
  property_count: 6
  slug: b2-native-api-create-key-request-structure
- name: B2 Native Api Delete Bucket Request Structure
  property_count: 2
  slug: b2-native-api-delete-bucket-request-structure
- name: B2 Native Api Delete File Version Request Structure
  property_count: 3
  slug: b2-native-api-delete-file-version-request-structure
- name: B2 Native Api Delete File Version Response Structure
  property_count: 2
  slug: b2-native-api-delete-file-version-response-structure
- name: B2 Native Api Delete Key Request Structure
  property_count: 1
  slug: b2-native-api-delete-key-request-structure
- name: B2 Native Api File Info Structure
  property_count: 10
  slug: b2-native-api-file-info-structure
- name: B2 Native Api Finish Large File Request Structure
  property_count: 2
  slug: b2-native-api-finish-large-file-request-structure
- name: B2 Native Api Get Bucket Notification Rules Request Structure
  property_count: 1
  slug: b2-native-api-get-bucket-notification-rules-request-structure
- name: B2 Native Api Get Download Authorization Request Structure
  property_count: 3
  slug: b2-native-api-get-download-authorization-request-structure
- name: B2 Native Api Get Download Authorization Response Structure
  property_count: 3
  slug: b2-native-api-get-download-authorization-response-structure
- name: B2 Native Api Get File Info Request Structure
  property_count: 1
  slug: b2-native-api-get-file-info-request-structure
- name: B2 Native Api Get Upload Part Url Request Structure
  property_count: 1
  slug: b2-native-api-get-upload-part-url-request-structure
- name: B2 Native Api Get Upload Part Url Response Structure
  property_count: 3
  slug: b2-native-api-get-upload-part-url-response-structure
- name: B2 Native Api Get Upload Url Request Structure
  property_count: 1
  slug: b2-native-api-get-upload-url-request-structure
- name: B2 Native Api Get Upload Url Response Structure
  property_count: 3
  slug: b2-native-api-get-upload-url-response-structure
- name: B2 Native Api Hide File Request Structure
  property_count: 2
  slug: b2-native-api-hide-file-request-structure
- name: B2 Native Api List Buckets Request Structure
  property_count: 4
  slug: b2-native-api-list-buckets-request-structure
- name: B2 Native Api List Buckets Response Structure
  property_count: 1
  slug: b2-native-api-list-buckets-response-structure
- name: B2 Native Api List File Names Request Structure
  property_count: 5
  slug: b2-native-api-list-file-names-request-structure
- name: B2 Native Api List File Names Response Structure
  property_count: 2
  slug: b2-native-api-list-file-names-response-structure
- name: B2 Native Api List File Versions Request Structure
  property_count: 6
  slug: b2-native-api-list-file-versions-request-structure
- name: B2 Native Api List File Versions Response Structure
  property_count: 3
  slug: b2-native-api-list-file-versions-response-structure
- name: B2 Native Api List Keys Request Structure
  property_count: 3
  slug: b2-native-api-list-keys-request-structure
- name: B2 Native Api List Keys Response Structure
  property_count: 2
  slug: b2-native-api-list-keys-response-structure
- name: B2 Native Api List Parts Request Structure
  property_count: 3
  slug: b2-native-api-list-parts-request-structure
- name: B2 Native Api List Parts Response Structure
  property_count: 2
  slug: b2-native-api-list-parts-response-structure
- name: B2 Native Api List Unfinished Large Files Request Structure
  property_count: 4
  slug: b2-native-api-list-unfinished-large-files-request-structure
- name: B2 Native Api List Unfinished Large Files Response Structure
  property_count: 2
  slug: b2-native-api-list-unfinished-large-files-response-structure
- name: B2 Native Api Notification Rule Structure
  property_count: 4
  slug: b2-native-api-notification-rule-structure
- name: B2 Native Api Set Bucket Notification Rules Request Structure
  property_count: 2
  slug: b2-native-api-set-bucket-notification-rules-request-structure
- name: B2 Native Api Start Large File Request Structure
  property_count: 5
  slug: b2-native-api-start-large-file-request-structure
- name: B2 Native Api Update Bucket Request Structure
  property_count: 7
  slug: b2-native-api-update-bucket-request-structure
jsonld:
- class_count: 42
  name: Backblaze B2 Context
  property_count: 68
  slug: backblaze-b2-context
- class_count: 43
  name: Backblaze Context
  property_count: 63
  slug: backblaze-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server Source
  slug: mcp-server-source
modified: '2026-09-13'
name: Backblaze
nav: Providers
network: true
overview: 'Backblaze is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Application Keys API, Authorization API, Buckets API, and 4 more. Tagged areas include Cloud Storage, Object Storage, Storage, Backup, and Artificial Intelligence.


  The Backblaze catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Backblaze''s developer surface includes API reference, signup flow, authentication, changelog, CLI, developer portal, documentation, and 72 more developer resources.'
plans:
- name: Backblaze Plans Pricing
  plan_count: 2
  slug: backblaze-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Backblaze Rate Limits
  slug: backblaze-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Backblaze — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: backblaze-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Backblaze API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 3
  slug: backblaze-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Backblaze API Rules
  rule_count: 36
  severity_counts:
    error: 12
    hint: 0
    info: 8
    warn: 16
  slug: backblaze-spectral-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.81
  coverage:
    artifact_dirs: 47
    catalog_earned: 78.0
    catalog_earned_first_party: 8.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 33.1
    developer_ergonomics: 88.8
    discoverability: 71.4
    operational_transparency: 50.0
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/backblaze/backblaze-2026-07-25T202216.png
security:
- kind: authentication
  name: Backblaze Authentication
  slug: backblaze-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Backblaze Domain Security
  slug: backblaze-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Backblaze Trust Center
  slug: backblaze-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA, GDPR, UK GDPR, CCPA/CPRA, PCI-DSS, GovRAMP, TX-RAMP, HECVAT, TPN (Trusted Partner Network) Blue Shield, VPAT (Section 508), Internet2 Cloud Scorecard
skill_count: 1
skills:
- name: backblaze-authorize-and-get-download-authorization
  slug: backblaze-authorize-and-get-download-authorization
  url: https://artifacts.apis.io/backblaze/skills/backblaze-authorize-and-get-download-authorization.md
slug: backblaze
tags:
- Cloud Storage
- Object Storage
- Storage
- Backup
- Artificial Intelligence
- S3 Compatible
- Media
- Enterprise
use_cases:
- description: Store application data, user-uploaded content, and media files in the cloud.
  name: Application Data Storage
- description: Use Backblaze B2 as the storage backend for backup tools like Arq, MSP360, and Veeam.
  name: Backup and Disaster Recovery
- description: Host images, videos, and other media files and serve them via CDN integration.
  name: Media Hosting and Delivery
- description: Store infrequently accessed archival data at low cost with lifecycle-based management.
  name: Archival Storage
- description: Migrate data from S3 or other cloud storage providers using the S3-compatible API.
  name: Data Migration
- description: Store build artifacts, logs, and deployment packages in B2 buckets.
  name: CI/CD Artifact Storage
website: https://www.backblaze.com
---
