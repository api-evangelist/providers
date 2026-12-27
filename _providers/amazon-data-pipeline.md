---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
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
    idempotency: documented
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Amazon Data Pipeline Agentic Access
  operation_count: 22
  slug: amazon-data-pipeline-agentic-access
  summary_line: 22 operations · 17 acting
api_count: 5
apis:
- baseURL: https://datapipeline.amazonaws.com
  baseurl_source: declared
  description: Operations for managing pipeline object definitions
  name: Amazon Data Pipeline Objects API
  phrasing_intents:
  - id: GetPipelineDefinition
    intent: Get a pipeline's definition
    question: What does a pipeline's definition contain?
  - id: PutPipelineDefinition
    intent: Save a pipeline's definition
    question: How do I add tasks and schedules to a pipeline?
  - id: ValidatePipelineDefinition
    intent: Validate a pipeline definition
    question: Can I check a pipeline definition for errors before saving it?
  phrasing_ops: 3
  slug: amazon-data-pipeline-pipeline-objects-api
- baseURL: https://datapipeline.amazonaws.com
  baseurl_source: declared
  description: Operations for managing pipeline execution and task runs
  name: Amazon Data Pipeline Runs API
  phrasing_intents:
  - id: ActivatePipeline
    intent: Activate a pipeline for processing
    question: How do I start a pipeline running after fixing its components?
  - id: DeactivatePipeline
    intent: Pause a running pipeline
    question: How do I temporarily stop a pipeline that's failing?
  - id: QueryObjects
    intent: Find object names in a pipeline
    question: Which components or instances match a condition in my pipeline?
  - id: DescribeObjects
    intent: Get the definitions of pipeline objects
    question: What properties do the objects in my pipeline have?
  phrasing_ops: 4
  slug: amazon-data-pipeline-pipeline-runs-api
- baseURL: https://datapipeline.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data pipelines
  name: Amazon Data Pipeline Pipelines API
  phrasing_intents:
  - id: CreatePipeline
    intent: Create an empty pipeline
    question: How do I create a new empty pipeline to schedule data jobs?
  - id: DeletePipeline
    intent: Delete a pipeline and its history
    question: How do I permanently delete a pipeline and all its run history?
  - id: DescribePipelines
    intent: Describe pipeline metadata
    question: What state and owner does a pipeline have, and how do I check them?
  - id: ListPipelines
    intent: List my active pipelines
    question: Which of my pipelines are still active?
  phrasing_ops: 4
  slug: amazon-data-pipeline-pipelines-api
- baseURL: https://datapipeline.amazonaws.com
  baseurl_source: declared
  description: Operations for managing pipeline tags
  name: Amazon Data Pipeline Tags API
  phrasing_intents:
  - id: AddTags
    intent: Add tags to a Data Pipeline
    question: How do I tag a Data Pipeline for cost allocation?
  - id: RemoveTags
    intent: Remove tags from a Data Pipeline
    question: How do I remove tags from a Data Pipeline?
  phrasing_ops: 2
  slug: amazon-data-pipeline-tags-api
- baseURL: https://datapipeline.amazonaws.com
  baseurl_source: declared
  description: The Data Pipeline Operations API from Amazon Data Pipeline — 6 operation(s) for data pipeline operations.
  name: Amazon Data Pipeline Data Pipeline Operations API
  phrasing_intents:
  - id: ActivatePipeline
    intent: Activate a pipeline
    question: How do I start a pipeline running after it's been created?
  - id: DeactivatePipeline
    intent: Deactivate a running pipeline
    question: How do I pause a pipeline that's running so I can investigate a problem?
  - id: EvaluateExpression
    intent: Evaluate an expression in a pipeline object
    question: Can a task runner evaluate a SQL query stored in Amazon S3?
  - id: PollForTask
    intent: Poll for a task to perform
    question: How does a task runner get a task to run on a pipeline?
  - id: QueryObjects
    intent: Query a pipeline's objects
    question: Which components or instances in a pipeline match a query?
  - id: ReportTaskProgress
    intent: Report progress on a task
    question: How often must a task runner report progress on a task?
  - id: ReportTaskRunnerHeartbeat
    intent: Report a task runner heartbeat
    question: How does a task runner keep its instance alive in AWS Data Pipeline?
  - id: SetStatus
    intent: Set the status of pipeline objects
    question: How do I pause or resume a pipeline component?
  phrasing_ops: 9
  slug: amazon-data-pipeline-operations-api
