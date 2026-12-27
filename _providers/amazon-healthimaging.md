---
access_model:
  confidence: high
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
  - rate-limits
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
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Amazon HealthImaging Agentic Access
  operation_count: 18
  slug: amazon-healthimaging-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 5
apis:
- baseURL: https://medical-imaging.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Datastore API from Amazon HealthImaging — 10 operation(s) for datastore.
  name: Amazon HealthImaging Datastore API
  phrasing_intents:
  - id: CreateDatastore
    intent: Create a DICOM data store
    question: How do I create a new DICOM data store for storing imaging studies?
  - id: ListDatastores
    intent: List DICOM data stores
    question: Which DICOM data stores exist in my HealthImaging account?
  - id: GetDatastore
    intent: Get a DICOM data store
    question: What are the properties of a particular DICOM data store?
  - id: DeleteDatastore
    intent: Delete a DICOM data store
    question: How do I delete a DICOM data store?
  - id: CopyImageSet
    intent: Copy an image set
    question: How do I copy a DICOM image set to another data store?
  - id: DeleteImageSet
    intent: Delete an image set
    question: How do I delete a DICOM image set?
  - id: GetImageFrame
    intent: Get pixel data of an image frame
    question: How do I fetch the pixel data for one frame of a DICOM image set?
  - id: GetImageSet
    intent: Get a DICOM image set
    question: What are the properties of a DICOM image set?
  phrasing_ops: 12
  slug: amazon-healthimaging-datastore-api
- baseURL: https://medical-imaging.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon HealthImaging — 2 operation(s) for tags.
  name: Amazon HealthImaging Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a medical imaging resource
    question: What tags are attached to a DICOM store or study?
  - id: TagResource
    intent: Tag a medical imaging resource
    question: How do I add a custom tag to a DICOM store?
  - id: UntagResource
    intent: Remove tags from a medical imaging resource
    question: How do I remove a tag from a DICOM store?
  phrasing_ops: 3
  slug: amazon-healthimaging-tags-api
- baseURL: https://medical-imaging.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Get DICOM Import Job API from Amazon HealthImaging — 1 operation(s) for get dicom import job.
  name: Amazon HealthImaging Get DICOM Import Job API
  phrasing_intents:
  - id: GetDICOMImportJob
    intent: Get a DICOM import job
    question: How do I check the progress of a DICOM import job?
  phrasing_ops: 1
  slug: amazon-healthimaging-get-dicom-import-job-api
- baseURL: https://medical-imaging.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The List DICOM Import Jobs API from Amazon HealthImaging — 1 operation(s) for list dicom import jobs.
  name: Amazon HealthImaging List DICOM Import Jobs API
  phrasing_intents:
  - id: ListDICOMImportJobs
    intent: List DICOM import jobs in a data store
    question: Which DICOM import jobs have been created in my data store?
  phrasing_ops: 1
  slug: amazon-healthimaging-list-dicom-import-jobs-api
- baseURL: https://medical-imaging.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Start DICOM Import Job API from Amazon HealthImaging — 1 operation(s) for start dicom import job.
  name: Amazon HealthImaging Start DICOM Import Job API
  phrasing_intents:
  - id: StartDICOMImportJob
    intent: Import DICOM files into a data store
    question: How do I bulk import DICOM files into an active HealthImaging data store?
  phrasing_ops: 1
  slug: amazon-healthimaging-start-dicom-import-job-api
arazzos:
- description: List completed import jobs, read the most recent job's detail, then search the imported image sets.
  name: Amazon HealthImaging Audit Completed Imports
  slug: amazon-healthimaging-audit-completed-imports-workflow
- description: Resolve a source image set version, copy it to a destination, then poll until ACTIVE.
  name: Amazon HealthImaging Copy Image Set
  slug: amazon-healthimaging-copy-image-set-workflow
- description: Search image sets by DICOM patient ID, then read the top match's properties and metadata.
  name: Amazon HealthImaging Find Image Set by Patient
  slug: amazon-healthimaging-find-image-set-by-patient-workflow
- description: Start a DICOM import job, poll until COMPLETED, then search the imported image sets.
  name: Amazon HealthImaging Import DICOM and Search
  slug: amazon-healthimaging-import-dicom-and-search-workflow
- description: Read image set properties, fetch its metadata, then retrieve an image frame.
  name: Amazon HealthImaging Inspect Image Set
  slug: amazon-healthimaging-inspect-image-set-workflow
- description: Create a data store, wait until ACTIVE, then start a DICOM import and poll to completion.
  name: Amazon HealthImaging Onboard Data Store and Import
  slug: amazon-healthimaging-onboard-datastore-and-import-workflow
- description: Create a data store and poll until it becomes ACTIVE before use.
  name: Amazon HealthImaging Provision Data Store
  slug: amazon-healthimaging-provision-datastore-workflow
- description: Resolve an image set's ARN, attach tags to it, then list the tags back.
  name: Amazon HealthImaging Tag Image Set
  slug: amazon-healthimaging-tag-image-set-workflow
- description: Read an image set's latest version, apply DICOM metadata updates, then list its versions.
  name: Amazon HealthImaging Update Image Set Metadata
  slug: amazon-healthimaging-update-image-set-metadata-workflow
artifact_total: 355
collections:
- collection_type: postman
  name: AWS Health Imaging Datastore API
  slug: postman-amazon-healthimaging-datastore-api
- collection_type: postman
  name: AWS Health Imaging Datastore GetDICOMImportJob API
  slug: postman-amazon-healthimaging-getdicomimportjob-api
- collection_type: postman
  name: AWS Health Imaging Datastore ListDICOMImportJobs API
  slug: postman-amazon-healthimaging-listdicomimportjobs-api
- collection_type: postman
  name: AWS Health Imaging Datastore StartDICOMImportJob API
  slug: postman-amazon-healthimaging-startdicomimportjob-api
- collection_type: postman
  name: AWS Health Imaging Datastore Tags API
  slug: postman-amazon-healthimaging-tags-api
- collection_type: postman
  name: AWS Health Imaging
  slug: postman-amazon-healthimaging
- collection_type: open
  name: AWS Health Imaging Datastore API
  slug: open-amazon-healthimaging-datastore-api
