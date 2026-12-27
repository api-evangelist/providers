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
    openapi_examples: false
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
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Amazon Mainframe Modernization Agentic Access
  operation_count: 38
  slug: amazon-mainframe-modernization-agentic-access
  summary_line: 38 operations · 17 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Applications API from Amazon Mainframe Modernization — 19 operation(s) for applications.
  name: Amazon Mainframe Modernization Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an application
    question: How do I create a new application with a definition file?
  - id: ListApplications
    intent: List applications in a runtime environment
    question: Which applications are deployed in my runtime environment?
  - id: GetApplication
    intent: Get an application's details
    question: What are the details of a specific application?
  - id: UpdateApplication
    intent: Update an application and create a new version
    question: How do I update an application's definition and create a new version?
  - id: DeleteApplication
    intent: Delete an application
    question: Can I delete an application that is still running?
  - id: CancelBatchJobExecution
    intent: Cancel a running batch job execution
    question: How do I stop a batch job that is still running?
  - id: CreateDataSetImportTask
    intent: Import data sets into an application
    question: How do I import mainframe data sets into a deployed application?
  - id: CreateDeployment
    intent: Deploy an application version to a runtime environment
    question: How do I deploy a specific application version to a runtime environment?
  phrasing_ops: 23
  slug: amazon-mainframe-modernization-applications-api
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Engine Versions API from Amazon Mainframe Modernization — 1 operation(s) for engine versions.
  name: Amazon Mainframe Modernization Engine Versions API
  phrasing_intents:
  - id: ListEngineVersions
    intent: List available engine versions
    question: Which engine versions are available for mainframe modernization?
  phrasing_ops: 1
  slug: amazon-mainframe-modernization-engine-versions-api
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Environments API from Amazon Mainframe Modernization — 2 operation(s) for environments.
  name: Amazon Mainframe Modernization Environments API
  phrasing_intents:
  - id: DeleteApplicationFromEnvironment
    intent: Remove an application from a runtime environment
    question: How do I detach an application from a runtime environment so I can delete the environment?
  - id: CreateEnvironment
    intent: Create a runtime environment
    question: How do I create a runtime environment for my mainframe applications?
  - id: ListEnvironments
    intent: List runtime environments
    question: Which runtime environments exist in my account?
  - id: GetEnvironment
    intent: Describe a runtime environment
    question: What are the settings of one runtime environment?
  - id: UpdateEnvironment
    intent: Update a runtime environment's settings
    question: Can I change the instance type or engine version of an existing environment?
  - id: DeleteEnvironment
    intent: Delete a runtime environment
    question: How do I delete a runtime environment?
  phrasing_ops: 6
  slug: amazon-mainframe-modernization-environments-api
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Signed Bi Url API from Amazon Mainframe Modernization — 1 operation(s) for signed bi url.
  name: Amazon Mainframe Modernization Signed Bi Url API
  phrasing_intents:
  - id: GetSignedBluinsightsUrl
    intent: Get a signed URL for Blu Insights
    question: How do I get a single sign-on URL for Blu Insights?
  phrasing_ops: 1
  slug: amazon-mainframe-modernization-signed-bi-url-api
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Mainframe Modernization — 2 operation(s) for tags.
  name: Amazon Mainframe Modernization Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are attached to a mainframe modernization resource?
  - id: TagResource
    intent: Tag a resource
    question: How do I add tags to a mainframe modernization application?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a resource?
  phrasing_ops: 3
  slug: amazon-mainframe-modernization-tags-api
- baseURL: https://m2.amazonaws.com
  baseurl_source: declared
  description: The Mainframe Modernization Operations API from Amazon Mainframe Modernization — 4 operation(s) for mainframe modernization operations.
  name: Amazon Mainframe Modernization Mainframe Modernization Operations API
  phrasing_intents:
  - id: CreateDataSetExportTask
    intent: Export an application's data sets
    question: How do I export all the data sets of a mainframe application?
  - id: GetDataSetExportTask
    intent: Check a data set export task
    question: Has my data set export finished?
  - id: ListDataSetExportHistory
    intent: List an application's data set exports
    question: Which data set exports have run for my application?
  - id: ListBatchJobRestartPoints
    intent: List restart points for a batch job
    question: Where can I restart a failed batch job step by step?
  phrasing_ops: 4
  slug: amazon-mainframe-modernization-operations-api
artifact_total: 552
collections:
- collection_type: postman
  name: AWSMainframeModernization Applications API
  slug: postman-amazon-mainframe-modernization-applications-api
- collection_type: postman
  name: AWSMainframeModernization Applications Engine Versions API
  slug: postman-amazon-mainframe-modernization-engine-versions-api
- collection_type: postman
  name: AWSMainframeModernization Applications Environments API
  slug: postman-amazon-mainframe-modernization-environments-api
- collection_type: postman
  name: AWSMainframeModernization Applications Signed Bi Url API
  slug: postman-amazon-mainframe-modernization-signed-bi-url-api
- collection_type: postman
  name: AWSMainframeModernization Applications Tags API
  slug: postman-amazon-mainframe-modernization-tags-api
- collection_type: open
  name: AWSMainframeModernization Applications API
  slug: open-amazon-mainframe-modernization-applications-api
- collection_type: open
  name: AWSMainframeModernization Applications Engine Versions API
  slug: open-amazon-mainframe-modernization-engine-versions-api
- collection_type: open
  name: AWSMainframeModernization Applications Environments API
  slug: open-amazon-mainframe-modernization-environments-api
- collection_type: open
  name: AWSMainframeModernization Applications Signed Bi Url API
  slug: open-amazon-mainframe-modernization-signed-bi-url-api
- collection_type: open
  name: AWSMainframeModernization Applications Tags API
  slug: open-amazon-mainframe-modernization-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/rules/amazon-mainframe-modernization-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mainframe-modernization-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/rules/amazon-mainframe-modernization-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mainframe-modernization-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/rules/amazon-mainframe-modernization-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-mainframe-modernization-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/vocabulary/amazon-mainframe-modernization-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mainframe-modernization-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/data-model/amazon-mainframe-modernization-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-mainframe-modernization-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-mainframe-modernization/cli/amazon-mainframe-modernization-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-mainframe-modernization-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/conventions/amazon-mainframe-modernization-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-mainframe-modernization-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/conventions/amazon-mainframe-modernization-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-mainframe-modernization-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/lifecycle/amazon-mainframe-modernization-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-mainframe-modernization-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/errors/amazon-mainframe-modernization-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-mainframe-modernization-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/conformance/amazon-mainframe-modernization-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-mainframe-modernization-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-mainframe-modernization/llms/amazon-mainframe-modernization-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-mainframe-modernization-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-mainframe-modernization/well-known/amazon-mainframe-modernization-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-mainframe-modernization-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-mainframe-modernization/well-known/amazon-mainframe-modernization-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-mainframe-modernization-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-mainframe-modernization/hosts/amazon-mainframe-modernization-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-mainframe-modernization-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-mainframe-modernization/vendors/amazon-mainframe-modernization-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-mainframe-modernization-vendors.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-mainframe-modernization/plans/amazon-mainframe-modernization-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-mainframe-modernization-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-mainframe-modernization/rate-limits/amazon-mainframe-modernization-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-mainframe-modernization-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-mainframe-modernization/finops/amazon-mainframe-modernization-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-mainframe-modernization-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/mainframe-modernization/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-mainframe-modernization/overview
- group: agent
  href: https://artifacts.apis.io/amazon-mainframe-modernization/agentic-access/amazon-mainframe-modernization-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-mainframe-modernization-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mainframe-modernization/security/amazon-mainframe-modernization-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-mainframe-modernization-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mainframe-modernization/security/amazon-mainframe-modernization-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-mainframe-modernization-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mainframe-modernization/security/amazon-mainframe-modernization-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-mainframe-modernization-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-mainframe-modernization/authentication/amazon-mainframe-modernization-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-mainframe-modernization-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/mainframe-modernization/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/m2/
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
  url: https://aws.amazon.com/blogs/modernizing-with-aws/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/m2/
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
  href: https://artifacts.apis.io/amazon-mainframe-modernization/rules/amazon-mainframe-modernization-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-mainframe-modernization-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-mainframe-modernization/vocabulary/amazon-mainframe-modernization-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-mainframe-modernization-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-mainframe-modernization/terms/amazon-mainframe-modernization-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-mainframe-modernization-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-mainframe-modernization/privacy/amazon-mainframe-modernization-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-mainframe-modernization-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-mainframe-modernization/eligibility/amazon-mainframe-modernization-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-mainframe-modernization-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-mainframe-modernization/ai-preferences/amazon-mainframe-modernization-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-mainframe-modernization-ai-preferences.yml
