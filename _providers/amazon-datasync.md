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
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Amazon DataSync Agentic Access
  operation_count: 55
  slug: amazon-datasync-agentic-access
  summary_line: 55 operations · 50 acting
api_count: 14
apis:
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Amazon DataSync REST API API from Amazon DataSync — 1 operation(s) for amazon datasync rest api.
  name: Amazon DataSync Amazon DataSync REST API
  phrasing_intents:
  - id: StartTaskExecution
    intent: Start a DataSync transfer task
    question: How do I kick off a DataSync transfer task?
  - id: CreateAgent
    intent: Activate a DataSync agent
    question: How do I activate a DataSync agent I deployed in my storage environment?
  - id: CreateLocationS3
    intent: Create an S3 transfer location
    question: How do I create a location for transferring data to or from an S3 bucket?
  - id: CreateTask
    intent: Configure a DataSync transfer task
    question: How do I define a transfer task that copies data from a source to a destination?
  - id: DescribeTask
    intent: Get details about a transfer task
    question: What source, destination and options does a particular task use?
  - id: ListTasks
    intent: List my DataSync tasks
    question: Which transfer tasks have I created?
  phrasing_ops: 6
  slug: amazon-datasync-amazon-datasync-rest-api-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Agent API from Amazon DataSync — 4 operation(s) for datasync agent.
  name: Amazon DataSync Datasync Agent API
  phrasing_intents:
  - id: CreateAgent
    intent: Activate a DataSync agent
    question: How do I activate a DataSync agent I deployed in my storage environment?
  - id: DeleteAgent
    intent: Remove a DataSync agent
    question: How do I remove a DataSync agent from my account?
  - id: DescribeAgent
    intent: Get information about a DataSync agent
    question: What is the status and service endpoint type of a DataSync agent?
  - id: ListAgents
    intent: List DataSync agents
    question: Which DataSync agents are in my account?
  - id: UpdateAgent
    intent: Rename a DataSync agent
    question: How do I rename a DataSync agent?
  phrasing_ops: 5
  slug: amazon-datasync-agent-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Azure Blob API from Amazon DataSync — 3 operation(s) for datasync location azure blob.
  name: Amazon DataSync Datasync Location Azure Blob API
  phrasing_intents:
  - id: CreateLocationAzureBlob
    intent: Create an Azure Blob Storage location
    question: How do I create a DataSync location for an Azure Blob Storage container?
  - id: DescribeLocationAzureBlob
    intent: Describe an Azure Blob Storage location
    question: What are the settings of my Azure Blob Storage transfer location?
  - id: UpdateLocationAzureBlob
    intent: Update an Azure Blob Storage location
    question: How do I change the access tier of an existing Azure Blob location?
  phrasing_ops: 3
  slug: amazon-datasync-location-azure-blob-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Ef API from Amazon DataSync — 3 operation(s) for datasync location ef.
  name: Amazon DataSync Datasync Location Ef API
  phrasing_intents:
  - id: CreateLocationEfs
    intent: Create an EFS file system transfer location
    question: How do I set up DataSync to transfer data to or from an Amazon EFS file system?
  - id: DescribeLocationEfs
    intent: Describe an EFS transfer location
    question: What mount path and encryption settings does an EFS transfer location use?
  - id: UpdateLocationEfs
    intent: Update an EFS transfer location
    question: Can I change the mount path of an existing EFS transfer location?
  phrasing_ops: 3
  slug: amazon-datasync-location-ef-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Fsx Lustre API from Amazon DataSync — 3 operation(s) for datasync location fsx lustre.
  name: Amazon DataSync Datasync Location Fsx Lustre API
  phrasing_intents:
  - id: CreateLocationFsxLustre
    intent: Create a DataSync location for FSx for Lustre
    question: How do I make an Amazon FSx for Lustre file system a DataSync source or destination?
  - id: DescribeLocationFsxLustre
    intent: Describe an FSx for Lustre transfer location
    question: What subdirectory and security groups are configured on my FSx for Lustre location?
  - id: UpdateLocationFsxLustre
    intent: Change an FSx for Lustre transfer location
    question: How do I change the subdirectory path of an FSx for Lustre location?
  phrasing_ops: 3
  slug: amazon-datasync-location-fsx-lustre-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Fsx Ontap API from Amazon DataSync — 3 operation(s) for datasync location fsx ontap.
  name: Amazon DataSync Datasync Location Fsx Ontap API
  phrasing_intents:
  - id: CreateLocationFsxOntap
    intent: Create an FSx for ONTAP location
    question: How do I create a DataSync location for an FSx for ONTAP file system?
  - id: DescribeLocationFsxOntap
    intent: Describe an FSx for ONTAP location
    question: What protocol and subdirectory does my ONTAP location use?
  - id: UpdateLocationFsxOntap
    intent: Update an FSx for ONTAP location
    question: How do I change the subdirectory of an existing ONTAP location?
  phrasing_ops: 3
  slug: amazon-datasync-location-fsx-ontap-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Fsx Open Zf API from Amazon DataSync — 3 operation(s) for datasync location fsx open zf.
  name: Amazon DataSync Datasync Location Fsx Open Zf API
  phrasing_intents:
  - id: CreateLocationFsxOpenZfs
    intent: Create a location for an FSx for OpenZFS file system
    question: How do I create a DataSync location for an FSx for OpenZFS file system?
  - id: DescribeLocationFsxOpenZfs
    intent: Describe an FSx for OpenZFS location
    question: What protocol and subdirectory is an FSx for OpenZFS location configured with?
  - id: UpdateLocationFsxOpenZfs
    intent: Update an FSx for OpenZFS location
    question: How do I change the protocol of an existing FSx for OpenZFS location?
  phrasing_ops: 3
  slug: amazon-datasync-location-fsx-open-zf-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Fsx Window API from Amazon DataSync — 3 operation(s) for datasync location fsx window.
  name: Amazon DataSync Datasync Location Fsx Window API
  phrasing_intents:
  - id: CreateLocationFsxWindows
    intent: Create an FSx for Windows File Server location
    question: How do I create a DataSync location for an FSx for Windows File Server file system?
  - id: DescribeLocationFsxWindows
    intent: Describe an FSx for Windows File Server location
    question: How is my FSx for Windows File Server location configured?
  - id: UpdateLocationFsxWindows
    intent: Update an FSx for Windows File Server location
    question: How do I change the user or password of an existing Windows file server location?
  phrasing_ops: 3
  slug: amazon-datasync-location-fsx-window-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Hdf API from Amazon DataSync — 3 operation(s) for datasync location hdf.
  name: Amazon DataSync Datasync Location Hdf API
  phrasing_intents:
  - id: CreateLocationHdfs
    intent: Create an HDFS transfer location
    question: How do I transfer data to or from a Hadoop Distributed File System cluster?
  - id: DescribeLocationHdfs
    intent: Describe an HDFS transfer location
    question: What configuration does an HDFS location have?
  - id: UpdateLocationHdfs
    intent: Update an HDFS transfer location
    question: Can I change the subdirectory or replication factor of an existing HDFS location?
  phrasing_ops: 3
  slug: amazon-datasync-location-hdf-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Nf API from Amazon DataSync — 3 operation(s) for datasync location nf.
  name: Amazon DataSync Datasync Location Nf API
  phrasing_intents:
  - id: CreateLocationNfs
    intent: Create an NFS file server location
    question: How do I add an NFS file server as a source or destination for DataSync?
  - id: DescribeLocationNfs
    intent: Describe an NFS file server location
    question: What server and export path does a given NFS location use?
  - id: UpdateLocationNfs
    intent: Update an NFS file server location
    question: How do I change the export path of an existing NFS location?
  phrasing_ops: 3
  slug: amazon-datasync-location-nf-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Object Storage API from Amazon DataSync — 3 operation(s) for datasync location object storage.
  name: Amazon DataSync Datasync Location Object Storage API
  phrasing_intents:
  - id: CreateLocationObjectStorage
    intent: Create an object storage location
    question: How do I set up an object storage bucket as a source or destination for DataSync?
  - id: DescribeLocationObjectStorage
    intent: Describe an object storage location
    question: What host, port and protocol is an object storage location configured with?
  - id: UpdateLocationObjectStorage
    intent: Update an object storage location
    question: How do I change the host or port of an existing object storage location?
  phrasing_ops: 3
  slug: amazon-datasync-location-object-storage-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Location Smb API from Amazon DataSync — 3 operation(s) for datasync location smb.
  name: Amazon DataSync Datasync Location Smb API
  phrasing_intents:
  - id: CreateLocationSmb
    intent: Create an SMB file server location
    question: How do I create a location for an SMB file server so DataSync can transfer files to it?
  - id: DescribeLocationSmb
    intent: Describe an SMB file server location
    question: What share and agents are configured on an SMB location?
  - id: UpdateLocationSmb
    intent: Update an SMB file server location
    question: Can I change the share or agents on an existing SMB location?
  phrasing_ops: 3
  slug: amazon-datasync-location-smb-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Operations API from Amazon DataSync — 9 operation(s) for datasync operations.
  name: Amazon DataSync Datasync Operations API
  phrasing_intents:
  - id: DescribeLocationS3
    intent: Describe an S3 transfer location
    question: How is a DataSync location for an S3 bucket configured?
  - id: UpdateLocationS3
    intent: Update an S3 transfer location
    question: Can I change the storage class of an S3 location?
  - id: DeleteTask
    intent: Delete a transfer task
    question: How do I remove a DataSync task?
  - id: UpdateTask
    intent: Update a transfer task's configuration
    question: Can I change the schedule of an existing task?
  - id: DeleteLocation
    intent: Delete a transfer location
    question: How do I remove an S3 location from DataSync?
  - id: ListLocations
    intent: List transfer locations
    question: Which source and destination locations exist in my account?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are applied to a DataSync location or task?
  - id: TagResource
    intent: Tag a DataSync resource
    question: How do I tag a location or task for cost allocation?
  phrasing_ops: 9
  slug: amazon-datasync-operations-api
