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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: Amazon CloudFormation Agentic Access
  operation_count: 90
  slug: amazon-cloudformation-agentic-access
  summary_line: 90 operations · 65 acting · 1 human-in-the-loop
api_count: 12
apis:
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing stack resources
  name: Amazon CloudFormation Resources API
  phrasing_intents:
  - id: DescribeStackResources
    intent: Describe resources in a stack
    question: How do I see what resources a CloudFormation stack has?
  - id: ListStackResources
    intent: List all resources of a stack
    question: Which resources does a CloudFormation stack contain?
  phrasing_ops: 2
  slug: amazon-cloudformation-resources-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing CloudFormation stacks
  name: Amazon CloudFormation Stacks API
  phrasing_intents:
  - id: CreateStack
    intent: Create a CloudFormation stack
    question: How do I create a new CloudFormation stack from a template?
  - id: DeleteStack
    intent: Delete a CloudFormation stack
    question: How do I delete a CloudFormation stack I no longer need?
  - id: DescribeStacks
    intent: Describe a CloudFormation stack
    question: What is the status of a particular CloudFormation stack?
  - id: ImportStacksToStackSet
    intent: Import stacks into a StackSet
    question: How do I import existing stacks into a StackSet?
  - id: ListStacks
    intent: List CloudFormation stacks
    question: Which stacks are currently in progress or have failed?
  - id: UpdateStack
    intent: Update a CloudFormation stack
    question: How do I update an existing stack with a new template?
  phrasing_ops: 6
  slug: amazon-cloudformation-stacks-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for working with CloudFormation templates
  name: Amazon CloudFormation Templates API
  phrasing_intents:
  - id: GetTemplate
    intent: Get a stack's template body
    question: How do I download the template CloudFormation used to create a stack?
  - id: ValidateTemplate
    intent: Validate a template
    question: How do I check that a template is valid JSON or YAML before I create a stack?
  - id: GetTemplateSummary
    intent: Summarize a template's parameters
    question: What parameters does a template expect, and what are their defaults?
  phrasing_ops: 3
  slug: amazon-cloudformation-templates-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing CloudFormation change sets
  name: Amazon CloudFormation Changesets API
  phrasing_intents:
  - id: CreateChangeSet
    intent: Preview changes to a stack
    question: How do I see what a CloudFormation template will change before applying it?
  - id: DeleteChangeSet
    intent: Delete a change set
    question: How do I remove a change set so no one applies it by mistake?
  - id: DescribeChangeSet
    intent: Describe a change set's changes
    question: What changes will a change set make to my stack?
  - id: ExecuteChangeSet
    intent: Apply a change set to a stack
    question: How do I apply a change set to update a stack?
  - id: ListChangeSets
    intent: List a stack's change sets
    question: Which change sets exist for a stack right now?
  phrasing_ops: 5
  slug: amazon-cloudformation-changesets-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Generated Template API from Amazon CloudFormation — 6 operation(s) for cloudformation generated template.
  name: Amazon CloudFormation Cloudformation Generated Template API
  phrasing_intents:
  - id: CreateGeneratedTemplate
    intent: Generate a template from existing resources
    question: How do I generate a CloudFormation template from resources I already have?
  - id: DeleteGeneratedTemplate
    intent: Delete a generated template
    question: How do I delete a generated template?
  - id: DescribeGeneratedTemplate
    intent: Check a generated template's status
    question: Has my generated template finished being created?
  - id: GetGeneratedTemplate
    intent: Retrieve a generated template
    question: How do I download the template CloudFormation generated for my resources?
  - id: ListGeneratedTemplates
    intent: List generated templates
    question: Which generated templates do I have?
  - id: UpdateGeneratedTemplate
    intent: Update a generated template
    question: How do I add resources to a generated template?
  phrasing_ops: 6
  slug: amazon-cloudformation-generated-template-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Operations API from Amazon CloudFormation — 44 operation(s) for cloudformation operations.
  name: Amazon CloudFormation Cloudformation Operations API
  phrasing_intents:
  - id: ActivateOrganizationsAccess
    intent: Enable trusted access with Organizations
    question: How do I let the organization administrator create StackSets across my account?
  - id: ActivateType
    intent: Activate a public third-party extension
    question: How do I make a public third-party resource type available in my account?
  - id: ContinueUpdateRollback
    intent: Continue rolling back a stack
    question: How do I finish rolling back a stack that failed to roll back?
  - id: DeactivateOrganizationsAccess
    intent: Disable trusted access with Organizations
    question: How do I stop the organization administrator from creating StackSets in my account?
  - id: DeactivateType
    intent: Deactivate a public extension
    question: How do I stop using a public third-party extension I no longer need?
  - id: DetectStackDrift
    intent: Detect drift in a stack's configuration
    question: Has my stack drifted from its template configuration?
  - id: DetectStackResourceDrift
    intent: Detect drift in one stack resource
    question: Has a single resource in my stack drifted from its template?
  - id: DetectStackSetDrift
    intent: Detect drift in a StackSet
    question: Has the stack associated with each instance of my StackSet drifted?
  phrasing_ops: 44
  slug: amazon-cloudformation-operations-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Resource Scan API from Amazon CloudFormation — 3 operation(s) for cloudformation resource scan.
  name: Amazon CloudFormation Cloudformation Resource Scan API
  phrasing_intents:
  - id: DescribeResourceScan
    intent: Describe a resource scan
    question: What does a specific resource scan cover?
  - id: ListResourceScans
    intent: List resource scans
    question: Which resource scans have run in my account?
  - id: StartResourceScan
    intent: Start a resource scan
    question: How do I start a resource scan of my account?
  phrasing_ops: 3
  slug: amazon-cloudformation-resource-scan-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Stack Instance API from Amazon CloudFormation — 5 operation(s) for cloudformation stack instance.
  name: Amazon CloudFormation Cloudformation Stack Instance API
  phrasing_intents:
  - id: CreateStackInstances
    intent: Create stack instances across accounts and regions
    question: How do I deploy a stack into several accounts and regions at once?
  - id: DeleteStackInstances
    intent: Delete stack instances from accounts and regions
    question: How do I remove stack instances from specific accounts and regions?
  - id: DescribeStackInstance
    intent: Get one stack instance's status
    question: What status is a particular stack instance in for one account and region?
  - id: ListStackInstances
    intent: List stack instances for a stack set
    question: Which accounts and regions have stack instances for my stack set?
  - id: UpdateStackInstances
    intent: Update parameter values on existing stack instances
    question: How do I change parameter values on stack instances that already exist?
  phrasing_ops: 5
  slug: amazon-cloudformation-stack-instance-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Stack Refactor API from Amazon CloudFormation — 4 operation(s) for cloudformation stack refactor.
  name: Amazon CloudFormation Cloudformation Stack Refactor API
  phrasing_intents:
  - id: CreateStackRefactor
    intent: Create a stack refactor across multiple stacks
    question: How do I refactor several CloudFormation stacks at once?
  - id: DescribeStackRefactor
    intent: Describe a stack refactor
    question: What is the status of a stack refactor I created?
  - id: ExecuteStackRefactor
    intent: Execute a stack refactor
    question: How do I run a stack refactor once it's created?
  - id: ListStackRefactors
    intent: List stack refactors
    question: Which stack refactors have I run?
  phrasing_ops: 4
  slug: amazon-cloudformation-stack-refactor-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Stack Set API from Amazon CloudFormation — 5 operation(s) for cloudformation stack set.
  name: Amazon CloudFormation Cloudformation Stack Set API
  phrasing_intents:
  - id: CreateStackSet
    intent: Create a stack set
    question: How do I create a stack set from a template?
  - id: DeleteStackSet
    intent: Delete a stack set
    question: How do I delete a stack set?
  - id: DescribeStackSet
    intent: Describe a stack set
    question: What is the status and template of a stack set?
  - id: ListStackSets
    intent: List stack sets
    question: Which stack sets exist in my account?
  - id: UpdateStackSet
    intent: Update a stack set
    question: How do I change the template of an existing stack set?
  phrasing_ops: 5
  slug: amazon-cloudformation-stack-set-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Stack Set Operation API from Amazon CloudFormation — 3 operation(s) for cloudformation stack set operation.
  name: Amazon CloudFormation Cloudformation Stack Set Operation API
  phrasing_intents:
  - id: DescribeStackSetOperation
    intent: Describe one operation on a stack set
    question: What status and details does a single stack set operation have?
  - id: ListStackSetOperations
    intent: List operations on a stack set
    question: Which operations have been run on a stack set?
  - id: StopStackSetOperation
    intent: Stop an in-progress stack set operation
    question: How do I cancel a stack set operation that is still in progress?
  phrasing_ops: 3
  slug: amazon-cloudformation-stack-set-operation-api