created: '2026-03-16'
description: AWS Mainframe Modernization provides tools and resources to help you plan and implement migration and modernization of your mainframe applications to AWS. It supports automated refactoring and replatforming of COBOL applications to run natively on AWS with managed runtime environments, deployment pipelines, and batch job execution capabilities.
examples:
- key_count: 0
  name: Amazon Mainframe Modernization Access Denied Exception Example
  slug: amazon-mainframe-modernization-access-denied-exception-example
- key_count: 4
  name: Amazon Mainframe Modernization Alternate Key Example
  slug: amazon-mainframe-modernization-alternate-key-example
- key_count: 0
  name: Amazon Mainframe Modernization Alternate Key List Example
  slug: amazon-mainframe-modernization-alternate-key-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Application Deployment Lifecycle Example
  slug: amazon-mainframe-modernization-application-deployment-lifecycle-example
- key_count: 0
  name: Amazon Mainframe Modernization Application Lifecycle Example
  slug: amazon-mainframe-modernization-application-lifecycle-example
- key_count: 13
  name: Amazon Mainframe Modernization Application Summary Example
  slug: amazon-mainframe-modernization-application-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Application Summary List Example
  slug: amazon-mainframe-modernization-application-summary-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Application Version Lifecycle Example
  slug: amazon-mainframe-modernization-application-version-lifecycle-example
- key_count: 4
  name: Amazon Mainframe Modernization Application Version Summary Example
  slug: amazon-mainframe-modernization-application-version-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Application Version Summary List Example
  slug: amazon-mainframe-modernization-application-version-summary-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Arn Example
  slug: amazon-mainframe-modernization-arn-example
- key_count: 0
  name: Amazon Mainframe Modernization Arn List Example
  slug: amazon-mainframe-modernization-arn-list-example
- key_count: 2
  name: Amazon Mainframe Modernization Batch Job Definition Example
  slug: amazon-mainframe-modernization-batch-job-definition-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Job Definitions Example
  slug: amazon-mainframe-modernization-batch-job-definitions-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Job Execution Status Example
  slug: amazon-mainframe-modernization-batch-job-execution-status-example
- key_count: 10
  name: Amazon Mainframe Modernization Batch Job Execution Summary Example
  slug: amazon-mainframe-modernization-batch-job-execution-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Job Execution Summary List Example
  slug: amazon-mainframe-modernization-batch-job-execution-summary-list-example
- key_count: 2
  name: Amazon Mainframe Modernization Batch Job Identifier Example
  slug: amazon-mainframe-modernization-batch-job-identifier-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Job Parameters Map Example
  slug: amazon-mainframe-modernization-batch-job-parameters-map-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Job Type Example
  slug: amazon-mainframe-modernization-batch-job-type-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Param Key Example
  slug: amazon-mainframe-modernization-batch-param-key-example
- key_count: 0
  name: Amazon Mainframe Modernization Batch Param Value Example
  slug: amazon-mainframe-modernization-batch-param-value-example
- key_count: 0
  name: Amazon Mainframe Modernization Boolean Example
  slug: amazon-mainframe-modernization-boolean-example
- key_count: 0
  name: Amazon Mainframe Modernization Cancel Batch Job Execution Request Example
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Cancel Batch Job Execution Response Example
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Capacity Value Example
  slug: amazon-mainframe-modernization-capacity-value-example
- key_count: 0
  name: Amazon Mainframe Modernization Conflict Exception Example
  slug: amazon-mainframe-modernization-conflict-exception-example
- key_count: 8
  name: Amazon Mainframe Modernization Create Application Request Example
  slug: amazon-mainframe-modernization-create-application-request-example
- key_count: 3
  name: Amazon Mainframe Modernization Create Application Response Example
  slug: amazon-mainframe-modernization-create-application-response-example
- key_count: 2
  name: Amazon Mainframe Modernization Create Data Set Import Task Request Example
  slug: amazon-mainframe-modernization-create-data-set-import-task-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Create Data Set Import Task Response Example
  slug: amazon-mainframe-modernization-create-data-set-import-task-response-example
- key_count: 3
  name: Amazon Mainframe Modernization Create Deployment Request Example
  slug: amazon-mainframe-modernization-create-deployment-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Create Deployment Response Example
  slug: amazon-mainframe-modernization-create-deployment-response-example
- key_count: 14
  name: Amazon Mainframe Modernization Create Environment Request Example
  slug: amazon-mainframe-modernization-create-environment-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Create Environment Response Example
  slug: amazon-mainframe-modernization-create-environment-response-example
- key_count: 5
  name: Amazon Mainframe Modernization Data Set Example
  slug: amazon-mainframe-modernization-data-set-example
- key_count: 2
  name: Amazon Mainframe Modernization Data Set Import Config Example
  slug: amazon-mainframe-modernization-data-set-import-config-example
- key_count: 2
  name: Amazon Mainframe Modernization Data Set Import Item Example
  slug: amazon-mainframe-modernization-data-set-import-item-example
- key_count: 0
  name: Amazon Mainframe Modernization Data Set Import List Example
  slug: amazon-mainframe-modernization-data-set-import-list-example
- key_count: 5
  name: Amazon Mainframe Modernization Data Set Import Summary Example
  slug: amazon-mainframe-modernization-data-set-import-summary-example
- key_count: 3
  name: Amazon Mainframe Modernization Data Set Import Task Example
  slug: amazon-mainframe-modernization-data-set-import-task-example
- key_count: 0
  name: Amazon Mainframe Modernization Data Set Import Task List Example
  slug: amazon-mainframe-modernization-data-set-import-task-list-example
- key_count: 6
  name: Amazon Mainframe Modernization Data Set Summary Example
  slug: amazon-mainframe-modernization-data-set-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Data Set Task Lifecycle Example
  slug: amazon-mainframe-modernization-data-set-task-lifecycle-example
- key_count: 0
  name: Amazon Mainframe Modernization Data Sets Summary List Example
  slug: amazon-mainframe-modernization-data-sets-summary-list-example
- key_count: 4
  name: Amazon Mainframe Modernization Dataset Detail Org Attributes Example
  slug: amazon-mainframe-modernization-dataset-detail-org-attributes-example
- key_count: 4
  name: Amazon Mainframe Modernization Dataset Org Attributes Example
  slug: amazon-mainframe-modernization-dataset-org-attributes-example
- key_count: 2
  name: Amazon Mainframe Modernization Definition Example
  slug: amazon-mainframe-modernization-definition-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Application From Environment Request Example
  slug: amazon-mainframe-modernization-delete-application-from-environment-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Application From Environment Response Example
  slug: amazon-mainframe-modernization-delete-application-from-environment-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Application Request Example
  slug: amazon-mainframe-modernization-delete-application-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Application Response Example
  slug: amazon-mainframe-modernization-delete-application-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Environment Request Example
  slug: amazon-mainframe-modernization-delete-environment-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Delete Environment Response Example
  slug: amazon-mainframe-modernization-delete-environment-response-example
- key_count: 3
  name: Amazon Mainframe Modernization Deployed Version Summary Example
  slug: amazon-mainframe-modernization-deployed-version-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Deployment Lifecycle Example
  slug: amazon-mainframe-modernization-deployment-lifecycle-example
- key_count: 0
  name: Amazon Mainframe Modernization Deployment List Example
  slug: amazon-mainframe-modernization-deployment-list-example
- key_count: 7
  name: Amazon Mainframe Modernization Deployment Summary Example
  slug: amazon-mainframe-modernization-deployment-summary-example
- key_count: 2
  name: Amazon Mainframe Modernization Efs Storage Configuration Example
  slug: amazon-mainframe-modernization-efs-storage-configuration-example
- key_count: 0
  name: Amazon Mainframe Modernization Engine Type Example
  slug: amazon-mainframe-modernization-engine-type-example
- key_count: 0
  name: Amazon Mainframe Modernization Engine Version Example
  slug: amazon-mainframe-modernization-engine-version-example
- key_count: 2
  name: Amazon Mainframe Modernization Engine Versions Summary Example
  slug: amazon-mainframe-modernization-engine-versions-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Engine Versions Summary List Example
  slug: amazon-mainframe-modernization-engine-versions-summary-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Entity Description Example
  slug: amazon-mainframe-modernization-entity-description-example
- key_count: 0
  name: Amazon Mainframe Modernization Entity Name Example
  slug: amazon-mainframe-modernization-entity-name-example
- key_count: 0
  name: Amazon Mainframe Modernization Entity Name List Example
  slug: amazon-mainframe-modernization-entity-name-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Environment Lifecycle Example
  slug: amazon-mainframe-modernization-environment-lifecycle-example
- key_count: 8
  name: Amazon Mainframe Modernization Environment Summary Example
  slug: amazon-mainframe-modernization-environment-summary-example
- key_count: 0
  name: Amazon Mainframe Modernization Environment Summary List Example
  slug: amazon-mainframe-modernization-environment-summary-list-example
