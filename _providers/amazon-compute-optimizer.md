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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Amazon Compute Optimizer Agentic Access
  operation_count: 28
  slug: amazon-compute-optimizer-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 5
apis:
- baseURL: https://compute-optimizer.amazonaws.com
  baseurl_source: declared
  description: The AWS Compute Optimizer API from Amazon Compute Optimizer — 21 operation(s) for aws compute optimizer.
  name: Amazon Compute Optimizer AWS Compute Optimizer API
  phrasing_intents:
  - id: DeleteRecommendationPreferences
    intent: Delete a Compute Optimizer recommendation preference
    question: How do I turn off enhanced infrastructure metrics for a resource type?
  - id: GetRecommendationPreferences
    intent: Get recommendation preferences
    question: Are enhanced infrastructure metrics preferences turned on for my account?
  - id: PutRecommendationPreferences
    intent: Set a Compute Optimizer recommendation preference
    question: How do I turn on enhanced infrastructure metrics for my instances?
  - id: DescribeRecommendationExportJobs
    intent: List recommendation export jobs
    question: Which Auto Scaling group or EBS volume export jobs are in progress?
  - id: ExportAutoScalingGroupRecommendations
    intent: Export Auto Scaling group recommendations
    question: How do I save my Auto Scaling group optimization recommendations to a bucket?
  - id: GetAutoScalingGroupRecommendations
    intent: Get Auto Scaling group recommendations
    question: What rightsizing recommendations does Compute Optimizer have for my Auto Scaling groups?
  - id: ExportEBSVolumeRecommendations
    intent: Export EBS volume recommendations
    question: How do I export recommendations for my Amazon EBS volumes?
  - id: GetEBSVolumeRecommendations
    intent: Get EBS volume recommendations
    question: What EBS volume recommendations does Compute Optimizer have?
  phrasing_ops: 21
  slug: amazon-compute-optimizer-aws-compute-optimizer-api
- baseURL: https://aco-automation.{region}.amazonaws.com
  baseurl_source: declared
  description: The Compute Optimizer Operations API from Amazon Compute Optimizer — 7 operation(s) for compute optimizer operations.
  name: Amazon Compute Optimizer Compute Optimizer Operations API
  phrasing_intents:
  - id: RollbackAutomationEvent
    intent: Roll back a completed automation event
    question: How do I undo a completed automation event?
  - id: ExportIdleRecommendations
    intent: Export idle resource recommendations
    question: How do I export recommendations for idle resources to S3?
  - id: GetIdleRecommendations
    intent: Get recommendations for idle resources
    question: Which resources are idle and could be rightsized?
  - id: ExportLicenseRecommendations
    intent: Export license recommendations
    question: How do I export recommendations for licenses I'm running?
  - id: GetLicenseRecommendations
    intent: Get license recommendations for EC2 instances
    question: Which EC2 instances are under-licensed, and what license should I buy?
  - id: ExportRDSDatabaseRecommendations
    intent: Export Aurora and RDS database recommendations
    question: How do I export recommendations for my Aurora and RDS databases?
  - id: GetRDSDatabaseRecommendations
    intent: Get Aurora and RDS database recommendations
    question: What instance types should my Aurora or RDS databases run on?
  - id: GetRDSDatabaseRecommendationProjectedMetrics
    intent: Get projected metrics for RDS recommendations
    question: How would a recommended RDS instance perform compared with my current one?
  phrasing_ops: 19
  slug: amazon-compute-optimizer-operations-api
- baseURL: https://aco-automation.{region}.amazonaws.com
  baseurl_source: declared
  description: The Compute Optimizer Account API from Amazon Compute Optimizer — 3 operation(s) for compute optimizer account.
  name: Amazon Compute Optimizer Compute Optimizer Account API
  phrasing_intents:
  - id: AssociateAccounts
    intent: Associate member accounts with Compute Optimizer
    question: How do I centralize Compute Optimizer automation across member accounts?
  - id: DisassociateAccounts
    intent: Disassociate member accounts from Compute Optimizer
    question: How do I stop centralized Compute Optimizer automation for member accounts?
  - id: ListAccounts
    intent: List accounts enrolled in Compute Optimizer
    question: Which member accounts are enrolled in Compute Optimizer?
  phrasing_ops: 3
  slug: amazon-compute-optimizer-account-api
- baseURL: https://aco-automation.{region}.amazonaws.com
  baseurl_source: declared
  description: The Compute Optimizer Automation Event API from Amazon Compute Optimizer — 3 operation(s) for compute optimizer automation event.
  name: Amazon Compute Optimizer Compute Optimizer Automation Event API
  phrasing_intents:
  - id: GetAutomationEvent
    intent: Get details of an automation event
    question: What happened during a specific Compute Optimizer automation event?
  - id: ListAutomationEvents
    intent: List automation events
    question: Which Compute Optimizer automation events happened in a time range?
  - id: StartAutomationEvent
    intent: Run a recommended action on demand
    question: Can I trigger a recommended action right away instead of waiting for the schedule?
  phrasing_ops: 3
  slug: amazon-compute-optimizer-automation-event-api
- baseURL: https://aco-automation.{region}.amazonaws.com
  baseurl_source: declared
  description: The Compute Optimizer Automation Rule API from Amazon Compute Optimizer — 5 operation(s) for compute optimizer automation rule.
  name: Amazon Compute Optimizer Compute Optimizer Automation Rule API
  phrasing_intents:
  - id: CreateAutomationRule
    intent: Create an automation rule
    question: How do I automate Compute Optimizer recommendations across my organization?
  - id: DeleteAutomationRule
    intent: Delete a Compute Optimizer automation rule
    question: How do I delete an automation rule that no longer applies?
  - id: GetAutomationRule
    intent: Get a Compute Optimizer automation rule
    question: What settings does a Compute Optimizer automation rule contain?
  - id: ListAutomationRules
    intent: List automation rules
    question: Which automation rules exist in my account?
  - id: UpdateAutomationRule
    intent: Update an automation rule
    question: How do I change the schedule of an existing automation rule?
  phrasing_ops: 5
  slug: amazon-compute-optimizer-automation-rule-api
artifact_total: 724
collections:
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-deleterecommendationpreferences-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DescribeRecommendationExportJobs API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-describerecommendationexportjobs-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.ExportAutoScalingGroupRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-exportautoscalinggrouprecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.ExportEBSVolumeRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-exportebsvolumerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.ExportEC2InstanceRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-exportec2instancerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.ExportECSServiceRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-exportecsservicerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.ExportLambdaFunctionRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-exportlambdafunctionrecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetAutoScalingGroupRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getautoscalinggrouprecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEBSVolumeRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getebsvolumerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEC2InstanceRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getec2instancerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEC2RecommendationProjectedMetrics API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getec2recommendationprojectedmetrics-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetECSServiceRecommendationProjectedMetrics API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getecsservicerecommendationprojectedmetrics-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetECSServiceRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getecsservicerecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEffectiveRecommendationPreferences API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-geteffectiverecommendationpreferences-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEnrollmentStatus API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getenrollmentstatus-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetEnrollmentStatusesForOrganization API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getenrollmentstatusesfororganization-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetLambdaFunctionRecommendations API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getlambdafunctionrecommendations-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetRecommendationPreferences API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getrecommendationpreferences-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.GetRecommendationSummaries API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-getrecommendationsummaries-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.PutRecommendationPreferences API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-putrecommendationpreferences-api
- collection_type: open
  name: 'AWS Compute Optimizer #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.DeleteRecommendationPreferences #X Amz Target=ComputeOptimizerService.UpdateEnrollmentStatus API'
  slug: open-amazon-compute-optimizer-x-amz-target-computeoptimizerservice-updateenrollmentstatus-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-compute-optimizer/finops/amazon-compute-optimizer-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-compute-optimizer-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-compute-optimizer/rate-limits/amazon-compute-optimizer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-compute-optimizer-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/rules/amazon-compute-optimizer-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-compute-optimizer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/rules/amazon-compute-optimizer-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-compute-optimizer-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/rules/amazon-compute-optimizer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-compute-optimizer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/json-ld/amazon-compute-optimizer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-compute-optimizer-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/vocabulary/amazon-compute-optimizer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-compute-optimizer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-compute-optimizer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/data-model/amazon-compute-optimizer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-compute-optimizer-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-compute-optimizer/cli/amazon-compute-optimizer-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-compute-optimizer-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/conventions/amazon-compute-optimizer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-compute-optimizer-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/conventions/amazon-compute-optimizer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-compute-optimizer-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/sdkref/latest/guide/version-locking.html
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/hosts/amazon-compute-optimizer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-compute-optimizer-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/vendors/amazon-compute-optimizer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-compute-optimizer-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-compute-optimizer/packages/amazon-compute-optimizer-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-compute-optimizer-packages.yml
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
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/capabilities/amazon-compute-optimizer-capability-edges.yml
  title: Amazon Compute Optimizer Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-compute-optimizer-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-compute-optimizer/plans/amazon-compute-optimizer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-compute-optimizer-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-compute-optimizer/mcp/amazon-compute-optimizer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-compute-optimizer-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/overlays/amazon-compute-optimizer-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-compute-optimizer-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-compute-optimizer/agentic-access/amazon-compute-optimizer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-compute-optimizer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-compute-optimizer/security/amazon-compute-optimizer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-compute-optimizer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-compute-optimizer/security/amazon-compute-optimizer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-compute-optimizer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-compute-optimizer/security/amazon-compute-optimizer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-compute-optimizer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-compute-optimizer/authentication/amazon-compute-optimizer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-compute-optimizer-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/compute-optimizer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/compute-optimizer/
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
  url: https://aws.amazon.com/blogs/aws/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/compute-optimizer/
- group: start
  title: ''
  type: SignUp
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
  href: https://artifacts.apis.io/amazon-compute-optimizer/rules/amazon-compute-optimizer-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-compute-optimizer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-compute-optimizer/vocabulary/amazon-compute-optimizer-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-compute-optimizer-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-compute-optimizer/packages/amazon-compute-optimizer-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-compute-optimizer-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-compute-optimizer/well-known/amazon-compute-optimizer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-compute-optimizer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-compute-optimizer/well-known/amazon-compute-optimizer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-compute-optimizer-security.txt
- group: commercial
  href: https://artifacts.apis.io/amazon-compute-optimizer/terms/amazon-compute-optimizer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-compute-optimizer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/privacy/amazon-compute-optimizer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-compute-optimizer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-compute-optimizer/compliance/amazon-compute-optimizer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-compute-optimizer-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-compute-optimizer/ai-preferences/amazon-compute-optimizer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-compute-optimizer-ai-preferences.yml
created: '2026-03-16'
description: Amazon Compute Optimizer analyzes the configuration and utilization metrics of your AWS resources and provides recommendations to help you identify optimal AWS resource configurations. It uses machine learning to analyze historical utilization metrics and generates rightsizing recommendations for EC2 instances, Auto Scaling groups, EBS volumes, Lambda functions, ECS services on Fargate, and RDS instances to help reduce costs and improve performance.
examples:
- key_count: 4
  name: Compute Optimizer Account Enrollment Status Example
  slug: compute-optimizer-account-enrollment-status-example
- key_count: 4
  name: Compute Optimizer Auto Scaling Group Configuration Example
  slug: compute-optimizer-auto-scaling-group-configuration-example
- key_count: 12
  name: Compute Optimizer Auto Scaling Group Recommendation Example
  slug: compute-optimizer-auto-scaling-group-recommendation-example
- key_count: 6
  name: Compute Optimizer Auto Scaling Group Recommendation Option Example
  slug: compute-optimizer-auto-scaling-group-recommendation-option-example
- key_count: 3
  name: Compute Optimizer Container Configuration Example
  slug: compute-optimizer-container-configuration-example
- key_count: 3
  name: Compute Optimizer Container Recommendation Example
  slug: compute-optimizer-container-recommendation-example
- key_count: 4
  name: Compute Optimizer Current Performance Risk Ratings Example
  slug: compute-optimizer-current-performance-risk-ratings-example