- baseURL: https://datasync.amazonaws.com
  baseurl_source: declared
  description: The Datasync Task Execution API from Amazon DataSync — 4 operation(s) for datasync task execution.
  name: Amazon DataSync Datasync Task Execution API
  phrasing_intents:
  - id: CancelTaskExecution
    intent: Cancel a running DataSync task execution
    question: How do I stop a DataSync task execution that's in progress?
  - id: DescribeTaskExecution
    intent: Describe a DataSync task execution
    question: What's the progress of a DataSync task execution I started?
  - id: ListTaskExecutions
    intent: List executions of a DataSync task
    question: Which task executions have run for a given DataSync task?
  - id: StartTaskExecution
    intent: Start a transfer task execution
    question: How do I kick off a DataSync transfer for a task?
  - id: UpdateTaskExecution
    intent: Throttle a running DataSync task execution
    question: Can I throttle the bandwidth of a DataSync task that's already running?
  phrasing_ops: 5
  slug: amazon-datasync-task-execution-api
artifact_total: 168
collections:
- collection_type: postman
  name: Amazon DataSync REST Amazon DataSync REST API API
  slug: postman-amazon-datasync-amazon-datasync-rest-api-api
- collection_type: postman
  name: 'Amazon DataSync REST Amazon DataSync REST API #CreateAgent API'
  slug: postman-amazon-datasync-createagent-api
