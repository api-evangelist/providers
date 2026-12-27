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
    openapi_examples: documented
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 2
  name: Amazon Fault Injection Simulator Agentic Access
  operation_count: 26
  slug: amazon-fault-injection-simulator-agentic-access
  summary_line: 26 operations · 11 acting · 2 human-in-the-loop
api_count: 8
apis:
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Discover available FIS fault injection actions
  name: Amazon Fault Injection Simulator Actions API
  phrasing_intents:
  - id: GetAction
    intent: Get a fault injection action
    question: What does a specific FIS action do?
  - id: ListActions
    intent: List fault injection actions
    question: Which actions can I use in fault injection experiments?
  phrasing_ops: 2
  slug: amazon-fault-injection-simulator-actions-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Create and manage fault injection experiment templates
  name: Amazon Fault Injection Simulator Experiment Templates API
  phrasing_intents:
  - id: CreateExperimentTemplate
    intent: Create an experiment template
    question: How do I create a reusable experiment template with targets and actions?
  - id: ListExperimentTemplates
    intent: List experiment templates
    question: Which experiment templates have I saved in Fault Injection Simulator?
  - id: DeleteExperimentTemplate
    intent: Delete an experiment template
    question: How do I delete an experiment template I no longer use?
  - id: GetExperimentTemplate
    intent: Get an experiment template
    question: What targets and actions does a particular experiment template define?
  - id: UpdateExperimentTemplate
    intent: Update an experiment template
    question: Can I change the stop conditions on an existing experiment template?
  phrasing_ops: 5
  slug: amazon-fault-injection-simulator-experiment-templates-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Start, stop, and monitor fault injection experiments
  name: Amazon Fault Injection Simulator Experiments API
  phrasing_intents:
  - id: GetExperiment
    intent: Get an experiment
    question: How do I see the details of a running experiment?
  - id: StopExperiment
    intent: Stop an experiment
    question: How do I stop an experiment that is running?
  - id: ListExperiments
    intent: List experiments
    question: Which experiments have I run?
  - id: StartExperiment
    intent: Start an experiment from a template
    question: How do I run a chaos experiment from a template?
  phrasing_ops: 4
  slug: amazon-fault-injection-simulator-experiments-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Manage safety levers for experiment control
  name: Amazon Fault Injection Simulator Safety Levers API
  phrasing_intents:
  - id: GetSafetyLever
    intent: Get a safety lever's state
    question: Is a particular safety lever currently enabled or disabled?
  - id: UpdateSafetyLeverState
    intent: Enable or disable a safety lever
    question: How do I turn a safety lever on or off?
  phrasing_ops: 2
  slug: amazon-fault-injection-simulator-safety-levers-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Manage tags on FIS resources
  name: Amazon Fault Injection Simulator Tagging API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are applied to a Fault Injection Simulator experiment?
  - id: TagResource
    intent: Tag a resource with tags
    question: How do I tag an experiment or workload with custom metadata?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from an experiment?
  phrasing_ops: 3
  slug: amazon-fault-injection-simulator-tagging-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: Discover available target resource types
  name: Amazon Fault Injection Simulator Target Resource Types API
  phrasing_intents:
  - id: GetTargetResourceType
    intent: Look up a target resource type
    question: What does a given target resource type cover in Fault Injection Simulator?
  - id: ListTargetResourceTypes
    intent: List target resource types
    question: Which resource types can I target in a fault injection experiment?
  phrasing_ops: 2
  slug: amazon-fault-injection-simulator-target-resource-types-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: The Fault Injection Simulator Operations API from Amazon Fault Injection Simulator — 1 operation(s) for fault injection simulator operations.
  name: Amazon Fault Injection Simulator Fault Injection Simulator Operations API
  phrasing_intents:
  - id: ListExperimentResolvedTargets
    intent: List resolved targets of an experiment
    question: Which targets did my experiment actually resolve to?
  phrasing_ops: 1
  slug: amazon-fault-injection-simulator-operations-api
