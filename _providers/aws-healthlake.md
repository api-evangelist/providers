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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: AWS HealthLake Agentic Access
  operation_count: 26
  slug: aws-healthlake-agentic-access
  summary_line: 26 operations · 19 acting
api_count: 11
apis:
- description: Asynchronous bulk import API for loading FHIR R4 resources from Amazon S3 into a HealthLake data store. Supports starting, describing, and listing import jobs with up to 1 million files and 5 TB total
  name: AWS HealthLake FHIR Import API
  slug: aws-healthlake-fhir-import-api
- description: Asynchronous bulk export API for exporting FHIR R4 resources from a HealthLake data store to Amazon S3. Supports starting, describing, listing, and canceling export jobs, and exporting to analytics-re
  name: AWS HealthLake FHIR Export API
  slug: aws-healthlake-fhir-export-api
- description: 'Transactional FHIR R4 server endpoints for reading, writing, searching, and validating FHIR resources within a data store. Supports SMART on FHIR authorization, FHIR Bulk Data Access, US Core IG, HL7 '
  name: AWS HealthLake FHIR R4 Server API
  slug: aws-healthlake-fhir-r4-server-api
- description: API operations for adding, listing, and removing tags on HealthLake resources such as data stores. Supports up to 200 tags per resource for cost allocation and resource management.
  name: AWS HealthLake Resource Tagging API
  slug: aws-healthlake-resource-tagging-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, describing, listing, and deleting FHIR R4 data stores
  name: AWS HealthLake Datastore API
  phrasing_intents:
  - id: CreateFHIRDatastore
    intent: Create a FHIR data store
    question: How do I create a FHIR data store for storing HL7 FHIR resources?
  - id: DeleteFHIRDatastore
    intent: Delete a FHIR data store
    question: How do I delete a FHIR data store I no longer need?
  - id: DescribeFHIRDatastore
    intent: Describe a FHIR data store
    question: What are the properties of a FHIR data store?
  - id: ListFHIRDatastores
    intent: List FHIR data stores
    question: Which FHIR data stores exist in my account?
  phrasing_ops: 4
  slug: aws-healthlake-datastore-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Asynchronous bulk export operations for exporting FHIR resources to Amazon S3
  name: AWS HealthLake Export API
  phrasing_intents:
  - id: DescribeFHIRExportJob
    intent: Get a FHIR export job's status
    question: Has my FHIR export finished?
  - id: ListFHIRExportJobs
    intent: List FHIR export jobs
    question: Which FHIR export jobs have I started?
  - id: StartFHIRExportJob
    intent: Start a FHIR export
    question: How do I export FHIR data from a data store?
  phrasing_ops: 3
  slug: aws-healthlake-export-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Asynchronous bulk import operations for loading FHIR resources from Amazon S3
  name: AWS HealthLake Import API
  phrasing_intents:
  - id: DescribeFHIRImportJob
    intent: Get the status of a FHIR import job
    question: Has my FHIR import job finished?
  - id: ListFHIRImportJobs
    intent: List FHIR import jobs
    question: Which FHIR import jobs have run in my account?
  - id: StartFHIRImportJob
    intent: Import bulk FHIR data into a data store
    question: How do I bulk import FHIR data into an active HealthLake data store?
  phrasing_ops: 3
  slug: aws-healthlake-import-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Resource tagging operations for cost allocation and resource management
  name: AWS HealthLake Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a HealthLake data store
    question: Which tags are attached to my HealthLake data store?
  - id: TagResource
    intent: Add a tag to a HealthLake data store
    question: How do I label a HealthLake data store with a custom key and value?
  - id: UntagResource
    intent: Remove a tag from a HealthLake data store
    question: How do I remove a tag from a HealthLake data store?
  phrasing_ops: 3
  slug: aws-healthlake-tags-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Healthlake Data Transformation Job API from AWS HealthLake — 3 operation(s) for healthlake data transformation job.
  name: AWS HealthLake Healthlake Data Transformation Job API
  phrasing_intents:
  - id: DescribeDataTransformationJob
    intent: Describe a data transformation job
    question: What is the status and progress of a data transformation job?
  - id: ListDataTransformationJobs
    intent: List data transformation jobs
    question: Which data transformation jobs have I run?
  - id: StartDataTransformationJob
    intent: Start a data transformation job
    question: How do I convert source files from S3 into HealthLake?
  phrasing_ops: 3
  slug: aws-healthlake-data-transformation-job-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Healthlake Data Transformation Profile API from AWS HealthLake — 5 operation(s) for healthlake data transformation profile.
  name: AWS HealthLake Healthlake Data Transformation Profile API
  phrasing_intents:
  - id: CreateDataTransformationProfile
    intent: Create a data transformation profile
    question: How do I create a data transformation profile for C-CDA or CSV data?
  - id: DeleteDataTransformationProfile
    intent: Delete a data transformation profile
    question: How do I delete a data transformation profile and all its versions?
  - id: GetDataTransformationProfile
    intent: Get a data transformation profile
    question: How do I retrieve the content of a transformation profile at a specific version?
  - id: ListDataTransformationProfiles
    intent: List data transformation profiles
    question: Which data transformation profiles exist in my account?
  - id: UpdateDataTransformationProfile
    intent: Update a data transformation profile's draft
    question: How do I replace the draft version of a transformation profile?
  phrasing_ops: 5
  slug: aws-healthlake-data-transformation-profile-api