- collection_type: postman
  name: 'Amazon DataSync REST Amazon DataSync REST API #CreateLocationS3 API'
  slug: postman-amazon-datasync-createlocations3-api
- collection_type: postman
  name: 'Amazon DataSync REST Amazon DataSync REST API #DescribeTask API'
  slug: postman-amazon-datasync-describetask-api
- collection_type: postman
  name: 'Amazon DataSync REST Amazon DataSync REST API #ListTasks API'
  slug: postman-amazon-datasync-listtasks-api
- collection_type: postman
  name: 'Amazon DataSync REST Amazon DataSync REST API #StartTaskExecution API'
  slug: postman-amazon-datasync-starttaskexecution-api
- collection_type: open
  name: Amazon DataSync REST Amazon DataSync REST API API
  slug: open-amazon-datasync-amazon-datasync-rest-api-api
- collection_type: open
  name: Amazon DataSync REST API
  slug: open-amazon-datasync-api
- collection_type: open
  name: 'Amazon DataSync REST Amazon DataSync REST API #CreateAgent API'
  slug: open-amazon-datasync-createagent-api
- collection_type: open
  name: 'Amazon DataSync REST Amazon DataSync REST API #CreateLocationS3 API'
  slug: open-amazon-datasync-createlocations3-api
- collection_type: open
  name: 'Amazon DataSync REST Amazon DataSync REST API #DescribeTask API'
  slug: open-amazon-datasync-describetask-api