- collection_type: open
  name: AWS Health Imaging Datastore GetDICOMImportJob API
  slug: open-amazon-healthimaging-getdicomimportjob-api
- collection_type: open
  name: AWS Health Imaging Datastore ListDICOMImportJobs API
  slug: open-amazon-healthimaging-listdicomimportjobs-api
- collection_type: open
  name: AWS Health Imaging Datastore StartDICOMImportJob API
  slug: open-amazon-healthimaging-startdicomimportjob-api
- collection_type: open
  name: AWS Health Imaging Datastore Tags API
  slug: open-amazon-healthimaging-tags-api
common:
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/rules/amazon-healthimaging-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-healthimaging-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/rules/amazon-healthimaging-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-healthimaging-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/rules/amazon-healthimaging-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-healthimaging-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/vocabulary/amazon-healthimaging-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-healthimaging-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/data-model/amazon-healthimaging-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-healthimaging-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-healthimaging/cli/amazon-healthimaging-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-healthimaging-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-healthimaging/changelog/amazon-healthimaging-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-healthimaging-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/conventions/amazon-healthimaging-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-healthimaging-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/conventions/amazon-healthimaging-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-healthimaging-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/lifecycle/amazon-healthimaging-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-healthimaging-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/errors/amazon-healthimaging-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-healthimaging-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/conformance/amazon-healthimaging-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-healthimaging-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-healthimaging/llms/amazon-healthimaging-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-healthimaging-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-healthimaging/mcp/amazon-healthimaging-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-healthimaging-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-healthimaging/well-known/amazon-healthimaging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-healthimaging-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-healthimaging/well-known/amazon-healthimaging-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-healthimaging-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/hosts/amazon-healthimaging-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-healthimaging-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/vendors/amazon-healthimaging-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-healthimaging-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-healthimaging/packages/amazon-healthimaging-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-healthimaging-packages.yml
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
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/2024/05/aws-healthimaging-cross-account-data-imports/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/healthimaging/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-healthimaging/rate-limits/amazon-healthimaging-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-healthimaging-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-healthimaging/finops/amazon-healthimaging-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-healthimaging-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-healthimaging/plans/amazon-healthimaging-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-healthimaging-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/healthimaging/
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/capabilities/amazon-healthimaging-capability-edges.yml
  title: Amazon HealthImaging Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-healthimaging-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-healthimaging/agentic-access/amazon-healthimaging-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-healthimaging-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-healthimaging/security/amazon-healthimaging-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-healthimaging-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-healthimaging/security/amazon-healthimaging-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-healthimaging-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-healthimaging/security/amazon-healthimaging-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-healthimaging-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-healthimaging/authentication/amazon-healthimaging-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-healthimaging-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-healthimaging/overview
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-audit-completed-imports-workflow.yml
  title: Amazon HealthImaging Audit Completed Imports
  type: Arazzo
  url: arazzo/amazon-healthimaging-audit-completed-imports-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-copy-image-set-workflow.yml
  title: Amazon HealthImaging Copy Image Set
  type: Arazzo
  url: arazzo/amazon-healthimaging-copy-image-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-find-image-set-by-patient-workflow.yml
  title: Amazon HealthImaging Find Image Set by Patient
  type: Arazzo
  url: arazzo/amazon-healthimaging-find-image-set-by-patient-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-import-dicom-and-search-workflow.yml
  title: Amazon HealthImaging Import DICOM and Search
  type: Arazzo
  url: arazzo/amazon-healthimaging-import-dicom-and-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-inspect-image-set-workflow.yml
  title: Amazon HealthImaging Inspect Image Set
  type: Arazzo
  url: arazzo/amazon-healthimaging-inspect-image-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-onboard-datastore-and-import-workflow.yml
  title: Amazon HealthImaging Onboard Data Store and Import
  type: Arazzo
  url: arazzo/amazon-healthimaging-onboard-datastore-and-import-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-provision-datastore-workflow.yml
  title: Amazon HealthImaging Provision Data Store
  type: Arazzo
  url: arazzo/amazon-healthimaging-provision-datastore-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-tag-image-set-workflow.yml
  title: Amazon HealthImaging Tag Image Set
  type: Arazzo
  url: arazzo/amazon-healthimaging-tag-image-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/arazzo/amazon-healthimaging-update-image-set-metadata-workflow.yml
  title: Amazon HealthImaging Update Image Set Metadata
  type: Arazzo
  url: arazzo/amazon-healthimaging-update-image-set-metadata-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/healthimaging/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/healthimaging/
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
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/developer/tools/
- group: build
  title: ''
  type: CLI
  url: https://awscli.amazonaws.com/v2/documentation/api/latest/reference/medical-imaging/index.html
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/rules/amazon-healthimaging-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-healthimaging-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-healthimaging/vocabulary/amazon-healthimaging-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-healthimaging-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-healthimaging/terms/amazon-healthimaging-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-healthimaging-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/privacy/amazon-healthimaging-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-healthimaging-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/compliance/amazon-healthimaging-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-healthimaging-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-healthimaging/eligibility/amazon-healthimaging-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-healthimaging-eligibility.yml
created: '2026-03-16'
description: AWS HealthImaging is a HIPAA-eligible service that helps healthcare providers and their software partners store, transform, and apply machine learning to medical images. It provides sub-second image retrieval and enables scaling from hundreds to millions of medical images.
examples:
- key_count: 2
  name: Healthimaging Copy Destination Image Set Example
  slug: healthimaging-copy-destination-image-set-example
- key_count: 7
  name: Healthimaging Copy Destination Image Set Properties Example
  slug: healthimaging-copy-destination-image-set-properties-example
- key_count: 2
  name: Healthimaging Copy Image Set Information Example
  slug: healthimaging-copy-image-set-information-example
- key_count: 1
  name: Healthimaging Copy Image Set Request Example
  slug: healthimaging-copy-image-set-request-example
- key_count: 3
  name: Healthimaging Copy Image Set Response Example
  slug: healthimaging-copy-image-set-response-example
- key_count: 1
  name: Healthimaging Copy Source Image Set Information Example
  slug: healthimaging-copy-source-image-set-information-example
- key_count: 7
  name: Healthimaging Copy Source Image Set Properties Example
  slug: healthimaging-copy-source-image-set-properties-example