- baseURL: https://healthlake.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Healthlake Operations API from AWS HealthLake — 7 operation(s) for healthlake operations.
  name: AWS HealthLake Healthlake Operations API
  phrasing_intents:
  - id: PublishDataTransformationProfile
    intent: Publish a data transformation profile
    question: How do I promote a draft data transformation profile to a published version?
  - id: RestoreFHIRDatastore
    intent: Restore a FHIR data store from a backup
    question: How do I restore a backup-enabled FHIR data store to a point in time?
  - id: UpdateFHIRDatastore
    intent: Update a FHIR data store
    question: How do I change the name or analytics settings of an existing FHIR data store?
  - id: ListDataTransformationProfileVersions
    intent: List versions of a data transformation profile
    question: What versions exist for a data transformation profile, newest first?
  - id: TagResource
    intent: Add tags to a data store
    question: How do I tag a FHIR data store with custom key-value pairs?
  - id: UntagResource
    intent: Remove tags from a data store
    question: How do I remove tags from a FHIR data store?
  - id: UpdateProfileWithAgent
    intent: Edit a transformation profile with an agent
    question: Can I chat with an agent to customize a data transformation profile?
  phrasing_ops: 7
  slug: aws-healthlake-operations-api
artifact_total: 120
collections:
- collection_type: postman
  name: Amazon HealthLake Datastore API
  slug: postman-aws-healthlake-datastore-api
- collection_type: postman
  name: Amazon HealthLake Datastore Export API
  slug: postman-aws-healthlake-export-api
- collection_type: postman
  name: Amazon HealthLake Datastore Import API
  slug: postman-aws-healthlake-import-api
- collection_type: postman
  name: Amazon HealthLake Datastore Tags API
  slug: postman-aws-healthlake-tags-api
- collection_type: open
  name: Amazon HealthLake Datastore API
  slug: open-aws-healthlake-datastore-api
- collection_type: open
  name: Amazon HealthLake Datastore Export API
  slug: open-aws-healthlake-export-api
- collection_type: open
  name: Amazon HealthLake Datastore Import API
  slug: open-aws-healthlake-import-api
- collection_type: open
  name: Amazon HealthLake Datastore Tags API
  slug: open-aws-healthlake-tags-api