- key_count: 3
  name: Compute Optimizer Delete Recommendation Preferences Request Example
  slug: compute-optimizer-delete-recommendation-preferences-request-example
- key_count: 0
  name: Compute Optimizer Delete Recommendation Preferences Response Example
  slug: compute-optimizer-delete-recommendation-preferences-response-example
- key_count: 4
  name: Compute Optimizer Describe Recommendation Export Jobs Request Example
  slug: compute-optimizer-describe-recommendation-export-jobs-request-example
- key_count: 2
  name: Compute Optimizer Describe Recommendation Export Jobs Response Example
  slug: compute-optimizer-describe-recommendation-export-jobs-response-example
- key_count: 2
  name: Compute Optimizer Ebs Filter Example
  slug: compute-optimizer-ebs-filter-example
- key_count: 3
  name: Compute Optimizer Ebs Utilization Metric Example
  slug: compute-optimizer-ebs-utilization-metric-example
- key_count: 4
  name: Compute Optimizer Ecs Service Projected Metric Example
  slug: compute-optimizer-ecs-service-projected-metric-example
- key_count: 4
  name: Compute Optimizer Ecs Service Projected Utilization Metric Example
  slug: compute-optimizer-ecs-service-projected-utilization-metric-example
- key_count: 12
  name: Compute Optimizer Ecs Service Recommendation Example
  slug: compute-optimizer-ecs-service-recommendation-example
- key_count: 2
  name: Compute Optimizer Ecs Service Recommendation Filter Example
  slug: compute-optimizer-ecs-service-recommendation-filter-example
- key_count: 5
  name: Compute Optimizer Ecs Service Recommendation Option Example
  slug: compute-optimizer-ecs-service-recommendation-option-example
- key_count: 3
  name: Compute Optimizer Ecs Service Recommended Option Projected Metric Example
  slug: compute-optimizer-ecs-service-recommended-option-projected-metric-example
- key_count: 3
  name: Compute Optimizer Ecs Service Utilization Metric Example
  slug: compute-optimizer-ecs-service-utilization-metric-example
- key_count: 4
  name: Compute Optimizer Effective Recommendation Preferences Example
  slug: compute-optimizer-effective-recommendation-preferences-example
- key_count: 2
  name: Compute Optimizer Enrollment Filter Example
  slug: compute-optimizer-enrollment-filter-example
- key_count: 2
  name: Compute Optimizer Estimated Monthly Savings Example
  slug: compute-optimizer-estimated-monthly-savings-example
- key_count: 7
  name: Compute Optimizer Export Auto Scaling Group Recommendations Request Example
  slug: compute-optimizer-export-auto-scaling-group-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Export Auto Scaling Group Recommendations Response Example
  slug: compute-optimizer-export-auto-scaling-group-recommendations-response-example
- key_count: 1
  name: Compute Optimizer Export Destination Example
  slug: compute-optimizer-export-destination-example
- key_count: 6
  name: Compute Optimizer Export Ebs Volume Recommendations Request Example
  slug: compute-optimizer-export-ebs-volume-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Export Ebs Volume Recommendations Response Example
  slug: compute-optimizer-export-ebs-volume-recommendations-response-example
- key_count: 7
  name: Compute Optimizer Export Ec2 Instance Recommendations Request Example
  slug: compute-optimizer-export-ec2-instance-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Export Ec2 Instance Recommendations Response Example
  slug: compute-optimizer-export-ec2-instance-recommendations-response-example
- key_count: 6
  name: Compute Optimizer Export Ecs Service Recommendations Request Example
  slug: compute-optimizer-export-ecs-service-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Export Ecs Service Recommendations Response Example
  slug: compute-optimizer-export-ecs-service-recommendations-response-example
- key_count: 6
  name: Compute Optimizer Export Lambda Function Recommendations Request Example
  slug: compute-optimizer-export-lambda-function-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Export Lambda Function Recommendations Response Example
  slug: compute-optimizer-export-lambda-function-recommendations-response-example
- key_count: 2
  name: Compute Optimizer External Metric Status Example
  slug: compute-optimizer-external-metric-status-example
- key_count: 1
  name: Compute Optimizer External Metrics Preference Example
  slug: compute-optimizer-external-metrics-preference-example
- key_count: 2
  name: Compute Optimizer Filter Example
  slug: compute-optimizer-filter-example
- key_count: 6
  name: Compute Optimizer Get Auto Scaling Group Recommendations Request Example
  slug: compute-optimizer-get-auto-scaling-group-recommendations-request-example
- key_count: 3
  name: Compute Optimizer Get Auto Scaling Group Recommendations Response Example
  slug: compute-optimizer-get-auto-scaling-group-recommendations-response-example
- key_count: 5
  name: Compute Optimizer Get Ebs Volume Recommendations Request Example
  slug: compute-optimizer-get-ebs-volume-recommendations-request-example
- key_count: 3
  name: Compute Optimizer Get Ebs Volume Recommendations Response Example
  slug: compute-optimizer-get-ebs-volume-recommendations-response-example
- key_count: 6
  name: Compute Optimizer Get Ec2 Instance Recommendations Request Example
  slug: compute-optimizer-get-ec2-instance-recommendations-request-example
- key_count: 3
  name: Compute Optimizer Get Ec2 Instance Recommendations Response Example
  slug: compute-optimizer-get-ec2-instance-recommendations-response-example
- key_count: 6
  name: Compute Optimizer Get Ec2 Recommendation Projected Metrics Request Example
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-request-example
- key_count: 1
  name: Compute Optimizer Get Ec2 Recommendation Projected Metrics Response Example
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-response-example
- key_count: 5
  name: Compute Optimizer Get Ecs Service Recommendation Projected Metrics Request Example
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-request-example
- key_count: 1
  name: Compute Optimizer Get Ecs Service Recommendation Projected Metrics Response Example
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-response-example
- key_count: 5
  name: Compute Optimizer Get Ecs Service Recommendations Request Example
  slug: compute-optimizer-get-ecs-service-recommendations-request-example
- key_count: 3
  name: Compute Optimizer Get Ecs Service Recommendations Response Example
  slug: compute-optimizer-get-ecs-service-recommendations-response-example
- key_count: 1
  name: Compute Optimizer Get Effective Recommendation Preferences Request Example
  slug: compute-optimizer-get-effective-recommendation-preferences-request-example
- key_count: 2
  name: Compute Optimizer Get Effective Recommendation Preferences Response Example
  slug: compute-optimizer-get-effective-recommendation-preferences-response-example
- key_count: 0
  name: Compute Optimizer Get Enrollment Status Request Example
  slug: compute-optimizer-get-enrollment-status-request-example
- key_count: 5
  name: Compute Optimizer Get Enrollment Status Response Example
  slug: compute-optimizer-get-enrollment-status-response-example
- key_count: 3
  name: Compute Optimizer Get Enrollment Statuses For Organization Request Example
  slug: compute-optimizer-get-enrollment-statuses-for-organization-request-example
- key_count: 2
  name: Compute Optimizer Get Enrollment Statuses For Organization Response Example
  slug: compute-optimizer-get-enrollment-statuses-for-organization-response-example
- key_count: 5
  name: Compute Optimizer Get Lambda Function Recommendations Request Example
  slug: compute-optimizer-get-lambda-function-recommendations-request-example
- key_count: 2
  name: Compute Optimizer Get Lambda Function Recommendations Response Example
  slug: compute-optimizer-get-lambda-function-recommendations-response-example
- key_count: 4
  name: Compute Optimizer Get Recommendation Preferences Request Example
  slug: compute-optimizer-get-recommendation-preferences-request-example
- key_count: 2
  name: Compute Optimizer Get Recommendation Preferences Response Example
  slug: compute-optimizer-get-recommendation-preferences-response-example
- key_count: 3
  name: Compute Optimizer Get Recommendation Summaries Request Example
  slug: compute-optimizer-get-recommendation-summaries-request-example
- key_count: 2
  name: Compute Optimizer Get Recommendation Summaries Response Example
  slug: compute-optimizer-get-recommendation-summaries-response-example
- key_count: 2
  name: Compute Optimizer Inferred Workload Saving Example
  slug: compute-optimizer-inferred-workload-saving-example
- key_count: 17
  name: Compute Optimizer Instance Recommendation Example
  slug: compute-optimizer-instance-recommendation-example
- key_count: 7
  name: Compute Optimizer Instance Recommendation Option Example
  slug: compute-optimizer-instance-recommendation-option-example
- key_count: 2
  name: Compute Optimizer Job Filter Example
  slug: compute-optimizer-job-filter-example
- key_count: 3
  name: Compute Optimizer Lambda Function Memory Projected Metric Example
  slug: compute-optimizer-lambda-function-memory-projected-metric-example
- key_count: 4
  name: Compute Optimizer Lambda Function Memory Recommendation Option Example
  slug: compute-optimizer-lambda-function-memory-recommendation-option-example
- key_count: 13
  name: Compute Optimizer Lambda Function Recommendation Example
  slug: compute-optimizer-lambda-function-recommendation-example
- key_count: 2
  name: Compute Optimizer Lambda Function Recommendation Filter Example
  slug: compute-optimizer-lambda-function-recommendation-filter-example
- key_count: 3
  name: Compute Optimizer Lambda Function Utilization Metric Example
  slug: compute-optimizer-lambda-function-utilization-metric-example
- key_count: 2
  name: Compute Optimizer Memory Size Configuration Example
  slug: compute-optimizer-memory-size-configuration-example
- key_count: 0
  name: Compute Optimizer Missing Authentication Token Example
  slug: compute-optimizer-missing-authentication-token-example
- key_count: 3
  name: Compute Optimizer Projected Metric Example
  slug: compute-optimizer-projected-metric-example
- key_count: 5
  name: Compute Optimizer Put Recommendation Preferences Request Example
  slug: compute-optimizer-put-recommendation-preferences-request-example
- key_count: 0
  name: Compute Optimizer Put Recommendation Preferences Response Example
  slug: compute-optimizer-put-recommendation-preferences-response-example
- key_count: 2
  name: Compute Optimizer Reason Code Summary Example
  slug: compute-optimizer-reason-code-summary-example
- key_count: 7
  name: Compute Optimizer Recommendation Export Job Example
  slug: compute-optimizer-recommendation-export-job-example
- key_count: 5
  name: Compute Optimizer Recommendation Preferences Detail Example
  slug: compute-optimizer-recommendation-preferences-detail-example
- key_count: 1
  name: Compute Optimizer Recommendation Preferences Example
  slug: compute-optimizer-recommendation-preferences-example
- key_count: 2
  name: Compute Optimizer Recommendation Source Example
  slug: compute-optimizer-recommendation-source-example
- key_count: 6
  name: Compute Optimizer Recommendation Summary Example
  slug: compute-optimizer-recommendation-summary-example
- key_count: 3
  name: Compute Optimizer Recommended Option Projected Metric Example
  slug: compute-optimizer-recommended-option-projected-metric-example
- key_count: 2
  name: Compute Optimizer S3 Destination Config Example
  slug: compute-optimizer-s3-destination-config-example
- key_count: 3
  name: Compute Optimizer S3 Destination Example
  slug: compute-optimizer-s3-destination-example
- key_count: 2
  name: Compute Optimizer Savings Opportunity Example
  slug: compute-optimizer-savings-opportunity-example
- key_count: 2
  name: Compute Optimizer Scope Example
  slug: compute-optimizer-scope-example
- key_count: 5
  name: Compute Optimizer Service Configuration Example
  slug: compute-optimizer-service-configuration-example
- key_count: 3
  name: Compute Optimizer Summary Example
  slug: compute-optimizer-summary-example
- key_count: 2
  name: Compute Optimizer Tag Example
  slug: compute-optimizer-tag-example
- key_count: 2
  name: Compute Optimizer Update Enrollment Status Request Example
  slug: compute-optimizer-update-enrollment-status-request-example
- key_count: 2
  name: Compute Optimizer Update Enrollment Status Response Example
  slug: compute-optimizer-update-enrollment-status-response-example