- key_count: 1
  name: Amazon Mainframe Modernization External Location Example
  slug: amazon-mainframe-modernization-external-location-example
- key_count: 2
  name: Amazon Mainframe Modernization File Batch Job Definition Example
  slug: amazon-mainframe-modernization-file-batch-job-definition-example
- key_count: 2
  name: Amazon Mainframe Modernization File Batch Job Identifier Example
  slug: amazon-mainframe-modernization-file-batch-job-identifier-example
- key_count: 2
  name: Amazon Mainframe Modernization Fsx Storage Configuration Example
  slug: amazon-mainframe-modernization-fsx-storage-configuration-example
- key_count: 2
  name: Amazon Mainframe Modernization Gdg Attributes Example
  slug: amazon-mainframe-modernization-gdg-attributes-example
- key_count: 2
  name: Amazon Mainframe Modernization Gdg Detail Attributes Example
  slug: amazon-mainframe-modernization-gdg-detail-attributes-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Application Request Example
  slug: amazon-mainframe-modernization-get-application-request-example
- key_count: 20
  name: Amazon Mainframe Modernization Get Application Response Example
  slug: amazon-mainframe-modernization-get-application-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Application Version Request Example
  slug: amazon-mainframe-modernization-get-application-version-request-example
- key_count: 7
  name: Amazon Mainframe Modernization Get Application Version Response Example
  slug: amazon-mainframe-modernization-get-application-version-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Batch Job Execution Request Example
  slug: amazon-mainframe-modernization-get-batch-job-execution-request-example
- key_count: 12
  name: Amazon Mainframe Modernization Get Batch Job Execution Response Example
  slug: amazon-mainframe-modernization-get-batch-job-execution-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Data Set Details Request Example
  slug: amazon-mainframe-modernization-get-data-set-details-request-example
- key_count: 8
  name: Amazon Mainframe Modernization Get Data Set Details Response Example
  slug: amazon-mainframe-modernization-get-data-set-details-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Data Set Import Task Request Example
  slug: amazon-mainframe-modernization-get-data-set-import-task-request-example
- key_count: 3
  name: Amazon Mainframe Modernization Get Data Set Import Task Response Example
  slug: amazon-mainframe-modernization-get-data-set-import-task-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Deployment Request Example
  slug: amazon-mainframe-modernization-get-deployment-request-example
- key_count: 7
  name: Amazon Mainframe Modernization Get Deployment Response Example
  slug: amazon-mainframe-modernization-get-deployment-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Get Environment Request Example
  slug: amazon-mainframe-modernization-get-environment-request-example
- key_count: 22
  name: Amazon Mainframe Modernization Get Environment Response Example
  slug: amazon-mainframe-modernization-get-environment-response-example
- key_count: 1
  name: Amazon Mainframe Modernization Get Signed Bluinsights Url Response Example
  slug: amazon-mainframe-modernization-get-signed-bluinsights-url-response-example
- key_count: 1
  name: Amazon Mainframe Modernization High Availability Config Example
  slug: amazon-mainframe-modernization-high-availability-config-example
- key_count: 0
  name: Amazon Mainframe Modernization Identifier Example
  slug: amazon-mainframe-modernization-identifier-example
- key_count: 0
  name: Amazon Mainframe Modernization Identifier List Example
  slug: amazon-mainframe-modernization-identifier-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Integer Example
  slug: amazon-mainframe-modernization-integer-example
- key_count: 0
  name: Amazon Mainframe Modernization Internal Server Exception Example
  slug: amazon-mainframe-modernization-internal-server-exception-example
- key_count: 0
  name: Amazon Mainframe Modernization List Application Versions Request Example
  slug: amazon-mainframe-modernization-list-application-versions-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Application Versions Response Example
  slug: amazon-mainframe-modernization-list-application-versions-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Applications Request Example
  slug: amazon-mainframe-modernization-list-applications-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Applications Response Example
  slug: amazon-mainframe-modernization-list-applications-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Batch Job Definitions Request Example
  slug: amazon-mainframe-modernization-list-batch-job-definitions-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Batch Job Definitions Response Example
  slug: amazon-mainframe-modernization-list-batch-job-definitions-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Batch Job Executions Request Example
  slug: amazon-mainframe-modernization-list-batch-job-executions-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Batch Job Executions Response Example
  slug: amazon-mainframe-modernization-list-batch-job-executions-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Data Set Import History Request Example
  slug: amazon-mainframe-modernization-list-data-set-import-history-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Data Set Import History Response Example
  slug: amazon-mainframe-modernization-list-data-set-import-history-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Data Sets Request Example
  slug: amazon-mainframe-modernization-list-data-sets-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Data Sets Response Example
  slug: amazon-mainframe-modernization-list-data-sets-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Deployments Request Example
  slug: amazon-mainframe-modernization-list-deployments-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Deployments Response Example
  slug: amazon-mainframe-modernization-list-deployments-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Engine Versions Request Example
  slug: amazon-mainframe-modernization-list-engine-versions-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Engine Versions Response Example
  slug: amazon-mainframe-modernization-list-engine-versions-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Environments Request Example
  slug: amazon-mainframe-modernization-list-environments-request-example
- key_count: 2
  name: Amazon Mainframe Modernization List Environments Response Example
  slug: amazon-mainframe-modernization-list-environments-response-example
- key_count: 0
  name: Amazon Mainframe Modernization List Tags For Resource Request Example
  slug: amazon-mainframe-modernization-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Mainframe Modernization List Tags For Resource Response Example
  slug: amazon-mainframe-modernization-list-tags-for-resource-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Log Group Identifier Example
  slug: amazon-mainframe-modernization-log-group-identifier-example
- key_count: 0
  name: Amazon Mainframe Modernization Log Group Summaries Example
  slug: amazon-mainframe-modernization-log-group-summaries-example
- key_count: 2
  name: Amazon Mainframe Modernization Log Group Summary Example
  slug: amazon-mainframe-modernization-log-group-summary-example
- key_count: 2
  name: Amazon Mainframe Modernization Maintenance Schedule Example
  slug: amazon-mainframe-modernization-maintenance-schedule-example
- key_count: 0
  name: Amazon Mainframe Modernization Max Results Example
  slug: amazon-mainframe-modernization-max-results-example
- key_count: 0
  name: Amazon Mainframe Modernization Next Token Example
  slug: amazon-mainframe-modernization-next-token-example
- key_count: 2
  name: Amazon Mainframe Modernization Pending Maintenance Example
  slug: amazon-mainframe-modernization-pending-maintenance-example
- key_count: 3
  name: Amazon Mainframe Modernization Po Attributes Example
  slug: amazon-mainframe-modernization-po-attributes-example
- key_count: 2
  name: Amazon Mainframe Modernization Po Detail Attributes Example
  slug: amazon-mainframe-modernization-po-detail-attributes-example
- key_count: 0
  name: Amazon Mainframe Modernization Port List Example
  slug: amazon-mainframe-modernization-port-list-example
- key_count: 3
  name: Amazon Mainframe Modernization Primary Key Example
  slug: amazon-mainframe-modernization-primary-key-example
- key_count: 2
  name: Amazon Mainframe Modernization Ps Attributes Example
  slug: amazon-mainframe-modernization-ps-attributes-example
- key_count: 2
  name: Amazon Mainframe Modernization Ps Detail Attributes Example
  slug: amazon-mainframe-modernization-ps-detail-attributes-example
- key_count: 2
  name: Amazon Mainframe Modernization Record Length Example
  slug: amazon-mainframe-modernization-record-length-example
- key_count: 0
  name: Amazon Mainframe Modernization Resource Not Found Exception Example
  slug: amazon-mainframe-modernization-resource-not-found-exception-example
- key_count: 1
  name: Amazon Mainframe Modernization Script Batch Job Definition Example
  slug: amazon-mainframe-modernization-script-batch-job-definition-example
- key_count: 1
  name: Amazon Mainframe Modernization Script Batch Job Identifier Example
  slug: amazon-mainframe-modernization-script-batch-job-identifier-example
- key_count: 0
  name: Amazon Mainframe Modernization Service Quota Exceeded Exception Example
  slug: amazon-mainframe-modernization-service-quota-exceeded-exception-example
- key_count: 0
  name: Amazon Mainframe Modernization Start Application Request Example
  slug: amazon-mainframe-modernization-start-application-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Start Application Response Example
  slug: amazon-mainframe-modernization-start-application-response-example
- key_count: 2
  name: Amazon Mainframe Modernization Start Batch Job Request Example
  slug: amazon-mainframe-modernization-start-batch-job-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Start Batch Job Response Example
  slug: amazon-mainframe-modernization-start-batch-job-response-example
- key_count: 1
  name: Amazon Mainframe Modernization Stop Application Request Example
  slug: amazon-mainframe-modernization-stop-application-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Stop Application Response Example
  slug: amazon-mainframe-modernization-stop-application-response-example
