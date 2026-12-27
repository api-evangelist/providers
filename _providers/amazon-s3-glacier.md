---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Amazon S3 Glacier Agentic Access
  operation_count: 33
  slug: amazon-s3-glacier-agentic-access
  summary_line: 33 operations · 20 acting
api_count: 7
apis:
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The Vaults API from Amazon S3 Glacier — 4 operation(s) for vaults.
  name: Amazon S3 Glacier Vaults API
  phrasing_intents:
  - id: CreateVault
    intent: Create a vault
    question: How do I create a new vault for storing archives?
  - id: DeleteVault
    intent: Delete a vault
    question: How do I delete a vault that is no longer needed?
  - id: DescribeVault
    intent: Get a vault's details
    question: What is the ARN and creation date of a vault?
  - id: ListVaults
    intent: List my vaults
    question: Which vaults do I own in this region?
  - id: UploadArchive
    intent: Upload an archive to a vault
    question: How do I upload a file to a vault so it can be archived?
  - id: InitiateJob
    intent: Start a vault job
    question: How do I retrieve an archive from a vault?
  - id: ListJobs
    intent: List jobs on a vault
    question: What jobs are running or have finished on a vault?
  phrasing_ops: 7
  slug: amazon-s3-glacier-vaults-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Access Policy API from Amazon S3 Glacier — 1 operation(s) for s3 glacier access policy.
  name: Amazon S3 Glacier S3 Glacier Access Policy API
  phrasing_intents:
  - id: DeleteVaultAccessPolicy
    intent: Delete a vault's access policy
    question: How do I remove the access policy from a vault?
  - id: GetVaultAccessPolicy
    intent: Get a vault's access policy
    question: What access policy is set on my Glacier vault?
  - id: SetVaultAccessPolicy
    intent: Set a vault's access policy
    question: How do I restrict who can access a Glacier vault?
  phrasing_ops: 3
  slug: amazon-s3-glacier-access-policy-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Lock Policy API from Amazon S3 Glacier — 2 operation(s) for s3 glacier lock policy.
  name: Amazon S3 Glacier S3 Glacier Lock Policy API
  phrasing_intents:
  - id: AbortVaultLock
    intent: Abort a vault lock in progress
    question: Can I stop the vault locking process before it completes?
  - id: GetVaultLock
    intent: Get a vault's lock policy and state
    question: Is my vault currently locked, and when does its lock expire?
  - id: InitiateVaultLock
    intent: Start locking a vault
    question: How do I put a vault into a locked state?
  - id: CompleteVaultLock
    intent: Complete a vault lock
    question: How do I finish locking a vault once its policy is set?
  phrasing_ops: 4
  slug: amazon-s3-glacier-lock-policy-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Multipart Uploads API from Amazon S3 Glacier — 2 operation(s) for s3 glacier multipart uploads.
  name: Amazon S3 Glacier S3 Glacier Multipart Uploads API
  phrasing_intents:
  - id: AbortMultipartUpload
    intent: Abort an in-progress multipart upload
    question: How do I cancel a multipart upload that hasn't finished?
  - id: CompleteMultipartUpload
    intent: Complete a multipart upload
    question: How do I finish a multipart upload and save the archive?
  - id: ListParts
    intent: List parts of an in-progress multipart upload
    question: Which parts have been uploaded so far in a multipart upload?
  - id: UploadMultipartPart
    intent: Upload a part of an archive
    question: How do I upload a part of an archive in a multipart upload?
  - id: InitiateMultipartUpload
    intent: Start a multipart upload
    question: How do I start uploading an archive in parts?
  - id: ListMultipartUploads
    intent: List in-progress multipart uploads
    question: Which multipart uploads are still in progress in a vault?
  phrasing_ops: 6
  slug: amazon-s3-glacier-multipart-uploads-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Notification Configuration API from Amazon S3 Glacier — 1 operation(s) for s3 glacier notification configuration.
  name: Amazon S3 Glacier S3 Glacier Notification Configuration API
  phrasing_intents:
  - id: DeleteVaultNotifications
    intent: Delete a vault's notification configuration
    question: How do I stop notifications from a vault?
  - id: GetVaultNotifications
    intent: Get a vault's notification configuration
    question: Which SNS topic and events is a vault configured to notify on?
  - id: SetVaultNotifications
    intent: Configure notifications for a vault
    question: How do I get an SNS topic notified when archives are archived or deleted?
  phrasing_ops: 3
  slug: amazon-s3-glacier-notification-configuration-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Operations API from Amazon S3 Glacier — 5 operation(s) for s3 glacier operations.
  name: Amazon S3 Glacier S3 Glacier Operations API
  phrasing_intents:
  - id: DeleteArchive
    intent: Delete an archive from a vault
    question: How do I permanently remove an archive from a Glacier vault?
  - id: DescribeJob
    intent: Check the status of a vault job
    question: Has my archive retrieval or inventory job finished?
  - id: GetDataRetrievalPolicy
    intent: Get the data retrieval policy
    question: What data retrieval policy is set for my account?
  - id: SetDataRetrievalPolicy
    intent: Set the data retrieval policy
    question: How do I change the daily data retrieval limit for my account?
  - id: GetJobOutput
    intent: Download the output of a vault job
    question: How do I download the archive or inventory from a completed job?
  - id: ListProvisionedCapacity
    intent: List provisioned capacity units
    question: Which provisioned capacity units are reserved for my account?
  - id: PurchaseProvisionedCapacity
    intent: Purchase provisioned capacity
    question: How do I buy a provisioned capacity unit for faster retrievals?
  phrasing_ops: 7
  slug: amazon-s3-glacier-operations-api