- key_count: 4
  name: Healthimaging Create Datastore Request Example
  slug: healthimaging-create-datastore-request-example
- key_count: 2
  name: Healthimaging Create Datastore Response Example
  slug: healthimaging-create-datastore-response-example
- key_count: 7
  name: Healthimaging Datastore Properties Example
  slug: healthimaging-datastore-properties-example
- key_count: 6
  name: Healthimaging Datastore Summary Example
  slug: healthimaging-datastore-summary-example
- key_count: 0
  name: Healthimaging Delete Datastore Request Example
  slug: healthimaging-delete-datastore-request-example
- key_count: 2
  name: Healthimaging Delete Datastore Response Example
  slug: healthimaging-delete-datastore-response-example
- key_count: 0
  name: Healthimaging Delete Image Set Request Example
  slug: healthimaging-delete-image-set-request-example
- key_count: 4
  name: Healthimaging Delete Image Set Response Example
  slug: healthimaging-delete-image-set-response-example
- key_count: 10
  name: Healthimaging Dicom Import Job Properties Example
  slug: healthimaging-dicom-import-job-properties-example
- key_count: 8
  name: Healthimaging Dicom Import Job Summary Example
  slug: healthimaging-dicom-import-job-summary-example
- key_count: 2
  name: Healthimaging Dicom Study Date And Time Example
  slug: healthimaging-dicom-study-date-and-time-example
- key_count: 12
  name: Healthimaging Dicom Tags Example
  slug: healthimaging-dicom-tags-example
- key_count: 2
  name: Healthimaging Dicom Updates Example
  slug: healthimaging-dicom-updates-example
- key_count: 0
  name: Healthimaging Get Datastore Request Example
  slug: healthimaging-get-datastore-request-example
- key_count: 1
  name: Healthimaging Get Datastore Response Example
  slug: healthimaging-get-datastore-response-example
- key_count: 0
  name: Healthimaging Get Dicom Import Job Request Example
  slug: healthimaging-get-dicom-import-job-request-example
- key_count: 1
  name: Healthimaging Get Dicom Import Job Response Example
  slug: healthimaging-get-dicom-import-job-response-example
- key_count: 1
  name: Healthimaging Get Image Frame Request Example
  slug: healthimaging-get-image-frame-request-example
- key_count: 1
  name: Healthimaging Get Image Frame Response Example
  slug: healthimaging-get-image-frame-response-example
- key_count: 0
  name: Healthimaging Get Image Set Metadata Request Example
  slug: healthimaging-get-image-set-metadata-request-example
- key_count: 1
  name: Healthimaging Get Image Set Metadata Response Example
  slug: healthimaging-get-image-set-metadata-response-example
- key_count: 0
  name: Healthimaging Get Image Set Request Example
  slug: healthimaging-get-image-set-request-example
- key_count: 10
  name: Healthimaging Get Image Set Response Example
  slug: healthimaging-get-image-set-response-example
- key_count: 1
  name: Healthimaging Image Frame Information Example
  slug: healthimaging-image-frame-information-example
- key_count: 8
  name: Healthimaging Image Set Properties Example
  slug: healthimaging-image-set-properties-example
- key_count: 5
  name: Healthimaging Image Sets Metadata Summary Example
  slug: healthimaging-image-sets-metadata-summary-example
- key_count: 0
  name: Healthimaging List Datastores Request Example
  slug: healthimaging-list-datastores-request-example
- key_count: 2
  name: Healthimaging List Datastores Response Example
  slug: healthimaging-list-datastores-response-example
- key_count: 0
  name: Healthimaging List Dicom Import Jobs Request Example
  slug: healthimaging-list-dicom-import-jobs-request-example
- key_count: 2
  name: Healthimaging List Dicom Import Jobs Response Example
  slug: healthimaging-list-dicom-import-jobs-response-example
- key_count: 0
  name: Healthimaging List Image Set Versions Request Example
  slug: healthimaging-list-image-set-versions-request-example
- key_count: 2
  name: Healthimaging List Image Set Versions Response Example
  slug: healthimaging-list-image-set-versions-response-example
- key_count: 0
  name: Healthimaging List Tags For Resource Request Example
  slug: healthimaging-list-tags-for-resource-request-example
- key_count: 1
  name: Healthimaging List Tags For Resource Response Example
  slug: healthimaging-list-tags-for-resource-response-example
- key_count: 1
  name: Healthimaging Metadata Updates Example
  slug: healthimaging-metadata-updates-example
- key_count: 6
  name: Healthimaging Search By Attribute Value Example
  slug: healthimaging-search-by-attribute-value-example
- key_count: 1
  name: Healthimaging Search Criteria Example
  slug: healthimaging-search-criteria-example
- key_count: 2
  name: Healthimaging Search Filter Example
  slug: healthimaging-search-filter-example
- key_count: 1
  name: Healthimaging Search Image Sets Request Example
  slug: healthimaging-search-image-sets-request-example
- key_count: 2
  name: Healthimaging Search Image Sets Response Example
  slug: healthimaging-search-image-sets-response-example
- key_count: 5
  name: Healthimaging Start Dicom Import Job Request Example
  slug: healthimaging-start-dicom-import-job-request-example
- key_count: 4
  name: Healthimaging Start Dicom Import Job Response Example
  slug: healthimaging-start-dicom-import-job-response-example
- key_count: 0
  name: Healthimaging Tag Map Example
  slug: healthimaging-tag-map-example
- key_count: 1
  name: Healthimaging Tag Resource Request Example
  slug: healthimaging-tag-resource-request-example
- key_count: 0
  name: Healthimaging Tag Resource Response Example
  slug: healthimaging-tag-resource-response-example
- key_count: 0
  name: Healthimaging Untag Resource Request Example
  slug: healthimaging-untag-resource-request-example
- key_count: 0
  name: Healthimaging Untag Resource Response Example
  slug: healthimaging-untag-resource-response-example
- key_count: 1
  name: Healthimaging Update Image Set Metadata Request Example
  slug: healthimaging-update-image-set-metadata-request-example
- key_count: 8
  name: Healthimaging Update Image Set Metadata Response Example
  slug: healthimaging-update-image-set-metadata-response-example