- key_count: 3
  name: Compute Optimizer Utilization Metric Example
  slug: compute-optimizer-utilization-metric-example
- key_count: 7
  name: Compute Optimizer Volume Configuration Example
  slug: compute-optimizer-volume-configuration-example
- key_count: 10
  name: Compute Optimizer Volume Recommendation Example
  slug: compute-optimizer-volume-recommendation-example
- key_count: 4
  name: Compute Optimizer Volume Recommendation Option Example
  slug: compute-optimizer-volume-recommendation-option-example
features:
- description: Get rightsizing recommendations for over-provisioned or under-provisioned EC2 instances based on utilization metrics.
  name: EC2 Instance Recommendations
- description: Optimize Auto Scaling group configurations for cost and performance based on historical usage patterns.
  name: Auto Scaling Group Recommendations
- description: Identify EBS volumes that can be downsized or converted to a different volume type for cost savings.
  name: EBS Volume Recommendations
- description: Optimize Lambda function memory settings based on actual invocation utilization.
  name: Lambda Function Recommendations
- description: Rightsize ECS services running on AWS Fargate for CPU and memory efficiency.
  name: ECS Service Recommendations
- description: Get rightsizing recommendations for RDS database instances and clusters.
  name: RDS Instance Recommendations
- description: Estimate the potential cost savings from implementing rightsizing recommendations.
  name: Savings Opportunity Estimation
- description: Analyze recommendations across all accounts in an AWS Organization.
  name: Organization-Wide Analysis
finops:
- has_sources: true
  method: derived
  name: Amazon Compute Optimizer Finops
  primary_unit: resource/hour
  service_category: ''
  slug: amazon-compute-optimizer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-compute-optimizer.png
integrations:
- description: Correlate Compute Optimizer recommendations with Cost Explorer data for accurate savings projections.
  name: AWS Cost Explorer
- description: Enroll and analyze recommendations across all accounts in an AWS Organization.
  name: AWS Organizations
- description: Compute Optimizer uses CloudWatch utilization metrics to generate its ML-based recommendations.
  name: Amazon CloudWatch
- description: Complementary service that also provides rightsizing recommendations alongside Compute Optimizer.
  name: AWS Trusted Advisor
- description: Use Systems Manager to implement EC2 instance type changes recommended by Compute Optimizer.
  name: AWS Systems Manager
json_schemas:
- name: AssociateAccountsRequest
  property_count: 2
  slug: amazon-compute-optimizer-associate-accounts-request
- name: AssociateAccountsResponse
  property_count: 2
  slug: amazon-compute-optimizer-associate-accounts-response
- name: CreateAutomationRuleRequest
  property_count: 11
  slug: amazon-compute-optimizer-create-automation-rule-request
- name: CreateAutomationRuleResponse
  property_count: 14
  slug: amazon-compute-optimizer-create-automation-rule-response
- name: DisassociateAccountsRequest
  property_count: 2
  slug: amazon-compute-optimizer-disassociate-accounts-request
- name: DisassociateAccountsResponse
  property_count: 2
  slug: amazon-compute-optimizer-disassociate-accounts-response
- name: ExportIdleRecommendationsRequest
  property_count: 6
  slug: amazon-compute-optimizer-export-idle-recommendations-request
- name: ExportLicenseRecommendationsRequest
  property_count: 6
  slug: amazon-compute-optimizer-export-license-recommendations-request
- name: ExportRDSDatabaseRecommendationsRequest
  property_count: 7
  slug: amazon-compute-optimizer-export-rdsdatabase-recommendations-request
- name: GetAutomationEventRequest
  property_count: 1
  slug: amazon-compute-optimizer-get-automation-event-request
- name: GetAutomationEventResponse
  property_count: 15
  slug: amazon-compute-optimizer-get-automation-event-response
- name: GetAutomationRuleResponse
  property_count: 16
  slug: amazon-compute-optimizer-get-automation-rule-response
- name: GetIdleRecommendationsRequest
  property_count: 6
  slug: amazon-compute-optimizer-get-idle-recommendations-request
- name: GetLicenseRecommendationsRequest
  property_count: 5
  slug: amazon-compute-optimizer-get-license-recommendations-request
- name: GetRDSDatabaseRecommendationsRequest
  property_count: 6
  slug: amazon-compute-optimizer-get-rdsdatabase-recommendations-request
- name: ListAccountsRequest
  property_count: 2
  slug: amazon-compute-optimizer-list-accounts-request
- name: ListAccountsResponse
  property_count: 2
  slug: amazon-compute-optimizer-list-accounts-response
- name: ListAutomationEventsRequest
  property_count: 5
  slug: amazon-compute-optimizer-list-automation-events-request
- name: ListAutomationEventsResponse
  property_count: 2
  slug: amazon-compute-optimizer-list-automation-events-response
- name: ListAutomationRulesRequest
  property_count: 3
  slug: amazon-compute-optimizer-list-automation-rules-request
- name: StartAutomationEventRequest
  property_count: 2
  slug: amazon-compute-optimizer-start-automation-event-request
- name: StartAutomationEventResponse
  property_count: 3
  slug: amazon-compute-optimizer-start-automation-event-response
- name: UpdateAutomationRuleRequest
  property_count: 12
  slug: amazon-compute-optimizer-update-automation-rule-request
- name: UpdateAutomationRuleResponse
  property_count: 13
  slug: amazon-compute-optimizer-update-automation-rule-response
- name: AccountEnrollmentStatus
  property_count: 4
  slug: compute-optimizer-account-enrollment-status
- name: AccountEnrollmentStatuses
  property_count: 0
  slug: compute-optimizer-account-enrollment-statuses
- name: AccountId
  property_count: 0
  slug: compute-optimizer-account-id
- name: AccountIds
  property_count: 0
  slug: compute-optimizer-account-ids
- name: AutoScalingConfiguration
  property_count: 0
  slug: compute-optimizer-auto-scaling-configuration
- name: AutoScalingGroupArn
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-arn
- name: AutoScalingGroupArns
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-arns
- name: AutoScalingGroupConfiguration
  property_count: 4
  slug: compute-optimizer-auto-scaling-group-configuration
- name: AutoScalingGroupName
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-name
- name: AutoScalingGroupRecommendationOption
  property_count: 6
  slug: compute-optimizer-auto-scaling-group-recommendation-option
- name: AutoScalingGroupRecommendationOptions
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-recommendation-options
- name: AutoScalingGroupRecommendation
  property_count: 12
  slug: compute-optimizer-auto-scaling-group-recommendation
- name: AutoScalingGroupRecommendations
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-recommendations
- name: Code
  property_count: 0
  slug: compute-optimizer-code
- name: ContainerConfiguration
  property_count: 3
  slug: compute-optimizer-container-configuration
- name: ContainerConfigurations
  property_count: 0
  slug: compute-optimizer-container-configurations
- name: ContainerName
  property_count: 0
  slug: compute-optimizer-container-name
- name: ContainerRecommendation
  property_count: 3
  slug: compute-optimizer-container-recommendation
- name: ContainerRecommendations
  property_count: 0
  slug: compute-optimizer-container-recommendations
- name: CpuSize
  property_count: 0
  slug: compute-optimizer-cpu-size
- name: CpuVendorArchitecture
  property_count: 0
  slug: compute-optimizer-cpu-vendor-architecture
- name: CpuVendorArchitectures
  property_count: 0
  slug: compute-optimizer-cpu-vendor-architectures
- name: CreationTimestamp
  property_count: 0
  slug: compute-optimizer-creation-timestamp
- name: Currency
  property_count: 0
  slug: compute-optimizer-currency
- name: CurrentInstanceType
  property_count: 0
  slug: compute-optimizer-current-instance-type
- name: CurrentPerformanceRiskRatings
  property_count: 4
  slug: compute-optimizer-current-performance-risk-ratings
- name: CurrentPerformanceRisk
  property_count: 0
  slug: compute-optimizer-current-performance-risk
- name: DeleteRecommendationPreferencesRequest
  property_count: 3
  slug: compute-optimizer-delete-recommendation-preferences-request
- name: DeleteRecommendationPreferencesResponse
  property_count: 0
  slug: compute-optimizer-delete-recommendation-preferences-response
- name: DescribeRecommendationExportJobsRequest
  property_count: 4
  slug: compute-optimizer-describe-recommendation-export-jobs-request
- name: DescribeRecommendationExportJobsResponse
  property_count: 2
  slug: compute-optimizer-describe-recommendation-export-jobs-response
- name: DesiredCapacity
  property_count: 0
  slug: compute-optimizer-desired-capacity
- name: DestinationBucket
  property_count: 0
  slug: compute-optimizer-destination-bucket
- name: DestinationKeyPrefix
  property_count: 0
  slug: compute-optimizer-destination-key-prefix
- name: DestinationKey
  property_count: 0
  slug: compute-optimizer-destination-key
- name: EBSFilterName
  property_count: 0
  slug: compute-optimizer-ebs-filter-name
- name: EBSFilter
  property_count: 2
  slug: compute-optimizer-ebs-filter
- name: EBSFilters
  property_count: 0
  slug: compute-optimizer-ebs-filters
- name: EBSFinding
  property_count: 0
  slug: compute-optimizer-ebs-finding
- name: EBSMetricName
  property_count: 0
  slug: compute-optimizer-ebs-metric-name
- name: EBSUtilizationMetric
  property_count: 3
  slug: compute-optimizer-ebs-utilization-metric
- name: EBSUtilizationMetrics
  property_count: 0
  slug: compute-optimizer-ebs-utilization-metrics
- name: ECSServiceLaunchType
  property_count: 0
  slug: compute-optimizer-ecs-service-launch-type
- name: ECSServiceMetricName
  property_count: 0
  slug: compute-optimizer-ecs-service-metric-name
- name: ECSServiceMetricStatistic
  property_count: 0
  slug: compute-optimizer-ecs-service-metric-statistic
- name: ECSServiceProjectedMetric
  property_count: 4
  slug: compute-optimizer-ecs-service-projected-metric
- name: ECSServiceProjectedMetrics
  property_count: 0
  slug: compute-optimizer-ecs-service-projected-metrics
- name: ECSServiceProjectedUtilizationMetric
  property_count: 4
  slug: compute-optimizer-ecs-service-projected-utilization-metric
- name: ECSServiceProjectedUtilizationMetrics
  property_count: 0
  slug: compute-optimizer-ecs-service-projected-utilization-metrics
- name: ECSServiceRecommendationFilterName
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-filter-name
- name: ECSServiceRecommendationFilter
  property_count: 2
  slug: compute-optimizer-ecs-service-recommendation-filter
- name: ECSServiceRecommendationFilters
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-filters
- name: ECSServiceRecommendationFindingReasonCode
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding-reason-code
- name: ECSServiceRecommendationFindingReasonCodes
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding-reason-codes
- name: ECSServiceRecommendationFinding
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding
- name: ECSServiceRecommendationOption
  property_count: 5
  slug: compute-optimizer-ecs-service-recommendation-option
- name: ECSServiceRecommendationOptions
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-options
- name: ECSServiceRecommendation
  property_count: 12
  slug: compute-optimizer-ecs-service-recommendation
- name: ECSServiceRecommendations
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendations
- name: ECSServiceRecommendedOptionProjectedMetric
  property_count: 3
  slug: compute-optimizer-ecs-service-recommended-option-projected-metric
- name: ECSServiceRecommendedOptionProjectedMetrics
  property_count: 0
  slug: compute-optimizer-ecs-service-recommended-option-projected-metrics
- name: ECSServiceUtilizationMetric
  property_count: 3
  slug: compute-optimizer-ecs-service-utilization-metric
- name: ECSServiceUtilizationMetrics
  property_count: 0
  slug: compute-optimizer-ecs-service-utilization-metrics
- name: EffectiveRecommendationPreferences
  property_count: 4
  slug: compute-optimizer-effective-recommendation-preferences
- name: EnhancedInfrastructureMetrics
  property_count: 0
  slug: compute-optimizer-enhanced-infrastructure-metrics
