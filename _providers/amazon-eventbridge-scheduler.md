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
    cli: na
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Amazon EventBridge Scheduler Agentic Access
  operation_count: 12
  slug: amazon-eventbridge-scheduler-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 3
apis:
- baseURL: https://scheduler.amazonaws.com
  baseurl_source: declared
  description: The Schedule Groups API from Amazon EventBridge Scheduler — 2 operation(s) for schedule groups.
  name: Amazon EventBridge Scheduler Schedule Groups API
  phrasing_intents:
  - id: CreateScheduleGroup
    intent: Create a schedule group
    question: How do I group schedules together so they can be managed as one?
  - id: GetScheduleGroup
    intent: Get a schedule group
    question: What are the settings of a particular schedule group?
  - id: DeleteScheduleGroup
    intent: Delete a schedule group
    question: What happens to the schedules inside a group when I delete the group?
  - id: ListScheduleGroups
    intent: List schedule groups
    question: Which schedule groups do I have?
  phrasing_ops: 4
  slug: amazon-eventbridge-scheduler-schedule-groups-api
- baseURL: https://scheduler.amazonaws.com
  baseurl_source: declared
  description: The Schedules API from Amazon EventBridge Scheduler — 2 operation(s) for schedules.
  name: Amazon EventBridge Scheduler Schedules API
  phrasing_intents:
  - id: CreateSchedule
    intent: Create an EventBridge Scheduler schedule
    question: How do I create a schedule that runs a target on a recurring basis?
  - id: GetSchedule
    intent: Get an EventBridge Scheduler schedule
    question: What are the details of a schedule I created in EventBridge Scheduler?
  - id: UpdateSchedule
    intent: Update an EventBridge Scheduler schedule
    question: How do I change when a schedule runs and what happens after it finishes?
  - id: DeleteSchedule
    intent: Delete an EventBridge Scheduler schedule
    question: How do I remove a schedule I no longer need?
  - id: ListSchedules
    intent: List EventBridge Scheduler schedules
    question: Which schedules have I created in EventBridge Scheduler?
  phrasing_ops: 5
  slug: amazon-eventbridge-scheduler-schedules-api
- baseURL: https://scheduler.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon EventBridge Scheduler — 2 operation(s) for tags.
  name: Amazon EventBridge Scheduler Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a schedule group
    question: Which tags are attached to my EventBridge Scheduler schedule group?
  - id: TagResource
    intent: Tag a schedule group
    question: How do I tag a schedule group with a key and value?
  - id: UntagResource
    intent: Remove tags from a schedule group
    question: How do I remove a tag from a schedule group?
  phrasing_ops: 3
  slug: amazon-eventbridge-scheduler-tags-api
arazzos:
- description: List schedule groups, inspect the first match, then list its tags.
  name: EventBridge Scheduler Audit Schedule Group Tags
  slug: amazon-eventbridge-scheduler-audit-schedule-group-tags-workflow
- description: Create a schedule, update its expression and state, then read it back.
  name: EventBridge Scheduler Create Then Update Schedule
  slug: amazon-eventbridge-scheduler-create-then-update-schedule-workflow
- description: List schedules in a group, inspect the first match, then delete it.
  name: EventBridge Scheduler List Inspect And Delete Schedule
  slug: amazon-eventbridge-scheduler-list-inspect-delete-schedule-workflow
- description: Create a schedule group, add a schedule to it, then read the schedule back.
  name: EventBridge Scheduler Provision Grouped Schedule
  slug: amazon-eventbridge-scheduler-provision-grouped-schedule-workflow
- description: Create a schedule group, confirm it, then delete it.
  name: EventBridge Scheduler Schedule Group Lifecycle
  slug: amazon-eventbridge-scheduler-schedule-group-lifecycle-workflow
- description: Create a schedule group, tag it, then list its tags to confirm.
  name: EventBridge Scheduler Tag Schedule Group
  slug: amazon-eventbridge-scheduler-tag-schedule-group-workflow
- description: Resolve a schedule group ARN, remove tag keys, then list remaining tags.
  name: EventBridge Scheduler Untag Schedule Group
  slug: amazon-eventbridge-scheduler-untag-schedule-group-workflow
artifact_total: 329
collections:
- collection_type: postman
  name: Amazon EventBridge Scheduler Schedule Groups API
  slug: postman-amazon-eventbridge-scheduler-schedule-groups-api
- collection_type: postman
  name: Amazon EventBridge Scheduler Schedule Groups Schedules API
  slug: postman-amazon-eventbridge-scheduler-schedules-api
- collection_type: postman
  name: Amazon EventBridge Scheduler Schedule Groups Tags API
  slug: postman-amazon-eventbridge-scheduler-tags-api
- collection_type: postman
  name: Amazon EventBridge Scheduler
  slug: postman-amazon-eventbridge-scheduler
- collection_type: open
  name: Amazon EventBridge Scheduler Schedule Groups API
  slug: open-amazon-eventbridge-scheduler-schedule-groups-api
- collection_type: open
  name: Amazon EventBridge Scheduler Schedule Groups Schedules API
  slug: open-amazon-eventbridge-scheduler-schedules-api