- key_count: 2
  name: Amazon Mainframe Modernization Storage Configuration Example
  slug: amazon-mainframe-modernization-storage-configuration-example
- key_count: 0
  name: Amazon Mainframe Modernization Storage Configuration List Example
  slug: amazon-mainframe-modernization-storage-configuration-list-example
- key_count: 0
  name: Amazon Mainframe Modernization String Example
  slug: amazon-mainframe-modernization-string-example
- key_count: 0
  name: Amazon Mainframe Modernization String Free65000 Example
  slug: amazon-mainframe-modernization-string-free65000-example
- key_count: 0
  name: Amazon Mainframe Modernization String100 Example
  slug: amazon-mainframe-modernization-string100-example
- key_count: 0
  name: Amazon Mainframe Modernization String20 Example
  slug: amazon-mainframe-modernization-string20-example
- key_count: 0
  name: Amazon Mainframe Modernization String20 List Example
  slug: amazon-mainframe-modernization-string20-list-example
- key_count: 0
  name: Amazon Mainframe Modernization String200 Example
  slug: amazon-mainframe-modernization-string200-example
- key_count: 0
  name: Amazon Mainframe Modernization String2000 Example
  slug: amazon-mainframe-modernization-string2000-example
- key_count: 0
  name: Amazon Mainframe Modernization String50 Example
  slug: amazon-mainframe-modernization-string50-example
- key_count: 0
  name: Amazon Mainframe Modernization String50 List Example
  slug: amazon-mainframe-modernization-string50-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Tag Key Example
  slug: amazon-mainframe-modernization-tag-key-example
- key_count: 0
  name: Amazon Mainframe Modernization Tag Key List Example
  slug: amazon-mainframe-modernization-tag-key-list-example
- key_count: 0
  name: Amazon Mainframe Modernization Tag Map Example
  slug: amazon-mainframe-modernization-tag-map-example
- key_count: 1
  name: Amazon Mainframe Modernization Tag Resource Request Example
  slug: amazon-mainframe-modernization-tag-resource-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Tag Resource Response Example
  slug: amazon-mainframe-modernization-tag-resource-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Tag Value Example
  slug: amazon-mainframe-modernization-tag-value-example
- key_count: 0
  name: Amazon Mainframe Modernization Throttling Exception Example
  slug: amazon-mainframe-modernization-throttling-exception-example
- key_count: 0
  name: Amazon Mainframe Modernization Timestamp Example
  slug: amazon-mainframe-modernization-timestamp-example
- key_count: 0
  name: Amazon Mainframe Modernization Untag Resource Request Example
  slug: amazon-mainframe-modernization-untag-resource-request-example
- key_count: 0
  name: Amazon Mainframe Modernization Untag Resource Response Example
  slug: amazon-mainframe-modernization-untag-resource-response-example
- key_count: 3
  name: Amazon Mainframe Modernization Update Application Request Example
  slug: amazon-mainframe-modernization-update-application-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Update Application Response Example
  slug: amazon-mainframe-modernization-update-application-response-example
- key_count: 5
  name: Amazon Mainframe Modernization Update Environment Request Example
  slug: amazon-mainframe-modernization-update-environment-request-example
- key_count: 1
  name: Amazon Mainframe Modernization Update Environment Response Example
  slug: amazon-mainframe-modernization-update-environment-response-example
- key_count: 0
  name: Amazon Mainframe Modernization Validation Exception Example
  slug: amazon-mainframe-modernization-validation-exception-example
- key_count: 0
  name: Amazon Mainframe Modernization Version Example
  slug: amazon-mainframe-modernization-version-example
- key_count: 5
  name: Amazon Mainframe Modernization Vsam Attributes Example
  slug: amazon-mainframe-modernization-vsam-attributes-example
- key_count: 6
  name: Amazon Mainframe Modernization Vsam Detail Attributes Example
  slug: amazon-mainframe-modernization-vsam-detail-attributes-example
features:
- description: Automatically refactor COBOL mainframe applications to run natively on AWS.
  name: Automated Refactoring
- description: Create and manage runtime environments using Micro Focus or Blue Age engines on AWS.
  name: Managed Runtime Environments
- description: Deploy and manage versions of modernized mainframe applications.
  name: Application Deployment
- description: Execute batch jobs migrated from mainframe in managed AWS environments.
  name: Batch Job Execution
- description: Import and manage mainframe data sets for use by modernized applications.
  name: Data Set Management
finops:
- has_sources: true
  method: derived
  name: Amazon Mainframe Modernization Finops
  primary_unit: instance-hour
  service_category: ''
  slug: amazon-mainframe-modernization-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-mainframe-modernization.png
integrations:
- description: Use Micro Focus Enterprise Server as the runtime engine for replatformed applications.
  name: Micro Focus Runtime
- description: Use Blue Age as the runtime engine for refactored applications.
  name: Blue Age Runtime
- description: Store application artifacts and data sets in Elastic File System.
  name: Amazon EFS
- description: Monitor application and batch job metrics through CloudWatch.
  name: AWS CloudWatch
- description: Deploy environments within a Virtual Private Cloud for network isolation.
  name: AWS VPC
json_schemas:
- name: AccessDeniedException
  property_count: 0
  slug: amazon-mainframe-modernization-access-denied-exception
- name: AlternateKeyList
  property_count: 0
  slug: amazon-mainframe-modernization-alternate-key-list
- name: AlternateKey
  property_count: 4
  slug: amazon-mainframe-modernization-alternate-key
- name: ApplicationDeploymentLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-application-deployment-lifecycle
- name: ApplicationLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-application-lifecycle
- name: ApplicationSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-application-summary-list
- name: ApplicationSummary
  property_count: 13
  slug: amazon-mainframe-modernization-application-summary
- name: ApplicationVersionLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-application-version-lifecycle
- name: ApplicationVersionSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-application-version-summary-list
- name: ApplicationVersionSummary
  property_count: 4
  slug: amazon-mainframe-modernization-application-version-summary
- name: ArnList
  property_count: 0
  slug: amazon-mainframe-modernization-arn-list
- name: Arn
  property_count: 0
  slug: amazon-mainframe-modernization-arn
- name: BatchJobDefinition
  property_count: 2
  slug: amazon-mainframe-modernization-batch-job-definition
- name: BatchJobDefinitions
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-definitions
- name: BatchJobExecutionStatus
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-execution-status
- name: BatchJobExecutionSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-execution-summary-list
- name: BatchJobExecutionSummary
  property_count: 10
  slug: amazon-mainframe-modernization-batch-job-execution-summary
- name: BatchJobIdentifier
  property_count: 2
  slug: amazon-mainframe-modernization-batch-job-identifier
- name: BatchJobParametersMap
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-parameters-map
- name: BatchJobType
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-type
- name: BatchParamKey
  property_count: 0
  slug: amazon-mainframe-modernization-batch-param-key
- name: BatchParamValue
  property_count: 0
  slug: amazon-mainframe-modernization-batch-param-value
- name: Boolean
  property_count: 0
  slug: amazon-mainframe-modernization-boolean
- name: CancelBatchJobExecutionRequest
  property_count: 0
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-request
- name: CancelBatchJobExecutionResponse
  property_count: 0
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-response
- name: CapacityValue
  property_count: 0
  slug: amazon-mainframe-modernization-capacity-value
- name: ConflictException
  property_count: 0
  slug: amazon-mainframe-modernization-conflict-exception
- name: CreateApplicationRequest
  property_count: 8
  slug: amazon-mainframe-modernization-create-application-request
- name: CreateApplicationResponse
  property_count: 3
  slug: amazon-mainframe-modernization-create-application-response
- name: CreateDataSetExportTaskRequest
  property_count: 4
  slug: amazon-mainframe-modernization-create-data-set-export-task-request
- name: CreateDataSetImportTaskRequest
  property_count: 2
  slug: amazon-mainframe-modernization-create-data-set-import-task-request
- name: CreateDataSetImportTaskResponse
  property_count: 1
  slug: amazon-mainframe-modernization-create-data-set-import-task-response
- name: CreateDeploymentRequest
  property_count: 3
  slug: amazon-mainframe-modernization-create-deployment-request
- name: CreateDeploymentResponse
  property_count: 1
  slug: amazon-mainframe-modernization-create-deployment-response
- name: CreateEnvironmentRequest
  property_count: 14
  slug: amazon-mainframe-modernization-create-environment-request
- name: CreateEnvironmentResponse
  property_count: 1
  slug: amazon-mainframe-modernization-create-environment-response
- name: DataSetImportConfig
  property_count: 2
  slug: amazon-mainframe-modernization-data-set-import-config
- name: DataSetImportItem
  property_count: 2
  slug: amazon-mainframe-modernization-data-set-import-item