- name: EnrollmentFilterName
  property_count: 0
  slug: compute-optimizer-enrollment-filter-name
- name: EnrollmentFilter
  property_count: 2
  slug: compute-optimizer-enrollment-filter
- name: EnrollmentFilters
  property_count: 0
  slug: compute-optimizer-enrollment-filters
- name: EstimatedMonthlySavings
  property_count: 2
  slug: compute-optimizer-estimated-monthly-savings
- name: ExportAutoScalingGroupRecommendationsRequest
  property_count: 7
  slug: compute-optimizer-export-auto-scaling-group-recommendations-request
- name: ExportAutoScalingGroupRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-export-auto-scaling-group-recommendations-response
- name: ExportDestination
  property_count: 1
  slug: compute-optimizer-export-destination
- name: ExportEBSVolumeRecommendationsRequest
  property_count: 6
  slug: compute-optimizer-export-ebs-volume-recommendations-request
- name: ExportEBSVolumeRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-export-ebs-volume-recommendations-response
- name: ExportEC2InstanceRecommendationsRequest
  property_count: 7
  slug: compute-optimizer-export-ec2-instance-recommendations-request
- name: ExportEC2InstanceRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-export-ec2-instance-recommendations-response
- name: ExportECSServiceRecommendationsRequest
  property_count: 6
  slug: compute-optimizer-export-ecs-service-recommendations-request
- name: ExportECSServiceRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-export-ecs-service-recommendations-response
- name: ExportLambdaFunctionRecommendationsRequest
  property_count: 6
  slug: compute-optimizer-export-lambda-function-recommendations-request
- name: ExportLambdaFunctionRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-export-lambda-function-recommendations-response
- name: ExportableAutoScalingGroupField
  property_count: 0
  slug: compute-optimizer-exportable-auto-scaling-group-field
- name: ExportableAutoScalingGroupFields
  property_count: 0
  slug: compute-optimizer-exportable-auto-scaling-group-fields
- name: ExportableECSServiceField
  property_count: 0
  slug: compute-optimizer-exportable-ecs-service-field
- name: ExportableECSServiceFields
  property_count: 0
  slug: compute-optimizer-exportable-ecs-service-fields
- name: ExportableInstanceField
  property_count: 0
  slug: compute-optimizer-exportable-instance-field
- name: ExportableInstanceFields
  property_count: 0
  slug: compute-optimizer-exportable-instance-fields
- name: ExportableLambdaFunctionField
  property_count: 0
  slug: compute-optimizer-exportable-lambda-function-field
- name: ExportableLambdaFunctionFields
  property_count: 0
  slug: compute-optimizer-exportable-lambda-function-fields
- name: ExportableVolumeField
  property_count: 0
  slug: compute-optimizer-exportable-volume-field
- name: ExportableVolumeFields
  property_count: 0
  slug: compute-optimizer-exportable-volume-fields
- name: ExternalMetricStatusCode
  property_count: 0
  slug: compute-optimizer-external-metric-status-code
- name: ExternalMetricStatusReason
  property_count: 0
  slug: compute-optimizer-external-metric-status-reason
- name: ExternalMetricStatus
  property_count: 2
  slug: compute-optimizer-external-metric-status
- name: ExternalMetricsPreference
  property_count: 1
  slug: compute-optimizer-external-metrics-preference
- name: ExternalMetricsSource
  property_count: 0
  slug: compute-optimizer-external-metrics-source
- name: FailureReason
  property_count: 0
  slug: compute-optimizer-failure-reason
- name: FileFormat
  property_count: 0
  slug: compute-optimizer-file-format
- name: FilterName
  property_count: 0
  slug: compute-optimizer-filter-name
- name: Filter
  property_count: 2
  slug: compute-optimizer-filter
- name: FilterValue
  property_count: 0
  slug: compute-optimizer-filter-value
- name: FilterValues
  property_count: 0
  slug: compute-optimizer-filter-values
- name: Filters
  property_count: 0
  slug: compute-optimizer-filters
- name: FindingReasonCode
  property_count: 0
  slug: compute-optimizer-finding-reason-code
- name: Finding
  property_count: 0
  slug: compute-optimizer-finding
- name: FunctionArn
  property_count: 0
  slug: compute-optimizer-function-arn
- name: FunctionArns
  property_count: 0
  slug: compute-optimizer-function-arns
- name: FunctionVersion
  property_count: 0
  slug: compute-optimizer-function-version
- name: GetAutoScalingGroupRecommendationsRequest
  property_count: 6
  slug: compute-optimizer-get-auto-scaling-group-recommendations-request
- name: GetAutoScalingGroupRecommendationsResponse
  property_count: 3
  slug: compute-optimizer-get-auto-scaling-group-recommendations-response
- name: GetEBSVolumeRecommendationsRequest
  property_count: 5
  slug: compute-optimizer-get-ebs-volume-recommendations-request
- name: GetEBSVolumeRecommendationsResponse
  property_count: 3
  slug: compute-optimizer-get-ebs-volume-recommendations-response
- name: GetEC2InstanceRecommendationsRequest
  property_count: 6
  slug: compute-optimizer-get-ec2-instance-recommendations-request
- name: GetEC2InstanceRecommendationsResponse
  property_count: 3
  slug: compute-optimizer-get-ec2-instance-recommendations-response
- name: GetEC2RecommendationProjectedMetricsRequest
  property_count: 6
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-request
- name: GetEC2RecommendationProjectedMetricsResponse
  property_count: 1
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-response
- name: GetECSServiceRecommendationProjectedMetricsRequest
  property_count: 5
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-request
- name: GetECSServiceRecommendationProjectedMetricsResponse
  property_count: 1
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-response
- name: GetECSServiceRecommendationsRequest
  property_count: 5
  slug: compute-optimizer-get-ecs-service-recommendations-request
- name: GetECSServiceRecommendationsResponse
  property_count: 3
  slug: compute-optimizer-get-ecs-service-recommendations-response
- name: GetEffectiveRecommendationPreferencesRequest
  property_count: 1
  slug: compute-optimizer-get-effective-recommendation-preferences-request
- name: GetEffectiveRecommendationPreferencesResponse
  property_count: 2
  slug: compute-optimizer-get-effective-recommendation-preferences-response
- name: GetEnrollmentStatusRequest
  property_count: 0
  slug: compute-optimizer-get-enrollment-status-request
- name: GetEnrollmentStatusResponse
  property_count: 5
  slug: compute-optimizer-get-enrollment-status-response
- name: GetEnrollmentStatusesForOrganizationRequest
  property_count: 3
  slug: compute-optimizer-get-enrollment-statuses-for-organization-request
- name: GetEnrollmentStatusesForOrganizationResponse
  property_count: 2
  slug: compute-optimizer-get-enrollment-statuses-for-organization-response
- name: GetLambdaFunctionRecommendationsRequest
  property_count: 5
  slug: compute-optimizer-get-lambda-function-recommendations-request
- name: GetLambdaFunctionRecommendationsResponse
  property_count: 2
  slug: compute-optimizer-get-lambda-function-recommendations-response
- name: GetRecommendationPreferencesRequest
  property_count: 4
  slug: compute-optimizer-get-recommendation-preferences-request
- name: GetRecommendationPreferencesResponse
  property_count: 2
  slug: compute-optimizer-get-recommendation-preferences-response
- name: GetRecommendationSummariesRequest
  property_count: 3
  slug: compute-optimizer-get-recommendation-summaries-request
- name: GetRecommendationSummariesResponse
  property_count: 2
  slug: compute-optimizer-get-recommendation-summaries-response
- name: High
  property_count: 0
  slug: compute-optimizer-high
- name: Identifier
  property_count: 0
  slug: compute-optimizer-identifier
- name: IncludeMemberAccounts
  property_count: 0
  slug: compute-optimizer-include-member-accounts
- name: InferredWorkloadSaving
  property_count: 2
  slug: compute-optimizer-inferred-workload-saving
- name: InferredWorkloadSavings
  property_count: 0
  slug: compute-optimizer-inferred-workload-savings
- name: InferredWorkloadType
  property_count: 0
  slug: compute-optimizer-inferred-workload-type
- name: InferredWorkloadTypesPreference
  property_count: 0
  slug: compute-optimizer-inferred-workload-types-preference
- name: InferredWorkloadTypes
  property_count: 0
  slug: compute-optimizer-inferred-workload-types
- name: InstanceArn
  property_count: 0
  slug: compute-optimizer-instance-arn
- name: InstanceArns
  property_count: 0
  slug: compute-optimizer-instance-arns
- name: InstanceName
  property_count: 0
  slug: compute-optimizer-instance-name
- name: InstanceRecommendationFindingReasonCode
  property_count: 0
  slug: compute-optimizer-instance-recommendation-finding-reason-code
- name: InstanceRecommendationFindingReasonCodes
  property_count: 0
  slug: compute-optimizer-instance-recommendation-finding-reason-codes
- name: InstanceRecommendationOption
  property_count: 7
  slug: compute-optimizer-instance-recommendation-option
- name: InstanceRecommendation
  property_count: 17
  slug: compute-optimizer-instance-recommendation
- name: InstanceRecommendations
  property_count: 0
  slug: compute-optimizer-instance-recommendations
- name: InstanceState
  property_count: 0
  slug: compute-optimizer-instance-state
- name: InstanceType
  property_count: 0
  slug: compute-optimizer-instance-type
- name: JobFilterName
  property_count: 0
  slug: compute-optimizer-job-filter-name
- name: JobFilter
  property_count: 2
  slug: compute-optimizer-job-filter
- name: JobFilters
  property_count: 0
  slug: compute-optimizer-job-filters
- name: JobId
  property_count: 0
  slug: compute-optimizer-job-id
- name: JobIds
  property_count: 0
  slug: compute-optimizer-job-ids
- name: JobStatus
  property_count: 0
  slug: compute-optimizer-job-status
- name: LambdaFunctionMemoryMetricName
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-metric-name
- name: LambdaFunctionMemoryMetricStatistic
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-metric-statistic
- name: LambdaFunctionMemoryProjectedMetric
  property_count: 3
  slug: compute-optimizer-lambda-function-memory-projected-metric
- name: LambdaFunctionMemoryProjectedMetrics
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-projected-metrics
- name: LambdaFunctionMemoryRecommendationOption
  property_count: 4
  slug: compute-optimizer-lambda-function-memory-recommendation-option
- name: LambdaFunctionMemoryRecommendationOptions
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-recommendation-options
- name: LambdaFunctionMetricName
  property_count: 0
  slug: compute-optimizer-lambda-function-metric-name
- name: LambdaFunctionMetricStatistic
  property_count: 0
  slug: compute-optimizer-lambda-function-metric-statistic
- name: LambdaFunctionRecommendationFilterName
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-filter-name
- name: LambdaFunctionRecommendationFilter
  property_count: 2
  slug: compute-optimizer-lambda-function-recommendation-filter
- name: LambdaFunctionRecommendationFilters
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-filters
- name: LambdaFunctionRecommendationFindingReasonCode
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding-reason-code
- name: LambdaFunctionRecommendationFindingReasonCodes
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding-reason-codes
- name: LambdaFunctionRecommendationFinding
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding
- name: LambdaFunctionRecommendation
  property_count: 13
  slug: compute-optimizer-lambda-function-recommendation
- name: LambdaFunctionRecommendations
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendations
- name: LambdaFunctionUtilizationMetric
  property_count: 3
  slug: compute-optimizer-lambda-function-utilization-metric
- name: LambdaFunctionUtilizationMetrics
  property_count: 0
  slug: compute-optimizer-lambda-function-utilization-metrics
- name: LastRefreshTimestamp
  property_count: 0
  slug: compute-optimizer-last-refresh-timestamp
- name: LastUpdatedTimestamp
  property_count: 0
  slug: compute-optimizer-last-updated-timestamp
- name: LookBackPeriodInDays
  property_count: 0
  slug: compute-optimizer-look-back-period-in-days
- name: Low
  property_count: 0
  slug: compute-optimizer-low
- name: LowerBoundValue
  property_count: 0
  slug: compute-optimizer-lower-bound-value