common:
- group: design
  href: https://artifacts.apis.io/aws-healthlake/rules/aws-healthlake-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-healthlake-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/rules/aws-healthlake-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-healthlake-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/json-ld/aws-healthlake-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-healthlake-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-healthlake/vocabulary/aws-healthlake-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-healthlake-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/data-model/aws-healthlake-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-healthlake-data-model.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/conventions/aws-healthlake-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aws-healthlake-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/conventions/aws-healthlake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-healthlake-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/lifecycle/aws-healthlake-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-healthlake-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/errors/aws-healthlake-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-healthlake-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-healthlake/conformance/aws-healthlake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-healthlake-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-healthlake/llms/aws-healthlake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-healthlake-llms.txt
- group: build
  href: https://artifacts.apis.io/aws-healthlake/mcp/aws-healthlake-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aws-healthlake-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aws-healthlake/mcp/aws-healthlake-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aws-healthlake-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/well-known/aws-healthlake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-healthlake-security.txt
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/well-known/aws-healthlake-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-healthlake-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-healthlake/well-known/aws-healthlake-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-healthlake-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-healthlake/hosts/aws-healthlake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-healthlake-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-healthlake/vendors/aws-healthlake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-healthlake-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-healthlake/packages/aws-healthlake-packages.yml
  title: ''
  type: Packages
  url: packages/aws-healthlake-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: other
  href: https://artifacts.apis.io/aws-healthlake/capabilities/aws-healthlake-capability-edges.yml
  title: AWS HealthLake Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-healthlake-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/aws-healthlake/overview
- group: agent
  href: https://artifacts.apis.io/aws-healthlake/agentic-access/aws-healthlake-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-healthlake-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/security/aws-healthlake-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-healthlake-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/security/aws-healthlake-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-healthlake-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/security/aws-healthlake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-healthlake-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-healthlake/authentication/aws-healthlake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-healthlake-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/healthlake/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/healthlake/latest/devguide/what-is-amazon-health-lake.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/healthlake/latest/APIReference/Welcome.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/healthlake/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/healthlake/latest/devguide/getting-started-amazon-health-lake.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/healthlake/home
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/developer/tools/
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/healthlake/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/healthlake/latest/devguide/releases.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/healthlake/latest/devguide/security-iam.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/hipaa-compliance/
- group: other
  title: ''
  type: PrivateLink
  url: https://docs.aws.amazon.com/healthlake/latest/devguide/vpc-endpoints.html
- group: commercial
  href: https://artifacts.apis.io/aws-healthlake/plans/aws-healthlake-plans.yml
  title: ''
  type: Plans
  url: plans/aws-healthlake-plans.yml
- group: operate
  href: https://artifacts.apis.io/aws-healthlake/rate-limits/aws-healthlake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-healthlake-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-healthlake/finops/aws-healthlake-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-healthlake-finops.yml
- group: company
  title: ''
  type: Partners
  url: https://aws.amazon.com/healthlake/partners/
- group: operate
  title: ''
  type: Forums
  url: https://repost.aws/tags/questions/TAFhiamjeiTUCXp3LbfpEJhw/aws-health-lake
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/publicsector/feed/
- group: other
  href: https://artifacts.apis.io/aws-healthlake/compliance/aws-healthlake-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-healthlake-compliance.yml
created: '2026-06-13'
description: Amazon HealthLake is a HIPAA-eligible, FHIR R4-compliant managed service for importing, transforming, storing, and querying health data from patients and clinical systems. It provides a transactional FHIR server with bulk import/export, medical NLP for unstructured data extraction, SMART on FHIR authorization, and integration with AWS analytics services.
examples:
- key_count: 5
  name: Createfhirdatastore
  slug: CreateFHIRDatastore
- key_count: 5
  name: Deletefhirdatastore
  slug: DeleteFHIRDatastore
- key_count: 5
  name: Describefhirdatastore
  slug: DescribeFHIRDatastore