- name: DataSetImportList
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-import-list
- name: DataSetImportSummary
  property_count: 5
  slug: amazon-mainframe-modernization-data-set-import-summary
- name: DataSetImportTaskList
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-import-task-list
- name: DataSetImportTask
  property_count: 3
  slug: amazon-mainframe-modernization-data-set-import-task
- name: DataSet
  property_count: 5
  slug: amazon-mainframe-modernization-data-set
- name: DataSetSummary
  property_count: 6
  slug: amazon-mainframe-modernization-data-set-summary
- name: DataSetTaskLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-task-lifecycle
- name: DataSetsSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-data-sets-summary-list
- name: DatasetDetailOrgAttributes
  property_count: 4
  slug: amazon-mainframe-modernization-dataset-detail-org-attributes
- name: DatasetOrgAttributes
  property_count: 4
  slug: amazon-mainframe-modernization-dataset-org-attributes
- name: Definition
  property_count: 2
  slug: amazon-mainframe-modernization-definition
- name: DeleteApplicationFromEnvironmentRequest
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-from-environment-request
- name: DeleteApplicationFromEnvironmentResponse
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-from-environment-response
- name: DeleteApplicationRequest
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-request
- name: DeleteApplicationResponse
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-response
- name: DeleteEnvironmentRequest
  property_count: 0
  slug: amazon-mainframe-modernization-delete-environment-request
- name: DeleteEnvironmentResponse
  property_count: 0
  slug: amazon-mainframe-modernization-delete-environment-response
- name: DeployedVersionSummary
  property_count: 3
  slug: amazon-mainframe-modernization-deployed-version-summary
- name: DeploymentLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-deployment-lifecycle
- name: DeploymentList
  property_count: 0
  slug: amazon-mainframe-modernization-deployment-list
- name: DeploymentSummary
  property_count: 7
  slug: amazon-mainframe-modernization-deployment-summary
- name: EfsStorageConfiguration
  property_count: 2
  slug: amazon-mainframe-modernization-efs-storage-configuration
- name: EngineType
  property_count: 0
  slug: amazon-mainframe-modernization-engine-type
- name: EngineVersion
  property_count: 0
  slug: amazon-mainframe-modernization-engine-version
- name: EngineVersionsSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-engine-versions-summary-list
- name: EngineVersionsSummary
  property_count: 2
  slug: amazon-mainframe-modernization-engine-versions-summary
- name: EntityDescription
  property_count: 0
  slug: amazon-mainframe-modernization-entity-description
- name: EntityNameList
  property_count: 0
  slug: amazon-mainframe-modernization-entity-name-list
- name: EntityName
  property_count: 0
  slug: amazon-mainframe-modernization-entity-name
- name: EnvironmentLifecycle
  property_count: 0
  slug: amazon-mainframe-modernization-environment-lifecycle
- name: EnvironmentSummaryList
  property_count: 0
  slug: amazon-mainframe-modernization-environment-summary-list
- name: EnvironmentSummary
  property_count: 8
  slug: amazon-mainframe-modernization-environment-summary
- name: ExternalLocation
  property_count: 1
  slug: amazon-mainframe-modernization-external-location
- name: FileBatchJobDefinition
  property_count: 2
  slug: amazon-mainframe-modernization-file-batch-job-definition
- name: FileBatchJobIdentifier
  property_count: 2
  slug: amazon-mainframe-modernization-file-batch-job-identifier
- name: FsxStorageConfiguration
  property_count: 2
  slug: amazon-mainframe-modernization-fsx-storage-configuration
- name: GdgAttributes
  property_count: 2
  slug: amazon-mainframe-modernization-gdg-attributes
- name: GdgDetailAttributes
  property_count: 2
  slug: amazon-mainframe-modernization-gdg-detail-attributes
- name: GetApplicationRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-application-request
- name: GetApplicationResponse
  property_count: 20
  slug: amazon-mainframe-modernization-get-application-response
- name: GetApplicationVersionRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-application-version-request
- name: GetApplicationVersionResponse
  property_count: 7
  slug: amazon-mainframe-modernization-get-application-version-response
- name: GetBatchJobExecutionRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-batch-job-execution-request
- name: GetBatchJobExecutionResponse
  property_count: 12
  slug: amazon-mainframe-modernization-get-batch-job-execution-response
- name: GetDataSetDetailsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-data-set-details-request
- name: GetDataSetDetailsResponse
  property_count: 8
  slug: amazon-mainframe-modernization-get-data-set-details-response
- name: GetDataSetExportTaskRequest
  property_count: 2
  slug: amazon-mainframe-modernization-get-data-set-export-task-request
- name: GetDataSetExportTaskResponse
  property_count: 5
  slug: amazon-mainframe-modernization-get-data-set-export-task-response
- name: GetDataSetImportTaskRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-data-set-import-task-request
- name: GetDataSetImportTaskResponse
  property_count: 3
  slug: amazon-mainframe-modernization-get-data-set-import-task-response
- name: GetDeploymentRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-deployment-request
- name: GetDeploymentResponse
  property_count: 7
  slug: amazon-mainframe-modernization-get-deployment-response
- name: GetEnvironmentRequest
  property_count: 0
  slug: amazon-mainframe-modernization-get-environment-request
- name: GetEnvironmentResponse
  property_count: 22
  slug: amazon-mainframe-modernization-get-environment-response
- name: GetSignedBluinsightsUrlResponse
  property_count: 1
  slug: amazon-mainframe-modernization-get-signed-bluinsights-url-response
- name: HighAvailabilityConfig
  property_count: 1
  slug: amazon-mainframe-modernization-high-availability-config
- name: IdentifierList
  property_count: 0
  slug: amazon-mainframe-modernization-identifier-list
- name: Identifier
  property_count: 0
  slug: amazon-mainframe-modernization-identifier
- name: Integer
  property_count: 0
  slug: amazon-mainframe-modernization-integer
- name: InternalServerException
  property_count: 0
  slug: amazon-mainframe-modernization-internal-server-exception
- name: ListApplicationVersionsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-application-versions-request
- name: ListApplicationVersionsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-application-versions-response
- name: ListApplicationsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-applications-response
- name: ListBatchJobDefinitionsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-batch-job-definitions-request
- name: ListBatchJobDefinitionsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-batch-job-definitions-response
- name: ListBatchJobExecutionsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-batch-job-executions-request
- name: ListBatchJobExecutionsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-batch-job-executions-response
- name: ListBatchJobRestartPointsRequest
  property_count: 3
  slug: amazon-mainframe-modernization-list-batch-job-restart-points-request
- name: ListDataSetExportHistoryRequest
  property_count: 3
  slug: amazon-mainframe-modernization-list-data-set-export-history-request
- name: ListDataSetExportHistoryResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-data-set-export-history-response
- name: ListDataSetImportHistoryRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-data-set-import-history-request
- name: ListDataSetImportHistoryResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-data-set-import-history-response
- name: ListDataSetsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-data-sets-request
- name: ListDataSetsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-data-sets-response
- name: ListDeploymentsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-deployments-request
- name: ListDeploymentsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-deployments-response
- name: ListEngineVersionsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-engine-versions-request
- name: ListEngineVersionsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-engine-versions-response
- name: ListEnvironmentsRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-environments-request
- name: ListEnvironmentsResponse
  property_count: 2
  slug: amazon-mainframe-modernization-list-environments-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-mainframe-modernization-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-mainframe-modernization-list-tags-for-resource-response
- name: LogGroupIdentifier
  property_count: 0
  slug: amazon-mainframe-modernization-log-group-identifier
- name: LogGroupSummaries
  property_count: 0
  slug: amazon-mainframe-modernization-log-group-summaries
- name: LogGroupSummary
  property_count: 2
  slug: amazon-mainframe-modernization-log-group-summary
- name: MaintenanceSchedule
  property_count: 2
  slug: amazon-mainframe-modernization-maintenance-schedule
- name: MaxResults
  property_count: 0
  slug: amazon-mainframe-modernization-max-results
- name: NextToken
  property_count: 0
  slug: amazon-mainframe-modernization-next-token
- name: PendingMaintenance
  property_count: 2
  slug: amazon-mainframe-modernization-pending-maintenance
- name: PoAttributes
  property_count: 3
  slug: amazon-mainframe-modernization-po-attributes
- name: PoDetailAttributes
  property_count: 2
  slug: amazon-mainframe-modernization-po-detail-attributes
- name: PortList
  property_count: 0
  slug: amazon-mainframe-modernization-port-list
- name: PrimaryKey
  property_count: 3
  slug: amazon-mainframe-modernization-primary-key
- name: PsAttributes
  property_count: 2
  slug: amazon-mainframe-modernization-ps-attributes
- name: PsDetailAttributes
  property_count: 2
  slug: amazon-mainframe-modernization-ps-detail-attributes