- name: MaxResults
  property_count: 0
  slug: compute-optimizer-max-results
- name: MaxSize
  property_count: 0
  slug: compute-optimizer-max-size
- name: Medium
  property_count: 0
  slug: compute-optimizer-medium
- name: MemberAccountsEnrolled
  property_count: 0
  slug: compute-optimizer-member-accounts-enrolled
- name: MemorySizeConfiguration
  property_count: 2
  slug: compute-optimizer-memory-size-configuration
- name: MemorySize
  property_count: 0
  slug: compute-optimizer-memory-size
- name: Message
  property_count: 0
  slug: compute-optimizer-message
- name: MetadataKey
  property_count: 0
  slug: compute-optimizer-metadata-key
- name: MetricName
  property_count: 0
  slug: compute-optimizer-metric-name
- name: MetricStatistic
  property_count: 0
  slug: compute-optimizer-metric-statistic
- name: MetricValue
  property_count: 0
  slug: compute-optimizer-metric-value
- name: MetricValues
  property_count: 0
  slug: compute-optimizer-metric-values
- name: MigrationEffort
  property_count: 0
  slug: compute-optimizer-migration-effort
- name: MinSize
  property_count: 0
  slug: compute-optimizer-min-size
- name: MissingAuthenticationToken
  property_count: 0
  slug: compute-optimizer-missing-authentication-token
- name: NextToken
  property_count: 0
  slug: compute-optimizer-next-token
- name: NullableCpu
  property_count: 0
  slug: compute-optimizer-nullable-cpu
- name: NullableMemoryReservation
  property_count: 0
  slug: compute-optimizer-nullable-memory-reservation
- name: NullableMemory
  property_count: 0
  slug: compute-optimizer-nullable-memory
- name: NumberOfInvocations
  property_count: 0
  slug: compute-optimizer-number-of-invocations
- name: NumberOfMemberAccountsOptedIn
  property_count: 0
  slug: compute-optimizer-number-of-member-accounts-opted-in
- name: PerformanceRisk
  property_count: 0
  slug: compute-optimizer-performance-risk
- name: Period
  property_count: 0
  slug: compute-optimizer-period
- name: PlatformDifference
  property_count: 0
  slug: compute-optimizer-platform-difference
- name: PlatformDifferences
  property_count: 0
  slug: compute-optimizer-platform-differences
- name: ProjectedMetric
  property_count: 3
  slug: compute-optimizer-projected-metric
- name: ProjectedMetrics
  property_count: 0
  slug: compute-optimizer-projected-metrics
- name: ProjectedUtilizationMetrics
  property_count: 0
  slug: compute-optimizer-projected-utilization-metrics
- name: PutRecommendationPreferencesRequest
  property_count: 5
  slug: compute-optimizer-put-recommendation-preferences-request
- name: PutRecommendationPreferencesResponse
  property_count: 0
  slug: compute-optimizer-put-recommendation-preferences-response
- name: Rank
  property_count: 0
  slug: compute-optimizer-rank
- name: ReasonCodeSummaries
  property_count: 0
  slug: compute-optimizer-reason-code-summaries
- name: ReasonCodeSummary
  property_count: 2
  slug: compute-optimizer-reason-code-summary
- name: RecommendationExportJob
  property_count: 7
  slug: compute-optimizer-recommendation-export-job
- name: RecommendationExportJobs
  property_count: 0
  slug: compute-optimizer-recommendation-export-jobs
- name: RecommendationOptions
  property_count: 0
  slug: compute-optimizer-recommendation-options
- name: RecommendationPreferenceName
  property_count: 0
  slug: compute-optimizer-recommendation-preference-name
- name: RecommendationPreferenceNames
  property_count: 0
  slug: compute-optimizer-recommendation-preference-names
- name: RecommendationPreferencesDetail
  property_count: 5
  slug: compute-optimizer-recommendation-preferences-detail
- name: RecommendationPreferencesDetails
  property_count: 0
  slug: compute-optimizer-recommendation-preferences-details
- name: RecommendationPreferences
  property_count: 1
  slug: compute-optimizer-recommendation-preferences
- name: RecommendationSourceArn
  property_count: 0
  slug: compute-optimizer-recommendation-source-arn
- name: RecommendationSource
  property_count: 2
  slug: compute-optimizer-recommendation-source
- name: RecommendationSourceType
  property_count: 0
  slug: compute-optimizer-recommendation-source-type
- name: RecommendationSources
  property_count: 0
  slug: compute-optimizer-recommendation-sources
- name: RecommendationSummaries
  property_count: 0
  slug: compute-optimizer-recommendation-summaries
- name: RecommendationSummary
  property_count: 6
  slug: compute-optimizer-recommendation-summary
- name: RecommendedInstanceType
  property_count: 0
  slug: compute-optimizer-recommended-instance-type
- name: RecommendedOptionProjectedMetric
  property_count: 3
  slug: compute-optimizer-recommended-option-projected-metric
- name: RecommendedOptionProjectedMetrics
  property_count: 0
  slug: compute-optimizer-recommended-option-projected-metrics
- name: ResourceArn
  property_count: 0
  slug: compute-optimizer-resource-arn
- name: ResourceType
  property_count: 0
  slug: compute-optimizer-resource-type
- name: RootVolume
  property_count: 0
  slug: compute-optimizer-root-volume
- name: S3DestinationConfig
  property_count: 2
  slug: compute-optimizer-s3-destination-config
- name: S3Destination
  property_count: 3
  slug: compute-optimizer-s3-destination
- name: SavingsOpportunityPercentage
  property_count: 0
  slug: compute-optimizer-savings-opportunity-percentage
- name: SavingsOpportunity
  property_count: 2
  slug: compute-optimizer-savings-opportunity
- name: ScopeName
  property_count: 0
  slug: compute-optimizer-scope-name
- name: Scope
  property_count: 2
  slug: compute-optimizer-scope
- name: ScopeValue
  property_count: 0
  slug: compute-optimizer-scope-value
- name: ServiceArn
  property_count: 0
  slug: compute-optimizer-service-arn
- name: ServiceArns
  property_count: 0
  slug: compute-optimizer-service-arns
- name: ServiceConfiguration
  property_count: 5
  slug: compute-optimizer-service-configuration
- name: StatusReason
  property_count: 0
  slug: compute-optimizer-status-reason
- name: Status
  property_count: 0
  slug: compute-optimizer-status
- name: Summaries
  property_count: 0
  slug: compute-optimizer-summaries
- name: Summary
  property_count: 3
  slug: compute-optimizer-summary
- name: SummaryValue
  property_count: 0
  slug: compute-optimizer-summary-value
- name: TagKey
  property_count: 0
  slug: compute-optimizer-tag-key
- name: Tag
  property_count: 2
  slug: compute-optimizer-tag
- name: TagValue
  property_count: 0
  slug: compute-optimizer-tag-value
- name: Tags
  property_count: 0
  slug: compute-optimizer-tags
- name: TaskDefinitionArn
  property_count: 0
  slug: compute-optimizer-task-definition-arn
- name: Timestamp
  property_count: 0
  slug: compute-optimizer-timestamp
- name: Timestamps
  property_count: 0
  slug: compute-optimizer-timestamps
- name: UpdateEnrollmentStatusRequest
  property_count: 2
  slug: compute-optimizer-update-enrollment-status-request
- name: UpdateEnrollmentStatusResponse
  property_count: 2
  slug: compute-optimizer-update-enrollment-status-response
- name: UpperBoundValue
  property_count: 0
  slug: compute-optimizer-upper-bound-value
- name: UtilizationMetric
  property_count: 3
  slug: compute-optimizer-utilization-metric
- name: UtilizationMetrics
  property_count: 0
  slug: compute-optimizer-utilization-metrics
- name: Value
  property_count: 0
  slug: compute-optimizer-value
- name: VeryLow
  property_count: 0
  slug: compute-optimizer-very-low
- name: VolumeArn
  property_count: 0
  slug: compute-optimizer-volume-arn
- name: VolumeArns
  property_count: 0
  slug: compute-optimizer-volume-arns
- name: VolumeBaselineIOPS
  property_count: 0
  slug: compute-optimizer-volume-baseline-iops
- name: VolumeBaselineThroughput
  property_count: 0
  slug: compute-optimizer-volume-baseline-throughput
- name: VolumeBurstIOPS
  property_count: 0
  slug: compute-optimizer-volume-burst-iops
- name: VolumeBurstThroughput
  property_count: 0
  slug: compute-optimizer-volume-burst-throughput
- name: VolumeConfiguration
  property_count: 7
  slug: compute-optimizer-volume-configuration
- name: VolumeRecommendationOption
  property_count: 4
  slug: compute-optimizer-volume-recommendation-option
- name: VolumeRecommendationOptions
  property_count: 0
  slug: compute-optimizer-volume-recommendation-options
- name: VolumeRecommendation
  property_count: 10
  slug: compute-optimizer-volume-recommendation
- name: VolumeRecommendations
  property_count: 0
  slug: compute-optimizer-volume-recommendations
- name: VolumeSize
  property_count: 0
  slug: compute-optimizer-volume-size
- name: VolumeType
  property_count: 0
  slug: compute-optimizer-volume-type
json_structures:
- name: Compute Optimizer Account Enrollment Status Structure
  property_count: 4
  slug: compute-optimizer-account-enrollment-status-structure
- name: Compute Optimizer Account Enrollment Statuses Structure
  property_count: 0
  slug: compute-optimizer-account-enrollment-statuses-structure
- name: Compute Optimizer Account Id Structure
  property_count: 0
  slug: compute-optimizer-account-id-structure
- name: Compute Optimizer Account Ids Structure
  property_count: 0
  slug: compute-optimizer-account-ids-structure
- name: Compute Optimizer Auto Scaling Configuration Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-configuration-structure
- name: Compute Optimizer Auto Scaling Group Arn Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-arn-structure
- name: Compute Optimizer Auto Scaling Group Arns Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-arns-structure
- name: Compute Optimizer Auto Scaling Group Configuration Structure
  property_count: 4
  slug: compute-optimizer-auto-scaling-group-configuration-structure
- name: Compute Optimizer Auto Scaling Group Name Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-name-structure
- name: Compute Optimizer Auto Scaling Group Recommendation Option Structure
  property_count: 6
  slug: compute-optimizer-auto-scaling-group-recommendation-option-structure
- name: Compute Optimizer Auto Scaling Group Recommendation Options Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-recommendation-options-structure
- name: Compute Optimizer Auto Scaling Group Recommendation Structure
  property_count: 12
  slug: compute-optimizer-auto-scaling-group-recommendation-structure
- name: Compute Optimizer Auto Scaling Group Recommendations Structure
  property_count: 0
  slug: compute-optimizer-auto-scaling-group-recommendations-structure
- name: Compute Optimizer Code Structure
  property_count: 0
  slug: compute-optimizer-code-structure
- name: Compute Optimizer Container Configuration Structure
  property_count: 3
  slug: compute-optimizer-container-configuration-structure
- name: Compute Optimizer Container Configurations Structure
  property_count: 0
  slug: compute-optimizer-container-configurations-structure
- name: Compute Optimizer Container Name Structure
  property_count: 0
  slug: compute-optimizer-container-name-structure
- name: Compute Optimizer Container Recommendation Structure
  property_count: 3
  slug: compute-optimizer-container-recommendation-structure
- name: Compute Optimizer Container Recommendations Structure
  property_count: 0
  slug: compute-optimizer-container-recommendations-structure
- name: Compute Optimizer Cpu Size Structure
  property_count: 0
  slug: compute-optimizer-cpu-size-structure
- name: Compute Optimizer Cpu Vendor Architecture Structure
  property_count: 0
  slug: compute-optimizer-cpu-vendor-architecture-structure
- name: Compute Optimizer Cpu Vendor Architectures Structure
  property_count: 0
  slug: compute-optimizer-cpu-vendor-architectures-structure
- name: Compute Optimizer Creation Timestamp Structure
  property_count: 0
  slug: compute-optimizer-creation-timestamp-structure