- collection_type: open
  name: Amazon EventBridge Scheduler Schedule Groups Tags API
  slug: open-amazon-eventbridge-scheduler-tags-api
- collection_type: open
  name: Amazon EventBridge Scheduler
  slug: open-amazon-eventbridge-scheduler
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/events/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/rules/amazon-eventbridge-scheduler-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-scheduler-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/rules/amazon-eventbridge-scheduler-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-scheduler-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/rules/amazon-eventbridge-scheduler-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-scheduler-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/vocabulary/amazon-eventbridge-scheduler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eventbridge-scheduler-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/data-model/amazon-eventbridge-scheduler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-eventbridge-scheduler-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/conventions/amazon-eventbridge-scheduler-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-eventbridge-scheduler-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/conventions/amazon-eventbridge-scheduler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-eventbridge-scheduler-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/errors/amazon-eventbridge-scheduler-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-eventbridge-scheduler-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/errors/amazon-eventbridge-scheduler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-eventbridge-scheduler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/conformance/amazon-eventbridge-scheduler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-eventbridge-scheduler-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/llms/amazon-eventbridge-scheduler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-eventbridge-scheduler-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/well-known/amazon-eventbridge-scheduler-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eventbridge-scheduler-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/well-known/amazon-eventbridge-scheduler-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eventbridge-scheduler-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/well-known/amazon-eventbridge-scheduler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-eventbridge-scheduler-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/hosts/amazon-eventbridge-scheduler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-eventbridge-scheduler-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/vendors/amazon-eventbridge-scheduler-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-eventbridge-scheduler-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/packages/amazon-eventbridge-scheduler-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-eventbridge-scheduler-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/packages/amazon-eventbridge-scheduler-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-eventbridge-scheduler-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/capabilities/amazon-eventbridge-scheduler-capability-edges.yml
  title: Amazon EventBridge Scheduler Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-eventbridge-scheduler-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/plans/amazon-eventbridge-scheduler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-eventbridge-scheduler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/rate-limits/amazon-eventbridge-scheduler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-eventbridge-scheduler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/finops/amazon-eventbridge-scheduler-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-eventbridge-scheduler-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/eventbridge/scheduler/
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/agentic-access/amazon-eventbridge-scheduler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-eventbridge-scheduler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/security/amazon-eventbridge-scheduler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-eventbridge-scheduler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/security/amazon-eventbridge-scheduler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-eventbridge-scheduler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/security/amazon-eventbridge-scheduler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-eventbridge-scheduler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/authentication/amazon-eventbridge-scheduler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-eventbridge-scheduler-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-eventbridge-scheduler/overview
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-audit-schedule-group-tags-workflow.yml
  title: EventBridge Scheduler Audit Schedule Group Tags
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-audit-schedule-group-tags-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-create-then-update-schedule-workflow.yml
  title: EventBridge Scheduler Create Then Update Schedule
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-create-then-update-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-list-inspect-delete-schedule-workflow.yml
  title: EventBridge Scheduler List Inspect And Delete Schedule
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-list-inspect-delete-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-provision-grouped-schedule-workflow.yml
  title: EventBridge Scheduler Provision Grouped Schedule
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-provision-grouped-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-schedule-group-lifecycle-workflow.yml
  title: EventBridge Scheduler Schedule Group Lifecycle
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-schedule-group-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-tag-schedule-group-workflow.yml
  title: EventBridge Scheduler Tag Schedule Group
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-tag-schedule-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/arazzo/amazon-eventbridge-scheduler-untag-schedule-group-workflow.yml
  title: EventBridge Scheduler Untag Schedule Group
  type: Arazzo
  url: arazzo/amazon-eventbridge-scheduler-untag-schedule-group-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/eventbridge/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/eventbridge/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/scheduler/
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
  type: Support
  url: https://aws.amazon.com/support/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/eventbridge/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/eventbridge
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/rules/amazon-eventbridge-scheduler-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-eventbridge-scheduler-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/vocabulary/amazon-eventbridge-scheduler-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eventbridge-scheduler-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/terms/amazon-eventbridge-scheduler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-eventbridge-scheduler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/privacy/amazon-eventbridge-scheduler-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-eventbridge-scheduler-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge-scheduler/eligibility/amazon-eventbridge-scheduler-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-eventbridge-scheduler-eligibility.yml
created: '2024-01-15'
description: Amazon EventBridge Scheduler is a fully managed, serverless scheduler that enables you to create, run, and manage tasks from one central, managed service. With EventBridge Scheduler, you can create millions of schedules using cron and rate expressions.
examples:
- key_count: 3
  name: Amazon EventBridge Scheduler Aws Vpc Configuration Example
  slug: amazon-eventbridge-scheduler-aws-vpc-configuration-example
- key_count: 3
  name: Amazon EventBridge Scheduler Capacity Provider Strategy Item Example
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-example
- key_count: 0
  name: Amazon EventBridge Scheduler Conflict Exception Example
  slug: amazon-eventbridge-scheduler-conflict-exception-example
- key_count: 2
  name: Amazon EventBridge Scheduler Create Schedule Group Input Example
  slug: amazon-eventbridge-scheduler-create-schedule-group-input-example
- key_count: 1
  name: Amazon EventBridge Scheduler Create Schedule Group Output Example
  slug: amazon-eventbridge-scheduler-create-schedule-group-output-example