- baseURL: https://fis.amazonaws.com
  baseurl_source: declared
  description: The Fault Injection Simulator Targetaccountconfigurations API from Amazon Fault Injection Simulator — 4 operation(s) for fault injection simulator targetaccountconfigurations.
  name: Amazon Fault Injection Simulator Fault Injection Simulator Targetaccountconfigurations API
  phrasing_intents:
  - id: CreateTargetAccountConfiguration
    intent: Add a target account to a template
    question: How do I add a target account to an experiment template?
  - id: DeleteTargetAccountConfiguration
    intent: Remove a target account from a template
    question: How do I remove a target account from an experiment template?
  - id: GetTargetAccountConfiguration
    intent: Get a target account configuration for a template
    question: Which IAM role is configured for a target account in an experiment template?
  - id: UpdateTargetAccountConfiguration
    intent: Update a target account configuration
    question: Can I change the role ARN of an existing target account?
  - id: GetExperimentTargetAccountConfiguration
    intent: Get a target account config of an experiment
    question: Which account has target account configurations set for my experiment?
  - id: ListExperimentTargetAccountConfigurations
    intent: List target accounts of an experiment
    question: Which target accounts are configured for a running experiment?
  - id: ListTargetAccountConfigurations
    intent: List target accounts of an experiment template
    question: Which AWS accounts are set up as targets in my experiment template?
  phrasing_ops: 7
  slug: amazon-fault-injection-simulator-targetaccountconfigurations-api
arazzos:
- description: List the available FIS actions and fetch the full detail of the first action returned.
  name: AWS FIS Discover Action Detail
  slug: amazon-fault-injection-simulator-discover-action-detail-workflow
- description: List the supported target resource types and fetch the full detail of the first one returned.
  name: AWS FIS Discover Target Resource Type
  slug: amazon-fault-injection-simulator-discover-target-resource-type-workflow
- description: List experiments for a template, and if the first one is still active, stop it and confirm the stop.
  name: AWS FIS Find and Stop Running Experiment
  slug: amazon-fault-injection-simulator-find-and-stop-running-experiment-workflow
- description: List experiment templates and fetch the full definition of the first one returned.
  name: AWS FIS List Then Get Experiment Template
  slug: amazon-fault-injection-simulator-list-then-get-template-workflow
- description: Create an experiment template, start an experiment from it, and poll until the experiment reaches a terminal state.
  name: AWS FIS Run Experiment to Completion
  slug: amazon-fault-injection-simulator-run-experiment-to-completion-workflow
- description: Start an experiment from an existing template, confirm it is running, stop it, and poll until it is fully stopped.
  name: AWS FIS Start Then Stop Experiment
  slug: amazon-fault-injection-simulator-start-then-stop-experiment-workflow
- description: Fetch an existing experiment template, update its description, and start an experiment from the revised template.
  name: AWS FIS Update Template Then Run
  slug: amazon-fault-injection-simulator-update-template-then-run-workflow
artifact_total: 107
collections:
- collection_type: postman
  name: AWS Fault Injection Simulator API
  slug: postman-amazon-fis
- collection_type: open
  name: AWS Fault Injection Simulator Actions API
  slug: open-amazon-fault-injection-simulator-actions-api
- collection_type: open
  name: AWS Fault Injection Simulator Actions Experiment Templates API
  slug: open-amazon-fault-injection-simulator-experiment-templates-api
- collection_type: open
  name: AWS Fault Injection Simulator Actions Experiments API
  slug: open-amazon-fault-injection-simulator-experiments-api
- collection_type: open
  name: AWS Fault Injection Simulator Actions Safety Levers API
  slug: open-amazon-fault-injection-simulator-safety-levers-api
- collection_type: open
  name: AWS Fault Injection Simulator Actions Tagging API
  slug: open-amazon-fault-injection-simulator-tagging-api
- collection_type: open
  name: AWS Fault Injection Simulator Actions Target Resource Types API
  slug: open-amazon-fault-injection-simulator-target-resource-types-api
- collection_type: open
  name: AWS Fault Injection Simulator API
  slug: open-amazon-fis