- baseURL: https://glacier.amazonaws.com
  baseurl_source: declared
  description: The S3 Glacier Tags API from Amazon S3 Glacier — 3 operation(s) for s3 glacier tags.
  name: Amazon S3 Glacier S3 Glacier Tags API
  phrasing_intents:
  - id: AddTagsToVault
    intent: Tag a Glacier vault
    question: How do I tag a Glacier vault with a key and value?
  - id: ListTagsForVault
    intent: List tags on a Glacier vault
    question: Which tags are attached to a Glacier vault?
  - id: RemoveTagsFromVault
    intent: Remove tags from a Glacier vault
    question: How do I remove tags from a Glacier vault?
  phrasing_ops: 3
  slug: amazon-s3-glacier-tags-api
artifact_total: 76
collections:
- collection_type: postman
  name: Amazon S3 Glacier REST Vaults API
  slug: postman-amazon-s3-glacier-vaults-api
- collection_type: open
  name: Amazon S3 Glacier REST API
  slug: open-amazon-s3-glacier-api
- collection_type: open
  name: Amazon S3 Glacier REST Vaults API
  slug: open-amazon-s3-glacier-vaults-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/rules/amazon-s3-glacier-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-glacier-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/rules/amazon-s3-glacier-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-glacier-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/rules/amazon-s3-glacier-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-s3-glacier-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/vocabulary/amazon-s3-glacier-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-s3-glacier-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3-glacier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/data-model/amazon-s3-glacier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-s3-glacier-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/cli/amazon-s3-glacier-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-s3-glacier-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/conventions/amazon-s3-glacier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-s3-glacier-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/amazonglacier/latest/dev/introduction.html
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/lifecycle/amazon-s3-glacier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-s3-glacier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/errors/amazon-s3-glacier-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-s3-glacier-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/errors/amazon-s3-glacier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-s3-glacier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/conformance/amazon-s3-glacier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-s3-glacier-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-s3-glacier/llms/amazon-s3-glacier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-s3-glacier-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-s3-glacier/well-known/amazon-s3-glacier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-s3-glacier-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-s3-glacier/well-known/amazon-s3-glacier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-s3-glacier-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3-glacier/hosts/amazon-s3-glacier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-s3-glacier-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3-glacier/vendors/amazon-s3-glacier-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-s3-glacier-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/packages/amazon-s3-glacier-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-s3-glacier-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/packages/amazon-s3-glacier-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-s3-glacier-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-s3-glacier/plans/amazon-s3-glacier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-s3-glacier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-s3-glacier/rate-limits/amazon-s3-glacier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-s3-glacier-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-s3-glacier/finops/amazon-s3-glacier-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-s3-glacier-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3-glacier/capabilities/amazon-s3-glacier-capability-edges.yml
  title: Amazon S3 Glacier Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-s3-glacier-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/s3/storage-classes/glacier/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-s3-glacier/overview