- key_count: 10
  name: Amazon EventBridge Scheduler Create Schedule Input Example
  slug: amazon-eventbridge-scheduler-create-schedule-input-example
- key_count: 1
  name: Amazon EventBridge Scheduler Create Schedule Output Example
  slug: amazon-eventbridge-scheduler-create-schedule-output-example
- key_count: 1
  name: Amazon EventBridge Scheduler Dead Letter Config Example
  slug: amazon-eventbridge-scheduler-dead-letter-config-example
- key_count: 0
  name: Amazon EventBridge Scheduler Delete Schedule Group Input Example
  slug: amazon-eventbridge-scheduler-delete-schedule-group-input-example
- key_count: 0
  name: Amazon EventBridge Scheduler Delete Schedule Group Output Example
  slug: amazon-eventbridge-scheduler-delete-schedule-group-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler Delete Schedule Input Example
  slug: amazon-eventbridge-scheduler-delete-schedule-input-example
- key_count: 0
  name: Amazon EventBridge Scheduler Delete Schedule Output Example
  slug: amazon-eventbridge-scheduler-delete-schedule-output-example
- key_count: 10
  name: Amazon EventBridge Scheduler Ecs Parameters Example
  slug: amazon-eventbridge-scheduler-ecs-parameters-example
- key_count: 2
  name: Amazon EventBridge Scheduler Event Bridge Parameters Example
  slug: amazon-eventbridge-scheduler-event-bridge-parameters-example
- key_count: 2
  name: Amazon EventBridge Scheduler Flexible Time Window Example
  slug: amazon-eventbridge-scheduler-flexible-time-window-example
- key_count: 0
  name: Amazon EventBridge Scheduler Get Schedule Group Input Example
  slug: amazon-eventbridge-scheduler-get-schedule-group-input-example
- key_count: 5
  name: Amazon EventBridge Scheduler Get Schedule Group Output Example
  slug: amazon-eventbridge-scheduler-get-schedule-group-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler Get Schedule Input Example
  slug: amazon-eventbridge-scheduler-get-schedule-input-example
- key_count: 10
  name: Amazon EventBridge Scheduler Get Schedule Output Example
  slug: amazon-eventbridge-scheduler-get-schedule-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler Internal Server Exception Example
  slug: amazon-eventbridge-scheduler-internal-server-exception-example
- key_count: 1
  name: Amazon EventBridge Scheduler Kinesis Parameters Example
  slug: amazon-eventbridge-scheduler-kinesis-parameters-example
- key_count: 0
  name: Amazon EventBridge Scheduler List Schedule Groups Input Example
  slug: amazon-eventbridge-scheduler-list-schedule-groups-input-example
- key_count: 2
  name: Amazon EventBridge Scheduler List Schedule Groups Output Example
  slug: amazon-eventbridge-scheduler-list-schedule-groups-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler List Schedules Input Example
  slug: amazon-eventbridge-scheduler-list-schedules-input-example
- key_count: 2
  name: Amazon EventBridge Scheduler List Schedules Output Example
  slug: amazon-eventbridge-scheduler-list-schedules-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler List Tags For Resource Input Example
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-input-example
- key_count: 1
  name: Amazon EventBridge Scheduler List Tags For Resource Output Example
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-output-example
- key_count: 1
  name: Amazon EventBridge Scheduler Network Configuration Example
  slug: amazon-eventbridge-scheduler-network-configuration-example
- key_count: 2
  name: Amazon EventBridge Scheduler Placement Constraint Example
  slug: amazon-eventbridge-scheduler-placement-constraint-example
- key_count: 2
  name: Amazon EventBridge Scheduler Placement Strategy Example
  slug: amazon-eventbridge-scheduler-placement-strategy-example
- key_count: 0
  name: Amazon EventBridge Scheduler Resource Not Found Exception Example
  slug: amazon-eventbridge-scheduler-resource-not-found-exception-example
- key_count: 2
  name: Amazon EventBridge Scheduler Retry Policy Example
  slug: amazon-eventbridge-scheduler-retry-policy-example
- key_count: 2
  name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameter Example
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-example
- key_count: 1
  name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameters Example
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameters-example
- key_count: 5
  name: Amazon EventBridge Scheduler Schedule Group Summary Example
  slug: amazon-eventbridge-scheduler-schedule-group-summary-example
- key_count: 7
  name: Amazon EventBridge Scheduler Schedule Summary Example
  slug: amazon-eventbridge-scheduler-schedule-summary-example
- key_count: 0
  name: Amazon EventBridge Scheduler Service Quota Exceeded Exception Example
  slug: amazon-eventbridge-scheduler-service-quota-exceeded-exception-example
- key_count: 1
  name: Amazon EventBridge Scheduler Sqs Parameters Example
  slug: amazon-eventbridge-scheduler-sqs-parameters-example
- key_count: 2
  name: Amazon EventBridge Scheduler Tag Example
  slug: amazon-eventbridge-scheduler-tag-example
- key_count: 0
  name: Amazon EventBridge Scheduler Tag Map Example
  slug: amazon-eventbridge-scheduler-tag-map-example