features:
- description: Fully HIPAA-eligible service for storing protected health information including medical images.
  name: HIPAA-Eligible Storage
- description: Native support for DICOM format, the standard for medical imaging data exchange and storage.
  name: DICOM Support
- description: Optimized storage architecture enabling sub-second retrieval of medical images at any scale.
  name: Sub-Second Retrieval
- description: Built-in support for applying machine learning models to medical imaging data for analysis.
  name: Machine Learning Integration
- description: Create and manage datastores that scale from hundreds to millions of medical images.
  name: Scalable Datastores
- description: Organize medical images into sets with comprehensive metadata management and versioning.
  name: Image Set Management
- description: DICOM import jobs enable bulk import of medical imaging data from Amazon S3.
  name: Bulk Import
finops:
- has_sources: true
  method: derived
  name: Amazon HealthImaging Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-healthimaging-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-healthimaging.png
integrations:
- description: Import medical imaging data from S3 buckets using DICOM import jobs.
  name: Amazon S3
- description: Control access to HealthImaging resources using IAM roles and policies.
  name: AWS IAM
- description: Monitor HealthImaging operations and performance metrics through CloudWatch.
  name: Amazon CloudWatch
- description: Integrate with HealthLake for combining medical imaging with FHIR health records.
  name: AWS HealthLake
- description: Apply SageMaker ML models to medical images for AI-powered analysis and diagnostics.
  name: Amazon SageMaker
json_schemas:
- name: CopyImageSetRequest
  property_count: 5
  slug: amazon-healthimaging-copy-image-set-request
- name: CreateDatastoreRequest
  property_count: 6
  slug: amazon-healthimaging-create-datastore-request
- name: GetDICOMImportJobRequest
  property_count: 2
  slug: amazon-healthimaging-get-dicomimport-job-request
- name: GetDICOMImportJobResponse
  property_count: 1
  slug: amazon-healthimaging-get-dicomimport-job-response
- name: GetImageFrameResponse
  property_count: 2
  slug: amazon-healthimaging-get-image-frame-response
- name: GetImageSetResponse
  property_count: 14
  slug: amazon-healthimaging-get-image-set-response
- name: ListDICOMImportJobsRequest
  property_count: 4
  slug: amazon-healthimaging-list-dicomimport-jobs-request
- name: ListDICOMImportJobsResponse
  property_count: 2
  slug: amazon-healthimaging-list-dicomimport-jobs-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-healthimaging-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-healthimaging-list-tags-for-resource-response
- name: StartDICOMImportJobRequest
  property_count: 8
  slug: amazon-healthimaging-start-dicomimport-job-request
- name: StartDICOMImportJobResponse
  property_count: 4
  slug: amazon-healthimaging-start-dicomimport-job-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-healthimaging-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-healthimaging-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-healthimaging-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-healthimaging-untag-resource-response
- name: UpdateImageSetMetadataRequest
  property_count: 6
  slug: amazon-healthimaging-update-image-set-metadata-request
- name: UpdateImageSetMetadataResponse
  property_count: 8
  slug: amazon-healthimaging-update-image-set-metadata-response
- name: AccessDeniedException
  property_count: 0
  slug: healthimaging-access-denied-exception
- name: Arn
  property_count: 0
  slug: healthimaging-arn
- name: ClientToken
  property_count: 0
  slug: healthimaging-client-token
- name: ConflictException
  property_count: 0
  slug: healthimaging-conflict-exception
- name: CopyDestinationImageSetProperties
  property_count: 7
  slug: healthimaging-copy-destination-image-set-properties
- name: CopyDestinationImageSet
  property_count: 2
  slug: healthimaging-copy-destination-image-set
- name: CopyImageSetInformation
  property_count: 2
  slug: healthimaging-copy-image-set-information
- name: CopyImageSetRequest
  property_count: 1
  slug: healthimaging-copy-image-set-request
- name: CopyImageSetResponse
  property_count: 3
  slug: healthimaging-copy-image-set-response
- name: CopySourceImageSetInformation
  property_count: 1
  slug: healthimaging-copy-source-image-set-information
- name: CopySourceImageSetProperties
  property_count: 7
  slug: healthimaging-copy-source-image-set-properties
- name: CreateDatastoreRequest
  property_count: 4
  slug: healthimaging-create-datastore-request
- name: CreateDatastoreResponse
  property_count: 2
  slug: healthimaging-create-datastore-response
- name: DatastoreId
  property_count: 0
  slug: healthimaging-datastore-id
- name: DatastoreName
  property_count: 0
  slug: healthimaging-datastore-name
- name: DatastoreProperties
  property_count: 7
  slug: healthimaging-datastore-properties
- name: DatastoreStatus
  property_count: 0
  slug: healthimaging-datastore-status
- name: DatastoreSummaries
  property_count: 0
  slug: healthimaging-datastore-summaries
- name: DatastoreSummary
  property_count: 6
  slug: healthimaging-datastore-summary
- name: Date
  property_count: 0
  slug: healthimaging-date
- name: DeleteDatastoreRequest
  property_count: 0
  slug: healthimaging-delete-datastore-request
- name: DeleteDatastoreResponse
  property_count: 2
  slug: healthimaging-delete-datastore-response
- name: DeleteImageSetRequest
  property_count: 0
  slug: healthimaging-delete-image-set-request
- name: DeleteImageSetResponse
  property_count: 4
  slug: healthimaging-delete-image-set-response
- name: DICOMAccessionNumber
  property_count: 0
  slug: healthimaging-dicom-accession-number
- name: DICOMAttribute
  property_count: 0
  slug: healthimaging-dicom-attribute
- name: DICOMImportJobProperties
  property_count: 10
  slug: healthimaging-dicom-import-job-properties
- name: DICOMImportJobSummaries
  property_count: 0
  slug: healthimaging-dicom-import-job-summaries
- name: DICOMImportJobSummary
  property_count: 8
  slug: healthimaging-dicom-import-job-summary
- name: DICOMNumberOfStudyRelatedInstances
  property_count: 0
  slug: healthimaging-dicom-number-of-study-related-instances
- name: DICOMNumberOfStudyRelatedSeries
  property_count: 0
  slug: healthimaging-dicom-number-of-study-related-series
- name: DICOMPatientBirthDate
  property_count: 0
  slug: healthimaging-dicom-patient-birth-date