- name: Compute Optimizer Currency Structure
  property_count: 0
  slug: compute-optimizer-currency-structure
- name: Compute Optimizer Current Instance Type Structure
  property_count: 0
  slug: compute-optimizer-current-instance-type-structure
- name: Compute Optimizer Current Performance Risk Ratings Structure
  property_count: 4
  slug: compute-optimizer-current-performance-risk-ratings-structure
- name: Compute Optimizer Current Performance Risk Structure
  property_count: 0
  slug: compute-optimizer-current-performance-risk-structure
- name: Compute Optimizer Delete Recommendation Preferences Request Structure
  property_count: 3
  slug: compute-optimizer-delete-recommendation-preferences-request-structure
- name: Compute Optimizer Delete Recommendation Preferences Response Structure
  property_count: 0
  slug: compute-optimizer-delete-recommendation-preferences-response-structure
- name: Compute Optimizer Describe Recommendation Export Jobs Request Structure
  property_count: 4
  slug: compute-optimizer-describe-recommendation-export-jobs-request-structure
- name: Compute Optimizer Describe Recommendation Export Jobs Response Structure
  property_count: 2
  slug: compute-optimizer-describe-recommendation-export-jobs-response-structure
- name: Compute Optimizer Desired Capacity Structure
  property_count: 0
  slug: compute-optimizer-desired-capacity-structure
- name: Compute Optimizer Destination Bucket Structure
  property_count: 0
  slug: compute-optimizer-destination-bucket-structure
- name: Compute Optimizer Destination Key Prefix Structure
  property_count: 0
  slug: compute-optimizer-destination-key-prefix-structure
- name: Compute Optimizer Destination Key Structure
  property_count: 0
  slug: compute-optimizer-destination-key-structure
- name: Compute Optimizer Ebs Filter Name Structure
  property_count: 0
  slug: compute-optimizer-ebs-filter-name-structure
- name: Compute Optimizer Ebs Filter Structure
  property_count: 2
  slug: compute-optimizer-ebs-filter-structure
- name: Compute Optimizer Ebs Filters Structure
  property_count: 0
  slug: compute-optimizer-ebs-filters-structure
- name: Compute Optimizer Ebs Finding Structure
  property_count: 0
  slug: compute-optimizer-ebs-finding-structure
- name: Compute Optimizer Ebs Metric Name Structure
  property_count: 0
  slug: compute-optimizer-ebs-metric-name-structure
- name: Compute Optimizer Ebs Utilization Metric Structure
  property_count: 3
  slug: compute-optimizer-ebs-utilization-metric-structure
- name: Compute Optimizer Ebs Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-ebs-utilization-metrics-structure
- name: Compute Optimizer Ecs Service Launch Type Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-launch-type-structure
- name: Compute Optimizer Ecs Service Metric Name Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-metric-name-structure
- name: Compute Optimizer Ecs Service Metric Statistic Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-metric-statistic-structure
- name: Compute Optimizer Ecs Service Projected Metric Structure
  property_count: 4
  slug: compute-optimizer-ecs-service-projected-metric-structure
- name: Compute Optimizer Ecs Service Projected Metrics Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-projected-metrics-structure
- name: Compute Optimizer Ecs Service Projected Utilization Metric Structure
  property_count: 4
  slug: compute-optimizer-ecs-service-projected-utilization-metric-structure
- name: Compute Optimizer Ecs Service Projected Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-projected-utilization-metrics-structure
- name: Compute Optimizer Ecs Service Recommendation Filter Name Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-filter-name-structure
- name: Compute Optimizer Ecs Service Recommendation Filter Structure
  property_count: 2
  slug: compute-optimizer-ecs-service-recommendation-filter-structure
- name: Compute Optimizer Ecs Service Recommendation Filters Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-filters-structure
- name: Compute Optimizer Ecs Service Recommendation Finding Reason Code Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding-reason-code-structure
- name: Compute Optimizer Ecs Service Recommendation Finding Reason Codes Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding-reason-codes-structure
- name: Compute Optimizer Ecs Service Recommendation Finding Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-finding-structure
- name: Compute Optimizer Ecs Service Recommendation Option Structure
  property_count: 5
  slug: compute-optimizer-ecs-service-recommendation-option-structure
- name: Compute Optimizer Ecs Service Recommendation Options Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendation-options-structure
- name: Compute Optimizer Ecs Service Recommendation Structure
  property_count: 12
  slug: compute-optimizer-ecs-service-recommendation-structure
- name: Compute Optimizer Ecs Service Recommendations Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommendations-structure
- name: Compute Optimizer Ecs Service Recommended Option Projected Metric Structure
  property_count: 3
  slug: compute-optimizer-ecs-service-recommended-option-projected-metric-structure
- name: Compute Optimizer Ecs Service Recommended Option Projected Metrics Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-recommended-option-projected-metrics-structure
- name: Compute Optimizer Ecs Service Utilization Metric Structure
  property_count: 3
  slug: compute-optimizer-ecs-service-utilization-metric-structure
- name: Compute Optimizer Ecs Service Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-ecs-service-utilization-metrics-structure
- name: Compute Optimizer Effective Recommendation Preferences Structure
  property_count: 4
  slug: compute-optimizer-effective-recommendation-preferences-structure
- name: Compute Optimizer Enhanced Infrastructure Metrics Structure
  property_count: 0
  slug: compute-optimizer-enhanced-infrastructure-metrics-structure
- name: Compute Optimizer Enrollment Filter Name Structure
  property_count: 0
  slug: compute-optimizer-enrollment-filter-name-structure
- name: Compute Optimizer Enrollment Filter Structure
  property_count: 2
  slug: compute-optimizer-enrollment-filter-structure
- name: Compute Optimizer Enrollment Filters Structure
  property_count: 0
  slug: compute-optimizer-enrollment-filters-structure
- name: Compute Optimizer Estimated Monthly Savings Structure
  property_count: 2
  slug: compute-optimizer-estimated-monthly-savings-structure
- name: Compute Optimizer Export Auto Scaling Group Recommendations Request Structure
  property_count: 7
  slug: compute-optimizer-export-auto-scaling-group-recommendations-request-structure
- name: Compute Optimizer Export Auto Scaling Group Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-export-auto-scaling-group-recommendations-response-structure
- name: Compute Optimizer Export Destination Structure
  property_count: 1
  slug: compute-optimizer-export-destination-structure
- name: Compute Optimizer Export Ebs Volume Recommendations Request Structure
  property_count: 6
  slug: compute-optimizer-export-ebs-volume-recommendations-request-structure
- name: Compute Optimizer Export Ebs Volume Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-export-ebs-volume-recommendations-response-structure
- name: Compute Optimizer Export Ec2 Instance Recommendations Request Structure
  property_count: 7
  slug: compute-optimizer-export-ec2-instance-recommendations-request-structure
- name: Compute Optimizer Export Ec2 Instance Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-export-ec2-instance-recommendations-response-structure
- name: Compute Optimizer Export Ecs Service Recommendations Request Structure
  property_count: 6
  slug: compute-optimizer-export-ecs-service-recommendations-request-structure
- name: Compute Optimizer Export Ecs Service Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-export-ecs-service-recommendations-response-structure
- name: Compute Optimizer Export Lambda Function Recommendations Request Structure
  property_count: 6
  slug: compute-optimizer-export-lambda-function-recommendations-request-structure
- name: Compute Optimizer Export Lambda Function Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-export-lambda-function-recommendations-response-structure
- name: Compute Optimizer Exportable Auto Scaling Group Field Structure
  property_count: 0
  slug: compute-optimizer-exportable-auto-scaling-group-field-structure
- name: Compute Optimizer Exportable Auto Scaling Group Fields Structure
  property_count: 0
  slug: compute-optimizer-exportable-auto-scaling-group-fields-structure
- name: Compute Optimizer Exportable Ecs Service Field Structure
  property_count: 0
  slug: compute-optimizer-exportable-ecs-service-field-structure
- name: Compute Optimizer Exportable Ecs Service Fields Structure
  property_count: 0
  slug: compute-optimizer-exportable-ecs-service-fields-structure
- name: Compute Optimizer Exportable Instance Field Structure
  property_count: 0
  slug: compute-optimizer-exportable-instance-field-structure
- name: Compute Optimizer Exportable Instance Fields Structure
  property_count: 0
  slug: compute-optimizer-exportable-instance-fields-structure
- name: Compute Optimizer Exportable Lambda Function Field Structure
  property_count: 0
  slug: compute-optimizer-exportable-lambda-function-field-structure
- name: Compute Optimizer Exportable Lambda Function Fields Structure
  property_count: 0
  slug: compute-optimizer-exportable-lambda-function-fields-structure
- name: Compute Optimizer Exportable Volume Field Structure
  property_count: 0
  slug: compute-optimizer-exportable-volume-field-structure
- name: Compute Optimizer Exportable Volume Fields Structure
  property_count: 0
  slug: compute-optimizer-exportable-volume-fields-structure
- name: Compute Optimizer External Metric Status Code Structure
  property_count: 0
  slug: compute-optimizer-external-metric-status-code-structure
- name: Compute Optimizer External Metric Status Reason Structure
  property_count: 0
  slug: compute-optimizer-external-metric-status-reason-structure
- name: Compute Optimizer External Metric Status Structure
  property_count: 2
  slug: compute-optimizer-external-metric-status-structure
- name: Compute Optimizer External Metrics Preference Structure
  property_count: 1
  slug: compute-optimizer-external-metrics-preference-structure
- name: Compute Optimizer External Metrics Source Structure
  property_count: 0
  slug: compute-optimizer-external-metrics-source-structure
- name: Compute Optimizer Failure Reason Structure
  property_count: 0
  slug: compute-optimizer-failure-reason-structure
- name: Compute Optimizer File Format Structure
  property_count: 0
  slug: compute-optimizer-file-format-structure
- name: Compute Optimizer Filter Name Structure
  property_count: 0
  slug: compute-optimizer-filter-name-structure
- name: Compute Optimizer Filter Structure
  property_count: 2
  slug: compute-optimizer-filter-structure
- name: Compute Optimizer Filter Value Structure
  property_count: 0
  slug: compute-optimizer-filter-value-structure
- name: Compute Optimizer Filter Values Structure
  property_count: 0
  slug: compute-optimizer-filter-values-structure
- name: Compute Optimizer Filters Structure
  property_count: 0
  slug: compute-optimizer-filters-structure
- name: Compute Optimizer Finding Reason Code Structure
  property_count: 0
  slug: compute-optimizer-finding-reason-code-structure
- name: Compute Optimizer Finding Structure
  property_count: 0
  slug: compute-optimizer-finding-structure
- name: Compute Optimizer Function Arn Structure
  property_count: 0
  slug: compute-optimizer-function-arn-structure
- name: Compute Optimizer Function Arns Structure
  property_count: 0
  slug: compute-optimizer-function-arns-structure
- name: Compute Optimizer Function Version Structure
  property_count: 0
  slug: compute-optimizer-function-version-structure
- name: Compute Optimizer Get Auto Scaling Group Recommendations Request Structure
  property_count: 6
  slug: compute-optimizer-get-auto-scaling-group-recommendations-request-structure
- name: Compute Optimizer Get Auto Scaling Group Recommendations Response Structure
  property_count: 3
  slug: compute-optimizer-get-auto-scaling-group-recommendations-response-structure
- name: Compute Optimizer Get Ebs Volume Recommendations Request Structure
  property_count: 5
  slug: compute-optimizer-get-ebs-volume-recommendations-request-structure
- name: Compute Optimizer Get Ebs Volume Recommendations Response Structure
  property_count: 3
  slug: compute-optimizer-get-ebs-volume-recommendations-response-structure
- name: Compute Optimizer Get Ec2 Instance Recommendations Request Structure
  property_count: 6
  slug: compute-optimizer-get-ec2-instance-recommendations-request-structure
- name: Compute Optimizer Get Ec2 Instance Recommendations Response Structure
  property_count: 3
  slug: compute-optimizer-get-ec2-instance-recommendations-response-structure