- key_count: 1
  name: Amazon EventBridge Scheduler Tag Resource Input Example
  slug: amazon-eventbridge-scheduler-tag-resource-input-example
- key_count: 0
  name: Amazon EventBridge Scheduler Tag Resource Output Example
  slug: amazon-eventbridge-scheduler-tag-resource-output-example
- key_count: 10
  name: Amazon EventBridge Scheduler Target Example
  slug: amazon-eventbridge-scheduler-target-example
- key_count: 1
  name: Amazon EventBridge Scheduler Target Summary Example
  slug: amazon-eventbridge-scheduler-target-summary-example
- key_count: 0
  name: Amazon EventBridge Scheduler Throttling Exception Example
  slug: amazon-eventbridge-scheduler-throttling-exception-example
- key_count: 0
  name: Amazon EventBridge Scheduler Untag Resource Input Example
  slug: amazon-eventbridge-scheduler-untag-resource-input-example
- key_count: 0
  name: Amazon EventBridge Scheduler Untag Resource Output Example
  slug: amazon-eventbridge-scheduler-untag-resource-output-example
- key_count: 10
  name: Amazon EventBridge Scheduler Update Schedule Input Example
  slug: amazon-eventbridge-scheduler-update-schedule-input-example
- key_count: 1
  name: Amazon EventBridge Scheduler Update Schedule Output Example
  slug: amazon-eventbridge-scheduler-update-schedule-output-example
- key_count: 0
  name: Amazon EventBridge Scheduler Validation Exception Example
  slug: amazon-eventbridge-scheduler-validation-exception-example
features:
- description: Schedule tasks using flexible cron expressions or simple rate expressions
  name: Cron and Rate Scheduling
- description: Create one-time schedules for future tasks with precise timing
  name: One-Time Schedules
- description: Organize schedules into groups for bulk management and operations
  name: Schedule Groups
- description: Allow schedules to run within flexible time windows for load distribution
  name: Flexible Time Windows
- description: Specify schedules in any timezone for global deployments
  name: Timezone Support
finops:
- has_sources: true
  method: derived
  name: Amazon EventBridge Scheduler Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-eventbridge-scheduler-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Invoke Lambda functions on a schedule
  name: AWS Lambda
- description: Send messages to SQS queues at scheduled intervals
  name: Amazon SQS
- description: Start Step Functions state machine executions on a schedule
  name: AWS Step Functions
- description: Run ECS tasks on a scheduled basis
  name: Amazon ECS
- description: Send events to EventBridge event buses on a schedule
  name: Amazon EventBridge
json_schemas:
- name: ActionAfterCompletion
  property_count: 0
  slug: amazon-eventbridge-scheduler-action-after-completion
- name: AssignPublicIp
  property_count: 0
  slug: amazon-eventbridge-scheduler-assign-public-ip
- name: AwsVpcConfiguration
  property_count: 3
  slug: amazon-eventbridge-scheduler-aws-vpc-configuration
- name: CapacityProvider
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider
- name: CapacityProviderStrategyItemBase
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-base
- name: CapacityProviderStrategyItem
  property_count: 3
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item
- name: CapacityProviderStrategyItemWeight
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-weight
- name: CapacityProviderStrategy
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy
- name: ClientToken
  property_count: 0
  slug: amazon-eventbridge-scheduler-client-token
- name: ConflictException
  property_count: 0
  slug: amazon-eventbridge-scheduler-conflict-exception
- name: CreateScheduleGroupInput
  property_count: 2
  slug: amazon-eventbridge-scheduler-create-schedule-group-input
- name: CreateScheduleGroupOutput
  property_count: 1
  slug: amazon-eventbridge-scheduler-create-schedule-group-output
- name: CreateScheduleInput
  property_count: 12
  slug: amazon-eventbridge-scheduler-create-schedule-input
- name: CreateScheduleOutput
  property_count: 1
  slug: amazon-eventbridge-scheduler-create-schedule-output
- name: CreationDate
  property_count: 0
  slug: amazon-eventbridge-scheduler-creation-date
- name: DeadLetterConfigArnString
  property_count: 0
  slug: amazon-eventbridge-scheduler-dead-letter-config-arn-string
- name: DeadLetterConfig
  property_count: 1
  slug: amazon-eventbridge-scheduler-dead-letter-config
- name: DeleteScheduleGroupInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-group-input
- name: DeleteScheduleGroupOutput
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-group-output
- name: DeleteScheduleInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-input
- name: DeleteScheduleOutput
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-output
- name: Description
  property_count: 0
  slug: amazon-eventbridge-scheduler-description
- name: DetailType
  property_count: 0
  slug: amazon-eventbridge-scheduler-detail-type
- name: EcsParameters
  property_count: 14
  slug: amazon-eventbridge-scheduler-ecs-parameters
- name: EnableECSManagedTags
  property_count: 0
  slug: amazon-eventbridge-scheduler-enable-ecs-managed-tags
- name: EnableExecuteCommand
  property_count: 0
  slug: amazon-eventbridge-scheduler-enable-execute-command
- name: EndDate
  property_count: 0
  slug: amazon-eventbridge-scheduler-end-date