- name: DICOMPatientId
  property_count: 0
  slug: healthimaging-dicom-patient-id
- name: DICOMPatientName
  property_count: 0
  slug: healthimaging-dicom-patient-name
- name: DICOMPatientSex
  property_count: 0
  slug: healthimaging-dicom-patient-sex
- name: DICOMStudyDateAndTime
  property_count: 2
  slug: healthimaging-dicom-study-date-and-time
- name: DICOMStudyDate
  property_count: 0
  slug: healthimaging-dicom-study-date
- name: DICOMStudyDescription
  property_count: 0
  slug: healthimaging-dicom-study-description
- name: DICOMStudyId
  property_count: 0
  slug: healthimaging-dicom-study-id
- name: DICOMStudyInstanceUID
  property_count: 0
  slug: healthimaging-dicom-study-instance-uid
- name: DICOMStudyTime
  property_count: 0
  slug: healthimaging-dicom-study-time
- name: DICOMTags
  property_count: 12
  slug: healthimaging-dicom-tags
- name: DICOMUpdates
  property_count: 2
  slug: healthimaging-dicom-updates
- name: GetDatastoreRequest
  property_count: 0
  slug: healthimaging-get-datastore-request
- name: GetDatastoreResponse
  property_count: 1
  slug: healthimaging-get-datastore-response
- name: GetDICOMImportJobRequest
  property_count: 0
  slug: healthimaging-get-dicom-import-job-request
- name: GetDICOMImportJobResponse
  property_count: 1
  slug: healthimaging-get-dicom-import-job-response
- name: GetImageFrameRequest
  property_count: 1
  slug: healthimaging-get-image-frame-request
- name: GetImageFrameResponse
  property_count: 1
  slug: healthimaging-get-image-frame-response
- name: GetImageSetMetadataRequest
  property_count: 0
  slug: healthimaging-get-image-set-metadata-request
- name: GetImageSetMetadataResponse
  property_count: 1
  slug: healthimaging-get-image-set-metadata-response
- name: GetImageSetRequest
  property_count: 0
  slug: healthimaging-get-image-set-request
- name: GetImageSetResponse
  property_count: 10
  slug: healthimaging-get-image-set-response
- name: ImageFrameId
  property_count: 0
  slug: healthimaging-image-frame-id
- name: ImageFrameInformation
  property_count: 1
  slug: healthimaging-image-frame-information
- name: ImageSetExternalVersionId
  property_count: 0
  slug: healthimaging-image-set-external-version-id
- name: ImageSetId
  property_count: 0
  slug: healthimaging-image-set-id
- name: ImageSetMetadataBlob
  property_count: 0
  slug: healthimaging-image-set-metadata-blob
- name: ImageSetPropertiesList
  property_count: 0
  slug: healthimaging-image-set-properties-list
- name: ImageSetProperties
  property_count: 8
  slug: healthimaging-image-set-properties
- name: ImageSetState
  property_count: 0
  slug: healthimaging-image-set-state
- name: ImageSetWorkflowStatus
  property_count: 0
  slug: healthimaging-image-set-workflow-status
- name: ImageSetsMetadataSummaries
  property_count: 0
  slug: healthimaging-image-sets-metadata-summaries
- name: ImageSetsMetadataSummary
  property_count: 5
  slug: healthimaging-image-sets-metadata-summary
- name: Integer
  property_count: 0
  slug: healthimaging-integer
- name: InternalServerException
  property_count: 0
  slug: healthimaging-internal-server-exception
- name: JobId
  property_count: 0
  slug: healthimaging-job-id
- name: JobName
  property_count: 0
  slug: healthimaging-job-name
- name: JobStatus
  property_count: 0
  slug: healthimaging-job-status
- name: KmsKeyArn
  property_count: 0
  slug: healthimaging-kms-key-arn
- name: ListDatastoresRequestMaxResultsInteger
  property_count: 0
  slug: healthimaging-list-datastores-request-max-results-integer
- name: ListDatastoresRequest
  property_count: 0
  slug: healthimaging-list-datastores-request
- name: ListDatastoresResponse
  property_count: 2
  slug: healthimaging-list-datastores-response
- name: ListDICOMImportJobsRequestMaxResultsInteger
  property_count: 0
  slug: healthimaging-list-dicom-import-jobs-request-max-results-integer
- name: ListDICOMImportJobsRequest
  property_count: 0
  slug: healthimaging-list-dicom-import-jobs-request
- name: ListDICOMImportJobsResponse
  property_count: 2
  slug: healthimaging-list-dicom-import-jobs-response
- name: ListImageSetVersionsRequestMaxResultsInteger
  property_count: 0
  slug: healthimaging-list-image-set-versions-request-max-results-integer
- name: ListImageSetVersionsRequest
  property_count: 0
  slug: healthimaging-list-image-set-versions-request
- name: ListImageSetVersionsResponse
  property_count: 2
  slug: healthimaging-list-image-set-versions-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: healthimaging-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: healthimaging-list-tags-for-resource-response
- name: Message
  property_count: 0
  slug: healthimaging-message
- name: MetadataUpdates
  property_count: 1
  slug: healthimaging-metadata-updates
- name: NextToken
  property_count: 0
  slug: healthimaging-next-token
- name: Operator
  property_count: 0
  slug: healthimaging-operator
- name: PayloadBlob
  property_count: 0
  slug: healthimaging-payload-blob
- name: ResourceNotFoundException
  property_count: 0
  slug: healthimaging-resource-not-found-exception
- name: RoleArn
  property_count: 0
  slug: healthimaging-role-arn
- name: S3Uri
  property_count: 0
  slug: healthimaging-s3-uri
- name: SearchByAttributeValue
  property_count: 6
  slug: healthimaging-search-by-attribute-value
- name: SearchCriteriaFiltersList
  property_count: 0
  slug: healthimaging-search-criteria-filters-list
- name: SearchCriteria
  property_count: 1
  slug: healthimaging-search-criteria
- name: SearchFilter
  property_count: 2
  slug: healthimaging-search-filter
- name: SearchFilterValuesList
  property_count: 0
  slug: healthimaging-search-filter-values-list