arazzos:
- description: Copy an existing pipeline's definition into a brand-new pipeline and activate it.
  name: Amazon Data Pipeline Clone Pipeline
  slug: amazon-data-pipeline-clone-pipeline-workflow
- description: Stop a running pipeline and then permanently remove it and its run history.
  name: Amazon Data Pipeline Deactivate and Delete
  slug: amazon-data-pipeline-deactivate-and-delete-workflow
- description: Confirm a pipeline exists and then export its active definition objects.
  name: Amazon Data Pipeline Export Definition
  slug: amazon-data-pipeline-export-definition-workflow
- description: Find running task instances in a pipeline and pull their full object definitions.
  name: Amazon Data Pipeline Inspect Running Tasks
  slug: amazon-data-pipeline-inspect-running-tasks-workflow
- description: List all accessible pipelines and pull full metadata for the first page of them.
  name: Amazon Data Pipeline List and Describe
  slug: amazon-data-pipeline-list-and-describe-workflow
- description: Create an empty pipeline, populate its definition, activate it, and confirm its state.
  name: Amazon Data Pipeline Provision and Activate
  slug: amazon-data-pipeline-provision-and-activate-workflow
- description: Deactivate a pipeline, write a new definition, then reactivate it with the new objects.
  name: Amazon Data Pipeline Redeploy Definition
  slug: amazon-data-pipeline-redeploy-definition-workflow
- description: Add governance tags to a pipeline and confirm they are attached.
  name: Amazon Data Pipeline Tag and Confirm
  slug: amazon-data-pipeline-tag-and-confirm-workflow
- description: Validate a candidate pipeline definition and only commit it when it is error free.
  name: Amazon Data Pipeline Validate Then Put Definition
  slug: amazon-data-pipeline-validate-then-put-definition-workflow
artifact_total: 105
collections:
- collection_type: postman
  name: AWS Data Pipeline API
  slug: postman-amazon-data-pipeline
- collection_type: open
  name: AWS Data Pipeline Pipeline Objects API
  slug: open-amazon-data-pipeline-pipeline-objects-api
- collection_type: open
  name: AWS Data Pipeline Pipeline Objects Pipeline Runs API
  slug: open-amazon-data-pipeline-pipeline-runs-api
- collection_type: open
  name: AWS Data Pipeline Pipeline Objects Pipelines API
  slug: open-amazon-data-pipeline-pipelines-api
- collection_type: open
  name: AWS Data Pipeline Pipeline Objects Tags API
  slug: open-amazon-data-pipeline-tags-api
- collection_type: open
  name: AWS Data Pipeline API
  slug: open-amazon-data-pipeline
common:
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/rules/amazon-data-pipeline-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-pipeline-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/rules/amazon-data-pipeline-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-pipeline-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/rules/amazon-data-pipeline-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-pipeline-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/vocabulary/amazon-data-pipeline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-pipeline-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/data-model/amazon-data-pipeline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-data-pipeline-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-pipeline/cli/amazon-data-pipeline-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-data-pipeline-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/conventions/amazon-data-pipeline-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-data-pipeline-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/conventions/amazon-data-pipeline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-data-pipeline-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/amazonvrp
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/lifecycle/amazon-data-pipeline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-data-pipeline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/errors/amazon-data-pipeline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-data-pipeline-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/conformance/amazon-data-pipeline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-data-pipeline-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-data-pipeline/llms/amazon-data-pipeline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-data-pipeline-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-data-pipeline/well-known/amazon-data-pipeline-aws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-data-pipeline-aws-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-data-pipeline/well-known/amazon-data-pipeline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-data-pipeline-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-pipeline/hosts/amazon-data-pipeline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-data-pipeline-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-pipeline/vendors/amazon-data-pipeline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-data-pipeline-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-pipeline/packages/amazon-data-pipeline-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-data-pipeline-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-pipeline/packages/amazon-data-pipeline-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-data-pipeline-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/datapipeline/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/datapipeline/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: operate
  href: https://artifacts.apis.io/amazon-data-pipeline/rate-limits/amazon-data-pipeline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-data-pipeline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-data-pipeline/finops/amazon-data-pipeline-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-data-pipeline-finops.yml
- group: company
  title: ''
  type: Website
  url: https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html