- collection_type: open
  name: 'Amazon DataSync REST Amazon DataSync REST API #ListTasks API'
  slug: open-amazon-datasync-listtasks-api
- collection_type: open
  name: 'Amazon DataSync REST Amazon DataSync REST API #StartTaskExecution API'
  slug: open-amazon-datasync-starttaskexecution-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: design
  href: https://artifacts.apis.io/amazon-datasync/rules/amazon-datasync-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datasync-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/rules/amazon-datasync-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datasync-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/rules/amazon-datasync-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datasync-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/vocabulary/amazon-datasync-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-datasync-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-datasync/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/data-model/amazon-datasync-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-datasync-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-datasync/cli/amazon-datasync-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-datasync-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-datasync/changelog/amazon-datasync-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-datasync-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/conventions/amazon-datasync-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-datasync-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  href: https://artifacts.apis.io/amazon-datasync/lifecycle/amazon-datasync-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-datasync-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/lifecycle/amazon-datasync-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-datasync-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/errors/amazon-datasync-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-datasync-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/errors/amazon-datasync-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-datasync-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/conformance/amazon-datasync-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-datasync-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-datasync/llms/amazon-datasync-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-datasync-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-datasync/well-known/amazon-datasync-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-datasync-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-datasync/well-known/amazon-datasync-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-datasync-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-datasync/hosts/amazon-datasync-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-datasync-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-datasync/vendors/amazon-datasync-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-datasync-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-datasync/packages/amazon-datasync-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-datasync-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-datasync/packages/amazon-datasync-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-datasync-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-datasync/capabilities/amazon-datasync-capability-edges.yml
  title: Amazon DataSync Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-datasync-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-datasync/plans/amazon-datasync-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-datasync-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-datasync/rate-limits/amazon-datasync-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-datasync-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-datasync/finops/amazon-datasync-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-datasync-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/datasync/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-datasync/overview
- group: agent
  href: https://artifacts.apis.io/amazon-datasync/agentic-access/amazon-datasync-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-datasync-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datasync/security/amazon-datasync-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-datasync-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datasync/security/amazon-datasync-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-datasync-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datasync/security/amazon-datasync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-datasync-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datasync/authentication/amazon-datasync-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-datasync-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/datasync/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/datasync/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/datasync/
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
  url: https://console.aws.amazon.com/datasync/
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
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-datasync
- group: design
  href: https://artifacts.apis.io/amazon-datasync/rules/amazon-datasync-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-datasync-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datasync/vocabulary/amazon-datasync-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-datasync-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-datasync/terms/amazon-datasync-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-datasync-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-datasync/privacy/amazon-datasync-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-datasync-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-datasync/compliance/amazon-datasync-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-datasync-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-datasync/eligibility/amazon-datasync-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-datasync-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-datasync/ai-preferences/amazon-datasync-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-datasync-ai-preferences.yml
created: '2024-01-15'
description: AWS DataSync is an online data transfer service that simplifies, automates, and accelerates moving data between on-premises storage systems, AWS storage services, and other cloud storage. DataSync can transfer data at speeds up to 10 times faster than open-source tools by using purpose-built network protocol and parallel multi-threaded architecture. It supports NFS, SMB, HDFS, S3, EFS, FSx, and more as transfer endpoints.
examples:
- key_count: 4
  name: Agent Example
  slug: agent-example
- key_count: 3
  name: Create Location S3 Request Example
  slug: create-location-s3-request-example
- key_count: 3
  name: Create Task Request Example
  slug: create-task-request-example
- key_count: 1
  name: Create Task Response Example
  slug: create-task-response-example