- name: RecordLength
  property_count: 2
  slug: amazon-mainframe-modernization-record-length
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-mainframe-modernization-resource-not-found-exception
- name: ScriptBatchJobDefinition
  property_count: 1
  slug: amazon-mainframe-modernization-script-batch-job-definition
- name: ScriptBatchJobIdentifier
  property_count: 1
  slug: amazon-mainframe-modernization-script-batch-job-identifier
- name: ServiceQuotaExceededException
  property_count: 0
  slug: amazon-mainframe-modernization-service-quota-exceeded-exception
- name: StartApplicationRequest
  property_count: 0
  slug: amazon-mainframe-modernization-start-application-request
- name: StartApplicationResponse
  property_count: 0
  slug: amazon-mainframe-modernization-start-application-response
- name: StartBatchJobRequest
  property_count: 2
  slug: amazon-mainframe-modernization-start-batch-job-request
- name: StartBatchJobResponse
  property_count: 1
  slug: amazon-mainframe-modernization-start-batch-job-response
- name: StopApplicationRequest
  property_count: 1
  slug: amazon-mainframe-modernization-stop-application-request
- name: StopApplicationResponse
  property_count: 0
  slug: amazon-mainframe-modernization-stop-application-response
- name: StorageConfigurationList
  property_count: 0
  slug: amazon-mainframe-modernization-storage-configuration-list
- name: StorageConfiguration
  property_count: 2
  slug: amazon-mainframe-modernization-storage-configuration
- name: StringFree65000
  property_count: 0
  slug: amazon-mainframe-modernization-string-free65000
- name: String
  property_count: 0
  slug: amazon-mainframe-modernization-string
- name: String100
  property_count: 0
  slug: amazon-mainframe-modernization-string100
- name: String20List
  property_count: 0
  slug: amazon-mainframe-modernization-string20-list
- name: String20
  property_count: 0
  slug: amazon-mainframe-modernization-string20
- name: String200
  property_count: 0
  slug: amazon-mainframe-modernization-string200
- name: String2000
  property_count: 0
  slug: amazon-mainframe-modernization-string2000
- name: String50List
  property_count: 0
  slug: amazon-mainframe-modernization-string50-list
- name: String50
  property_count: 0
  slug: amazon-mainframe-modernization-string50
- name: TagKeyList
  property_count: 0
  slug: amazon-mainframe-modernization-tag-key-list
- name: TagKey
  property_count: 0
  slug: amazon-mainframe-modernization-tag-key
- name: TagMap
  property_count: 0
  slug: amazon-mainframe-modernization-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: amazon-mainframe-modernization-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-mainframe-modernization-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-mainframe-modernization-tag-value
- name: ThrottlingException
  property_count: 0
  slug: amazon-mainframe-modernization-throttling-exception
- name: Timestamp
  property_count: 0
  slug: amazon-mainframe-modernization-timestamp
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-mainframe-modernization-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-mainframe-modernization-untag-resource-response
- name: UpdateApplicationRequest
  property_count: 3
  slug: amazon-mainframe-modernization-update-application-request
- name: UpdateApplicationResponse
  property_count: 1
  slug: amazon-mainframe-modernization-update-application-response
- name: UpdateEnvironmentRequest
  property_count: 5
  slug: amazon-mainframe-modernization-update-environment-request
- name: UpdateEnvironmentResponse
  property_count: 1
  slug: amazon-mainframe-modernization-update-environment-response
- name: ValidationException
  property_count: 0
  slug: amazon-mainframe-modernization-validation-exception
- name: Version
  property_count: 0
  slug: amazon-mainframe-modernization-version
- name: VsamAttributes
  property_count: 5
  slug: amazon-mainframe-modernization-vsam-attributes
- name: VsamDetailAttributes
  property_count: 6
  slug: amazon-mainframe-modernization-vsam-detail-attributes
json_structures:
- name: Amazon Mainframe Modernization Access Denied Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-access-denied-exception-structure
- name: Amazon Mainframe Modernization Alternate Key List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-alternate-key-list-structure
- name: Amazon Mainframe Modernization Alternate Key Structure
  property_count: 4
  slug: amazon-mainframe-modernization-alternate-key-structure
- name: Amazon Mainframe Modernization Application Deployment Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-application-deployment-lifecycle-structure
- name: Amazon Mainframe Modernization Application Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-application-lifecycle-structure
- name: Amazon Mainframe Modernization Application Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-application-summary-list-structure
- name: Amazon Mainframe Modernization Application Summary Structure
  property_count: 13
  slug: amazon-mainframe-modernization-application-summary-structure
- name: Amazon Mainframe Modernization Application Version Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-application-version-lifecycle-structure
- name: Amazon Mainframe Modernization Application Version Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-application-version-summary-list-structure
- name: Amazon Mainframe Modernization Application Version Summary Structure
  property_count: 4
  slug: amazon-mainframe-modernization-application-version-summary-structure
- name: Amazon Mainframe Modernization Arn List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-arn-list-structure
- name: Amazon Mainframe Modernization Arn Structure
  property_count: 0
  slug: amazon-mainframe-modernization-arn-structure
- name: Amazon Mainframe Modernization Batch Job Definition Structure
  property_count: 2
  slug: amazon-mainframe-modernization-batch-job-definition-structure
- name: Amazon Mainframe Modernization Batch Job Definitions Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-definitions-structure
- name: Amazon Mainframe Modernization Batch Job Execution Status Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-execution-status-structure
- name: Amazon Mainframe Modernization Batch Job Execution Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-execution-summary-list-structure
- name: Amazon Mainframe Modernization Batch Job Execution Summary Structure
  property_count: 10
  slug: amazon-mainframe-modernization-batch-job-execution-summary-structure
- name: Amazon Mainframe Modernization Batch Job Identifier Structure
  property_count: 2
  slug: amazon-mainframe-modernization-batch-job-identifier-structure
- name: Amazon Mainframe Modernization Batch Job Parameters Map Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-parameters-map-structure
- name: Amazon Mainframe Modernization Batch Job Type Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-job-type-structure
- name: Amazon Mainframe Modernization Batch Param Key Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-param-key-structure
- name: Amazon Mainframe Modernization Batch Param Value Structure
  property_count: 0
  slug: amazon-mainframe-modernization-batch-param-value-structure
- name: Amazon Mainframe Modernization Boolean Structure
  property_count: 0
  slug: amazon-mainframe-modernization-boolean-structure
- name: Amazon Mainframe Modernization Cancel Batch Job Execution Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-request-structure
- name: Amazon Mainframe Modernization Cancel Batch Job Execution Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-cancel-batch-job-execution-response-structure
- name: Amazon Mainframe Modernization Capacity Value Structure
  property_count: 0
  slug: amazon-mainframe-modernization-capacity-value-structure
- name: Amazon Mainframe Modernization Conflict Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-conflict-exception-structure
- name: Amazon Mainframe Modernization Create Application Request Structure
  property_count: 8
  slug: amazon-mainframe-modernization-create-application-request-structure
- name: Amazon Mainframe Modernization Create Application Response Structure
  property_count: 3
  slug: amazon-mainframe-modernization-create-application-response-structure
- name: Amazon Mainframe Modernization Create Data Set Import Task Request Structure
  property_count: 2
  slug: amazon-mainframe-modernization-create-data-set-import-task-request-structure
- name: Amazon Mainframe Modernization Create Data Set Import Task Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-create-data-set-import-task-response-structure
- name: Amazon Mainframe Modernization Create Deployment Request Structure
  property_count: 3
  slug: amazon-mainframe-modernization-create-deployment-request-structure
- name: Amazon Mainframe Modernization Create Deployment Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-create-deployment-response-structure
- name: Amazon Mainframe Modernization Create Environment Request Structure
  property_count: 14
  slug: amazon-mainframe-modernization-create-environment-request-structure
- name: Amazon Mainframe Modernization Create Environment Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-create-environment-response-structure
- name: Amazon Mainframe Modernization Data Set Import Config Structure
  property_count: 2
  slug: amazon-mainframe-modernization-data-set-import-config-structure
- name: Amazon Mainframe Modernization Data Set Import Item Structure
  property_count: 2
  slug: amazon-mainframe-modernization-data-set-import-item-structure
- name: Amazon Mainframe Modernization Data Set Import List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-import-list-structure
- name: Amazon Mainframe Modernization Data Set Import Summary Structure
  property_count: 5
  slug: amazon-mainframe-modernization-data-set-import-summary-structure
- name: Amazon Mainframe Modernization Data Set Import Task List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-import-task-list-structure
- name: Amazon Mainframe Modernization Data Set Import Task Structure
  property_count: 3
  slug: amazon-mainframe-modernization-data-set-import-task-structure
- name: Amazon Mainframe Modernization Data Set Structure
  property_count: 5
  slug: amazon-mainframe-modernization-data-set-structure