common:
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rules/amazon-fis-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fis-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rules/amazon-fault-injection-simulator-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fault-injection-simulator-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rules/amazon-fault-injection-simulator-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fault-injection-simulator-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rules/amazon-fault-injection-simulator-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-fault-injection-simulator-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/json-ld/amazon-fault-injection-simulator-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-fault-injection-simulator-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/vocabulary/amazon-fault-injection-simulator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fault-injection-simulator-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/data-model/amazon-fault-injection-simulator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-fault-injection-simulator-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/cli/amazon-fault-injection-simulator-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-fault-injection-simulator-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/changelog/amazon-fault-injection-simulator-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-fault-injection-simulator-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/conventions/amazon-fault-injection-simulator-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-fault-injection-simulator-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/conventions/amazon-fault-injection-simulator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-fault-injection-simulator-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/lifecycle/amazon-fault-injection-simulator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-fault-injection-simulator-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/errors/amazon-fault-injection-simulator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-fault-injection-simulator-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/conformance/amazon-fault-injection-simulator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-fault-injection-simulator-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/llms/amazon-fault-injection-simulator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-fault-injection-simulator-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/well-known/amazon-fault-injection-simulator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-fault-injection-simulator-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/well-known/amazon-fault-injection-simulator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-fault-injection-simulator-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/hosts/amazon-fault-injection-simulator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-fault-injection-simulator-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/vendors/amazon-fault-injection-simulator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-fault-injection-simulator-vendors.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/plans/amazon-fault-injection-simulator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-fault-injection-simulator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rate-limits/amazon-fault-injection-simulator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-fault-injection-simulator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/finops/amazon-fault-injection-simulator-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-fault-injection-simulator-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/agentic-access/amazon-fault-injection-simulator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-fault-injection-simulator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/security/amazon-fault-injection-simulator-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-fault-injection-simulator-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/security/amazon-fault-injection-simulator-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-fault-injection-simulator-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/security/amazon-fault-injection-simulator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-fault-injection-simulator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/authentication/amazon-fault-injection-simulator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-fault-injection-simulator-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-fault-injection-simulator/overview
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-discover-action-detail-workflow.yml
  title: AWS FIS Discover Action Detail
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-discover-action-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-discover-target-resource-type-workflow.yml
  title: AWS FIS Discover Target Resource Type
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-discover-target-resource-type-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-find-and-stop-running-experiment-workflow.yml
  title: AWS FIS Find and Stop Running Experiment
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-find-and-stop-running-experiment-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-list-then-get-template-workflow.yml
  title: AWS FIS List Then Get Experiment Template
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-list-then-get-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-run-experiment-to-completion-workflow.yml
  title: AWS FIS Run Experiment to Completion
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-run-experiment-to-completion-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-start-then-stop-experiment-workflow.yml
  title: AWS FIS Start Then Stop Experiment
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-start-then-stop-experiment-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/arazzo/amazon-fault-injection-simulator-update-template-then-run-workflow.yml
  title: AWS FIS Update Template Then Run
  type: Arazzo
  url: arazzo/amazon-fault-injection-simulator-update-template-then-run-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/fis/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/fis/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/fis/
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
  url: https://aws.amazon.com/blogs/devops/tag/aws-fault-injection-simulator/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/fis/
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
  url: https://stackoverflow.com/questions/tagged/aws-fis
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/rules/amazon-fis-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-fis-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/vocabulary/amazon-fis-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-fis-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/json-ld/amazon-fis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-fis-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace/
- group: commercial
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/terms/amazon-fault-injection-simulator-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-fault-injection-simulator-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/privacy/amazon-fault-injection-simulator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-fault-injection-simulator-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/compliance/amazon-fault-injection-simulator-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-fault-injection-simulator-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-fault-injection-simulator/ai-preferences/amazon-fault-injection-simulator-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-fault-injection-simulator-ai-preferences.yml
created: '2026-03-16'
description: AWS Fault Injection Simulator (FIS) is a fully managed service for running fault injection experiments on AWS. It allows you to improve an application's performance, observability, and resiliency by identifying and fixing weaknesses through controlled chaos engineering experiments.
examples:
- key_count: 6
  name: Amazon Fis Action Example
  slug: amazon-fis-action-example
- key_count: 11
  name: Amazon Fis Experiment Example
  slug: amazon-fis-experiment-example
- key_count: 2
  name: Amazon Fis Experiment State Example
  slug: amazon-fis-experiment-state-example
- key_count: 5
  name: Amazon Fis Experiment Template Action Example
  slug: amazon-fis-experiment-template-action-example
- key_count: 10
  name: Amazon Fis Experiment Template Example
  slug: amazon-fis-experiment-template-example
- key_count: 2
  name: Amazon Fis Experiment Template Stop Condition Example
  slug: amazon-fis-experiment-template-stop-condition-example
- key_count: 5
  name: Amazon Fis Experiment Template Target Example
  slug: amazon-fis-experiment-template-target-example
- key_count: 3
  name: Amazon Fis Safety Lever Example
  slug: amazon-fis-safety-lever-example
- key_count: 2
  name: Amazon Fis Safety Lever State Example
  slug: amazon-fis-safety-lever-state-example
- key_count: 3
  name: Amazon Fis Target Resource Type Example
  slug: amazon-fis-target-resource-type-example
features:
- description: Fully managed service requiring no agent installation with pre-built fault injection actions for EC2, RDS, ECS, EKS, and more.
  name: Managed Fault Injection
- description: Ready-to-use resilience scenarios for AZ failures, power interruptions, network disruptions, and cross-region connectivity issues.
  name: Pre-built Scenarios