- name: SearchImageSetsRequestMaxResultsInteger
  property_count: 0
  slug: healthimaging-search-image-sets-request-max-results-integer
- name: SearchImageSetsRequest
  property_count: 1
  slug: healthimaging-search-image-sets-request
- name: SearchImageSetsResponse
  property_count: 2
  slug: healthimaging-search-image-sets-response
- name: ServiceQuotaExceededException
  property_count: 0
  slug: healthimaging-service-quota-exceeded-exception
- name: StartDICOMImportJobRequest
  property_count: 5
  slug: healthimaging-start-dicom-import-job-request
- name: StartDICOMImportJobResponse
  property_count: 4
  slug: healthimaging-start-dicom-import-job-response
- name: String
  property_count: 0
  slug: healthimaging-string
- name: TagKeyList
  property_count: 0
  slug: healthimaging-tag-key-list
- name: TagKey
  property_count: 0
  slug: healthimaging-tag-key
- name: TagMap
  property_count: 0
  slug: healthimaging-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: healthimaging-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: healthimaging-tag-resource-response
- name: TagValue
  property_count: 0
  slug: healthimaging-tag-value
- name: ThrottlingException
  property_count: 0
  slug: healthimaging-throttling-exception
- name: UntagResourceRequest
  property_count: 0
  slug: healthimaging-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: healthimaging-untag-resource-response
- name: UpdateImageSetMetadataRequest
  property_count: 1
  slug: healthimaging-update-image-set-metadata-request
- name: UpdateImageSetMetadataResponse
  property_count: 8
  slug: healthimaging-update-image-set-metadata-response
- name: ValidationException
  property_count: 0
  slug: healthimaging-validation-exception
json_structures:
- name: Healthimaging Access Denied Exception Structure
  property_count: 0
  slug: healthimaging-access-denied-exception-structure
- name: Healthimaging Arn Structure
  property_count: 0
  slug: healthimaging-arn-structure
- name: Healthimaging Client Token Structure
  property_count: 0
  slug: healthimaging-client-token-structure
- name: Healthimaging Conflict Exception Structure
  property_count: 0
  slug: healthimaging-conflict-exception-structure
- name: Healthimaging Copy Destination Image Set Properties Structure
  property_count: 7
  slug: healthimaging-copy-destination-image-set-properties-structure
- name: Healthimaging Copy Destination Image Set Structure
  property_count: 2
  slug: healthimaging-copy-destination-image-set-structure
- name: Healthimaging Copy Image Set Information Structure
  property_count: 2
  slug: healthimaging-copy-image-set-information-structure
- name: Healthimaging Copy Image Set Request Structure
  property_count: 1
  slug: healthimaging-copy-image-set-request-structure
- name: Healthimaging Copy Image Set Response Structure
  property_count: 3
  slug: healthimaging-copy-image-set-response-structure
- name: Healthimaging Copy Source Image Set Information Structure
  property_count: 1
  slug: healthimaging-copy-source-image-set-information-structure
- name: Healthimaging Copy Source Image Set Properties Structure
  property_count: 7
  slug: healthimaging-copy-source-image-set-properties-structure
- name: Healthimaging Create Datastore Request Structure
  property_count: 4
  slug: healthimaging-create-datastore-request-structure
- name: Healthimaging Create Datastore Response Structure
  property_count: 2
  slug: healthimaging-create-datastore-response-structure
- name: Healthimaging Datastore Id Structure
  property_count: 0
  slug: healthimaging-datastore-id-structure
- name: Healthimaging Datastore Name Structure
  property_count: 0
  slug: healthimaging-datastore-name-structure
- name: Healthimaging Datastore Properties Structure
  property_count: 7
  slug: healthimaging-datastore-properties-structure
- name: Healthimaging Datastore Status Structure
  property_count: 0
  slug: healthimaging-datastore-status-structure
- name: Healthimaging Datastore Summaries Structure
  property_count: 0
  slug: healthimaging-datastore-summaries-structure
- name: Healthimaging Datastore Summary Structure
  property_count: 6
  slug: healthimaging-datastore-summary-structure
- name: Healthimaging Date Structure
  property_count: 0
  slug: healthimaging-date-structure
- name: Healthimaging Delete Datastore Request Structure
  property_count: 0
  slug: healthimaging-delete-datastore-request-structure
- name: Healthimaging Delete Datastore Response Structure
  property_count: 2
  slug: healthimaging-delete-datastore-response-structure
- name: Healthimaging Delete Image Set Request Structure
  property_count: 0
  slug: healthimaging-delete-image-set-request-structure
- name: Healthimaging Delete Image Set Response Structure
  property_count: 4
  slug: healthimaging-delete-image-set-response-structure
- name: Healthimaging Dicom Accession Number Structure
  property_count: 0
  slug: healthimaging-dicom-accession-number-structure
- name: Healthimaging Dicom Attribute Structure
  property_count: 0
  slug: healthimaging-dicom-attribute-structure
- name: Healthimaging Dicom Import Job Properties Structure
  property_count: 10
  slug: healthimaging-dicom-import-job-properties-structure
- name: Healthimaging Dicom Import Job Summaries Structure
  property_count: 0
  slug: healthimaging-dicom-import-job-summaries-structure
- name: Healthimaging Dicom Import Job Summary Structure
  property_count: 8
  slug: healthimaging-dicom-import-job-summary-structure
- name: Healthimaging Dicom Number Of Study Related Instances Structure
  property_count: 0
  slug: healthimaging-dicom-number-of-study-related-instances-structure
- name: Healthimaging Dicom Number Of Study Related Series Structure
  property_count: 0
  slug: healthimaging-dicom-number-of-study-related-series-structure
- name: Healthimaging Dicom Patient Birth Date Structure
  property_count: 0
  slug: healthimaging-dicom-patient-birth-date-structure
- name: Healthimaging Dicom Patient Id Structure
  property_count: 0
  slug: healthimaging-dicom-patient-id-structure
- name: Healthimaging Dicom Patient Name Structure
  property_count: 0
  slug: healthimaging-dicom-patient-name-structure
- name: Healthimaging Dicom Patient Sex Structure
  property_count: 0
  slug: healthimaging-dicom-patient-sex-structure
- name: Healthimaging Dicom Study Date And Time Structure
  property_count: 2
  slug: healthimaging-dicom-study-date-and-time-structure