- key_count: 2
  name: Error Example
  slug: error-example
- key_count: 3
  name: Location Example
  slug: location-example
- key_count: 5
  name: Options Example
  slug: options-example
- key_count: 5
  name: Task Example
  slug: task-example
- key_count: 5
  name: Task Execution Example
  slug: task-execution-example
- key_count: 3
  name: Task List Entry Example
  slug: task-list-entry-example
features:
- description: Transfer data at speeds up to 10 times faster than open-source tools using purpose-built multi-threaded network protocol over TLS.
  name: High-Speed Data Transfer
- description: Connect to NFS, SMB, HDFS, Amazon S3, Amazon EFS, FSx for Windows, FSx for Lustre, and FSx for NetApp ONTAP as transfer endpoints.
  name: Multi-Protocol Support
- description: Automatically verify data integrity using checksums at both source and destination to ensure byte-for-byte data consistency after transfer.
  name: Automated Data Validation
- description: Configure recurring scheduled transfers on hourly, daily, or weekly cadences for ongoing data synchronization between systems.
  name: Scheduled Transfers
- description: Deploy the DataSync agent VM on-premises to connect local NFS and SMB storage to AWS without opening inbound firewall ports.
  name: On-Premises Agent
- description: Control the network bandwidth consumed by DataSync transfers to minimize impact on production workloads during business hours.
  name: Bandwidth Throttling
- description: Monitor transfer metrics, task execution history, and set up alarms for failed transfers using Amazon CloudWatch.
  name: CloudWatch Integration
finops:
- has_sources: true
  method: derived
  name: Amazon DataSync Finops
  primary_unit: gigabyte (gb)
  service_category: ''
  slug: amazon-datasync-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-datasync.png
integrations:
- description: Primary cloud storage destination supporting all S3 storage classes including Glacier for cost-effective data archival.
  name: Amazon S3
- description: Transfer data to and from Amazon Elastic File System for shared file storage accessible from multiple EC2 instances.
  name: Amazon EFS
- description: Integrate with FSx for Windows, FSx for Lustre, and FSx for NetApp ONTAP as high-performance managed file system destinations.
  name: Amazon FSx
- description: Receive DataSync task execution metrics, transfer rates, and error alerts in CloudWatch for monitoring and incident response.
  name: Amazon CloudWatch
- description: Use Snowball for initial bulk data transfer followed by DataSync for ongoing incremental synchronization after migration.
  name: AWS Snowball
- description: Combine Storage Gateway for cache-based hybrid access with DataSync for bulk data movement between on-premises and cloud.
  name: AWS Storage Gateway
json_schemas:
- name: Agent
  property_count: 4
  slug: agent
- name: CreateAgentRequest
  property_count: 6
  slug: amazon-datasync-create-agent-request
- name: CreateLocationAzureBlobRequest
  property_count: 11
  slug: amazon-datasync-create-location-azure-blob-request
- name: CreateLocationAzureBlobResponse
  property_count: 1
  slug: amazon-datasync-create-location-azure-blob-response
- name: CreateLocationEfsRequest
  property_count: 7
  slug: amazon-datasync-create-location-efs-request
- name: CreateLocationEfsResponse
  property_count: 1
  slug: amazon-datasync-create-location-efs-response
- name: CreateLocationFsxLustreRequest
  property_count: 4
  slug: amazon-datasync-create-location-fsx-lustre-request
- name: CreateLocationFsxLustreResponse
  property_count: 1
  slug: amazon-datasync-create-location-fsx-lustre-response
- name: CreateLocationFsxOntapRequest
  property_count: 5
  slug: amazon-datasync-create-location-fsx-ontap-request
- name: CreateLocationFsxOntapResponse
  property_count: 1
  slug: amazon-datasync-create-location-fsx-ontap-response
- name: CreateLocationFsxOpenZfsRequest
  property_count: 5
  slug: amazon-datasync-create-location-fsx-open-zfs-request
- name: CreateLocationFsxOpenZfsResponse
  property_count: 1
  slug: amazon-datasync-create-location-fsx-open-zfs-response