- name: Amazon Mainframe Modernization Data Set Summary Structure
  property_count: 6
  slug: amazon-mainframe-modernization-data-set-summary-structure
- name: Amazon Mainframe Modernization Data Set Task Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-data-set-task-lifecycle-structure
- name: Amazon Mainframe Modernization Data Sets Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-data-sets-summary-list-structure
- name: Amazon Mainframe Modernization Dataset Detail Org Attributes Structure
  property_count: 4
  slug: amazon-mainframe-modernization-dataset-detail-org-attributes-structure
- name: Amazon Mainframe Modernization Dataset Org Attributes Structure
  property_count: 4
  slug: amazon-mainframe-modernization-dataset-org-attributes-structure
- name: Amazon Mainframe Modernization Definition Structure
  property_count: 2
  slug: amazon-mainframe-modernization-definition-structure
- name: Amazon Mainframe Modernization Delete Application From Environment Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-from-environment-request-structure
- name: Amazon Mainframe Modernization Delete Application From Environment Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-from-environment-response-structure
- name: Amazon Mainframe Modernization Delete Application Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-request-structure
- name: Amazon Mainframe Modernization Delete Application Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-application-response-structure
- name: Amazon Mainframe Modernization Delete Environment Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-environment-request-structure
- name: Amazon Mainframe Modernization Delete Environment Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-delete-environment-response-structure
- name: Amazon Mainframe Modernization Deployed Version Summary Structure
  property_count: 3
  slug: amazon-mainframe-modernization-deployed-version-summary-structure
- name: Amazon Mainframe Modernization Deployment Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-deployment-lifecycle-structure
- name: Amazon Mainframe Modernization Deployment List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-deployment-list-structure
- name: Amazon Mainframe Modernization Deployment Summary Structure
  property_count: 7
  slug: amazon-mainframe-modernization-deployment-summary-structure
- name: Amazon Mainframe Modernization Efs Storage Configuration Structure
  property_count: 2
  slug: amazon-mainframe-modernization-efs-storage-configuration-structure
- name: Amazon Mainframe Modernization Engine Type Structure
  property_count: 0
  slug: amazon-mainframe-modernization-engine-type-structure
- name: Amazon Mainframe Modernization Engine Version Structure
  property_count: 0
  slug: amazon-mainframe-modernization-engine-version-structure
- name: Amazon Mainframe Modernization Engine Versions Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-engine-versions-summary-list-structure
- name: Amazon Mainframe Modernization Engine Versions Summary Structure
  property_count: 2
  slug: amazon-mainframe-modernization-engine-versions-summary-structure
- name: Amazon Mainframe Modernization Entity Description Structure
  property_count: 0
  slug: amazon-mainframe-modernization-entity-description-structure
- name: Amazon Mainframe Modernization Entity Name List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-entity-name-list-structure
- name: Amazon Mainframe Modernization Entity Name Structure
  property_count: 0
  slug: amazon-mainframe-modernization-entity-name-structure
- name: Amazon Mainframe Modernization Environment Lifecycle Structure
  property_count: 0
  slug: amazon-mainframe-modernization-environment-lifecycle-structure
- name: Amazon Mainframe Modernization Environment Summary List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-environment-summary-list-structure
- name: Amazon Mainframe Modernization Environment Summary Structure
  property_count: 8
  slug: amazon-mainframe-modernization-environment-summary-structure
- name: Amazon Mainframe Modernization External Location Structure
  property_count: 1
  slug: amazon-mainframe-modernization-external-location-structure
- name: Amazon Mainframe Modernization File Batch Job Definition Structure
  property_count: 2
  slug: amazon-mainframe-modernization-file-batch-job-definition-structure
- name: Amazon Mainframe Modernization File Batch Job Identifier Structure
  property_count: 2
  slug: amazon-mainframe-modernization-file-batch-job-identifier-structure
- name: Amazon Mainframe Modernization Fsx Storage Configuration Structure
  property_count: 2
  slug: amazon-mainframe-modernization-fsx-storage-configuration-structure
- name: Amazon Mainframe Modernization Gdg Attributes Structure
  property_count: 2
  slug: amazon-mainframe-modernization-gdg-attributes-structure
- name: Amazon Mainframe Modernization Gdg Detail Attributes Structure
  property_count: 2
  slug: amazon-mainframe-modernization-gdg-detail-attributes-structure
- name: Amazon Mainframe Modernization Get Application Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-application-request-structure
- name: Amazon Mainframe Modernization Get Application Response Structure
  property_count: 20
  slug: amazon-mainframe-modernization-get-application-response-structure
- name: Amazon Mainframe Modernization Get Application Version Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-application-version-request-structure
- name: Amazon Mainframe Modernization Get Application Version Response Structure
  property_count: 7
  slug: amazon-mainframe-modernization-get-application-version-response-structure
- name: Amazon Mainframe Modernization Get Batch Job Execution Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-batch-job-execution-request-structure
- name: Amazon Mainframe Modernization Get Batch Job Execution Response Structure
  property_count: 12
  slug: amazon-mainframe-modernization-get-batch-job-execution-response-structure
- name: Amazon Mainframe Modernization Get Data Set Details Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-data-set-details-request-structure
- name: Amazon Mainframe Modernization Get Data Set Details Response Structure
  property_count: 8
  slug: amazon-mainframe-modernization-get-data-set-details-response-structure
- name: Amazon Mainframe Modernization Get Data Set Import Task Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-data-set-import-task-request-structure
- name: Amazon Mainframe Modernization Get Data Set Import Task Response Structure
  property_count: 3
  slug: amazon-mainframe-modernization-get-data-set-import-task-response-structure
- name: Amazon Mainframe Modernization Get Deployment Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-deployment-request-structure
- name: Amazon Mainframe Modernization Get Deployment Response Structure
  property_count: 7
  slug: amazon-mainframe-modernization-get-deployment-response-structure
- name: Amazon Mainframe Modernization Get Environment Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-get-environment-request-structure
- name: Amazon Mainframe Modernization Get Environment Response Structure
  property_count: 22
  slug: amazon-mainframe-modernization-get-environment-response-structure
- name: Amazon Mainframe Modernization Get Signed Bluinsights Url Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-get-signed-bluinsights-url-response-structure
- name: Amazon Mainframe Modernization High Availability Config Structure
  property_count: 1
  slug: amazon-mainframe-modernization-high-availability-config-structure
- name: Amazon Mainframe Modernization Identifier List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-identifier-list-structure
- name: Amazon Mainframe Modernization Identifier Structure
  property_count: 0
  slug: amazon-mainframe-modernization-identifier-structure
- name: Amazon Mainframe Modernization Integer Structure
  property_count: 0
  slug: amazon-mainframe-modernization-integer-structure
- name: Amazon Mainframe Modernization Internal Server Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-internal-server-exception-structure
- name: Amazon Mainframe Modernization List Application Versions Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-application-versions-request-structure
- name: Amazon Mainframe Modernization List Application Versions Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-application-versions-response-structure
- name: Amazon Mainframe Modernization List Applications Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-applications-request-structure
- name: Amazon Mainframe Modernization List Applications Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-applications-response-structure
- name: Amazon Mainframe Modernization List Batch Job Definitions Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-batch-job-definitions-request-structure
- name: Amazon Mainframe Modernization List Batch Job Definitions Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-batch-job-definitions-response-structure
- name: Amazon Mainframe Modernization List Batch Job Executions Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-batch-job-executions-request-structure
- name: Amazon Mainframe Modernization List Batch Job Executions Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-batch-job-executions-response-structure
- name: Amazon Mainframe Modernization List Data Set Import History Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-data-set-import-history-request-structure
- name: Amazon Mainframe Modernization List Data Set Import History Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-data-set-import-history-response-structure
- name: Amazon Mainframe Modernization List Data Sets Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-data-sets-request-structure
- name: Amazon Mainframe Modernization List Data Sets Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-data-sets-response-structure
- name: Amazon Mainframe Modernization List Deployments Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-deployments-request-structure
- name: Amazon Mainframe Modernization List Deployments Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-deployments-response-structure
- name: Amazon Mainframe Modernization List Engine Versions Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-engine-versions-request-structure
- name: Amazon Mainframe Modernization List Engine Versions Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-engine-versions-response-structure
- name: Amazon Mainframe Modernization List Environments Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-environments-request-structure
- name: Amazon Mainframe Modernization List Environments Response Structure
  property_count: 2
  slug: amazon-mainframe-modernization-list-environments-response-structure
- name: Amazon Mainframe Modernization List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-list-tags-for-resource-request-structure
- name: Amazon Mainframe Modernization List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-list-tags-for-resource-response-structure
- name: Amazon Mainframe Modernization Log Group Identifier Structure
  property_count: 0
  slug: amazon-mainframe-modernization-log-group-identifier-structure
- name: Amazon Mainframe Modernization Log Group Summaries Structure
  property_count: 0
  slug: amazon-mainframe-modernization-log-group-summaries-structure