- name: Healthimaging Dicom Study Date Structure
  property_count: 0
  slug: healthimaging-dicom-study-date-structure
- name: Healthimaging Dicom Study Description Structure
  property_count: 0
  slug: healthimaging-dicom-study-description-structure
- name: Healthimaging Dicom Study Id Structure
  property_count: 0
  slug: healthimaging-dicom-study-id-structure
- name: Healthimaging Dicom Study Instance Uid Structure
  property_count: 0
  slug: healthimaging-dicom-study-instance-uid-structure
- name: Healthimaging Dicom Study Time Structure
  property_count: 0
  slug: healthimaging-dicom-study-time-structure
- name: Healthimaging Dicom Tags Structure
  property_count: 12
  slug: healthimaging-dicom-tags-structure
- name: Healthimaging Dicom Updates Structure
  property_count: 2
  slug: healthimaging-dicom-updates-structure
- name: Healthimaging Get Datastore Request Structure
  property_count: 0
  slug: healthimaging-get-datastore-request-structure
- name: Healthimaging Get Datastore Response Structure
  property_count: 1
  slug: healthimaging-get-datastore-response-structure
- name: Healthimaging Get Dicom Import Job Request Structure
  property_count: 0
  slug: healthimaging-get-dicom-import-job-request-structure
- name: Healthimaging Get Dicom Import Job Response Structure
  property_count: 1
  slug: healthimaging-get-dicom-import-job-response-structure
- name: Healthimaging Get Image Frame Request Structure
  property_count: 1
  slug: healthimaging-get-image-frame-request-structure
- name: Healthimaging Get Image Frame Response Structure
  property_count: 1
  slug: healthimaging-get-image-frame-response-structure
- name: Healthimaging Get Image Set Metadata Request Structure
  property_count: 0
  slug: healthimaging-get-image-set-metadata-request-structure
- name: Healthimaging Get Image Set Metadata Response Structure
  property_count: 1
  slug: healthimaging-get-image-set-metadata-response-structure
- name: Healthimaging Get Image Set Request Structure
  property_count: 0
  slug: healthimaging-get-image-set-request-structure
- name: Healthimaging Get Image Set Response Structure
  property_count: 10
  slug: healthimaging-get-image-set-response-structure
- name: Healthimaging Image Frame Id Structure
  property_count: 0
  slug: healthimaging-image-frame-id-structure
- name: Healthimaging Image Frame Information Structure
  property_count: 1
  slug: healthimaging-image-frame-information-structure
- name: Healthimaging Image Set External Version Id Structure
  property_count: 0
  slug: healthimaging-image-set-external-version-id-structure
- name: Healthimaging Image Set Id Structure
  property_count: 0
  slug: healthimaging-image-set-id-structure
- name: Healthimaging Image Set Metadata Blob Structure
  property_count: 0
  slug: healthimaging-image-set-metadata-blob-structure
- name: Healthimaging Image Set Properties List Structure
  property_count: 0
  slug: healthimaging-image-set-properties-list-structure
- name: Healthimaging Image Set Properties Structure
  property_count: 8
  slug: healthimaging-image-set-properties-structure
- name: Healthimaging Image Set State Structure
  property_count: 0
  slug: healthimaging-image-set-state-structure
- name: Healthimaging Image Set Workflow Status Structure
  property_count: 0
  slug: healthimaging-image-set-workflow-status-structure
- name: Healthimaging Image Sets Metadata Summaries Structure
  property_count: 0
  slug: healthimaging-image-sets-metadata-summaries-structure
- name: Healthimaging Image Sets Metadata Summary Structure
  property_count: 5
  slug: healthimaging-image-sets-metadata-summary-structure
- name: Healthimaging Integer Structure
  property_count: 0
  slug: healthimaging-integer-structure
- name: Healthimaging Internal Server Exception Structure
  property_count: 0
  slug: healthimaging-internal-server-exception-structure
- name: Healthimaging Job Id Structure
  property_count: 0
  slug: healthimaging-job-id-structure
- name: Healthimaging Job Name Structure
  property_count: 0
  slug: healthimaging-job-name-structure
- name: Healthimaging Job Status Structure
  property_count: 0
  slug: healthimaging-job-status-structure
- name: Healthimaging Kms Key Arn Structure
  property_count: 0
  slug: healthimaging-kms-key-arn-structure
- name: Healthimaging List Datastores Request Max Results Integer Structure
  property_count: 0
  slug: healthimaging-list-datastores-request-max-results-integer-structure
- name: Healthimaging List Datastores Request Structure
  property_count: 0
  slug: healthimaging-list-datastores-request-structure
- name: Healthimaging List Datastores Response Structure
  property_count: 2
  slug: healthimaging-list-datastores-response-structure
- name: Healthimaging List Dicom Import Jobs Request Max Results Integer Structure
  property_count: 0
  slug: healthimaging-list-dicom-import-jobs-request-max-results-integer-structure
- name: Healthimaging List Dicom Import Jobs Request Structure
  property_count: 0
  slug: healthimaging-list-dicom-import-jobs-request-structure
- name: Healthimaging List Dicom Import Jobs Response Structure
  property_count: 2
  slug: healthimaging-list-dicom-import-jobs-response-structure
- name: Healthimaging List Image Set Versions Request Max Results Integer Structure
  property_count: 0
  slug: healthimaging-list-image-set-versions-request-max-results-integer-structure
- name: Healthimaging List Image Set Versions Request Structure
  property_count: 0
  slug: healthimaging-list-image-set-versions-request-structure
- name: Healthimaging List Image Set Versions Response Structure
  property_count: 2
  slug: healthimaging-list-image-set-versions-response-structure
- name: Healthimaging List Tags For Resource Request Structure
  property_count: 0
  slug: healthimaging-list-tags-for-resource-request-structure
- name: Healthimaging List Tags For Resource Response Structure
  property_count: 1
  slug: healthimaging-list-tags-for-resource-response-structure
- name: Healthimaging Message Structure
  property_count: 0
  slug: healthimaging-message-structure
- name: Healthimaging Metadata Updates Structure
  property_count: 1
  slug: healthimaging-metadata-updates-structure