- name: Compute Optimizer Get Ec2 Recommendation Projected Metrics Request Structure
  property_count: 6
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-request-structure
- name: Compute Optimizer Get Ec2 Recommendation Projected Metrics Response Structure
  property_count: 1
  slug: compute-optimizer-get-ec2-recommendation-projected-metrics-response-structure
- name: Compute Optimizer Get Ecs Service Recommendation Projected Metrics Request Structure
  property_count: 5
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-request-structure
- name: Compute Optimizer Get Ecs Service Recommendation Projected Metrics Response Structure
  property_count: 1
  slug: compute-optimizer-get-ecs-service-recommendation-projected-metrics-response-structure
- name: Compute Optimizer Get Ecs Service Recommendations Request Structure
  property_count: 5
  slug: compute-optimizer-get-ecs-service-recommendations-request-structure
- name: Compute Optimizer Get Ecs Service Recommendations Response Structure
  property_count: 3
  slug: compute-optimizer-get-ecs-service-recommendations-response-structure
- name: Compute Optimizer Get Effective Recommendation Preferences Request Structure
  property_count: 1
  slug: compute-optimizer-get-effective-recommendation-preferences-request-structure
- name: Compute Optimizer Get Effective Recommendation Preferences Response Structure
  property_count: 2
  slug: compute-optimizer-get-effective-recommendation-preferences-response-structure
- name: Compute Optimizer Get Enrollment Status Request Structure
  property_count: 0
  slug: compute-optimizer-get-enrollment-status-request-structure
- name: Compute Optimizer Get Enrollment Status Response Structure
  property_count: 5
  slug: compute-optimizer-get-enrollment-status-response-structure
- name: Compute Optimizer Get Enrollment Statuses For Organization Request Structure
  property_count: 3
  slug: compute-optimizer-get-enrollment-statuses-for-organization-request-structure
- name: Compute Optimizer Get Enrollment Statuses For Organization Response Structure
  property_count: 2
  slug: compute-optimizer-get-enrollment-statuses-for-organization-response-structure
- name: Compute Optimizer Get Lambda Function Recommendations Request Structure
  property_count: 5
  slug: compute-optimizer-get-lambda-function-recommendations-request-structure
- name: Compute Optimizer Get Lambda Function Recommendations Response Structure
  property_count: 2
  slug: compute-optimizer-get-lambda-function-recommendations-response-structure
- name: Compute Optimizer Get Recommendation Preferences Request Structure
  property_count: 4
  slug: compute-optimizer-get-recommendation-preferences-request-structure
- name: Compute Optimizer Get Recommendation Preferences Response Structure
  property_count: 2
  slug: compute-optimizer-get-recommendation-preferences-response-structure
- name: Compute Optimizer Get Recommendation Summaries Request Structure
  property_count: 3
  slug: compute-optimizer-get-recommendation-summaries-request-structure
- name: Compute Optimizer Get Recommendation Summaries Response Structure
  property_count: 2
  slug: compute-optimizer-get-recommendation-summaries-response-structure
- name: Compute Optimizer High Structure
  property_count: 0
  slug: compute-optimizer-high-structure
- name: Compute Optimizer Identifier Structure
  property_count: 0
  slug: compute-optimizer-identifier-structure
- name: Compute Optimizer Include Member Accounts Structure
  property_count: 0
  slug: compute-optimizer-include-member-accounts-structure
- name: Compute Optimizer Inferred Workload Saving Structure
  property_count: 2
  slug: compute-optimizer-inferred-workload-saving-structure
- name: Compute Optimizer Inferred Workload Savings Structure
  property_count: 0
  slug: compute-optimizer-inferred-workload-savings-structure
- name: Compute Optimizer Inferred Workload Type Structure
  property_count: 0
  slug: compute-optimizer-inferred-workload-type-structure
- name: Compute Optimizer Inferred Workload Types Preference Structure
  property_count: 0
  slug: compute-optimizer-inferred-workload-types-preference-structure
- name: Compute Optimizer Inferred Workload Types Structure
  property_count: 0
  slug: compute-optimizer-inferred-workload-types-structure
- name: Compute Optimizer Instance Arn Structure
  property_count: 0
  slug: compute-optimizer-instance-arn-structure
- name: Compute Optimizer Instance Arns Structure
  property_count: 0
  slug: compute-optimizer-instance-arns-structure
- name: Compute Optimizer Instance Name Structure
  property_count: 0
  slug: compute-optimizer-instance-name-structure
- name: Compute Optimizer Instance Recommendation Finding Reason Code Structure
  property_count: 0
  slug: compute-optimizer-instance-recommendation-finding-reason-code-structure
- name: Compute Optimizer Instance Recommendation Finding Reason Codes Structure
  property_count: 0
  slug: compute-optimizer-instance-recommendation-finding-reason-codes-structure
- name: Compute Optimizer Instance Recommendation Option Structure
  property_count: 7
  slug: compute-optimizer-instance-recommendation-option-structure
- name: Compute Optimizer Instance Recommendation Structure
  property_count: 17
  slug: compute-optimizer-instance-recommendation-structure
- name: Compute Optimizer Instance Recommendations Structure
  property_count: 0
  slug: compute-optimizer-instance-recommendations-structure
- name: Compute Optimizer Instance State Structure
  property_count: 0
  slug: compute-optimizer-instance-state-structure
- name: Compute Optimizer Instance Type Structure
  property_count: 0
  slug: compute-optimizer-instance-type-structure
- name: Compute Optimizer Job Filter Name Structure
  property_count: 0
  slug: compute-optimizer-job-filter-name-structure
- name: Compute Optimizer Job Filter Structure
  property_count: 2
  slug: compute-optimizer-job-filter-structure
- name: Compute Optimizer Job Filters Structure
  property_count: 0
  slug: compute-optimizer-job-filters-structure
- name: Compute Optimizer Job Id Structure
  property_count: 0
  slug: compute-optimizer-job-id-structure
- name: Compute Optimizer Job Ids Structure
  property_count: 0
  slug: compute-optimizer-job-ids-structure
- name: Compute Optimizer Job Status Structure
  property_count: 0
  slug: compute-optimizer-job-status-structure
- name: Compute Optimizer Lambda Function Memory Metric Name Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-metric-name-structure
- name: Compute Optimizer Lambda Function Memory Metric Statistic Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-metric-statistic-structure
- name: Compute Optimizer Lambda Function Memory Projected Metric Structure
  property_count: 3
  slug: compute-optimizer-lambda-function-memory-projected-metric-structure
- name: Compute Optimizer Lambda Function Memory Projected Metrics Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-projected-metrics-structure
- name: Compute Optimizer Lambda Function Memory Recommendation Option Structure
  property_count: 4
  slug: compute-optimizer-lambda-function-memory-recommendation-option-structure
- name: Compute Optimizer Lambda Function Memory Recommendation Options Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-memory-recommendation-options-structure
- name: Compute Optimizer Lambda Function Metric Name Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-metric-name-structure
- name: Compute Optimizer Lambda Function Metric Statistic Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-metric-statistic-structure
- name: Compute Optimizer Lambda Function Recommendation Filter Name Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-filter-name-structure
- name: Compute Optimizer Lambda Function Recommendation Filter Structure
  property_count: 2
  slug: compute-optimizer-lambda-function-recommendation-filter-structure
- name: Compute Optimizer Lambda Function Recommendation Filters Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-filters-structure
- name: Compute Optimizer Lambda Function Recommendation Finding Reason Code Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding-reason-code-structure
- name: Compute Optimizer Lambda Function Recommendation Finding Reason Codes Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding-reason-codes-structure
- name: Compute Optimizer Lambda Function Recommendation Finding Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendation-finding-structure
- name: Compute Optimizer Lambda Function Recommendation Structure
  property_count: 13
  slug: compute-optimizer-lambda-function-recommendation-structure
- name: Compute Optimizer Lambda Function Recommendations Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-recommendations-structure
- name: Compute Optimizer Lambda Function Utilization Metric Structure
  property_count: 3
  slug: compute-optimizer-lambda-function-utilization-metric-structure
- name: Compute Optimizer Lambda Function Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-lambda-function-utilization-metrics-structure
- name: Compute Optimizer Last Refresh Timestamp Structure
  property_count: 0
  slug: compute-optimizer-last-refresh-timestamp-structure
- name: Compute Optimizer Last Updated Timestamp Structure
  property_count: 0
  slug: compute-optimizer-last-updated-timestamp-structure
- name: Compute Optimizer Look Back Period In Days Structure
  property_count: 0
  slug: compute-optimizer-look-back-period-in-days-structure
- name: Compute Optimizer Low Structure
  property_count: 0
  slug: compute-optimizer-low-structure
- name: Compute Optimizer Lower Bound Value Structure
  property_count: 0
  slug: compute-optimizer-lower-bound-value-structure
- name: Compute Optimizer Max Results Structure
  property_count: 0
  slug: compute-optimizer-max-results-structure
- name: Compute Optimizer Max Size Structure
  property_count: 0
  slug: compute-optimizer-max-size-structure
- name: Compute Optimizer Medium Structure
  property_count: 0
  slug: compute-optimizer-medium-structure
- name: Compute Optimizer Member Accounts Enrolled Structure
  property_count: 0
  slug: compute-optimizer-member-accounts-enrolled-structure
- name: Compute Optimizer Memory Size Configuration Structure
  property_count: 2
  slug: compute-optimizer-memory-size-configuration-structure
- name: Compute Optimizer Memory Size Structure
  property_count: 0
  slug: compute-optimizer-memory-size-structure
- name: Compute Optimizer Message Structure
  property_count: 0
  slug: compute-optimizer-message-structure
- name: Compute Optimizer Metadata Key Structure
  property_count: 0
  slug: compute-optimizer-metadata-key-structure
- name: Compute Optimizer Metric Name Structure
  property_count: 0
  slug: compute-optimizer-metric-name-structure
- name: Compute Optimizer Metric Statistic Structure
  property_count: 0
  slug: compute-optimizer-metric-statistic-structure
- name: Compute Optimizer Metric Value Structure
  property_count: 0
  slug: compute-optimizer-metric-value-structure
- name: Compute Optimizer Metric Values Structure
  property_count: 0
  slug: compute-optimizer-metric-values-structure
- name: Compute Optimizer Migration Effort Structure
  property_count: 0
  slug: compute-optimizer-migration-effort-structure
- name: Compute Optimizer Min Size Structure
  property_count: 0
  slug: compute-optimizer-min-size-structure
- name: Compute Optimizer Missing Authentication Token Structure
  property_count: 0
  slug: compute-optimizer-missing-authentication-token-structure
- name: Compute Optimizer Next Token Structure
  property_count: 0
  slug: compute-optimizer-next-token-structure
- name: Compute Optimizer Nullable Cpu Structure
  property_count: 0
  slug: compute-optimizer-nullable-cpu-structure
- name: Compute Optimizer Nullable Memory Reservation Structure
  property_count: 0
  slug: compute-optimizer-nullable-memory-reservation-structure
- name: Compute Optimizer Nullable Memory Structure
  property_count: 0
  slug: compute-optimizer-nullable-memory-structure
- name: Compute Optimizer Number Of Invocations Structure
  property_count: 0
  slug: compute-optimizer-number-of-invocations-structure
- name: Compute Optimizer Number Of Member Accounts Opted In Structure
  property_count: 0
  slug: compute-optimizer-number-of-member-accounts-opted-in-structure
- name: Compute Optimizer Performance Risk Structure
  property_count: 0
  slug: compute-optimizer-performance-risk-structure
- name: Compute Optimizer Period Structure
  property_count: 0
  slug: compute-optimizer-period-structure
- name: Compute Optimizer Platform Difference Structure
  property_count: 0
  slug: compute-optimizer-platform-difference-structure
- name: Compute Optimizer Platform Differences Structure
  property_count: 0
  slug: compute-optimizer-platform-differences-structure
- name: Compute Optimizer Projected Metric Structure
  property_count: 3
  slug: compute-optimizer-projected-metric-structure
- name: Compute Optimizer Projected Metrics Structure
  property_count: 0
  slug: compute-optimizer-projected-metrics-structure