- baseURL: https://cloudformation.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudformation Type API from Amazon CloudFormation — 5 operation(s) for cloudformation type.
  name: Amazon CloudFormation Cloudformation Type API
  phrasing_intents:
  - id: DeregisterType
    intent: Deregister a CloudFormation extension version
    question: How do I stop an extension version from being used in CloudFormation?
  - id: DescribeType
    intent: Describe a CloudFormation extension
    question: What is the schema and provisioning type of a registered extension?
  - id: ListTypes
    intent: List CloudFormation registry extensions
    question: Which resource types and modules are available in my CloudFormation registry?
  - id: RegisterType
    intent: Register a CloudFormation extension
    question: How do I register a custom resource type so I can use it in templates?
  - id: TestType
    intent: Test a registered CloudFormation extension
    question: How do I test a registered extension before publishing it?
  phrasing_ops: 5
  slug: amazon-cloudformation-type-api
artifact_total: 138
collections:
- collection_type: open
  name: Amazon CloudFormation Change Sets API
  slug: open-amazon-cloudformation-change-sets-api
- collection_type: open
  name: Amazon CloudFormation Change Sets Resources API
  slug: open-amazon-cloudformation-resources-api
- collection_type: open
  name: Amazon CloudFormation Change Sets Stacks API
  slug: open-amazon-cloudformation-stacks-api