- name: CreateLocationFsxWindowsRequest
  property_count: 9
  slug: amazon-datasync-create-location-fsx-windows-request
- name: CreateLocationFsxWindowsResponse
  property_count: 1
  slug: amazon-datasync-create-location-fsx-windows-response
- name: CreateLocationHdfsRequest
  property_count: 15
  slug: amazon-datasync-create-location-hdfs-request
- name: CreateLocationHdfsResponse
  property_count: 1
  slug: amazon-datasync-create-location-hdfs-response
- name: CreateLocationNfsRequest
  property_count: 5
  slug: amazon-datasync-create-location-nfs-request
- name: CreateLocationNfsResponse
  property_count: 1
  slug: amazon-datasync-create-location-nfs-response
- name: CreateLocationObjectStorageRequest
  property_count: 13
  slug: amazon-datasync-create-location-object-storage-request
- name: CreateLocationObjectStorageResponse
  property_count: 1
  slug: amazon-datasync-create-location-object-storage-response
- name: CreateLocationSmbRequest
  property_count: 15
  slug: amazon-datasync-create-location-smb-request
- name: CreateLocationSmbResponse
  property_count: 1
  slug: amazon-datasync-create-location-smb-response
- name: DeleteAgentRequest
  property_count: 1
  slug: amazon-datasync-delete-agent-request
- name: DescribeAgentResponse
  property_count: 8
  slug: amazon-datasync-describe-agent-response
- name: DescribeLocationAzureBlobRequest
  property_count: 1
  slug: amazon-datasync-describe-location-azure-blob-request
- name: DescribeLocationAzureBlobResponse
  property_count: 11
  slug: amazon-datasync-describe-location-azure-blob-response
- name: DescribeLocationEfsRequest
  property_count: 1
  slug: amazon-datasync-describe-location-efs-request
- name: DescribeLocationEfsResponse
  property_count: 7
  slug: amazon-datasync-describe-location-efs-response
- name: DescribeLocationFsxLustreRequest
  property_count: 1
  slug: amazon-datasync-describe-location-fsx-lustre-request
- name: DescribeLocationFsxLustreResponse
  property_count: 4
  slug: amazon-datasync-describe-location-fsx-lustre-response
- name: DescribeLocationFsxOntapRequest
  property_count: 1
  slug: amazon-datasync-describe-location-fsx-ontap-request
- name: DescribeLocationFsxOntapResponse
  property_count: 7
  slug: amazon-datasync-describe-location-fsx-ontap-response
- name: DescribeLocationFsxOpenZfsRequest
  property_count: 1
  slug: amazon-datasync-describe-location-fsx-open-zfs-request
- name: DescribeLocationFsxOpenZfsResponse
  property_count: 5
  slug: amazon-datasync-describe-location-fsx-open-zfs-response
- name: DescribeLocationFsxWindowsRequest
  property_count: 1
  slug: amazon-datasync-describe-location-fsx-windows-request
- name: DescribeLocationFsxWindowsResponse
  property_count: 9
  slug: amazon-datasync-describe-location-fsx-windows-response
- name: DescribeLocationHdfsRequest
  property_count: 1
  slug: amazon-datasync-describe-location-hdfs-request
- name: DescribeLocationHdfsResponse
  property_count: 15
  slug: amazon-datasync-describe-location-hdfs-response
- name: DescribeLocationNfsRequest
  property_count: 1
  slug: amazon-datasync-describe-location-nfs-request
- name: DescribeLocationNfsResponse
  property_count: 5
  slug: amazon-datasync-describe-location-nfs-response
- name: DescribeLocationObjectStorageRequest
  property_count: 1
  slug: amazon-datasync-describe-location-object-storage-request
- name: DescribeLocationObjectStorageResponse
  property_count: 12
  slug: amazon-datasync-describe-location-object-storage-response
- name: DescribeLocationS3Response
  property_count: 6
  slug: amazon-datasync-describe-location-s3-response
- name: DescribeLocationSmbRequest
  property_count: 1
  slug: amazon-datasync-describe-location-smb-request
- name: DescribeLocationSmbResponse
  property_count: 13
  slug: amazon-datasync-describe-location-smb-response