- group: agent
  href: https://artifacts.apis.io/amazon-s3-glacier/agentic-access/amazon-s3-glacier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-s3-glacier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3-glacier/security/amazon-s3-glacier-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-s3-glacier-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3-glacier/security/amazon-s3-glacier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-s3-glacier-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3-glacier/security/amazon-s3-glacier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-s3-glacier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-s3-glacier/authentication/amazon-s3-glacier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-s3-glacier-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/s3/storage-classes/glacier/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/amazonglacier/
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
  type: Portal
  url: https://console.aws.amazon.com/glacier/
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
  href: https://artifacts.apis.io/amazon-s3-glacier/json-ld/amazon-s3-glacier-api-describe-vault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-glacier-api-describe-vault-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-ld/amazon-s3-glacier-api-job-parameters-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-glacier-api-job-parameters-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-ld/amazon-s3-glacier-api-list-vaults-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-glacier-api-list-vaults-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-ld/amazon-s3-glacier-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-glacier-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-ld/amazon-s3-glacier-vault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-s3-glacier-vault-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/json-schema/amazon-s3-glacier-api-describe-vault-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-s3-glacier-api-describe-vault-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/json-schema/amazon-s3-glacier-api-job-parameters-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-s3-glacier-api-job-parameters-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/json-schema/amazon-s3-glacier-api-list-vaults-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-s3-glacier-api-list-vaults-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/json-schema/amazon-s3-glacier-vault-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-s3-glacier-vault-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-structure/amazon-s3-glacier-api-describe-vault-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-s3-glacier-api-describe-vault-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-structure/amazon-s3-glacier-api-job-parameters-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-s3-glacier-api-job-parameters-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-structure/amazon-s3-glacier-api-list-vaults-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-s3-glacier-api-list-vaults-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/json-structure/amazon-s3-glacier-vault-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-s3-glacier-vault-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/examples/amazon-s3-glacier-api-describe-vault-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-s3-glacier-api-describe-vault-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/examples/amazon-s3-glacier-api-job-parameters-example.json
  title: ''
  type: Examples
  url: examples/amazon-s3-glacier-api-job-parameters-example.json
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/examples/amazon-s3-glacier-api-list-vaults-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-s3-glacier-api-list-vaults-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-s3-glacier/examples/amazon-s3-glacier-vault-example.json
  title: ''
  type: Examples
  url: examples/amazon-s3-glacier-vault-example.json
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/rules/amazon-s3-glacier-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-s3-glacier-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-s3-glacier/vocabulary/amazon-s3-glacier-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-s3-glacier-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/openapi/_superseded/amazon-s3-glacier-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-s3-glacier-api-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-s3-glacier/terms/amazon-s3-glacier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-s3-glacier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3-glacier/privacy/amazon-s3-glacier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-s3-glacier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-s3-glacier/compliance/amazon-s3-glacier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-s3-glacier-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-s3-glacier/ai-preferences/amazon-s3-glacier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-s3-glacier-ai-preferences.yml
created: '2024-01-15'
description: Amazon S3 Glacier is a secure, durable, and extremely low-cost Amazon S3 storage class purpose-built for long-term data archiving and digital preservation. It provides comprehensive security and compliance capabilities that can help meet even the most stringent regulatory requirements, with retrieval options ranging from minutes to hours depending on your access needs.
examples:
- key_count: 6
  name: Amazon S3 Glacier Api Describe Vault Output Example
  slug: amazon-s3-glacier-api-describe-vault-output-example
- key_count: 6
  name: Amazon S3 Glacier Api Job Parameters Example
  slug: amazon-s3-glacier-api-job-parameters-example
- key_count: 2
  name: Amazon S3 Glacier Api List Vaults Output Example
  slug: amazon-s3-glacier-api-list-vaults-output-example
- key_count: 9
  name: Amazon S3 Glacier Vault Example
  slug: amazon-s3-glacier-vault-example
finops:
- has_sources: true
  method: derived
  name: Amazon S3 Glacier Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-s3-glacier-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AbortVaultLockInput
  property_count: 2
  slug: amazon-s3-glacier-abort-vault-lock-input