- collection_type: open
  name: Amazon CloudFormation Change Sets Templates API
  slug: open-amazon-cloudformation-templates-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudformation/finops/amazon-cloudformation-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-cloudformation-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudformation/rate-limits/amazon-cloudformation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudformation-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/rules/amazon-cloudformation-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudformation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/rules/amazon-cloudformation-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudformation-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/rules/amazon-cloudformation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudformation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/vocabulary/amazon-cloudformation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudformation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/data-model/amazon-cloudformation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloudformation-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudformation/cli/amazon-cloudformation-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-cloudformation-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/conventions/amazon-cloudformation-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-cloudformation-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/conventions/amazon-cloudformation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-cloudformation-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeregisterType.html
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/errors/amazon-cloudformation-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-cloudformation-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudformation/llms/amazon-cloudformation-userguide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudformation-userguide-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/hosts/amazon-cloudformation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudformation-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/vendors/amazon-cloudformation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudformation-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudformation/packages/amazon-cloudformation-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloudformation-packages.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudformation/plans/amazon-cloudformation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-cloudformation-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-cloudformation/overview
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/capabilities/amazon-cloudformation-capability-edges.yml
  title: Amazon CloudFormation Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-cloudformation-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/overlays/amazon-cloudformation-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-cloudformation-openapi-overlay.yaml
- group: agent
  title: AWS IaC MCP Server
  type: MCPServer
  url: https://github.com/awslabs/mcp/tree/main/src/aws-iac-mcp-server