- name: DescribeTaskExecutionRequest
  property_count: 1
  slug: amazon-datasync-describe-task-execution-request
- name: DescribeTaskExecutionResponse
  property_count: 35
  slug: amazon-datasync-describe-task-execution-response
- name: ListAgentsRequest
  property_count: 2
  slug: amazon-datasync-list-agents-request
- name: ListAgentsResponse
  property_count: 2
  slug: amazon-datasync-list-agents-response
- name: ListLocationsRequest
  property_count: 3
  slug: amazon-datasync-list-locations-request
- name: ListTagsForResourceRequest
  property_count: 3
  slug: amazon-datasync-list-tags-for-resource-request
- name: ListTaskExecutionsRequest
  property_count: 3
  slug: amazon-datasync-list-task-executions-request
- name: ListTaskExecutionsResponse
  property_count: 2
  slug: amazon-datasync-list-task-executions-response
- name: StartTaskExecutionRequest
  property_count: 7
  slug: amazon-datasync-start-task-execution-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-datasync-tag-resource-request
- name: Amazon DataSync Task
  property_count: 12
  slug: amazon-datasync-task
- name: UpdateAgentRequest
  property_count: 2
  slug: amazon-datasync-update-agent-request
- name: UpdateLocationAzureBlobRequest
  property_count: 10
  slug: amazon-datasync-update-location-azure-blob-request
- name: UpdateLocationAzureBlobResponse
  property_count: 0
  slug: amazon-datasync-update-location-azure-blob-response
- name: UpdateLocationEfsRequest
  property_count: 5
  slug: amazon-datasync-update-location-efs-request
- name: UpdateLocationEfsResponse
  property_count: 0
  slug: amazon-datasync-update-location-efs-response
- name: UpdateLocationFsxLustreRequest
  property_count: 2
  slug: amazon-datasync-update-location-fsx-lustre-request
- name: UpdateLocationFsxLustreResponse
  property_count: 0
  slug: amazon-datasync-update-location-fsx-lustre-response
- name: UpdateLocationFsxOntapRequest
  property_count: 3
  slug: amazon-datasync-update-location-fsx-ontap-request
- name: UpdateLocationFsxOntapResponse
  property_count: 0
  slug: amazon-datasync-update-location-fsx-ontap-response
- name: UpdateLocationFsxOpenZfsRequest
  property_count: 3
  slug: amazon-datasync-update-location-fsx-open-zfs-request
- name: UpdateLocationFsxOpenZfsResponse
  property_count: 0
  slug: amazon-datasync-update-location-fsx-open-zfs-response
- name: UpdateLocationFsxWindowsRequest
  property_count: 7
  slug: amazon-datasync-update-location-fsx-windows-request
- name: UpdateLocationFsxWindowsResponse
  property_count: 0
  slug: amazon-datasync-update-location-fsx-windows-response
- name: UpdateLocationHdfsRequest
  property_count: 15
  slug: amazon-datasync-update-location-hdfs-request
- name: UpdateLocationHdfsResponse
  property_count: 0
  slug: amazon-datasync-update-location-hdfs-response
- name: UpdateLocationNfsRequest
  property_count: 5
  slug: amazon-datasync-update-location-nfs-request
- name: UpdateLocationNfsResponse
  property_count: 0
  slug: amazon-datasync-update-location-nfs-response
- name: UpdateLocationObjectStorageRequest
  property_count: 12
  slug: amazon-datasync-update-location-object-storage-request
- name: UpdateLocationObjectStorageResponse
  property_count: 0
  slug: amazon-datasync-update-location-object-storage-response
- name: UpdateLocationS3Request
  property_count: 4
  slug: amazon-datasync-update-location-s3-request
- name: UpdateLocationSmbRequest
  property_count: 15
  slug: amazon-datasync-update-location-smb-request
- name: UpdateLocationSmbResponse
  property_count: 0
  slug: amazon-datasync-update-location-smb-response
- name: UpdateTaskExecutionRequest
  property_count: 2
  slug: amazon-datasync-update-task-execution-request
- name: UpdateTaskRequest
  property_count: 9
  slug: amazon-datasync-update-task-request