- name: EventBridgeParameters
  property_count: 2
  slug: amazon-eventbridge-scheduler-event-bridge-parameters
- name: FlexibleTimeWindowMode
  property_count: 0
  slug: amazon-eventbridge-scheduler-flexible-time-window-mode
- name: FlexibleTimeWindow
  property_count: 2
  slug: amazon-eventbridge-scheduler-flexible-time-window
- name: GetScheduleGroupInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-get-schedule-group-input
- name: GetScheduleGroupOutput
  property_count: 5
  slug: amazon-eventbridge-scheduler-get-schedule-group-output
- name: GetScheduleInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-get-schedule-input
- name: GetScheduleOutput
  property_count: 15
  slug: amazon-eventbridge-scheduler-get-schedule-output
- name: Group
  property_count: 0
  slug: amazon-eventbridge-scheduler-group
- name: InternalServerException
  property_count: 0
  slug: amazon-eventbridge-scheduler-internal-server-exception
- name: KinesisParameters
  property_count: 1
  slug: amazon-eventbridge-scheduler-kinesis-parameters
- name: KmsKeyArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-kms-key-arn
- name: LastModificationDate
  property_count: 0
  slug: amazon-eventbridge-scheduler-last-modification-date
- name: LaunchType
  property_count: 0
  slug: amazon-eventbridge-scheduler-launch-type
- name: ListScheduleGroupsInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-schedule-groups-input
- name: ListScheduleGroupsOutput
  property_count: 2
  slug: amazon-eventbridge-scheduler-list-schedule-groups-output
- name: ListSchedulesInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-schedules-input
- name: ListSchedulesOutput
  property_count: 2
  slug: amazon-eventbridge-scheduler-list-schedules-output
- name: ListTagsForResourceInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-output
- name: MaxResults
  property_count: 0
  slug: amazon-eventbridge-scheduler-max-results
- name: MaximumEventAgeInSeconds
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-event-age-in-seconds
- name: MaximumRetryAttempts
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-retry-attempts
- name: MaximumWindowInMinutes
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-window-in-minutes
- name: MessageGroupId
  property_count: 0
  slug: amazon-eventbridge-scheduler-message-group-id
- name: NamePrefix
  property_count: 0
  slug: amazon-eventbridge-scheduler-name-prefix
- name: Name
  property_count: 0
  slug: amazon-eventbridge-scheduler-name
- name: NetworkConfiguration
  property_count: 1
  slug: amazon-eventbridge-scheduler-network-configuration
- name: NextToken
  property_count: 0
  slug: amazon-eventbridge-scheduler-next-token
- name: PlacementConstraintExpression
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraint-expression
- name: PlacementConstraint
  property_count: 2
  slug: amazon-eventbridge-scheduler-placement-constraint
- name: PlacementConstraintType
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraint-type
- name: PlacementConstraints
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraints
- name: PlacementStrategies
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategies
- name: PlacementStrategyField
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategy-field
- name: PlacementStrategy
  property_count: 2
  slug: amazon-eventbridge-scheduler-placement-strategy
- name: PlacementStrategyType
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategy-type
- name: PlatformVersion
  property_count: 0
  slug: amazon-eventbridge-scheduler-platform-version
- name: PropagateTags
  property_count: 0
  slug: amazon-eventbridge-scheduler-propagate-tags
- name: ReferenceId
  property_count: 0
  slug: amazon-eventbridge-scheduler-reference-id
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-eventbridge-scheduler-resource-not-found-exception
- name: RetryPolicy
  property_count: 2
  slug: amazon-eventbridge-scheduler-retry-policy
- name: RoleArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-role-arn
- name: SageMakerPipelineParameterList
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-list
- name: SageMakerPipelineParameterName
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-name
- name: SageMakerPipelineParameter
  property_count: 2
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter
- name: SageMakerPipelineParameterValue
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-value
- name: SageMakerPipelineParameters
  property_count: 1
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameters
- name: ScheduleArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-arn
- name: ScheduleExpression
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-expression
- name: ScheduleExpressionTimezone
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-expression-timezone
- name: ScheduleGroupArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-arn
- name: ScheduleGroupList
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-list
- name: ScheduleGroupNamePrefix
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-name-prefix
- name: ScheduleGroupName
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-name
- name: ScheduleGroupState
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-state
- name: ScheduleGroupSummary
  property_count: 5
  slug: amazon-eventbridge-scheduler-schedule-group-summary
- name: ScheduleList
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-list
- name: ScheduleState
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-state
- name: ScheduleSummary
  property_count: 7
  slug: amazon-eventbridge-scheduler-schedule-summary
- name: SecurityGroup
  property_count: 0
  slug: amazon-eventbridge-scheduler-security-group
- name: SecurityGroups
  property_count: 0
  slug: amazon-eventbridge-scheduler-security-groups
- name: ServiceQuotaExceededException
  property_count: 0
  slug: amazon-eventbridge-scheduler-service-quota-exceeded-exception
- name: Source
  property_count: 0
  slug: amazon-eventbridge-scheduler-source
- name: SqsParameters
  property_count: 1
  slug: amazon-eventbridge-scheduler-sqs-parameters
- name: StartDate
  property_count: 0
  slug: amazon-eventbridge-scheduler-start-date