- group: agent
  href: https://artifacts.apis.io/amazon-cloudformation/agentic-access/amazon-cloudformation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloudformation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudformation/security/amazon-cloudformation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudformation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudformation/security/amazon-cloudformation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudformation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudformation/security/amazon-cloudformation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudformation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudformation/authentication/amazon-cloudformation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloudformation-authentication.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudformation/well-known/amazon-cloudformation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudformation-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudformation/well-known/amazon-cloudformation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudformation-security.txt
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudformation/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/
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
  url: https://aws.amazon.com/blogs/devops/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudformation/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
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
  url: https://stackoverflow.com/questions/tagged/aws-cloudformation
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/rules/amazon-cloudformation-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudformation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudformation/vocabulary/amazon-cloudformation-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudformation-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudformation/terms/amazon-cloudformation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudformation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/privacy/amazon-cloudformation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloudformation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/compliance/amazon-cloudformation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudformation-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudformation/eligibility/amazon-cloudformation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloudformation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloudformation/ai-preferences/amazon-cloudformation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloudformation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudformation/data-license/amazon-cloudformation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-cloudformation-data-license.yml
created: '2024-01-01'
description: AWS CloudFormation is an infrastructure-as-code service that speeds up cloud provisioning by enabling developers to define and manage AWS resources programmatically through templates. Scale infrastructure globally and manage resources across all AWS accounts and regions through a single operation.
examples:
- key_count: 2
  name: Cloudformation Change Example
  slug: cloudformation-change-example
- key_count: 10
  name: Cloudformation Change Set Example
  slug: cloudformation-change-set-example
- key_count: 2
  name: Cloudformation Create Change Set Output Example
  slug: cloudformation-create-change-set-output-example
- key_count: 1
  name: Cloudformation Create Stack Output Example
  slug: cloudformation-create-stack-output-example
- key_count: 2
  name: Cloudformation Describe Stacks Output Example
  slug: cloudformation-describe-stacks-output-example
- key_count: 2
  name: Cloudformation List Stacks Output Example
  slug: cloudformation-list-stacks-output-example
- key_count: 4
  name: Cloudformation Output Example
  slug: cloudformation-output-example
- key_count: 4
  name: Cloudformation Parameter Example
  slug: cloudformation-parameter-example
- key_count: 2
  name: Cloudformation Rollback Configuration Example
  slug: cloudformation-rollback-configuration-example
- key_count: 2
  name: Cloudformation Stack Drift Information Example
  slug: cloudformation-stack-drift-information-example
- key_count: 20
  name: Cloudformation Stack Example
  slug: cloudformation-stack-example
- key_count: 2
  name: Cloudformation Stack Resource Drift Information Example
  slug: cloudformation-stack-resource-drift-information-example
- key_count: 10
  name: Cloudformation Stack Resource Example
  slug: cloudformation-stack-resource-example
- key_count: 2
  name: Cloudformation Tag Example
  slug: cloudformation-tag-example
- key_count: 1
  name: Cloudformation Update Stack Output Example
  slug: cloudformation-update-stack-output-example
features:
- description: Define AWS resources in JSON or YAML templates for repeatable, version-controlled deployments.
  name: Infrastructure as Code
- description: Deploy stacks across multiple AWS accounts and regions with a single operation.
  name: Multi-Account Stack Sets
- description: Preview changes to running stacks before executing them to avoid unintended updates.
  name: Change Sets
- description: Detect when deployed infrastructure has drifted from the CloudFormation template definition.
  name: Drift Detection
- description: Extend CloudFormation to manage third-party and community resources through the Registry.
  name: Registry Extensions
finops:
- has_sources: true
  method: derived
  name: Amazon CloudFormation Finops
  primary_unit: handler operations
  service_category: ''
  slug: amazon-cloudformation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloudformation.png
integrations:
- description: Automate CloudFormation deployments in CI/CD pipelines.
  name: AWS CodePipeline