- key_count: 5
  name: Describefhirexportjob
  slug: DescribeFHIRExportJob
- key_count: 5
  name: Describefhirimportjob
  slug: DescribeFHIRImportJob
- key_count: 5
  name: Listfhirdatastores
  slug: ListFHIRDatastores
- key_count: 5
  name: Listfhirexportjobs
  slug: ListFHIRExportJobs
- key_count: 5
  name: Listfhirimportjobs
  slug: ListFHIRImportJobs
- key_count: 5
  name: Listtagsforresource
  slug: ListTagsForResource
- key_count: 5
  name: Startfhirexportjob
  slug: StartFHIRExportJob
- key_count: 5
  name: Startfhirimportjob
  slug: StartFHIRImportJob
- key_count: 5
  name: Tagresource
  slug: TagResource
- key_count: 5
  name: Untagresource
  slug: UntagResource
finops:
- has_sources: true
  method: derived
  name: AWS HealthLake Finops
  primary_unit: hour
  service_category: ''
  slug: aws-healthlake-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-healthlake.png
json_schemas:
- name: CreateFHIRDatastoreRequest
  property_count: 7
  slug: CreateFHIRDatastoreRequest
- name: CreateFHIRDatastoreResponse
  property_count: 4
  slug: CreateFHIRDatastoreResponse
- name: DatastoreProperties
  property_count: 11
  slug: DatastoreProperties
- name: DeleteFHIRDatastoreRequest
  property_count: 1
  slug: DeleteFHIRDatastoreRequest
- name: DeleteFHIRDatastoreResponse
  property_count: 4
  slug: DeleteFHIRDatastoreResponse
- name: DescribeFHIRDatastoreRequest
  property_count: 1
  slug: DescribeFHIRDatastoreRequest
- name: DescribeFHIRDatastoreResponse
  property_count: 1
  slug: DescribeFHIRDatastoreResponse
- name: DescribeFHIRExportJobRequest
  property_count: 2
  slug: DescribeFHIRExportJobRequest
- name: DescribeFHIRExportJobResponse
  property_count: 1
  slug: DescribeFHIRExportJobResponse
- name: DescribeFHIRImportJobRequest
  property_count: 2
  slug: DescribeFHIRImportJobRequest
- name: DescribeFHIRImportJobResponse
  property_count: 1
  slug: DescribeFHIRImportJobResponse
- name: ErrorCause
  property_count: 2
  slug: ErrorCause
- name: ExportJobProperties
  property_count: 9
  slug: ExportJobProperties
- name: IdentityProviderConfiguration
  property_count: 4
  slug: IdentityProviderConfiguration
- name: ImportJobProperties
  property_count: 11
  slug: ImportJobProperties
- name: InputDataConfig
  property_count: 1
  slug: InputDataConfig
- name: KmsEncryptionConfig
  property_count: 2
  slug: KmsEncryptionConfig
- name: ListFHIRDatastoresRequest
  property_count: 3
  slug: ListFHIRDatastoresRequest
- name: ListFHIRDatastoresResponse
  property_count: 2
  slug: ListFHIRDatastoresResponse
- name: ListFHIRExportJobsRequest
  property_count: 7
  slug: ListFHIRExportJobsRequest
- name: ListFHIRExportJobsResponse
  property_count: 2
  slug: ListFHIRExportJobsResponse
- name: ListFHIRImportJobsRequest
  property_count: 7
  slug: ListFHIRImportJobsRequest
- name: ListFHIRImportJobsResponse
  property_count: 2
  slug: ListFHIRImportJobsResponse
- name: ListTagsForResourceRequest
  property_count: 1
  slug: ListTagsForResourceRequest
- name: ListTagsForResourceResponse
  property_count: 1
  slug: ListTagsForResourceResponse
- name: OutputDataConfig
  property_count: 1
  slug: OutputDataConfig