- name: Subnet
  property_count: 0
  slug: amazon-eventbridge-scheduler-subnet
- name: Subnets
  property_count: 0
  slug: amazon-eventbridge-scheduler-subnets
- name: TagKeyList
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-key-list
- name: TagKey
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-key
- name: TagList
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-list
- name: TagMap
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-map
- name: TagResourceArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-resource-arn
- name: TagResourceInput
  property_count: 1
  slug: amazon-eventbridge-scheduler-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-resource-output
- name: Tag
  property_count: 2
  slug: amazon-eventbridge-scheduler-tag
- name: TagValue
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-value
- name: Tags
  property_count: 0
  slug: amazon-eventbridge-scheduler-tags
- name: TargetArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-arn
- name: TargetInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-input
- name: TargetPartitionKey
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-partition-key
- name: Target
  property_count: 10
  slug: amazon-eventbridge-scheduler-target
- name: TargetSummary
  property_count: 1
  slug: amazon-eventbridge-scheduler-target-summary
- name: TaskCount
  property_count: 0
  slug: amazon-eventbridge-scheduler-task-count
- name: TaskDefinitionArn
  property_count: 0
  slug: amazon-eventbridge-scheduler-task-definition-arn
- name: ThrottlingException
  property_count: 0
  slug: amazon-eventbridge-scheduler-throttling-exception
- name: UntagResourceInput
  property_count: 0
  slug: amazon-eventbridge-scheduler-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-eventbridge-scheduler-untag-resource-output
- name: UpdateScheduleInput
  property_count: 12
  slug: amazon-eventbridge-scheduler-update-schedule-input
- name: UpdateScheduleOutput
  property_count: 1
  slug: amazon-eventbridge-scheduler-update-schedule-output
- name: ValidationException
  property_count: 0
  slug: amazon-eventbridge-scheduler-validation-exception
json_structures:
- name: Amazon EventBridge Scheduler Action After Completion Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-action-after-completion-structure
- name: Amazon EventBridge Scheduler Assign Public Ip Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-assign-public-ip-structure
- name: Amazon EventBridge Scheduler Aws Vpc Configuration Structure
  property_count: 3
  slug: amazon-eventbridge-scheduler-aws-vpc-configuration-structure
- name: Amazon EventBridge Scheduler Capacity Provider Strategy Item Base Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-base-structure
- name: Amazon EventBridge Scheduler Capacity Provider Strategy Item Structure
  property_count: 3
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-structure
- name: Amazon EventBridge Scheduler Capacity Provider Strategy Item Weight Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-item-weight-structure
- name: Amazon EventBridge Scheduler Capacity Provider Strategy Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-strategy-structure
- name: Amazon EventBridge Scheduler Capacity Provider Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-capacity-provider-structure
- name: Amazon EventBridge Scheduler Client Token Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-client-token-structure
- name: Amazon EventBridge Scheduler Conflict Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-conflict-exception-structure
- name: Amazon EventBridge Scheduler Create Schedule Group Input Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-create-schedule-group-input-structure
- name: Amazon EventBridge Scheduler Create Schedule Group Output Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-create-schedule-group-output-structure
- name: Amazon EventBridge Scheduler Create Schedule Input Structure
  property_count: 12
  slug: amazon-eventbridge-scheduler-create-schedule-input-structure
- name: Amazon EventBridge Scheduler Create Schedule Output Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-create-schedule-output-structure
- name: Amazon EventBridge Scheduler Creation Date Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-creation-date-structure
- name: Amazon EventBridge Scheduler Dead Letter Config Arn String Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-dead-letter-config-arn-string-structure
- name: Amazon EventBridge Scheduler Dead Letter Config Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-dead-letter-config-structure
- name: Amazon EventBridge Scheduler Delete Schedule Group Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-group-input-structure
- name: Amazon EventBridge Scheduler Delete Schedule Group Output Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-group-output-structure
- name: Amazon EventBridge Scheduler Delete Schedule Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-input-structure
- name: Amazon EventBridge Scheduler Delete Schedule Output Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-delete-schedule-output-structure
- name: Amazon EventBridge Scheduler Description Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-description-structure
- name: Amazon EventBridge Scheduler Detail Type Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-detail-type-structure
- name: Amazon EventBridge Scheduler Ecs Parameters Structure
  property_count: 14
  slug: amazon-eventbridge-scheduler-ecs-parameters-structure
- name: Amazon EventBridge Scheduler Enable Ecs Managed Tags Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-enable-ecs-managed-tags-structure
- name: Amazon EventBridge Scheduler Enable Execute Command Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-enable-execute-command-structure
- name: Amazon EventBridge Scheduler End Date Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-end-date-structure
- name: Amazon EventBridge Scheduler Event Bridge Parameters Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-event-bridge-parameters-structure
- name: Amazon EventBridge Scheduler Flexible Time Window Mode Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-flexible-time-window-mode-structure
- name: Amazon EventBridge Scheduler Flexible Time Window Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-flexible-time-window-structure
- name: Amazon EventBridge Scheduler Get Schedule Group Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-get-schedule-group-input-structure
- name: Amazon EventBridge Scheduler Get Schedule Group Output Structure
  property_count: 5
  slug: amazon-eventbridge-scheduler-get-schedule-group-output-structure