- description: Track infrastructure changes and detect drift with Config integration.
  name: AWS Config
- description: Control who can create and update CloudFormation stacks.
  name: AWS IAM
- description: Publish approved CloudFormation templates as self-service products.
  name: AWS Service Catalog
- description: Receive stack event notifications via SNS topics.
  name: Amazon SNS
json_schemas:
- name: ActivateTypeInput
  property_count: 10
  slug: amazon-cloudformation-activate-type-input
- name: ContinueUpdateRollbackInput
  property_count: 5
  slug: amazon-cloudformation-continue-update-rollback-input
- name: CreateGeneratedTemplateInput
  property_count: 4
  slug: amazon-cloudformation-create-generated-template-input
- name: CreateStackInstancesInput
  property_count: 8
  slug: amazon-cloudformation-create-stack-instances-input
- name: CreateStackRefactorInput
  property_count: 4
  slug: amazon-cloudformation-create-stack-refactor-input
- name: CreateStackRefactorOutput
  property_count: 1
  slug: amazon-cloudformation-create-stack-refactor-output
- name: CreateStackSetInput
  property_count: 15
  slug: amazon-cloudformation-create-stack-set-input
- name: DeleteStackInstancesInput
  property_count: 8
  slug: amazon-cloudformation-delete-stack-instances-input
- name: DeleteStackSetInput
  property_count: 2
  slug: amazon-cloudformation-delete-stack-set-input
- name: DeregisterTypeInput
  property_count: 4
  slug: amazon-cloudformation-deregister-type-input
- name: DescribeGeneratedTemplateOutput
  property_count: 11
  slug: amazon-cloudformation-describe-generated-template-output
- name: DescribeResourceScanInput
  property_count: 1
  slug: amazon-cloudformation-describe-resource-scan-input
- name: DescribeResourceScanOutput
  property_count: 10
  slug: amazon-cloudformation-describe-resource-scan-output
- name: DescribeStackDriftDetectionStatusOutput
  property_count: 7
  slug: amazon-cloudformation-describe-stack-drift-detection-status-output
- name: DescribeStackInstanceInput
  property_count: 4
  slug: amazon-cloudformation-describe-stack-instance-input
- name: DescribeStackRefactorInput
  property_count: 1
  slug: amazon-cloudformation-describe-stack-refactor-input
- name: DescribeStackRefactorOutput
  property_count: 7
  slug: amazon-cloudformation-describe-stack-refactor-output
- name: DescribeStackSetInput
  property_count: 2
  slug: amazon-cloudformation-describe-stack-set-input
- name: DescribeStackSetOperationInput
  property_count: 3
  slug: amazon-cloudformation-describe-stack-set-operation-input
- name: DescribeStackSetOperationOutput
  property_count: 1
  slug: amazon-cloudformation-describe-stack-set-operation-output
- name: DescribeTypeInput
  property_count: 6
  slug: amazon-cloudformation-describe-type-input
- name: DescribeTypeOutput
  property_count: 27
  slug: amazon-cloudformation-describe-type-output
- name: GetGeneratedTemplateInput
  property_count: 2
  slug: amazon-cloudformation-get-generated-template-input
- name: GetGeneratedTemplateOutput
  property_count: 2
  slug: amazon-cloudformation-get-generated-template-output
- name: GetTemplateSummaryInput
  property_count: 6
  slug: amazon-cloudformation-get-template-summary-input
- name: GetTemplateSummaryOutput
  property_count: 10
  slug: amazon-cloudformation-get-template-summary-output
- name: ListGeneratedTemplatesInput
  property_count: 2
  slug: amazon-cloudformation-list-generated-templates-input
- name: ListResourceScansInput
  property_count: 3
  slug: amazon-cloudformation-list-resource-scans-input
- name: ListResourceScansOutput
  property_count: 2
  slug: amazon-cloudformation-list-resource-scans-output