- name: PreloadDataConfig
  property_count: 1
  slug: PreloadDataConfig
- name: S3Configuration
  property_count: 2
  slug: S3Configuration
- name: SseConfiguration
  property_count: 1
  slug: SseConfiguration
- name: StartFHIRExportJobRequest
  property_count: 5
  slug: StartFHIRExportJobRequest
- name: StartFHIRExportJobResponse
  property_count: 3
  slug: StartFHIRExportJobResponse
- name: StartFHIRImportJobRequest
  property_count: 6
  slug: StartFHIRImportJobRequest
- name: StartFHIRImportJobResponse
  property_count: 3
  slug: StartFHIRImportJobResponse
- name: Tag
  property_count: 2
  slug: Tag
- name: TagResourceRequest
  property_count: 2
  slug: TagResourceRequest
- name: UntagResourceRequest
  property_count: 2
  slug: UntagResourceRequest
- name: CreateDataTransformationProfileRequest
  property_count: 7
  slug: aws-healthlake-create-data-transformation-profile-request
- name: CreateDataTransformationProfileResponse
  property_count: 6
  slug: aws-healthlake-create-data-transformation-profile-response
- name: CreateFHIRDatastoreRequest
  property_count: 11
  slug: aws-healthlake-create-fhirdatastore-request
- name: CreateFHIRDatastoreResponse
  property_count: 4
  slug: aws-healthlake-create-fhirdatastore-response
- name: DeleteFHIRDatastoreRequest
  property_count: 1
  slug: aws-healthlake-delete-fhirdatastore-request
- name: DeleteFHIRDatastoreResponse
  property_count: 4
  slug: aws-healthlake-delete-fhirdatastore-response
- name: DescribeDataTransformationJobRequest
  property_count: 1
  slug: aws-healthlake-describe-data-transformation-job-request
- name: DescribeDataTransformationJobResponse
  property_count: 1
  slug: aws-healthlake-describe-data-transformation-job-response
- name: DescribeFHIRExportJobRequest
  property_count: 2
  slug: aws-healthlake-describe-fhirexport-job-request
- name: DescribeFHIRExportJobResponse
  property_count: 1
  slug: aws-healthlake-describe-fhirexport-job-response
- name: DescribeFHIRImportJobRequest
  property_count: 2
  slug: aws-healthlake-describe-fhirimport-job-request
- name: DescribeFHIRImportJobResponse
  property_count: 1
  slug: aws-healthlake-describe-fhirimport-job-response
- name: GetDataTransformationProfileResponse
  property_count: 9
  slug: aws-healthlake-get-data-transformation-profile-response
- name: ListDataTransformationJobsRequest
  property_count: 6
  slug: aws-healthlake-list-data-transformation-jobs-request
- name: ListDataTransformationJobsResponse
  property_count: 2
  slug: aws-healthlake-list-data-transformation-jobs-response
- name: ListDataTransformationProfileVersionsRequest
  property_count: 3
  slug: aws-healthlake-list-data-transformation-profile-versions-request
- name: ListDataTransformationProfilesRequest
  property_count: 3
  slug: aws-healthlake-list-data-transformation-profiles-request
- name: ListFHIRDatastoresRequest
  property_count: 3
  slug: aws-healthlake-list-fhirdatastores-request
- name: ListFHIRDatastoresResponse
  property_count: 2
  slug: aws-healthlake-list-fhirdatastores-response
- name: ListFHIRExportJobsRequest
  property_count: 7
  slug: aws-healthlake-list-fhirexport-jobs-request
- name: ListFHIRExportJobsResponse
  property_count: 2
  slug: aws-healthlake-list-fhirexport-jobs-response
- name: ListFHIRImportJobsRequest
  property_count: 7
  slug: aws-healthlake-list-fhirimport-jobs-request
- name: ListFHIRImportJobsResponse
  property_count: 2
  slug: aws-healthlake-list-fhirimport-jobs-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: aws-healthlake-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: aws-healthlake-list-tags-for-resource-response