- name: AddTagsToVaultInput
  property_count: 3
  slug: amazon-s3-glacier-add-tags-to-vault-input
- name: DescribeVaultOutput
  property_count: 6
  slug: amazon-s3-glacier-api-describe-vault-output
- name: JobParameters
  property_count: 6
  slug: amazon-s3-glacier-api-job-parameters
- name: ListVaultsOutput
  property_count: 2
  slug: amazon-s3-glacier-api-list-vaults-output
- name: CompleteMultipartUploadInput
  property_count: 5
  slug: amazon-s3-glacier-complete-multipart-upload-input
- name: CompleteVaultLockInput
  property_count: 3
  slug: amazon-s3-glacier-complete-vault-lock-input
- name: CreateVaultInput
  property_count: 2
  slug: amazon-s3-glacier-create-vault-input
- name: DeleteArchiveInput
  property_count: 3
  slug: amazon-s3-glacier-delete-archive-input
- name: DeleteVaultAccessPolicyInput
  property_count: 2
  slug: amazon-s3-glacier-delete-vault-access-policy-input
- name: DeleteVaultNotificationsInput
  property_count: 2
  slug: amazon-s3-glacier-delete-vault-notifications-input
- name: DescribeJobInput
  property_count: 3
  slug: amazon-s3-glacier-describe-job-input
- name: DescribeVaultOutput
  property_count: 6
  slug: amazon-s3-glacier-describe-vault-output
- name: GetJobOutputInput
  property_count: 4
  slug: amazon-s3-glacier-get-job-output-input
- name: GetJobOutputOutput
  property_count: 7
  slug: amazon-s3-glacier-get-job-output-output
- name: GetVaultAccessPolicyInput
  property_count: 2
  slug: amazon-s3-glacier-get-vault-access-policy-input
- name: GetVaultAccessPolicyOutput
  property_count: 1
  slug: amazon-s3-glacier-get-vault-access-policy-output
- name: GetVaultLockInput
  property_count: 2
  slug: amazon-s3-glacier-get-vault-lock-input
- name: GetVaultLockOutput
  property_count: 4
  slug: amazon-s3-glacier-get-vault-lock-output
- name: GetVaultNotificationsInput
  property_count: 2
  slug: amazon-s3-glacier-get-vault-notifications-input
- name: GetVaultNotificationsOutput
  property_count: 1
  slug: amazon-s3-glacier-get-vault-notifications-output
- name: GlacierJobDescription
  property_count: 21
  slug: amazon-s3-glacier-glacier-job-description
- name: InitiateJobInput
  property_count: 3
  slug: amazon-s3-glacier-initiate-job-input
- name: InitiateMultipartUploadInput
  property_count: 4
  slug: amazon-s3-glacier-initiate-multipart-upload-input
- name: InitiateVaultLockInput
  property_count: 3
  slug: amazon-s3-glacier-initiate-vault-lock-input
- name: InitiateVaultLockOutput
  property_count: 1
  slug: amazon-s3-glacier-initiate-vault-lock-output
- name: ListJobsInput
  property_count: 6
  slug: amazon-s3-glacier-list-jobs-input
- name: ListMultipartUploadsInput
  property_count: 4
  slug: amazon-s3-glacier-list-multipart-uploads-input
- name: ListPartsInput
  property_count: 5
  slug: amazon-s3-glacier-list-parts-input
- name: ListPartsOutput
  property_count: 7
  slug: amazon-s3-glacier-list-parts-output
- name: ListTagsForVaultInput
  property_count: 2
  slug: amazon-s3-glacier-list-tags-for-vault-input
- name: ListTagsForVaultOutput
  property_count: 1
  slug: amazon-s3-glacier-list-tags-for-vault-output
- name: ListVaultsInput
  property_count: 3
  slug: amazon-s3-glacier-list-vaults-input
- name: RemoveTagsFromVaultInput
  property_count: 3
  slug: amazon-s3-glacier-remove-tags-from-vault-input
- name: SetDataRetrievalPolicyInput
  property_count: 2
  slug: amazon-s3-glacier-set-data-retrieval-policy-input
- name: SetVaultAccessPolicyInput
  property_count: 3
  slug: amazon-s3-glacier-set-vault-access-policy-input