- group: agent
  href: https://artifacts.apis.io/amazon-data-pipeline/agentic-access/amazon-data-pipeline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-data-pipeline-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-pipeline/security/amazon-data-pipeline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-data-pipeline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-pipeline/security/amazon-data-pipeline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-data-pipeline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-pipeline/security/amazon-data-pipeline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-data-pipeline-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-pipeline/authentication/amazon-data-pipeline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-data-pipeline-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-data-pipeline/overview
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-clone-pipeline-workflow.yml
  title: Amazon Data Pipeline Clone Pipeline
  type: Arazzo
  url: arazzo/amazon-data-pipeline-clone-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-deactivate-and-delete-workflow.yml
  title: Amazon Data Pipeline Deactivate and Delete
  type: Arazzo
  url: arazzo/amazon-data-pipeline-deactivate-and-delete-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-export-definition-workflow.yml
  title: Amazon Data Pipeline Export Definition
  type: Arazzo
  url: arazzo/amazon-data-pipeline-export-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-inspect-running-tasks-workflow.yml
  title: Amazon Data Pipeline Inspect Running Tasks
  type: Arazzo
  url: arazzo/amazon-data-pipeline-inspect-running-tasks-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-list-and-describe-workflow.yml
  title: Amazon Data Pipeline List and Describe
  type: Arazzo
  url: arazzo/amazon-data-pipeline-list-and-describe-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-provision-and-activate-workflow.yml
  title: Amazon Data Pipeline Provision and Activate
  type: Arazzo
  url: arazzo/amazon-data-pipeline-provision-and-activate-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-redeploy-definition-workflow.yml
  title: Amazon Data Pipeline Redeploy Definition
  type: Arazzo
  url: arazzo/amazon-data-pipeline-redeploy-definition-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-tag-and-confirm-workflow.yml
  title: Amazon Data Pipeline Tag and Confirm
  type: Arazzo
  url: arazzo/amazon-data-pipeline-tag-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/arazzo/amazon-data-pipeline-validate-then-put-definition-workflow.yml
  title: Amazon Data Pipeline Validate Then Put Definition
  type: Arazzo
  url: arazzo/amazon-data-pipeline-validate-then-put-definition-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/datapipeline/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/datapipeline/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/datapipeline/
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
  href: https://artifacts.apis.io/amazon-data-pipeline/rules/amazon-data-pipeline-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-data-pipeline-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-pipeline/vocabulary/amazon-data-pipeline-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-pipeline-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-data-pipeline/terms/amazon-data-pipeline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-data-pipeline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-pipeline/privacy/amazon-data-pipeline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-data-pipeline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-pipeline/compliance/amazon-data-pipeline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-data-pipeline-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-pipeline/eligibility/amazon-data-pipeline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-data-pipeline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-data-pipeline/ai-preferences/amazon-data-pipeline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-data-pipeline-ai-preferences.yml
created: '2024-01-15'
description: AWS Data Pipeline is a web service that helps you reliably process and move data between different AWS compute and storage services, as well as on-premises data sources, at specified intervals. With AWS Data Pipeline, you can regularly access your data where it is stored, transform and process it at scale, and efficiently transfer the results to AWS services such as Amazon S3, Amazon RDS, Amazon DynamoDB, and Amazon EMR. It supports data-driven workflows with retry, failure handling, and scheduling capabilities.
examples:
- key_count: 2
  name: Activate Pipeline Request Example
  slug: activate-pipeline-request-example
- key_count: 1
  name: Create Pipeline Output Example
  slug: create-pipeline-output-example
- key_count: 3
  name: Create Pipeline Request Example
  slug: create-pipeline-request-example
- key_count: 1
  name: Describe Pipelines Output Example
  slug: describe-pipelines-output-example
- key_count: 1
  name: Describe Pipelines Request Example
  slug: describe-pipelines-request-example
- key_count: 2
  name: Error Example
  slug: error-example
- key_count: 2
  name: Field Example
  slug: field-example
- key_count: 3
  name: Get Pipeline Definition Output Example
  slug: get-pipeline-definition-output-example
- key_count: 2
  name: List Pipelines Output Example
  slug: list-pipelines-output-example
- key_count: 4
  name: Pipeline Description Example
  slug: pipeline-description-example
- key_count: 2
  name: Pipeline Id Name Example
  slug: pipeline-id-name-example