- name: Create Location S3 Request
  property_count: 4
  slug: create-location-s3-request
- name: Create Task Request
  property_count: 6
  slug: create-task-request
- name: Create Task Response
  property_count: 1
  slug: create-task-response
- name: Error
  property_count: 2
  slug: error
- name: Location
  property_count: 3
  slug: location
- name: Options
  property_count: 5
  slug: options
- name: Task Execution
  property_count: 6
  slug: task-execution
- name: Task List Entry
  property_count: 3
  slug: task-list-entry
- name: Task
  property_count: 7
  slug: task
json_structures:
- name: Agent Structure
  property_count: 0
  slug: agent-structure
- name: Create Location S3 Request Structure
  property_count: 0
  slug: create-location-s3-request-structure
- name: Create Task Request Structure
  property_count: 0
  slug: create-task-request-structure
- name: Create Task Response Structure
  property_count: 0
  slug: create-task-response-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: Location Structure
  property_count: 0
  slug: location-structure
- name: Options Structure
  property_count: 0
  slug: options-structure
- name: Task Execution Structure
  property_count: 0
  slug: task-execution-structure
- name: Task List Entry Structure
  property_count: 0
  slug: task-list-entry-structure
- name: Task Structure
  property_count: 0
  slug: task-structure
jsonld:
- class_count: 0
  name: Amazon Datasync Context
  property_count: 3
  slug: amazon-datasync-context
layout: provider
modified: '2026-11-11'
name: Amazon DataSync
nav: Providers
network: true
overview: 'Amazon DataSync is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Amazon DataSync REST API, Datasync Agent API, Datasync Location Azure Blob API, and 11 more. Tagged areas include Amazon Web Services, Data Transfer, Migration, Storage, and Automation.


  The Amazon DataSync catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DataSync''s developer surface includes getting-started guide, CLI, changelog, authentication, developer portal, documentation, support, and 52 more developer resources.'
plans:
- name: Amazon DataSync Plans Pricing
  plan_count: 3
  slug: amazon-datasync-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Amazon DataSync Rate Limits
  slug: amazon-datasync-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon DataSync — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-datasync-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon DataSync API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-datasync-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Amazon DataSync API Rules
  rule_count: 21
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 7
  slug: amazon-datasync-spectral-rules
score:
  band: exemplar
  composite: 80.9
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
    base: 78.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.91
  coverage:
    artifact_dirs: 48
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 82.0
    discoverability: 91.1
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 80.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-datasync/amazon-datasync-2026-06-20T171614.png
security:
- kind: authentication
  name: Amazon DataSync Authentication
  slug: amazon-datasync-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon DataSync Domain Security
  slug: amazon-datasync-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DataSync Vulnerability Disclosure
  slug: amazon-datasync-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DataSync Trust Center
  slug: amazon-datasync-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-datasync-manage-agents
  slug: amazon-datasync-manage-agents
  url: https://artifacts.apis.io/amazon-datasync/skills/amazon-datasync-manage-agents.md
- name: amazon-datasync-transfer-to-s3
  slug: amazon-datasync-transfer-s3
  url: https://artifacts.apis.io/amazon-datasync/skills/amazon-datasync-transfer-s3.md
slug: amazon-datasync
tags:
- Amazon Web Services
- Data Transfer
- Migration
- Storage
- Automation
- Hybrid Cloud
use_cases:
- description: Migrate petabytes of data from on-premises NAS and SAN systems to Amazon S3 or EFS during cloud adoption and data center exit projects.
  name: Data Center Migration
- description: Keep on-premises and cloud storage in sync on a scheduled basis for hybrid cloud architectures and distributed workloads.
  name: Ongoing Hybrid Synchronization
- description: Transfer on-premises file data to Amazon S3 Glacier for cost-effective long-term archival and backup storage.
  name: Backup and Archive to Cloud
- description: Transfer datasets between AWS Regions or across AWS accounts for data sharing, disaster recovery, or multi-region analytics.
  name: Data Distribution
- description: Stage large datasets from S3 or on-premises storage to FSx for Lustre for high-performance computing workloads on AWS.
  name: HPC Data Staging
website: https://aws.amazon.com/datasync/
---