- name: Amazon Mainframe Modernization Log Group Summary Structure
  property_count: 2
  slug: amazon-mainframe-modernization-log-group-summary-structure
- name: Amazon Mainframe Modernization Maintenance Schedule Structure
  property_count: 2
  slug: amazon-mainframe-modernization-maintenance-schedule-structure
- name: Amazon Mainframe Modernization Max Results Structure
  property_count: 0
  slug: amazon-mainframe-modernization-max-results-structure
- name: Amazon Mainframe Modernization Next Token Structure
  property_count: 0
  slug: amazon-mainframe-modernization-next-token-structure
- name: Amazon Mainframe Modernization Pending Maintenance Structure
  property_count: 2
  slug: amazon-mainframe-modernization-pending-maintenance-structure
- name: Amazon Mainframe Modernization Po Attributes Structure
  property_count: 3
  slug: amazon-mainframe-modernization-po-attributes-structure
- name: Amazon Mainframe Modernization Po Detail Attributes Structure
  property_count: 2
  slug: amazon-mainframe-modernization-po-detail-attributes-structure
- name: Amazon Mainframe Modernization Port List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-port-list-structure
- name: Amazon Mainframe Modernization Primary Key Structure
  property_count: 3
  slug: amazon-mainframe-modernization-primary-key-structure
- name: Amazon Mainframe Modernization Ps Attributes Structure
  property_count: 2
  slug: amazon-mainframe-modernization-ps-attributes-structure
- name: Amazon Mainframe Modernization Ps Detail Attributes Structure
  property_count: 2
  slug: amazon-mainframe-modernization-ps-detail-attributes-structure
- name: Amazon Mainframe Modernization Record Length Structure
  property_count: 2
  slug: amazon-mainframe-modernization-record-length-structure
- name: Amazon Mainframe Modernization Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-resource-not-found-exception-structure
- name: Amazon Mainframe Modernization Script Batch Job Definition Structure
  property_count: 1
  slug: amazon-mainframe-modernization-script-batch-job-definition-structure
- name: Amazon Mainframe Modernization Script Batch Job Identifier Structure
  property_count: 1
  slug: amazon-mainframe-modernization-script-batch-job-identifier-structure
- name: Amazon Mainframe Modernization Service Quota Exceeded Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-service-quota-exceeded-exception-structure
- name: Amazon Mainframe Modernization Start Application Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-start-application-request-structure
- name: Amazon Mainframe Modernization Start Application Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-start-application-response-structure
- name: Amazon Mainframe Modernization Start Batch Job Request Structure
  property_count: 2
  slug: amazon-mainframe-modernization-start-batch-job-request-structure
- name: Amazon Mainframe Modernization Start Batch Job Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-start-batch-job-response-structure
- name: Amazon Mainframe Modernization Stop Application Request Structure
  property_count: 1
  slug: amazon-mainframe-modernization-stop-application-request-structure
- name: Amazon Mainframe Modernization Stop Application Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-stop-application-response-structure
- name: Amazon Mainframe Modernization Storage Configuration List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-storage-configuration-list-structure
- name: Amazon Mainframe Modernization Storage Configuration Structure
  property_count: 2
  slug: amazon-mainframe-modernization-storage-configuration-structure
- name: Amazon Mainframe Modernization String Free65000 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string-free65000-structure
- name: Amazon Mainframe Modernization String Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string-structure
- name: Amazon Mainframe Modernization String100 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string100-structure
- name: Amazon Mainframe Modernization String20 List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string20-list-structure
- name: Amazon Mainframe Modernization String20 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string20-structure
- name: Amazon Mainframe Modernization String200 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string200-structure
- name: Amazon Mainframe Modernization String2000 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string2000-structure
- name: Amazon Mainframe Modernization String50 List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string50-list-structure
- name: Amazon Mainframe Modernization String50 Structure
  property_count: 0
  slug: amazon-mainframe-modernization-string50-structure
- name: Amazon Mainframe Modernization Tag Key List Structure
  property_count: 0
  slug: amazon-mainframe-modernization-tag-key-list-structure
- name: Amazon Mainframe Modernization Tag Key Structure
  property_count: 0
  slug: amazon-mainframe-modernization-tag-key-structure
- name: Amazon Mainframe Modernization Tag Map Structure
  property_count: 0
  slug: amazon-mainframe-modernization-tag-map-structure
- name: Amazon Mainframe Modernization Tag Resource Request Structure
  property_count: 1
  slug: amazon-mainframe-modernization-tag-resource-request-structure
- name: Amazon Mainframe Modernization Tag Resource Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-tag-resource-response-structure
- name: Amazon Mainframe Modernization Tag Value Structure
  property_count: 0
  slug: amazon-mainframe-modernization-tag-value-structure
- name: Amazon Mainframe Modernization Throttling Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-throttling-exception-structure
- name: Amazon Mainframe Modernization Timestamp Structure
  property_count: 0
  slug: amazon-mainframe-modernization-timestamp-structure
- name: Amazon Mainframe Modernization Untag Resource Request Structure
  property_count: 0
  slug: amazon-mainframe-modernization-untag-resource-request-structure
- name: Amazon Mainframe Modernization Untag Resource Response Structure
  property_count: 0
  slug: amazon-mainframe-modernization-untag-resource-response-structure
- name: Amazon Mainframe Modernization Update Application Request Structure
  property_count: 3
  slug: amazon-mainframe-modernization-update-application-request-structure
- name: Amazon Mainframe Modernization Update Application Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-update-application-response-structure
- name: Amazon Mainframe Modernization Update Environment Request Structure
  property_count: 5
  slug: amazon-mainframe-modernization-update-environment-request-structure
- name: Amazon Mainframe Modernization Update Environment Response Structure
  property_count: 1
  slug: amazon-mainframe-modernization-update-environment-response-structure
- name: Amazon Mainframe Modernization Validation Exception Structure
  property_count: 0
  slug: amazon-mainframe-modernization-validation-exception-structure
- name: Amazon Mainframe Modernization Version Structure
  property_count: 0
  slug: amazon-mainframe-modernization-version-structure
- name: Amazon Mainframe Modernization Vsam Attributes Structure
  property_count: 5
  slug: amazon-mainframe-modernization-vsam-attributes-structure
- name: Amazon Mainframe Modernization Vsam Detail Attributes Structure
  property_count: 6
  slug: amazon-mainframe-modernization-vsam-detail-attributes-structure
jsonld:
- class_count: 108
  name: Amazon Mainframe Modernization Context
  property_count: 121
  slug: amazon-mainframe-modernization-context
layout: provider
modified: '2026-09-16'
name: Amazon Mainframe Modernization
nav: Providers
network: true
overview: 'Amazon Mainframe Modernization is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Applications API, Engine Versions API, Environments API, and 3 more. Tagged areas include Amazon Web Services, COBOL, Mainframe, Migration, and Modernization.


  The Amazon Mainframe Modernization catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Mainframe Modernization''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 42 more developer resources.'
plans:
- name: Amazon Mainframe Modernization Plans Pricing
  plan_count: 21
  slug: amazon-mainframe-modernization-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Amazon Mainframe Modernization Rate Limits
  slug: amazon-mainframe-modernization-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Mainframe Modernization — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-mainframe-modernization-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Mainframe Modernization API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: amazon-mainframe-modernization-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Mainframe Modernization API Rules
  rule_count: 22
  severity_counts:
    error: 7
    hint: 0
    info: 5
    warn: 10
  slug: amazon-mainframe-modernization-spectral-rules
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
    base: 70.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.28
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 84.8
    developer_ergonomics: 66.3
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
      total: 6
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
screenshot: https://apis.io/screenshots/amazon-mainframe-modernization/amazon-mainframe-modernization-2026-06-20T171731.png
security:
- kind: authentication
  name: Amazon Mainframe Modernization Authentication
  slug: amazon-mainframe-modernization-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Mainframe Modernization Domain Security
  slug: amazon-mainframe-modernization-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Mainframe Modernization Vulnerability Disclosure
  slug: amazon-mainframe-modernization-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Mainframe Modernization Trust Center
  slug: amazon-mainframe-modernization-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-mainframe-modernization
tags:
- Amazon Web Services
- COBOL
- Mainframe
- Migration
- Modernization
- Batch Processing
use_cases:
- description: Refactor legacy COBOL applications to Java or other modern languages running on AWS.
  name: COBOL Modernization
- description: Replatform mainframe workloads to AWS-managed environments without code changes.
  name: Mainframe Replatforming
- description: Migrate batch processing workloads from mainframe to AWS for cost savings and scalability.
  name: Batch Job Migration
- description: Decommission on-premises mainframe hardware by migrating all workloads to AWS.
  name: Mainframe Retirement
website: https://aws.amazon.com/mainframe-modernization/
---