- name: Amazon EventBridge Scheduler Get Schedule Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-get-schedule-input-structure
- name: Amazon EventBridge Scheduler Get Schedule Output Structure
  property_count: 15
  slug: amazon-eventbridge-scheduler-get-schedule-output-structure
- name: Amazon EventBridge Scheduler Group Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-group-structure
- name: Amazon EventBridge Scheduler Internal Server Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-internal-server-exception-structure
- name: Amazon EventBridge Scheduler Kinesis Parameters Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-kinesis-parameters-structure
- name: Amazon EventBridge Scheduler Kms Key Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-kms-key-arn-structure
- name: Amazon EventBridge Scheduler Last Modification Date Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-last-modification-date-structure
- name: Amazon EventBridge Scheduler Launch Type Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-launch-type-structure
- name: Amazon EventBridge Scheduler List Schedule Groups Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-schedule-groups-input-structure
- name: Amazon EventBridge Scheduler List Schedule Groups Output Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-list-schedule-groups-output-structure
- name: Amazon EventBridge Scheduler List Schedules Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-schedules-input-structure
- name: Amazon EventBridge Scheduler List Schedules Output Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-list-schedules-output-structure
- name: Amazon EventBridge Scheduler List Tags For Resource Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-input-structure
- name: Amazon EventBridge Scheduler List Tags For Resource Output Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-list-tags-for-resource-output-structure
- name: Amazon EventBridge Scheduler Max Results Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-max-results-structure
- name: Amazon EventBridge Scheduler Maximum Event Age In Seconds Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-event-age-in-seconds-structure
- name: Amazon EventBridge Scheduler Maximum Retry Attempts Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-retry-attempts-structure
- name: Amazon EventBridge Scheduler Maximum Window In Minutes Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-maximum-window-in-minutes-structure
- name: Amazon EventBridge Scheduler Message Group Id Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-message-group-id-structure
- name: Amazon EventBridge Scheduler Name Prefix Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-name-prefix-structure
- name: Amazon EventBridge Scheduler Name Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-name-structure
- name: Amazon EventBridge Scheduler Network Configuration Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-network-configuration-structure
- name: Amazon EventBridge Scheduler Next Token Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-next-token-structure
- name: Amazon EventBridge Scheduler Placement Constraint Expression Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraint-expression-structure
- name: Amazon EventBridge Scheduler Placement Constraint Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-placement-constraint-structure
- name: Amazon EventBridge Scheduler Placement Constraint Type Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraint-type-structure
- name: Amazon EventBridge Scheduler Placement Constraints Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-constraints-structure
- name: Amazon EventBridge Scheduler Placement Strategies Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategies-structure
- name: Amazon EventBridge Scheduler Placement Strategy Field Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategy-field-structure
- name: Amazon EventBridge Scheduler Placement Strategy Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-placement-strategy-structure
- name: Amazon EventBridge Scheduler Placement Strategy Type Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-placement-strategy-type-structure
- name: Amazon EventBridge Scheduler Platform Version Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-platform-version-structure
- name: Amazon EventBridge Scheduler Propagate Tags Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-propagate-tags-structure
- name: Amazon EventBridge Scheduler Reference Id Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-reference-id-structure
- name: Amazon EventBridge Scheduler Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-resource-not-found-exception-structure
- name: Amazon EventBridge Scheduler Retry Policy Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-retry-policy-structure
- name: Amazon EventBridge Scheduler Role Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-role-arn-structure
- name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameter List Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-list-structure
- name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameter Name Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-name-structure
- name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameter Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-structure
- name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameter Value Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameter-value-structure
- name: Amazon EventBridge Scheduler Sage Maker Pipeline Parameters Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-sage-maker-pipeline-parameters-structure
- name: Amazon EventBridge Scheduler Schedule Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-arn-structure
- name: Amazon EventBridge Scheduler Schedule Expression Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-expression-structure
- name: Amazon EventBridge Scheduler Schedule Expression Timezone Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-expression-timezone-structure
- name: Amazon EventBridge Scheduler Schedule Group Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-arn-structure
- name: Amazon EventBridge Scheduler Schedule Group List Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-list-structure
- name: Amazon EventBridge Scheduler Schedule Group Name Prefix Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-name-prefix-structure
- name: Amazon EventBridge Scheduler Schedule Group Name Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-name-structure
- name: Amazon EventBridge Scheduler Schedule Group State Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-group-state-structure
- name: Amazon EventBridge Scheduler Schedule Group Summary Structure
  property_count: 5
  slug: amazon-eventbridge-scheduler-schedule-group-summary-structure
- name: Amazon EventBridge Scheduler Schedule List Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-list-structure
- name: Amazon EventBridge Scheduler Schedule State Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-schedule-state-structure
- name: Amazon EventBridge Scheduler Schedule Summary Structure
  property_count: 7
  slug: amazon-eventbridge-scheduler-schedule-summary-structure