- name: SetVaultNotificationsInput
  property_count: 3
  slug: amazon-s3-glacier-set-vault-notifications-input
- name: UploadArchiveInput
  property_count: 5
  slug: amazon-s3-glacier-upload-archive-input
- name: UploadMultipartPartInput
  property_count: 6
  slug: amazon-s3-glacier-upload-multipart-part-input
- name: Amazon S3 Glacier Vault
  property_count: 9
  slug: amazon-s3-glacier-vault
json_structures:
- name: Amazon S3 Glacier Api Describe Vault Output Structure
  property_count: 6
  slug: amazon-s3-glacier-api-describe-vault-output-structure
- name: Amazon S3 Glacier Api Job Parameters Structure
  property_count: 6
  slug: amazon-s3-glacier-api-job-parameters-structure
- name: Amazon S3 Glacier Api List Vaults Output Structure
  property_count: 2
  slug: amazon-s3-glacier-api-list-vaults-output-structure
- name: Amazon S3 Glacier Vault Structure
  property_count: 9
  slug: amazon-s3-glacier-vault-structure
jsonld:
- class_count: 1
  name: Amazon S3 Glacier Api Describe Vault Context
  property_count: 6
  slug: amazon-s3-glacier-api-describe-vault-context
- class_count: 1
  name: Amazon S3 Glacier Api Job Parameters Context
  property_count: 6
  slug: amazon-s3-glacier-api-job-parameters-context
- class_count: 1
  name: Amazon S3 Glacier Api List Vaults Context
  property_count: 2
  slug: amazon-s3-glacier-api-list-vaults-context
- class_count: 0
  name: Amazon S3 Glacier Context
  property_count: 3
  slug: amazon-s3-glacier-context
- class_count: 1
  name: Amazon S3 Glacier Vault Context
  property_count: 9
  slug: amazon-s3-glacier-vault-context
layout: provider
modified: '2026-09-16'
name: Amazon S3 Glacier
nav: Providers
network: true
overview: 'Amazon S3 Glacier is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Vaults API, S3 Glacier Access Policy API, S3 Glacier Lock Policy API, and 4 more. Tagged areas include Archives, Amazon Web Services, Backup, and Storage.


  The Amazon S3 Glacier catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon S3 Glacier''s developer surface includes CLI, sandbox, getting-started guide, authentication, developer portal, documentation, support, and 66 more developer resources.'
plans:
- name: Amazon S3 Glacier Plans Pricing
  plan_count: 9
  slug: amazon-s3-glacier-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Amazon S3 Glacier Rate Limits
  slug: amazon-s3-glacier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon S3 Glacier — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-s3-glacier-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon S3 Glacier API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: amazon-s3-glacier-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon S3 Glacier API Rules
  rule_count: 25
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 16
  slug: amazon-s3-glacier-spectral-rules
score:
  band: exemplar
  composite: 76.8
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
    base: 73.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.81
  coverage:
    artifact_dirs: 47
    catalog_earned: 81.0
    catalog_earned_first_party: 20.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 82.0
    developer_ergonomics: 72.7
    discoverability: 82.1
    operational_transparency: 54.8
  previous_composite: 76.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/amazon-s3-glacier/amazon-s3-glacier-2026-06-20T171814.png
security:
- kind: authentication
  name: Amazon S3 Glacier Authentication
  slug: amazon-s3-glacier-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon S3 Glacier Domain Security
  slug: amazon-s3-glacier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon S3 Glacier Vulnerability Disclosure
  slug: amazon-s3-glacier-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon S3 Glacier Trust Center
  slug: amazon-s3-glacier-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: retrieve-archive
  slug: amazon-s3-glacier-retrieve-archive
  url: https://artifacts.apis.io/amazon-s3-glacier/skills/amazon-s3-glacier-retrieve-archive.md
- name: upload-large-archive
  slug: amazon-s3-glacier-upload-large-archive
  url: https://artifacts.apis.io/amazon-s3-glacier/skills/amazon-s3-glacier-upload-large-archive.md
slug: amazon-s3-glacier
tags:
- Archives
- Amazon Web Services
- Backup
- Storage
website: https://aws.amazon.com/s3/storage-classes/glacier/
---