- description: CloudWatch alarm-based stop conditions and safety levers prevent unintended impact during live testing.
  name: Safety Controls
- description: Tag-based resource targeting scopes experiments to specific environments, applications, or resource subsets.
  name: Fine-grained Targeting
- description: Run experiments across multiple AWS accounts using target account configurations.
  name: Multi-account Support
- description: API and CLI access enables automated resilience testing in deployment pipelines.
  name: CI/CD Integration
- description: Console and API provide real-time status of executing actions, affected resources, and triggered stop conditions.
  name: Real-time Visibility
- description: Fine-grained IAM controls restrict which users can create, run, or view experiments and affected resources.
  name: IAM Security
finops:
- has_sources: true
  method: derived
  name: Amazon Fault Injection Simulator Finops
  primary_unit: action-minute
  service_category: ''
  slug: amazon-fault-injection-simulator-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-fault-injection-simulator.png
integrations:
- description: Stop conditions use CloudWatch alarms to automatically halt experiments.
  name: Amazon CloudWatch
- description: Task execution roles define which AWS resources experiments can affect.
  name: AWS IAM
- description: Stop instances, terminate instances, and inject CPU/memory stress on EC2.
  name: Amazon EC2
- description: Stop ECS tasks and inject faults into containerized workloads.
  name: Amazon ECS
- description: Terminate Kubernetes nodes and pods running on EKS.
  name: Amazon EKS
- description: Trigger RDS failovers, reboot instances, and pause cluster I/O.
  name: Amazon RDS
- description: Inject latency and errors into Lambda function invocations.
  name: AWS Lambda
- description: Pause DynamoDB replication between replicas.
  name: Amazon DynamoDB
json_schemas:
- name: CreateTargetAccountConfigurationRequest
  property_count: 5
  slug: amazon-fault-injection-simulator-create-target-account-configuration-request
- name: DeleteTargetAccountConfigurationRequest
  property_count: 2
  slug: amazon-fault-injection-simulator-delete-target-account-configuration-request
- name: GetTargetResourceTypeRequest
  property_count: 1
  slug: amazon-fault-injection-simulator-get-target-resource-type-request
- name: GetTargetResourceTypeResponse
  property_count: 1
  slug: amazon-fault-injection-simulator-get-target-resource-type-response
- name: ListExperimentResolvedTargetsRequest
  property_count: 4
  slug: amazon-fault-injection-simulator-list-experiment-resolved-targets-request
- name: ListExperimentResolvedTargetsResponse
  property_count: 2
  slug: amazon-fault-injection-simulator-list-experiment-resolved-targets-response
- name: ListExperimentTargetAccountConfigurationsResponse
  property_count: 2
  slug: amazon-fault-injection-simulator-list-experiment-target-account-configurations-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-fault-injection-simulator-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-fault-injection-simulator-list-tags-for-resource-response
- name: ListTargetAccountConfigurationsRequest
  property_count: 3
  slug: amazon-fault-injection-simulator-list-target-account-configurations-request
- name: ListTargetAccountConfigurationsResponse
  property_count: 2
  slug: amazon-fault-injection-simulator-list-target-account-configurations-response
- name: ListTargetResourceTypesRequest
  property_count: 2
  slug: amazon-fault-injection-simulator-list-target-resource-types-request
- name: ListTargetResourceTypesResponse
  property_count: 2
  slug: amazon-fault-injection-simulator-list-target-resource-types-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-fault-injection-simulator-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-fault-injection-simulator-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-fault-injection-simulator-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-fault-injection-simulator-untag-resource-response
- name: UpdateTargetAccountConfigurationRequest
  property_count: 4
  slug: amazon-fault-injection-simulator-update-target-account-configuration-request
- name: Action
  property_count: 6
  slug: amazon-fis-action
- name: Experiment
  property_count: 11
  slug: amazon-fis-experiment
- name: ExperimentState
  property_count: 2
  slug: amazon-fis-experiment-state
- name: ExperimentTemplateAction
  property_count: 5
  slug: amazon-fis-experiment-template-action
- name: ExperimentTemplate
  property_count: 10
  slug: amazon-fis-experiment-template
- name: ExperimentTemplateStopCondition
  property_count: 2
  slug: amazon-fis-experiment-template-stop-condition
- name: ExperimentTemplateTarget
  property_count: 5
  slug: amazon-fis-experiment-template-target
- name: SafetyLever
  property_count: 3
  slug: amazon-fis-safety-lever
- name: SafetyLeverState
  property_count: 2
  slug: amazon-fis-safety-lever-state