- name: ListStackInstanceResourceDriftsInput
  property_count: 8
  slug: amazon-cloudformation-list-stack-instance-resource-drifts-input
- name: ListStackInstancesInput
  property_count: 7
  slug: amazon-cloudformation-list-stack-instances-input
- name: ListStackInstancesOutput
  property_count: 2
  slug: amazon-cloudformation-list-stack-instances-output
- name: ListStackRefactorsInput
  property_count: 3
  slug: amazon-cloudformation-list-stack-refactors-input
- name: ListStackRefactorsOutput
  property_count: 2
  slug: amazon-cloudformation-list-stack-refactors-output
- name: ListStackSetOperationsInput
  property_count: 4
  slug: amazon-cloudformation-list-stack-set-operations-input
- name: ListStackSetOperationsOutput
  property_count: 2
  slug: amazon-cloudformation-list-stack-set-operations-output
- name: ListStackSetsInput
  property_count: 4
  slug: amazon-cloudformation-list-stack-sets-input
- name: ListStackSetsOutput
  property_count: 2
  slug: amazon-cloudformation-list-stack-sets-output
- name: ListTypesInput
  property_count: 7
  slug: amazon-cloudformation-list-types-input
- name: RegisterTypeInput
  property_count: 6
  slug: amazon-cloudformation-register-type-input
- name: Amazon CloudFormation Stack
  property_count: 21
  slug: amazon-cloudformation-stack
- name: StartResourceScanInput
  property_count: 2
  slug: amazon-cloudformation-start-resource-scan-input
- name: StartResourceScanOutput
  property_count: 1
  slug: amazon-cloudformation-start-resource-scan-output
- name: StopStackSetOperationInput
  property_count: 3
  slug: amazon-cloudformation-stop-stack-set-operation-input
- name: StopStackSetOperationOutput
  property_count: 0
  slug: amazon-cloudformation-stop-stack-set-operation-output
- name: TestTypeInput
  property_count: 5
  slug: amazon-cloudformation-test-type-input
- name: UpdateGeneratedTemplateInput
  property_count: 6
  slug: amazon-cloudformation-update-generated-template-input
- name: UpdateStackInstancesInput
  property_count: 8
  slug: amazon-cloudformation-update-stack-instances-input
- name: UpdateStackSetInput
  property_count: 19
  slug: amazon-cloudformation-update-stack-set-input
- name: Change
  property_count: 2
  slug: cloudformation-change
- name: ChangeSet
  property_count: 10
  slug: cloudformation-change-set
- name: CreateChangeSetOutput
  property_count: 2
  slug: cloudformation-create-change-set-output
- name: CreateStackOutput
  property_count: 1
  slug: cloudformation-create-stack-output
- name: DescribeStacksOutput
  property_count: 2
  slug: cloudformation-describe-stacks-output
- name: ListStacksOutput
  property_count: 2
  slug: cloudformation-list-stacks-output
- name: Output
  property_count: 4
  slug: cloudformation-output
- name: Parameter
  property_count: 4
  slug: cloudformation-parameter
- name: RollbackConfiguration
  property_count: 2
  slug: cloudformation-rollback-configuration
- name: StackDriftInformation
  property_count: 2
  slug: cloudformation-stack-drift-information
- name: StackResourceDriftInformation
  property_count: 2
  slug: cloudformation-stack-resource-drift-information
- name: StackResource
  property_count: 10
  slug: cloudformation-stack-resource
- name: Stack
  property_count: 20
  slug: cloudformation-stack
- name: Tag
  property_count: 2
  slug: cloudformation-tag
- name: UpdateStackOutput
  property_count: 1
  slug: cloudformation-update-stack-output
json_structures:
- name: Cloudformation Change Set Structure
  property_count: 10
  slug: cloudformation-change-set-structure
- name: Cloudformation Change Structure
  property_count: 2
  slug: cloudformation-change-structure