- key_count: 3
  name: Pipeline Object Example
  slug: pipeline-object-example
- key_count: 3
  name: Put Pipeline Definition Output Example
  slug: put-pipeline-definition-output-example
- key_count: 2
  name: Query Objects Output Example
  slug: query-objects-output-example
- key_count: 2
  name: Tag Example
  slug: tag-example
- key_count: 2
  name: Validation Error Example
  slug: validation-error-example
features:
- description: Define complex data processing workflows with activities, data nodes, schedules, and preconditions using a declarative pipeline definition.
  name: Data-Driven Workflows
- description: Move and transform data between Amazon S3, Amazon RDS, Amazon DynamoDB, Amazon Redshift, and Amazon EMR in a single pipeline.
  name: Multi-Service Integration
- description: Schedule pipeline runs at fixed intervals (hourly, daily, weekly) or trigger them based on data availability preconditions.
  name: Flexible Scheduling
- description: Configure automatic retries for failed activities with configurable retry intervals, timeout settings, and failure notifications.
  name: Automated Retry and Failure Handling
- description: Process data from on-premises databases and file systems using the Data Pipeline Task Runner agent installed locally.
  name: On-Premises Data Support
- description: Launch and manage Amazon EMR clusters as pipeline resources to run Hive, Pig, and MapReduce jobs as part of data workflows.
  name: EMR Integration
- description: Manage active and latest pipeline definition versions, enabling updates to running pipelines without disrupting current execution.
  name: Pipeline Versioning
finops:
- has_sources: false
  method: generated
  name: Amazon Data Pipeline Finops
  primary_unit: request
  service_category: API
  slug: amazon-data-pipeline-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-data-pipeline.png
integrations:
- description: Primary data node type for reading input data and writing output data in pipeline ETL activities using S3DataNode.
  name: Amazon S3
- description: Managed Hadoop/Spark cluster resource for running large-scale data processing activities including Hive, Pig, and MapReduce jobs.
  name: Amazon EMR
- description: Relational database data node for SQL-based data extraction and loading between RDS instances and S3 or Redshift.
  name: Amazon RDS
- description: NoSQL data node for importing and exporting DynamoDB table data in pipeline activities for batch processing workflows.
  name: Amazon DynamoDB
- description: Data warehouse target for loading processed pipeline output data for business intelligence and analytics queries.
  name: Amazon Redshift
- description: Modern alternative managed ETL service that can complement or replace Data Pipeline for serverless data transformation workflows.
  name: AWS Glue
- description: Monitor pipeline execution status, set up alarms for pipeline failures, and track activity completion metrics.
  name: Amazon CloudWatch
json_schemas:
- name: Activate Pipeline Request
  property_count: 2
  slug: activate-pipeline-request
- name: PollForTaskInput
  property_count: 3
  slug: amazon-data-pipeline-poll-for-task-input
- name: QueryObjectsInput
  property_count: 5
  slug: amazon-data-pipeline-query-objects-input
- name: QueryObjectsOutput
  property_count: 3
  slug: amazon-data-pipeline-query-objects-output
- name: ReportTaskRunnerHeartbeatInput
  property_count: 3
  slug: amazon-data-pipeline-report-task-runner-heartbeat-input
- name: SetStatusInput
  property_count: 3
  slug: amazon-data-pipeline-set-status-input
- name: SetTaskStatusInput
  property_count: 5
  slug: amazon-data-pipeline-set-task-status-input
- name: Create Pipeline Output
  property_count: 1
  slug: create-pipeline-output
- name: Create Pipeline Request
  property_count: 4
  slug: create-pipeline-request
- name: Describe Pipelines Output
  property_count: 1
  slug: describe-pipelines-output
- name: Describe Pipelines Request
  property_count: 1
  slug: describe-pipelines-request
- name: Error
  property_count: 2
  slug: error
- name: Field
  property_count: 3
  slug: field
- name: Get Pipeline Definition Output
  property_count: 3
  slug: get-pipeline-definition-output
- name: List Pipelines Output
  property_count: 3
  slug: list-pipelines-output
- name: Pipeline Description
  property_count: 4
  slug: pipeline-description
- name: Pipeline ID Name
  property_count: 2
  slug: pipeline-id-name
- name: Pipeline Object
  property_count: 3
  slug: pipeline-object