- name: Compute Optimizer Projected Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-projected-utilization-metrics-structure
- name: Compute Optimizer Put Recommendation Preferences Request Structure
  property_count: 5
  slug: compute-optimizer-put-recommendation-preferences-request-structure
- name: Compute Optimizer Put Recommendation Preferences Response Structure
  property_count: 0
  slug: compute-optimizer-put-recommendation-preferences-response-structure
- name: Compute Optimizer Rank Structure
  property_count: 0
  slug: compute-optimizer-rank-structure
- name: Compute Optimizer Reason Code Summaries Structure
  property_count: 0
  slug: compute-optimizer-reason-code-summaries-structure
- name: Compute Optimizer Reason Code Summary Structure
  property_count: 2
  slug: compute-optimizer-reason-code-summary-structure
- name: Compute Optimizer Recommendation Export Job Structure
  property_count: 7
  slug: compute-optimizer-recommendation-export-job-structure
- name: Compute Optimizer Recommendation Export Jobs Structure
  property_count: 0
  slug: compute-optimizer-recommendation-export-jobs-structure
- name: Compute Optimizer Recommendation Options Structure
  property_count: 0
  slug: compute-optimizer-recommendation-options-structure
- name: Compute Optimizer Recommendation Preference Name Structure
  property_count: 0
  slug: compute-optimizer-recommendation-preference-name-structure
- name: Compute Optimizer Recommendation Preference Names Structure
  property_count: 0
  slug: compute-optimizer-recommendation-preference-names-structure
- name: Compute Optimizer Recommendation Preferences Detail Structure
  property_count: 5
  slug: compute-optimizer-recommendation-preferences-detail-structure
- name: Compute Optimizer Recommendation Preferences Details Structure
  property_count: 0
  slug: compute-optimizer-recommendation-preferences-details-structure
- name: Compute Optimizer Recommendation Preferences Structure
  property_count: 1
  slug: compute-optimizer-recommendation-preferences-structure
- name: Compute Optimizer Recommendation Source Arn Structure
  property_count: 0
  slug: compute-optimizer-recommendation-source-arn-structure
- name: Compute Optimizer Recommendation Source Structure
  property_count: 2
  slug: compute-optimizer-recommendation-source-structure
- name: Compute Optimizer Recommendation Source Type Structure
  property_count: 0
  slug: compute-optimizer-recommendation-source-type-structure
- name: Compute Optimizer Recommendation Sources Structure
  property_count: 0
  slug: compute-optimizer-recommendation-sources-structure
- name: Compute Optimizer Recommendation Summaries Structure
  property_count: 0
  slug: compute-optimizer-recommendation-summaries-structure
- name: Compute Optimizer Recommendation Summary Structure
  property_count: 6
  slug: compute-optimizer-recommendation-summary-structure
- name: Compute Optimizer Recommended Instance Type Structure
  property_count: 0
  slug: compute-optimizer-recommended-instance-type-structure
- name: Compute Optimizer Recommended Option Projected Metric Structure
  property_count: 3
  slug: compute-optimizer-recommended-option-projected-metric-structure
- name: Compute Optimizer Recommended Option Projected Metrics Structure
  property_count: 0
  slug: compute-optimizer-recommended-option-projected-metrics-structure
- name: Compute Optimizer Resource Arn Structure
  property_count: 0
  slug: compute-optimizer-resource-arn-structure
- name: Compute Optimizer Resource Type Structure
  property_count: 0
  slug: compute-optimizer-resource-type-structure
- name: Compute Optimizer Root Volume Structure
  property_count: 0
  slug: compute-optimizer-root-volume-structure
- name: Compute Optimizer S3 Destination Config Structure
  property_count: 2
  slug: compute-optimizer-s3-destination-config-structure
- name: Compute Optimizer S3 Destination Structure
  property_count: 3
  slug: compute-optimizer-s3-destination-structure
- name: Compute Optimizer Savings Opportunity Percentage Structure
  property_count: 0
  slug: compute-optimizer-savings-opportunity-percentage-structure
- name: Compute Optimizer Savings Opportunity Structure
  property_count: 2
  slug: compute-optimizer-savings-opportunity-structure
- name: Compute Optimizer Scope Name Structure
  property_count: 0
  slug: compute-optimizer-scope-name-structure
- name: Compute Optimizer Scope Structure
  property_count: 2
  slug: compute-optimizer-scope-structure
- name: Compute Optimizer Scope Value Structure
  property_count: 0
  slug: compute-optimizer-scope-value-structure
- name: Compute Optimizer Service Arn Structure
  property_count: 0
  slug: compute-optimizer-service-arn-structure
- name: Compute Optimizer Service Arns Structure
  property_count: 0
  slug: compute-optimizer-service-arns-structure
- name: Compute Optimizer Service Configuration Structure
  property_count: 5
  slug: compute-optimizer-service-configuration-structure
- name: Compute Optimizer Status Reason Structure
  property_count: 0
  slug: compute-optimizer-status-reason-structure
- name: Compute Optimizer Status Structure
  property_count: 0
  slug: compute-optimizer-status-structure
- name: Compute Optimizer Summaries Structure
  property_count: 0
  slug: compute-optimizer-summaries-structure
- name: Compute Optimizer Summary Structure
  property_count: 3
  slug: compute-optimizer-summary-structure
- name: Compute Optimizer Summary Value Structure
  property_count: 0
  slug: compute-optimizer-summary-value-structure
- name: Compute Optimizer Tag Key Structure
  property_count: 0
  slug: compute-optimizer-tag-key-structure
- name: Compute Optimizer Tag Structure
  property_count: 2
  slug: compute-optimizer-tag-structure
- name: Compute Optimizer Tag Value Structure
  property_count: 0
  slug: compute-optimizer-tag-value-structure
- name: Compute Optimizer Tags Structure
  property_count: 0
  slug: compute-optimizer-tags-structure
- name: Compute Optimizer Task Definition Arn Structure
  property_count: 0
  slug: compute-optimizer-task-definition-arn-structure
- name: Compute Optimizer Timestamp Structure
  property_count: 0
  slug: compute-optimizer-timestamp-structure
- name: Compute Optimizer Timestamps Structure
  property_count: 0
  slug: compute-optimizer-timestamps-structure
- name: Compute Optimizer Update Enrollment Status Request Structure
  property_count: 2
  slug: compute-optimizer-update-enrollment-status-request-structure
- name: Compute Optimizer Update Enrollment Status Response Structure
  property_count: 2
  slug: compute-optimizer-update-enrollment-status-response-structure
- name: Compute Optimizer Upper Bound Value Structure
  property_count: 0
  slug: compute-optimizer-upper-bound-value-structure
- name: Compute Optimizer Utilization Metric Structure
  property_count: 3
  slug: compute-optimizer-utilization-metric-structure
- name: Compute Optimizer Utilization Metrics Structure
  property_count: 0
  slug: compute-optimizer-utilization-metrics-structure
- name: Compute Optimizer Value Structure
  property_count: 0
  slug: compute-optimizer-value-structure
- name: Compute Optimizer Very Low Structure
  property_count: 0
  slug: compute-optimizer-very-low-structure
- name: Compute Optimizer Volume Arn Structure
  property_count: 0
  slug: compute-optimizer-volume-arn-structure
- name: Compute Optimizer Volume Arns Structure
  property_count: 0
  slug: compute-optimizer-volume-arns-structure
- name: Compute Optimizer Volume Baseline Iops Structure
  property_count: 0
  slug: compute-optimizer-volume-baseline-iops-structure
- name: Compute Optimizer Volume Baseline Throughput Structure
  property_count: 0
  slug: compute-optimizer-volume-baseline-throughput-structure
- name: Compute Optimizer Volume Burst Iops Structure
  property_count: 0
  slug: compute-optimizer-volume-burst-iops-structure
- name: Compute Optimizer Volume Burst Throughput Structure
  property_count: 0
  slug: compute-optimizer-volume-burst-throughput-structure
- name: Compute Optimizer Volume Configuration Structure
  property_count: 7
  slug: compute-optimizer-volume-configuration-structure
- name: Compute Optimizer Volume Recommendation Option Structure
  property_count: 4
  slug: compute-optimizer-volume-recommendation-option-structure
- name: Compute Optimizer Volume Recommendation Options Structure
  property_count: 0
  slug: compute-optimizer-volume-recommendation-options-structure
- name: Compute Optimizer Volume Recommendation Structure
  property_count: 10
  slug: compute-optimizer-volume-recommendation-structure
- name: Compute Optimizer Volume Recommendations Structure
  property_count: 0
  slug: compute-optimizer-volume-recommendations-structure
- name: Compute Optimizer Volume Size Structure
  property_count: 0
  slug: compute-optimizer-volume-size-structure
- name: Compute Optimizer Volume Type Structure
  property_count: 0
  slug: compute-optimizer-volume-type-structure
jsonld:
- class_count: 95
  name: Amazon Compute Optimizer Context
  property_count: 140
  slug: amazon-compute-optimizer-context
layout: provider
mcp_servers:
- description: 'AWS does not publish a dedicated Compute Optimizer MCP server. The official AWS Labs "Billing and Cost Management" MCP server surfaces Compute Optimizer rightsizing recommendations (EC2, Auto Scaling '
  name: Amazon Compute Optimizer MCP Server
  slug: awslabs-billing-cost-management-mcp-server
modified: '2026-06-20'
name: Amazon Compute Optimizer
nav: Providers
network: true
overview: 'Amazon Compute Optimizer is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including AWS Compute Optimizer API, Compute Optimizer Operations API, Compute Optimizer Account API, and 2 more. Tagged areas include Amazon Web Services, Cost Optimization, FinOps, Machine Learning, and Resource Recommendations.


  The Amazon Compute Optimizer catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Compute Optimizer''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 44 more developer resources.'
plans:
- name: Amazon Compute Optimizer Plans Pricing
  plan_count: 3
  slug: amazon-compute-optimizer-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Amazon Compute Optimizer Rate Limits
  slug: amazon-compute-optimizer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Compute Optimizer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-compute-optimizer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amazon Compute Optimizer API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: amazon-compute-optimizer-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Compute Optimizer API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 14
  slug: amazon-compute-optimizer-spectral-rules
score:
  band: exemplar
  composite: 76.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.8
  coverage:
    artifact_dirs: 45
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 80.8
    discoverability: 80.4
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-compute-optimizer/amazon-compute-optimizer-2026-07-25T200002.png
security:
- kind: authentication
  name: Amazon Compute Optimizer Authentication
  slug: amazon-compute-optimizer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Compute Optimizer Domain Security
  slug: amazon-compute-optimizer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Compute Optimizer Vulnerability Disclosure
  slug: amazon-compute-optimizer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Compute Optimizer Trust Center
  slug: amazon-compute-optimizer-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: automate-recommended-actions
  slug: amazon-compute-optimizer-automate-recommended-actions
  url: https://artifacts.apis.io/amazon-compute-optimizer/skills/amazon-compute-optimizer-automate-recommended-actions.md
- name: rightsize-ec2
  slug: amazon-compute-optimizer-rightsize-ec2
  url: https://artifacts.apis.io/amazon-compute-optimizer/skills/amazon-compute-optimizer-rightsize-ec2.md
slug: amazon-compute-optimizer
tags:
- Amazon Web Services
- Cost Optimization
- FinOps
- Machine Learning
- Resource Recommendations
use_cases:
- description: Identify and eliminate over-provisioned AWS resources to reduce monthly cloud spending.
  name: Cost Reduction
- description: Detect under-provisioned resources that may be causing performance issues and get upgrade recommendations.
  name: Performance Optimization
- description: Generate cross-account optimization reports to support FinOps practices and showback/chargeback processes.
  name: FinOps Reporting
- description: Use recommendations to rightsize resources before or after migrating workloads to AWS.
  name: Migration Planning
- description: Integrate recommendations into CI/CD pipelines to continuously monitor and optimize resource provisioning.
  name: Continuous Optimization
website: https://aws.amazon.com/compute-optimizer/
---