- name: TargetResourceType
  property_count: 3
  slug: amazon-fis-target-resource-type
json_structures:
- name: Amazon Fis Action Structure
  property_count: 6
  slug: amazon-fis-action-structure
- name: Amazon Fis Experiment State Structure
  property_count: 2
  slug: amazon-fis-experiment-state-structure
- name: Amazon Fis Experiment Structure
  property_count: 11
  slug: amazon-fis-experiment-structure
- name: Amazon Fis Experiment Template Action Structure
  property_count: 5
  slug: amazon-fis-experiment-template-action-structure
- name: Amazon Fis Experiment Template Stop Condition Structure
  property_count: 2
  slug: amazon-fis-experiment-template-stop-condition-structure
- name: Amazon Fis Experiment Template Structure
  property_count: 10
  slug: amazon-fis-experiment-template-structure
- name: Amazon Fis Experiment Template Target Structure
  property_count: 5
  slug: amazon-fis-experiment-template-target-structure
- name: Amazon Fis Safety Lever State Structure
  property_count: 2
  slug: amazon-fis-safety-lever-state-structure
- name: Amazon Fis Safety Lever Structure
  property_count: 3
  slug: amazon-fis-safety-lever-structure
- name: Amazon Fis Target Resource Type Structure
  property_count: 3
  slug: amazon-fis-target-resource-type-structure
jsonld:
- class_count: 120
  name: Amazon Fault Injection Simulator Context
  property_count: 75
  slug: amazon-fault-injection-simulator-context
- class_count: 13
  name: Amazon Fis Context
  property_count: 23
  slug: amazon-fis-context
layout: provider
modified: '2026-11-11'
name: Amazon Fault Injection Simulator
nav: Providers
network: true
overview: 'Amazon Fault Injection Simulator is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Actions API, Experiment Templates API, Experiments API, and 5 more. Tagged areas include Amazon Web Services, Chaos Engineering, DevOps, and Resilience Testing.


  The Amazon Fault Injection Simulator catalog on APIs.io includes 2 JSON-LD contexts and 4 Spectral governance rulesets.


  Amazon Fault Injection Simulator''s developer surface includes CLI, changelog, signup flow, getting-started guide, authentication, developer portal, documentation, and 54 more developer resources.'
plans:
- name: Amazon Fault Injection Simulator Plans Pricing
  plan_count: 3
  slug: amazon-fault-injection-simulator-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Amazon Fault Injection Simulator Rate Limits
  slug: amazon-fault-injection-simulator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Fault Injection Simulator — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-fault-injection-simulator-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Fault Injection Simulator API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: amazon-fault-injection-simulator-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Amazon Fault Injection Simulator API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 9
  slug: amazon-fault-injection-simulator-spectral-rules
- authorship: unmarked
  effective_rule_count: 28
  extends: []
  name: Amazon Fault Injection Simulator — amazon fis rules
  rule_count: 28
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 16
  slug: amazon-fis-spectral-rules
score:
  band: exemplar
  composite: 78.5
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
    base: 75.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.47
  coverage:
    artifact_dirs: 46
    catalog_earned: 87.8
    catalog_earned_first_party: 24.0
    catalog_gap: 27.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 88.0
    developer_ergonomics: 73.3
    discoverability: 82.1
    operational_transparency: 71.4
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/amazon-fault-injection-simulator/amazon-fault-injection-simulator-2026-06-20T171648.png
security:
- kind: authentication
  name: Amazon Fault Injection Simulator Authentication
  slug: amazon-fault-injection-simulator-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Fault Injection Simulator Domain Security
  slug: amazon-fault-injection-simulator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Fault Injection Simulator Vulnerability Disclosure
  slug: amazon-fault-injection-simulator-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Fault Injection Simulator Trust Center
  slug: amazon-fault-injection-simulator-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-fault-injection-simulator
tags:
- Amazon Web Services
- Chaos Engineering
- DevOps
- Resilience Testing
use_cases:
- description: Validate application behavior under resource failures before they occur in production.
  name: Application Resilience Testing
- description: Run structured fault injection experiments following chaos engineering principles.
  name: Chaos Engineering
- description: Verify that monitoring and alerting systems detect and respond to failures correctly.
  name: Observability Validation
- description: Conduct planned game day exercises simulating failure scenarios for team readiness.
  name: Game Days
- description: Integrate resilience testing into CI/CD pipelines for continuous validation.
  name: Automated Pipeline Testing
- description: Test cross-region failover mechanisms and recovery time objectives.
  name: Multi-region Failover Testing
website: https://aws.amazon.com/fis/
---