- name: Healthimaging Next Token Structure
  property_count: 0
  slug: healthimaging-next-token-structure
- name: Healthimaging Operator Structure
  property_count: 0
  slug: healthimaging-operator-structure
- name: Healthimaging Payload Blob Structure
  property_count: 0
  slug: healthimaging-payload-blob-structure
- name: Healthimaging Resource Not Found Exception Structure
  property_count: 0
  slug: healthimaging-resource-not-found-exception-structure
- name: Healthimaging Role Arn Structure
  property_count: 0
  slug: healthimaging-role-arn-structure
- name: Healthimaging S3 Uri Structure
  property_count: 0
  slug: healthimaging-s3-uri-structure
- name: Healthimaging Search By Attribute Value Structure
  property_count: 6
  slug: healthimaging-search-by-attribute-value-structure
- name: Healthimaging Search Criteria Filters List Structure
  property_count: 0
  slug: healthimaging-search-criteria-filters-list-structure
- name: Healthimaging Search Criteria Structure
  property_count: 1
  slug: healthimaging-search-criteria-structure
- name: Healthimaging Search Filter Structure
  property_count: 2
  slug: healthimaging-search-filter-structure
- name: Healthimaging Search Filter Values List Structure
  property_count: 0
  slug: healthimaging-search-filter-values-list-structure
- name: Healthimaging Search Image Sets Request Max Results Integer Structure
  property_count: 0
  slug: healthimaging-search-image-sets-request-max-results-integer-structure
- name: Healthimaging Search Image Sets Request Structure
  property_count: 1
  slug: healthimaging-search-image-sets-request-structure
- name: Healthimaging Search Image Sets Response Structure
  property_count: 2
  slug: healthimaging-search-image-sets-response-structure
- name: Healthimaging Service Quota Exceeded Exception Structure
  property_count: 0
  slug: healthimaging-service-quota-exceeded-exception-structure
- name: Healthimaging Start Dicom Import Job Request Structure
  property_count: 5
  slug: healthimaging-start-dicom-import-job-request-structure
- name: Healthimaging Start Dicom Import Job Response Structure
  property_count: 4
  slug: healthimaging-start-dicom-import-job-response-structure
- name: Healthimaging String Structure
  property_count: 0
  slug: healthimaging-string-structure
- name: Healthimaging Tag Key List Structure
  property_count: 0
  slug: healthimaging-tag-key-list-structure
- name: Healthimaging Tag Key Structure
  property_count: 0
  slug: healthimaging-tag-key-structure
- name: Healthimaging Tag Map Structure
  property_count: 0
  slug: healthimaging-tag-map-structure
- name: Healthimaging Tag Resource Request Structure
  property_count: 1
  slug: healthimaging-tag-resource-request-structure
- name: Healthimaging Tag Resource Response Structure
  property_count: 0
  slug: healthimaging-tag-resource-response-structure
- name: Healthimaging Tag Value Structure
  property_count: 0
  slug: healthimaging-tag-value-structure
- name: Healthimaging Throttling Exception Structure
  property_count: 0
  slug: healthimaging-throttling-exception-structure
- name: Healthimaging Untag Resource Request Structure
  property_count: 0
  slug: healthimaging-untag-resource-request-structure
- name: Healthimaging Untag Resource Response Structure
  property_count: 0
  slug: healthimaging-untag-resource-response-structure
- name: Healthimaging Update Image Set Metadata Request Structure
  property_count: 1
  slug: healthimaging-update-image-set-metadata-request-structure
- name: Healthimaging Update Image Set Metadata Response Structure
  property_count: 8
  slug: healthimaging-update-image-set-metadata-response-structure
- name: Healthimaging Validation Exception Structure
  property_count: 0
  slug: healthimaging-validation-exception-structure
jsonld:
- class_count: 113
  name: Amazon Healthimaging Context
  property_count: 0
  slug: amazon-healthimaging-context
layout: provider
mcp_servers:
- description: ''
  name: AWS HealthImaging MCP Server
  slug: aws-healthimaging-mcp-server
modified: '2026-09-16'
name: Amazon HealthImaging
nav: Providers
network: true
overview: 'Amazon HealthImaging is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Datastore API, Tags API, Get DICOM Import Job API, and 2 more. Tagged areas include Amazon Web Services, Healthcare, HIPAA, Machine Learning, and Medical Imaging.


  The Amazon HealthImaging catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon HealthImaging''s developer surface includes sandbox, CLI, changelog, signup flow, getting-started guide, pricing, authentication, and 58 more developer resources.'
plans:
- name: Amazon HealthImaging Plans Pricing
  plan_count: 5
  slug: amazon-healthimaging-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 44
  name: Amazon HealthImaging Rate Limits
  slug: amazon-healthimaging-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon HealthImaging — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-healthimaging-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon HealthImaging API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-healthimaging-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Amazon HealthImaging API Rules
  rule_count: 15
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 8
  slug: amazon-healthimaging-spectral-rules
score:
  band: exemplar
  composite: 78.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 12.1
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.0
  coverage:
    artifact_dirs: 48
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 77.9
    discoverability: 88.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-healthimaging/amazon-healthimaging-2026-07-25T200012.png
security:
- kind: authentication
  name: Amazon HealthImaging Authentication
  slug: amazon-healthimaging-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon HealthImaging Domain Security
  slug: amazon-healthimaging-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon HealthImaging Vulnerability Disclosure
  slug: amazon-healthimaging-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon HealthImaging Trust Center
  slug: amazon-healthimaging-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-healthimaging
tags:
- Amazon Web Services
- Healthcare
- HIPAA
- Machine Learning
- Medical Imaging
- DICOM
use_cases:
- description: Streamline radiology workflows by centralizing medical image storage and enabling rapid retrieval.
  name: Radiology Workflow
- description: Apply machine learning models to medical images for automated diagnostic assistance.
  name: AI-Powered Diagnostics
- description: Archive medical imaging data in a HIPAA-eligible, scalable environment with long-term retention.
  name: Healthcare Data Archiving
- description: Centralize medical imaging data from multiple healthcare sites for unified access and analysis.
  name: Multi-Site Imaging
- description: Support clinical research by providing scalable access to large medical imaging datasets.
  name: Clinical Research
website: https://aws.amazon.com/healthimaging/
---