- name: Amazon EventBridge Scheduler Security Group Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-security-group-structure
- name: Amazon EventBridge Scheduler Security Groups Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-security-groups-structure
- name: Amazon EventBridge Scheduler Service Quota Exceeded Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-service-quota-exceeded-exception-structure
- name: Amazon EventBridge Scheduler Source Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-source-structure
- name: Amazon EventBridge Scheduler Sqs Parameters Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-sqs-parameters-structure
- name: Amazon EventBridge Scheduler Start Date Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-start-date-structure
- name: Amazon EventBridge Scheduler Subnet Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-subnet-structure
- name: Amazon EventBridge Scheduler Subnets Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-subnets-structure
- name: Amazon EventBridge Scheduler Tag Key List Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-key-list-structure
- name: Amazon EventBridge Scheduler Tag Key Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-key-structure
- name: Amazon EventBridge Scheduler Tag List Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-list-structure
- name: Amazon EventBridge Scheduler Tag Map Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-map-structure
- name: Amazon EventBridge Scheduler Tag Resource Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-resource-arn-structure
- name: Amazon EventBridge Scheduler Tag Resource Input Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-tag-resource-input-structure
- name: Amazon EventBridge Scheduler Tag Resource Output Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-resource-output-structure
- name: Amazon EventBridge Scheduler Tag Structure
  property_count: 2
  slug: amazon-eventbridge-scheduler-tag-structure
- name: Amazon EventBridge Scheduler Tag Value Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tag-value-structure
- name: Amazon EventBridge Scheduler Tags Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-tags-structure
- name: Amazon EventBridge Scheduler Target Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-arn-structure
- name: Amazon EventBridge Scheduler Target Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-input-structure
- name: Amazon EventBridge Scheduler Target Partition Key Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-target-partition-key-structure
- name: Amazon EventBridge Scheduler Target Structure
  property_count: 10
  slug: amazon-eventbridge-scheduler-target-structure
- name: Amazon EventBridge Scheduler Target Summary Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-target-summary-structure
- name: Amazon EventBridge Scheduler Task Count Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-task-count-structure
- name: Amazon EventBridge Scheduler Task Definition Arn Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-task-definition-arn-structure
- name: Amazon EventBridge Scheduler Throttling Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-throttling-exception-structure
- name: Amazon EventBridge Scheduler Untag Resource Input Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-untag-resource-input-structure
- name: Amazon EventBridge Scheduler Untag Resource Output Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-untag-resource-output-structure
- name: Amazon EventBridge Scheduler Update Schedule Input Structure
  property_count: 12
  slug: amazon-eventbridge-scheduler-update-schedule-input-structure
- name: Amazon EventBridge Scheduler Update Schedule Output Structure
  property_count: 1
  slug: amazon-eventbridge-scheduler-update-schedule-output-structure
- name: Amazon EventBridge Scheduler Validation Exception Structure
  property_count: 0
  slug: amazon-eventbridge-scheduler-validation-exception-structure
jsonld:
- class_count: 44
  name: Amazon Eventbridge Scheduler Context
  property_count: 54
  slug: amazon-eventbridge-scheduler-context
layout: provider
modified: '2026-09-16'
name: Amazon EventBridge Scheduler
nav: Providers
network: true
overview: 'Amazon EventBridge Scheduler is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Schedule Groups API, Schedules API, and Tags API. Tagged areas include Amazon Web Services, Cron, Event-Driven, Scheduling, and Serverless.


  The Amazon EventBridge Scheduler catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EventBridge Scheduler''s developer surface includes API reference, getting-started guide, authentication, developer portal, documentation, engineering blog, developer console, and 56 more developer resources.'
plans:
- name: Amazon EventBridge Scheduler Plans Pricing
  plan_count: 12
  slug: amazon-eventbridge-scheduler-plans-pricing
- name: Amazon EventBridge Scheduler Price Estimates
  plan_count: 0
  slug: amazon-eventbridge-scheduler-price-estimates
random_paper: 22
rate_limits:
- limit_count: 9
  name: Amazon EventBridge Scheduler Rate Limits
  slug: amazon-eventbridge-scheduler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EventBridge Scheduler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-eventbridge-scheduler-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon EventBridge Scheduler API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: amazon-eventbridge-scheduler-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon EventBridge Scheduler API Rules
  rule_count: 24
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 13
  slug: amazon-eventbridge-scheduler-spectral-rules
score:
  band: exemplar
  composite: 75.7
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
    base: 73.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.74
  coverage:
    artifact_dirs: 43
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 70.9
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
screenshot: https://apis.io/screenshots/amazon-eventbridge-scheduler/amazon-eventbridge-scheduler-2026-06-20T171646.png
security:
- kind: authentication
  name: Amazon EventBridge Scheduler Authentication
  slug: amazon-eventbridge-scheduler-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EventBridge Scheduler Domain Security
  slug: amazon-eventbridge-scheduler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EventBridge Scheduler Vulnerability Disclosure
  slug: amazon-eventbridge-scheduler-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EventBridge Scheduler Trust Center
  slug: amazon-eventbridge-scheduler-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-eventbridge-scheduler
tags:
- Amazon Web Services
- Cron
- Event-Driven
- Scheduling
- Serverless
use_cases:
- description: Schedule periodic data processing and ETL batch jobs
  name: Batch Job Scheduling
- description: Automatically generate and deliver reports on a schedule
  name: Report Generation
- description: Schedule automatic cleanup of temporary resources and old data
  name: Resource Cleanup
- description: Send scheduled notifications and reminders to users
  name: Reminder Notifications
website: https://aws.amazon.com/eventbridge/scheduler/
---