- name: Cloudformation Create Change Set Output Structure
  property_count: 2
  slug: cloudformation-create-change-set-output-structure
- name: Cloudformation Create Stack Output Structure
  property_count: 1
  slug: cloudformation-create-stack-output-structure
- name: Cloudformation Describe Stacks Output Structure
  property_count: 2
  slug: cloudformation-describe-stacks-output-structure
- name: Cloudformation List Stacks Output Structure
  property_count: 2
  slug: cloudformation-list-stacks-output-structure
- name: Cloudformation Output Structure
  property_count: 4
  slug: cloudformation-output-structure
- name: Cloudformation Parameter Structure
  property_count: 4
  slug: cloudformation-parameter-structure
- name: Cloudformation Rollback Configuration Structure
  property_count: 2
  slug: cloudformation-rollback-configuration-structure
- name: Cloudformation Stack Drift Information Structure
  property_count: 2
  slug: cloudformation-stack-drift-information-structure
- name: Cloudformation Stack Resource Drift Information Structure
  property_count: 2
  slug: cloudformation-stack-resource-drift-information-structure
- name: Cloudformation Stack Resource Structure
  property_count: 10
  slug: cloudformation-stack-resource-structure
- name: Cloudformation Stack Structure
  property_count: 20
  slug: cloudformation-stack-structure
- name: Cloudformation Tag Structure
  property_count: 2
  slug: cloudformation-tag-structure
- name: Cloudformation Update Stack Output Structure
  property_count: 1
  slug: cloudformation-update-stack-output-structure
jsonld:
- class_count: 16
  name: Amazon Cloudformation Context
  property_count: 50
  slug: amazon-cloudformation-context
layout: provider
mcp_servers:
- description: ''
  name: AWS IaC MCP Server
  slug: aws-iac-mcp-server
- description: Local (stdio) MCP server; 8 tools listed.
  name: Amazon CloudFormation MCP Server
  slug: awslabs-cfn-mcp-server
modified: '2026-09-16'
name: Amazon CloudFormation
nav: Providers
network: true
overview: 'Amazon CloudFormation is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Resources API, Stacks API, Templates API, and 9 more. Tagged areas include Amazon Web Services, CloudFormation, Infrastructure as Code, DevOps, and IaC.


  The Amazon CloudFormation catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CloudFormation''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 47 more developer resources.'
plans:
- name: Amazon CloudFormation Plans Pricing
  plan_count: 3
  slug: amazon-cloudformation-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 15
  name: Amazon CloudFormation Rate Limits
  slug: amazon-cloudformation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon CloudFormation — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-cloudformation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon CloudFormation API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: amazon-cloudformation-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon CloudFormation API Rules
  rule_count: 24
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 11
  slug: amazon-cloudformation-spectral-rules
score:
  band: exemplar
  composite: 78.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.71
  coverage:
    artifact_dirs: 46
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 81.2
    developer_ergonomics: 80.2
    discoverability: 78.3
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-cloudformation/amazon-cloudformation-2026-07-25T195946.png
security:
- kind: authentication
  name: Amazon CloudFormation Authentication
  slug: amazon-cloudformation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CloudFormation Domain Security
  slug: amazon-cloudformation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudFormation Vulnerability Disclosure
  slug: amazon-cloudformation-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudFormation Trust Center
  slug: amazon-cloudformation-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloudformation
tags:
- Amazon Web Services
- CloudFormation
- Infrastructure as Code
- DevOps
- IaC
use_cases:
- description: Automate infrastructure testing and deployment through CI/CD pipelines.
  name: DevOps Automation
- description: Deploy consistent infrastructure across multiple AWS regions.
  name: Multi-Region Deployment
- description: Enforce organizational infrastructure standards through template guardrails.
  name: Compliance Governance
- description: Rapidly rebuild infrastructure from templates after failures.
  name: Disaster Recovery
website: https://aws.amazon.com/cloudformation/
---