- name: PublishDataTransformationProfileRequest
  property_count: 4
  slug: aws-healthlake-publish-data-transformation-profile-request
- name: PublishDataTransformationProfileResponse
  property_count: 6
  slug: aws-healthlake-publish-data-transformation-profile-response
- name: RestoreFHIRDatastoreRequest
  property_count: 10
  slug: aws-healthlake-restore-fhirdatastore-request
- name: RestoreFHIRDatastoreResponse
  property_count: 4
  slug: aws-healthlake-restore-fhirdatastore-response
- name: StartDataTransformationJobRequest
  property_count: 8
  slug: aws-healthlake-start-data-transformation-job-request
- name: StartDataTransformationJobResponse
  property_count: 2
  slug: aws-healthlake-start-data-transformation-job-response
- name: StartFHIRExportJobRequest
  property_count: 5
  slug: aws-healthlake-start-fhirexport-job-request
- name: StartFHIRExportJobResponse
  property_count: 3
  slug: aws-healthlake-start-fhirexport-job-response
- name: StartFHIRImportJobRequest
  property_count: 11
  slug: aws-healthlake-start-fhirimport-job-request
- name: StartFHIRImportJobResponse
  property_count: 3
  slug: aws-healthlake-start-fhirimport-job-response
- name: UpdateDataTransformationProfileRequest
  property_count: 3
  slug: aws-healthlake-update-data-transformation-profile-request
- name: UpdateDataTransformationProfileResponse
  property_count: 5
  slug: aws-healthlake-update-data-transformation-profile-response
- name: UpdateFHIRDatastoreRequest
  property_count: 7
  slug: aws-healthlake-update-fhirdatastore-request
jsonld:
- class_count: 82
  name: Aws Healthlake Context
  property_count: 109
  slug: aws-healthlake-context
- class_count: 0
  name: context Context
  property_count: 42
  slug: context
layout: provider
mcp_servers:
- description: MCP server; 11 tools listed.
  name: AWS HealthLake MCP Server
  slug: aws-healthlake-mcp-server
modified: '2026-06-13'
name: AWS HealthLake
nav: Providers
network: true
overview: 'AWS HealthLake is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Datastore API, Export API, Import API, and 8 more. Tagged areas include Healthcare, FHIR, Health Data, Clinical Data, and HIPAA.


  The AWS HealthLake catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  AWS HealthLake''s developer surface includes support, signup flow, authentication, documentation, API reference, pricing, getting-started guide, and 47 more developer resources.'
plans:
- name: AWS HealthLake Plans
  plan_count: 12
  slug: aws-healthlake-plans
- name: AWS HealthLake Price Estimates
  plan_count: 0
  slug: aws-healthlake-price-estimates
random_paper: 19
rate_limits:
- limit_count: 33
  name: AWS HealthLake Rate Limits
  slug: aws-healthlake-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AWS HealthLake — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aws-healthlake-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: AWS HealthLake API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: aws-healthlake-rules
score:
  band: exemplar
  composite: 73.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.21
  coverage:
    artifact_dirs: 40
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 80.2
    discoverability: 88.3
    operational_transparency: 50.0
  previous_composite: 73.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aws-healthlake/aws-healthlake-2026-06-20T172758.png
security:
- kind: authentication
  name: AWS HealthLake Authentication
  slug: aws-healthlake-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS HealthLake Domain Security
  slug: aws-healthlake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS HealthLake Vulnerability Disclosure
  slug: aws-healthlake-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS HealthLake Trust Center
  slug: aws-healthlake-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-healthlake
tags:
- Healthcare
- FHIR
- Health Data
- Clinical Data
- HIPAA
- Interoperability
- Natural Language Processing
- Medical
- HL7
- Amazon Web Services
website: https://aws.amazon.com/healthlake/
---