- name: Put Pipeline Definition Output
  property_count: 3
  slug: put-pipeline-definition-output
- name: Query Objects Output
  property_count: 3
  slug: query-objects-output
- name: Tag
  property_count: 2
  slug: tag
- name: Validation Error
  property_count: 2
  slug: validation-error
json_structures:
- name: Activate Pipeline Request Structure
  property_count: 0
  slug: activate-pipeline-request-structure
- name: Create Pipeline Output Structure
  property_count: 0
  slug: create-pipeline-output-structure
- name: Create Pipeline Request Structure
  property_count: 0
  slug: create-pipeline-request-structure
- name: Describe Pipelines Output Structure
  property_count: 0
  slug: describe-pipelines-output-structure
- name: Describe Pipelines Request Structure
  property_count: 0
  slug: describe-pipelines-request-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: Field Structure
  property_count: 0
  slug: field-structure
- name: Get Pipeline Definition Output Structure
  property_count: 0
  slug: get-pipeline-definition-output-structure
- name: List Pipelines Output Structure
  property_count: 0
  slug: list-pipelines-output-structure
- name: Pipeline Description Structure
  property_count: 0
  slug: pipeline-description-structure
- name: Pipeline Id Name Structure
  property_count: 0
  slug: pipeline-id-name-structure
- name: Pipeline Object Structure
  property_count: 0
  slug: pipeline-object-structure
- name: Put Pipeline Definition Output Structure
  property_count: 0
  slug: put-pipeline-definition-output-structure
- name: Query Objects Output Structure
  property_count: 0
  slug: query-objects-output-structure
- name: Tag Structure
  property_count: 0
  slug: tag-structure
- name: Validation Error Structure
  property_count: 0
  slug: validation-error-structure
jsonld:
- class_count: 0
  name: Amazon Data Pipeline Context
  property_count: 30
  slug: amazon-data-pipeline-context
layout: provider
modified: '2026-09-16'
name: Amazon Data Pipeline
nav: Providers
network: true
overview: 'Amazon Data Pipeline is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Objects API, Runs API, Pipelines API, and 2 more. Tagged areas include Amazon Web Services, Data Processing, ETL, Workflows, and Data Pipeline.


  The Amazon Data Pipeline catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Data Pipeline''s developer surface includes CLI, pricing, API reference, getting-started guide, authentication, developer portal, documentation, and 54 more developer resources.'
plans:
- name: Amazon Data Pipeline Plans Pricing
  plan_count: 0
  slug: amazon-data-pipeline-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 34
  name: Amazon Data Pipeline Rate Limits
  slug: amazon-data-pipeline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Data Pipeline — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-data-pipeline-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Data Pipeline API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: amazon-data-pipeline-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Data Pipeline API Rules
  rule_count: 26
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 8
  slug: amazon-data-pipeline-spectral-rules
score:
  band: exemplar
  composite: 70.8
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
    base: 68.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.84
  coverage:
    artifact_dirs: 46
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 70.9
    discoverability: 89.3
    operational_transparency: 64.3
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
screenshot: https://apis.io/screenshots/amazon-data-pipeline/amazon-data-pipeline-2026-06-20T171620.png
security:
- kind: authentication
  name: Amazon Data Pipeline Authentication
  slug: amazon-data-pipeline-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Data Pipeline Domain Security
  slug: amazon-data-pipeline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Data Pipeline Vulnerability Disclosure
  slug: amazon-data-pipeline-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Amazon Data Pipeline Trust Center
  slug: amazon-data-pipeline-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-data-pipeline
tags:
- Amazon Web Services
- Data Processing
- ETL
- Workflows
- Data Pipeline
- Automation
use_cases:
- description: Schedule daily extraction, transformation, and loading of data from relational databases into S3 or Redshift for analytics processing.
  name: Daily ETL Workflows
- description: Process application and server log files from S3 using EMR activities to generate aggregated reports and analytics datasets.
  name: Log Processing Pipelines
- description: Migrate data between on-premises databases and AWS managed database services using scheduled pipeline activities.
  name: Database Migration
- description: Automate the ingestion and transformation of raw data into structured formats in S3 data lakes for downstream analytics.
  name: Data Lake Ingestion
- description: Replicate DynamoDB tables or S3 data across AWS regions using scheduled pipeline copy activities for disaster recovery.
  name: Cross-Region Data Replication
website: https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html
---
