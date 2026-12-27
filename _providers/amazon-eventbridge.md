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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Amazon EventBridge Agentic Access
  operation_count: 57
  slug: amazon-eventbridge-agentic-access
  summary_line: 57 operations · 44 acting · 1 human-in-the-loop
api_count: 12
apis:
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: Operations for managing event archives.
  name: Amazon EventBridge Archives API
  phrasing_intents:
  - id: CreateArchive
    intent: Create an archive of events
    question: How do I archive events from a source event bus?
  - id: DeleteArchive
    intent: Delete an archive
    question: How do I delete an event archive?
  - id: DescribeArchive
    intent: Get details of an archive
    question: What are the settings of a given archive?
  - id: ListArchives
    intent: List event archives
    question: Which archives do I have?
  - id: UpdateArchive
    intent: Update an archive's settings
    question: How do I change the retention days of an existing archive?
  phrasing_ops: 5
  slug: amazon-eventbridge-archives-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: Operations for managing event buses.
  name: Amazon EventBridge Event Buses API
  phrasing_intents:
  - id: ListEventBuses
    intent: List event buses in my account
    question: Which event buses exist in my account?
  - id: CreateEventBus
    intent: Create an event bus
    question: How do I create a custom event bus to receive my own events?
  - id: DeleteEventBus
    intent: Delete an event bus
    question: How do I delete a custom event bus I no longer need?
  - id: DescribeEventBus
    intent: Describe an event bus
    question: What are the details of a particular event bus?
  phrasing_ops: 4
  slug: amazon-eventbridge-event-buses-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: Operations for putting events to EventBridge.
  name: Amazon EventBridge Events API
  phrasing_intents:
  - id: PutEvents
    intent: Send custom events to EventBridge
    question: How do I send my own custom events into EventBridge so rules can match them?
  phrasing_ops: 1
  slug: amazon-eventbridge-events-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EventBridge rules.
  name: Amazon EventBridge Rules API
  phrasing_intents:
  - id: DeleteRule
    intent: Delete an EventBridge rule
    question: How do I delete an EventBridge rule?
  - id: DescribeRule
    intent: Describe an EventBridge rule
    question: What is the schedule and state of a particular rule?
  - id: DisableRule
    intent: Disable an EventBridge rule
    question: How do I stop a scheduled rule from matching events?
  - id: EnableRule
    intent: Enable an EventBridge rule
    question: How do I re-enable a disabled rule?
  - id: ListRules
    intent: List EventBridge rules
    question: Which EventBridge rules do I have?
  - id: PutRule
    intent: Create or update an EventBridge rule
    question: How do I create a scheduled rule that runs on a cron schedule?
  phrasing_ops: 6
  slug: amazon-eventbridge-rules-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: Operations for managing rule targets.
  name: Amazon EventBridge Targets API
  phrasing_intents:
  - id: ListTargetsByRule
    intent: List the targets of an EventBridge rule
    question: Which targets are attached to a particular EventBridge rule?
  - id: PutTargets
    intent: Add or update targets on an EventBridge rule
    question: How do I make a rule invoke a new target when it fires?
  - id: RemoveTargets
    intent: Remove targets from an EventBridge rule
    question: How do I stop a rule from invoking certain targets?
  phrasing_ops: 3
  slug: amazon-eventbridge-targets-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Api Destination API from Amazon EventBridge — 5 operation(s) for eventbridge api destination.
  name: Amazon EventBridge Eventbridge Api Destination API
  phrasing_intents:
  - id: CreateApiDestination
    intent: Create an HTTP target for events
    question: How do I create an API destination so EventBridge can send events to my own HTTP endpoint?
  - id: DeleteApiDestination
    intent: Delete an API destination
    question: How do I remove an API destination I no longer use?
  - id: DescribeApiDestination
    intent: Describe an API destination
    question: What endpoint and method does a given API destination use?
  - id: ListApiDestinations
    intent: List API destinations
    question: Which API destinations exist in my account?
  - id: UpdateApiDestination
    intent: Update an API destination
    question: How do I change the endpoint or rate limit of an existing API destination?
  phrasing_ops: 5
  slug: amazon-eventbridge-api-destination-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Connection API from Amazon EventBridge — 5 operation(s) for eventbridge connection.
  name: Amazon EventBridge Eventbridge Connection API
  phrasing_intents:
  - id: CreateConnection
    intent: Create a connection to an API destination
    question: How do I authorize EventBridge to call an HTTP endpoint by creating a connection?
  - id: DeleteConnection
    intent: Delete a connection
    question: How do I remove a connection I no longer need?
  - id: DescribeConnection
    intent: Describe a connection
    question: What authorization type and state is a connection using?
  - id: ListConnections
    intent: List connections
    question: Which connections exist in my account?
  - id: UpdateConnection
    intent: Update a connection's settings
    question: How do I change the authorization parameters of an existing connection?
  phrasing_ops: 5
  slug: amazon-eventbridge-connection-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Endpoint API from Amazon EventBridge — 5 operation(s) for eventbridge endpoint.
  name: Amazon EventBridge Eventbridge Endpoint API
  phrasing_intents:
  - id: CreateEndpoint
    intent: Create a global endpoint
    question: How do I make my application regional-fault tolerant with a global endpoint?
  - id: DeleteEndpoint
    intent: Delete a global endpoint
    question: How do I remove a global endpoint I no longer need?
  - id: DescribeEndpoint
    intent: Describe a global endpoint
    question: What routing and replication settings does a global endpoint have?
  - id: ListEndpoints
    intent: List global endpoints
    question: Which global endpoints exist in my account?
  - id: UpdateEndpoint
    intent: Update a global endpoint
    question: How do I change the routing config of an existing global endpoint?
  phrasing_ops: 5
  slug: amazon-eventbridge-endpoint-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Event Bus API from Amazon EventBridge — 4 operation(s) for eventbridge event bus.
  name: Amazon EventBridge Eventbridge Event Bus API
  phrasing_intents:
  - id: CreateEventBus
    intent: Create a custom or partner event bus
    question: How do I create a custom event bus to receive events from my own applications?
  - id: DeleteEventBus
    intent: Delete a custom or partner event bus
    question: How do I delete a custom event bus I no longer need?
  - id: DescribeEventBus
    intent: Describe an event bus
    question: What is the state and policy of my default event bus?
  - id: UpdateEventBus
    intent: Update an event bus's settings
    question: How do I change the description of an existing event bus?
  phrasing_ops: 4
  slug: amazon-eventbridge-event-bus-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Operations API from Amazon EventBridge — 14 operation(s) for eventbridge operations.
  name: Amazon EventBridge Eventbridge Operations API
  phrasing_intents:
  - id: ActivateEventSource
    intent: Reactivate a deactivated partner event source
    question: How do I turn a partner event source back on after deactivating it?
  - id: DeactivateEventSource
    intent: Temporarily stop receiving partner events
    question: How do I pause a partner event source so I stop getting its events?
  - id: DeauthorizeConnection
    intent: Remove authorization from a connection
    question: How do I clear the secret from a connection so I can reuse it?
  - id: DescribeEventSource
    intent: Describe a partner event source
    question: What details are available for a partner event source shared with my account?
  - id: ListEventSources
    intent: List partner event sources shared with me
    question: Which partner event sources have been shared with my account?
  - id: ListPartnerEventSourceAccounts
    intent: List accounts a partner event source is associated with
    question: Which AWS account IDs is a given partner event source name associated with?
  - id: ListRuleNamesByTarget
    intent: Find rules that invoke a target
    question: Which EventBridge rules can invoke a given target?
  - id: ListTagsForResource
    intent: List tags on an EventBridge resource
    question: What tags are attached to an EventBridge rule or event bus?
  phrasing_ops: 14
  slug: amazon-eventbridge-operations-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Partner Event Source API from Amazon EventBridge — 4 operation(s) for eventbridge partner event source.
  name: Amazon EventBridge Eventbridge Partner Event Source API
  phrasing_intents:
  - id: CreatePartnerEventSource
    intent: Create a partner event source
    question: How does a SaaS partner create an event source for sharing events with AWS customers?
  - id: DeletePartnerEventSource
    intent: Delete a partner event source
    question: What happens to the partner event bus when its event source is deleted?
  - id: DescribePartnerEventSource
    intent: Describe a partner event source
    question: What details are stored for a partner event source I created?
  - id: ListPartnerEventSources
    intent: List partner event sources
    question: Which partner event sources have I created?
  phrasing_ops: 4
  slug: amazon-eventbridge-partner-event-source-api
- baseURL: https://events.amazonaws.com
  baseurl_source: declared
  description: The Eventbridge Replay API from Amazon EventBridge — 4 operation(s) for eventbridge replay.
  name: Amazon EventBridge Eventbridge Replay API
  phrasing_intents:
  - id: CancelReplay
    intent: Cancel a replay
    question: How do I stop a replay that's still running?
  - id: DescribeReplay
    intent: Get a replay's progress
    question: Has my replay caught up to the event time?
  - id: ListReplays
    intent: List replays
    question: Which replays have I started?
  - id: StartReplay
    intent: Replay events from an archive
    question: How do I replay events from an archive into a destination?
  phrasing_ops: 4
  slug: amazon-eventbridge-replay-api
arazzos:
- description: Create a bus, resolve its ARN, then archive matching events from it.
  name: Amazon EventBridge Archive Event Bus
  slug: amazon-eventbridge-archive-event-bus-workflow
- description: List event buses, list a bus's rules, then describe a chosen rule.
  name: Amazon EventBridge Audit Bus Rules
  slug: amazon-eventbridge-audit-bus-rules-workflow
- description: Create an event archive, then list archives to confirm it exists.
  name: Amazon EventBridge Create and Verify Archive
  slug: amazon-eventbridge-create-and-verify-archive-workflow
- description: Create a rule on an existing event bus, attach targets, and verify them.
  name: Amazon EventBridge Create Rule with Targets
  slug: amazon-eventbridge-create-rule-with-targets-workflow
- description: List a rule's targets, remove them, then delete the rule cleanly.
  name: Amazon EventBridge Decommission Rule
  slug: amazon-eventbridge-decommission-rule-workflow
- description: Describe a rule's configuration, then list the targets attached to it.
  name: Amazon EventBridge Inspect Rule and Targets
  slug: amazon-eventbridge-inspect-rule-and-targets-workflow
- description: Stand up a custom event bus, attach a rule, wire targets, and confirm the wiring.
  name: Amazon EventBridge Provision Event Bus Routing
  slug: amazon-eventbridge-provision-event-bus-routing-workflow
- description: Create a rule, attach a target, then publish a matching event onto the bus.
  name: Amazon EventBridge Route and Emit Event
  slug: amazon-eventbridge-route-and-emit-event-workflow
- description: Inspect a bus's rules, delete a rule, then delete the custom event bus.
  name: Amazon EventBridge Teardown Event Bus
  slug: amazon-eventbridge-teardown-event-bus-workflow
artifact_total: 189
asyncapis:
- description: Amazon EventBridge delivers events from event sources to targets based on rules you define. This AsyncAPI specification documents the event channels and message schemas for events delivered by EventBr
  name: Amazon EventBridge Event Delivery
  slug: amazon-eventbridge-asyncapi
collections:
- collection_type: postman
  name: Amazon EventBridge API
  slug: postman-amazon-eventbridge
- collection_type: open
  name: Amazon EventBridge Archives API
  slug: open-amazon-eventbridge-archives-api
- collection_type: open
  name: Amazon EventBridge Archives Event Buses API
  slug: open-amazon-eventbridge-event-buses-api
- collection_type: open
  name: Amazon EventBridge Archives Events API
  slug: open-amazon-eventbridge-events-api
- collection_type: open
  name: Amazon EventBridge Archives Rules API
  slug: open-amazon-eventbridge-rules-api
- collection_type: open
  name: Amazon EventBridge Archives Targets API
  slug: open-amazon-eventbridge-targets-api
- collection_type: open
  name: Amazon EventBridge API
  slug: open-amazon-eventbridge
common:
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/rules/amazon-eventbridge-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/rules/amazon-eventbridge-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/rules/amazon-eventbridge-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/rules/amazon-eventbridge-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-eventbridge-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/vocabulary/amazon-eventbridge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eventbridge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/data-model/amazon-eventbridge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-eventbridge-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge/cli/amazon-eventbridge-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-eventbridge-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/conventions/amazon-eventbridge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-eventbridge-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/lifecycle/amazon-eventbridge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-eventbridge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/errors/amazon-eventbridge-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-eventbridge-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/errors/amazon-eventbridge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-eventbridge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/conformance/amazon-eventbridge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-eventbridge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge/llms/amazon-eventbridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-eventbridge-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge/mcp/amazon-eventbridge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-eventbridge-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge/mcp/amazon-eventbridge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-eventbridge-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/well-known/amazon-eventbridge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eventbridge-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/well-known/amazon-eventbridge-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-eventbridge-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge/well-known/amazon-eventbridge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-eventbridge-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge/hosts/amazon-eventbridge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-eventbridge-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge/integrations/amazon-eventbridge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-eventbridge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge/vendors/amazon-eventbridge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-eventbridge-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge/packages/amazon-eventbridge-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-eventbridge-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-eventbridge/packages/amazon-eventbridge-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-eventbridge-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/events/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge/plans/amazon-eventbridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-eventbridge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-eventbridge/rate-limits/amazon-eventbridge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-eventbridge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge/finops/amazon-eventbridge-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-eventbridge-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/eventbridge/
- group: agent
  href: https://artifacts.apis.io/amazon-eventbridge/agentic-access/amazon-eventbridge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-eventbridge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/security/amazon-eventbridge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-eventbridge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/security/amazon-eventbridge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-eventbridge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/security/amazon-eventbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-eventbridge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-eventbridge/authentication/amazon-eventbridge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-eventbridge-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-eventbridge/overview
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-archive-event-bus-workflow.yml
  title: Amazon EventBridge Archive Event Bus
  type: Arazzo
  url: arazzo/amazon-eventbridge-archive-event-bus-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-audit-bus-rules-workflow.yml
  title: Amazon EventBridge Audit Bus Rules
  type: Arazzo
  url: arazzo/amazon-eventbridge-audit-bus-rules-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-create-and-verify-archive-workflow.yml
  title: Amazon EventBridge Create and Verify Archive
  type: Arazzo
  url: arazzo/amazon-eventbridge-create-and-verify-archive-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-create-rule-with-targets-workflow.yml
  title: Amazon EventBridge Create Rule with Targets
  type: Arazzo
  url: arazzo/amazon-eventbridge-create-rule-with-targets-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-decommission-rule-workflow.yml
  title: Amazon EventBridge Decommission Rule
  type: Arazzo
  url: arazzo/amazon-eventbridge-decommission-rule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-inspect-rule-and-targets-workflow.yml
  title: Amazon EventBridge Inspect Rule and Targets
  type: Arazzo
  url: arazzo/amazon-eventbridge-inspect-rule-and-targets-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-provision-event-bus-routing-workflow.yml
  title: Amazon EventBridge Provision Event Bus Routing
  type: Arazzo
  url: arazzo/amazon-eventbridge-provision-event-bus-routing-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-route-and-emit-event-workflow.yml
  title: Amazon EventBridge Route and Emit Event
  type: Arazzo
  url: arazzo/amazon-eventbridge-route-and-emit-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/arazzo/amazon-eventbridge-teardown-event-bus-workflow.yml
  title: Amazon EventBridge Teardown Event Bus
  type: Arazzo
  url: arazzo/amazon-eventbridge-teardown-event-bus-workflow.yml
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
  url: https://console.aws.amazon.com/events/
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
  href: https://artifacts.apis.io/amazon-eventbridge/rules/amazon-eventbridge-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-eventbridge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-eventbridge/vocabulary/amazon-eventbridge-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-eventbridge-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-eventbridge/terms/amazon-eventbridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-eventbridge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge/privacy/amazon-eventbridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-eventbridge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-eventbridge/compliance/amazon-eventbridge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-eventbridge-compliance.yml
created: '2024-01-15'
description: Amazon EventBridge is a serverless event bus service that makes it easy to connect your applications with data from a variety of sources. EventBridge delivers a stream of real-time data from your own applications, SaaS applications, and AWS services and routes that data to targets such as Lambda, SNS, SQS, and more.
examples:
- key_count: 5
  name: Amazon EventBridge Create Archive Request Example
  slug: amazon-eventbridge-create-archive-request-example
- key_count: 3
  name: Amazon EventBridge Create Archive Response Example
  slug: amazon-eventbridge-create-archive-response-example
- key_count: 3
  name: Amazon EventBridge Create Event Bus Request Example
  slug: amazon-eventbridge-create-event-bus-request-example
- key_count: 1
  name: Amazon EventBridge Create Event Bus Response Example
  slug: amazon-eventbridge-create-event-bus-response-example
- key_count: 1
  name: Amazon EventBridge Delete Event Bus Request Example
  slug: amazon-eventbridge-delete-event-bus-request-example
- key_count: 3
  name: Amazon EventBridge Delete Rule Request Example
  slug: amazon-eventbridge-delete-rule-request-example
- key_count: 1
  name: Amazon EventBridge Describe Event Bus Request Example
  slug: amazon-eventbridge-describe-event-bus-request-example
- key_count: 3
  name: Amazon EventBridge Describe Event Bus Response Example
  slug: amazon-eventbridge-describe-event-bus-response-example
- key_count: 2
  name: Amazon EventBridge Describe Rule Request Example
  slug: amazon-eventbridge-describe-rule-request-example
- key_count: 8
  name: Amazon EventBridge Describe Rule Response Example
  slug: amazon-eventbridge-describe-rule-response-example
- key_count: 3
  name: Amazon EventBridge Event Bus Example
  slug: amazon-eventbridge-event-bus-example
- key_count: 9
  name: Amazon EventBridge Event Example
  slug: amazon-eventbridge-event-example
- key_count: 5
  name: Amazon EventBridge List Archives Request Example
  slug: amazon-eventbridge-list-archives-request-example
- key_count: 2
  name: Amazon EventBridge List Archives Response Example
  slug: amazon-eventbridge-list-archives-response-example
- key_count: 3
  name: Amazon EventBridge List Event Buses Request Example
  slug: amazon-eventbridge-list-event-buses-request-example
- key_count: 2
  name: Amazon EventBridge List Event Buses Response Example
  slug: amazon-eventbridge-list-event-buses-response-example
- key_count: 4
  name: Amazon EventBridge List Rules Request Example
  slug: amazon-eventbridge-list-rules-request-example
- key_count: 2
  name: Amazon EventBridge List Rules Response Example
  slug: amazon-eventbridge-list-rules-response-example
- key_count: 4
  name: Amazon EventBridge List Targets By Rule Request Example
  slug: amazon-eventbridge-list-targets-by-rule-request-example
- key_count: 2
  name: Amazon EventBridge List Targets By Rule Response Example
  slug: amazon-eventbridge-list-targets-by-rule-response-example
- key_count: 1
  name: Amazon EventBridge Put Events Request Example
  slug: amazon-eventbridge-put-events-request-example
- key_count: 2
  name: Amazon EventBridge Put Events Response Example
  slug: amazon-eventbridge-put-events-response-example
- key_count: 8
  name: Amazon EventBridge Put Rule Request Example
  slug: amazon-eventbridge-put-rule-request-example
- key_count: 1
  name: Amazon EventBridge Put Rule Response Example
  slug: amazon-eventbridge-put-rule-response-example
- key_count: 3
  name: Amazon EventBridge Put Targets Request Example
  slug: amazon-eventbridge-put-targets-request-example
- key_count: 2
  name: Amazon EventBridge Put Targets Response Example
  slug: amazon-eventbridge-put-targets-response-example
- key_count: 4
  name: Amazon EventBridge Remove Targets Request Example
  slug: amazon-eventbridge-remove-targets-request-example
- key_count: 2
  name: Amazon EventBridge Remove Targets Response Example
  slug: amazon-eventbridge-remove-targets-response-example
- key_count: 8
  name: Amazon EventBridge Rule Example
  slug: amazon-eventbridge-rule-example
- key_count: 6
  name: Amazon EventBridge Target Example
  slug: amazon-eventbridge-target-example
features:
- description: Central event bus for routing events between AWS services and applications
  name: Event Bus
- description: Create rules to filter and route events to specific targets
  name: Event Rules
- description: Discover, create, and manage event schemas with code binding generation
  name: Schema Registry
- description: Receive events from SaaS partners like Zendesk, Datadog, and PagerDuty
  name: SaaS Integrations
- description: Send events to external HTTP endpoints via API Destinations
  name: API Destinations
finops:
- has_sources: true
  method: derived
  name: Amazon EventBridge Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-eventbridge-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Invoke Lambda functions in response to events
  name: AWS Lambda
- description: Fan out events to multiple subscribers via SNS topics
  name: Amazon SNS
- description: Queue events for reliable processing with SQS
  name: Amazon SQS
- description: Start state machine executions in response to events
  name: AWS Step Functions
- description: Receive Zendesk support ticket and activity events
  name: Zendesk
json_schemas:
- name: CancelReplayResponse
  property_count: 3
  slug: amazon-eventbridge-cancel-replay-response
- name: CreateApiDestinationRequest
  property_count: 6
  slug: amazon-eventbridge-create-api-destination-request
- name: CreateApiDestinationResponse
  property_count: 4
  slug: amazon-eventbridge-create-api-destination-response
- name: CreateArchiveRequest
  property_count: 5
  slug: amazon-eventbridge-create-archive-request
- name: CreateArchiveResponse
  property_count: 3
  slug: amazon-eventbridge-create-archive-response
- name: CreateConnectionRequest
  property_count: 6
  slug: amazon-eventbridge-create-connection-request
- name: CreateEndpointRequest
  property_count: 6
  slug: amazon-eventbridge-create-endpoint-request
- name: CreateEndpointResponse
  property_count: 7
  slug: amazon-eventbridge-create-endpoint-response
- name: CreateEventBusRequest
  property_count: 3
  slug: amazon-eventbridge-create-event-bus-request
- name: CreateEventBusResponse
  property_count: 1
  slug: amazon-eventbridge-create-event-bus-response
- name: CreatePartnerEventSourceRequest
  property_count: 2
  slug: amazon-eventbridge-create-partner-event-source-request
- name: DeauthorizeConnectionResponse
  property_count: 5
  slug: amazon-eventbridge-deauthorize-connection-response
- name: DeleteConnectionResponse
  property_count: 5
  slug: amazon-eventbridge-delete-connection-response
- name: DeleteEventBusRequest
  property_count: 1
  slug: amazon-eventbridge-delete-event-bus-request
- name: DeletePartnerEventSourceRequest
  property_count: 2
  slug: amazon-eventbridge-delete-partner-event-source-request
- name: DeleteRuleRequest
  property_count: 3
  slug: amazon-eventbridge-delete-rule-request
- name: DescribeApiDestinationResponse
  property_count: 10
  slug: amazon-eventbridge-describe-api-destination-response
- name: DescribeConnectionResponse
  property_count: 13
  slug: amazon-eventbridge-describe-connection-response
- name: DescribeEndpointResponse
  property_count: 13
  slug: amazon-eventbridge-describe-endpoint-response
- name: DescribeEventBusRequest
  property_count: 1
  slug: amazon-eventbridge-describe-event-bus-request
- name: DescribeEventBusResponse
  property_count: 3
  slug: amazon-eventbridge-describe-event-bus-response
- name: DescribeEventSourceResponse
  property_count: 6
  slug: amazon-eventbridge-describe-event-source-response
- name: DescribePartnerEventSourceRequest
  property_count: 1
  slug: amazon-eventbridge-describe-partner-event-source-request
- name: DescribePartnerEventSourceResponse
  property_count: 2
  slug: amazon-eventbridge-describe-partner-event-source-response
- name: DescribeReplayResponse
  property_count: 12
  slug: amazon-eventbridge-describe-replay-response
- name: DescribeRuleRequest
  property_count: 2
  slug: amazon-eventbridge-describe-rule-request
- name: DescribeRuleResponse
  property_count: 8
  slug: amazon-eventbridge-describe-rule-response
- name: EventBus
  property_count: 3
  slug: amazon-eventbridge-event-bus
- name: Amazon EventBridge Event
  property_count: 9
  slug: amazon-eventbridge-event
- name: ListApiDestinationsRequest
  property_count: 4
  slug: amazon-eventbridge-list-api-destinations-request
- name: ListApiDestinationsResponse
  property_count: 2
  slug: amazon-eventbridge-list-api-destinations-response
- name: ListArchivesRequest
  property_count: 5
  slug: amazon-eventbridge-list-archives-request
- name: ListArchivesResponse
  property_count: 2
  slug: amazon-eventbridge-list-archives-response
- name: ListConnectionsRequest
  property_count: 4
  slug: amazon-eventbridge-list-connections-request
- name: ListEndpointsRequest
  property_count: 4
  slug: amazon-eventbridge-list-endpoints-request
- name: ListEventBusesRequest
  property_count: 3
  slug: amazon-eventbridge-list-event-buses-request
- name: ListEventBusesResponse
  property_count: 2
  slug: amazon-eventbridge-list-event-buses-response
- name: ListEventSourcesRequest
  property_count: 3
  slug: amazon-eventbridge-list-event-sources-request
- name: ListPartnerEventSourceAccountsRequest
  property_count: 3
  slug: amazon-eventbridge-list-partner-event-source-accounts-request
- name: ListPartnerEventSourcesRequest
  property_count: 3
  slug: amazon-eventbridge-list-partner-event-sources-request
- name: ListPartnerEventSourcesResponse
  property_count: 2
  slug: amazon-eventbridge-list-partner-event-sources-response
- name: ListReplaysRequest
  property_count: 5
  slug: amazon-eventbridge-list-replays-request
- name: ListReplaysResponse
  property_count: 2
  slug: amazon-eventbridge-list-replays-response
- name: ListRuleNamesByTargetRequest
  property_count: 4
  slug: amazon-eventbridge-list-rule-names-by-target-request
- name: ListRulesRequest
  property_count: 4
  slug: amazon-eventbridge-list-rules-request
- name: ListRulesResponse
  property_count: 2
  slug: amazon-eventbridge-list-rules-response
- name: ListTargetsByRuleRequest
  property_count: 4
  slug: amazon-eventbridge-list-targets-by-rule-request
- name: ListTargetsByRuleResponse
  property_count: 2
  slug: amazon-eventbridge-list-targets-by-rule-response
- name: PutEventsRequest
  property_count: 1
  slug: amazon-eventbridge-put-events-request
- name: PutEventsResponse
  property_count: 2
  slug: amazon-eventbridge-put-events-response
- name: PutPermissionRequest
  property_count: 6
  slug: amazon-eventbridge-put-permission-request
- name: PutRuleRequest
  property_count: 8
  slug: amazon-eventbridge-put-rule-request
- name: PutRuleResponse
  property_count: 1
  slug: amazon-eventbridge-put-rule-response
- name: PutTargetsRequest
  property_count: 3
  slug: amazon-eventbridge-put-targets-request
- name: PutTargetsResponse
  property_count: 2
  slug: amazon-eventbridge-put-targets-response
- name: RemoveTargetsRequest
  property_count: 4
  slug: amazon-eventbridge-remove-targets-request
- name: RemoveTargetsResponse
  property_count: 2
  slug: amazon-eventbridge-remove-targets-response
- name: Rule
  property_count: 8
  slug: amazon-eventbridge-rule
- name: StartReplayRequest
  property_count: 6
  slug: amazon-eventbridge-start-replay-request
- name: StartReplayResponse
  property_count: 4
  slug: amazon-eventbridge-start-replay-response
- name: Target
  property_count: 6
  slug: amazon-eventbridge-target
- name: UpdateApiDestinationRequest
  property_count: 6
  slug: amazon-eventbridge-update-api-destination-request
- name: UpdateConnectionRequest
  property_count: 6
  slug: amazon-eventbridge-update-connection-request
- name: UpdateConnectionResponse
  property_count: 5
  slug: amazon-eventbridge-update-connection-response
- name: UpdateEndpointRequest
  property_count: 6
  slug: amazon-eventbridge-update-endpoint-request
- name: UpdateEndpointResponse
  property_count: 9
  slug: amazon-eventbridge-update-endpoint-response
- name: UpdateEventBusRequest
  property_count: 5
  slug: amazon-eventbridge-update-event-bus-request
- name: UpdateEventBusResponse
  property_count: 6
  slug: amazon-eventbridge-update-event-bus-response
json_structures:
- name: Amazon EventBridge Create Archive Request Structure
  property_count: 5
  slug: amazon-eventbridge-create-archive-request-structure
- name: Amazon EventBridge Create Archive Response Structure
  property_count: 3
  slug: amazon-eventbridge-create-archive-response-structure
- name: Amazon EventBridge Create Event Bus Request Structure
  property_count: 3
  slug: amazon-eventbridge-create-event-bus-request-structure
- name: Amazon EventBridge Create Event Bus Response Structure
  property_count: 1
  slug: amazon-eventbridge-create-event-bus-response-structure
- name: Amazon EventBridge Delete Event Bus Request Structure
  property_count: 1
  slug: amazon-eventbridge-delete-event-bus-request-structure
- name: Amazon EventBridge Delete Rule Request Structure
  property_count: 3
  slug: amazon-eventbridge-delete-rule-request-structure
- name: Amazon EventBridge Describe Event Bus Request Structure
  property_count: 1
  slug: amazon-eventbridge-describe-event-bus-request-structure
- name: Amazon EventBridge Describe Event Bus Response Structure
  property_count: 3
  slug: amazon-eventbridge-describe-event-bus-response-structure
- name: Amazon EventBridge Describe Rule Request Structure
  property_count: 2
  slug: amazon-eventbridge-describe-rule-request-structure
- name: Amazon EventBridge Describe Rule Response Structure
  property_count: 8
  slug: amazon-eventbridge-describe-rule-response-structure
- name: Amazon EventBridge Event Bus Structure
  property_count: 3
  slug: amazon-eventbridge-event-bus-structure
- name: Amazon EventBridge Event Structure
  property_count: 9
  slug: amazon-eventbridge-event-structure
- name: Amazon EventBridge List Archives Request Structure
  property_count: 5
  slug: amazon-eventbridge-list-archives-request-structure
- name: Amazon EventBridge List Archives Response Structure
  property_count: 2
  slug: amazon-eventbridge-list-archives-response-structure
- name: Amazon EventBridge List Event Buses Request Structure
  property_count: 3
  slug: amazon-eventbridge-list-event-buses-request-structure
- name: Amazon EventBridge List Event Buses Response Structure
  property_count: 2
  slug: amazon-eventbridge-list-event-buses-response-structure
- name: Amazon EventBridge List Rules Request Structure
  property_count: 4
  slug: amazon-eventbridge-list-rules-request-structure
- name: Amazon EventBridge List Rules Response Structure
  property_count: 2
  slug: amazon-eventbridge-list-rules-response-structure
- name: Amazon EventBridge List Targets By Rule Request Structure
  property_count: 4
  slug: amazon-eventbridge-list-targets-by-rule-request-structure
- name: Amazon EventBridge List Targets By Rule Response Structure
  property_count: 2
  slug: amazon-eventbridge-list-targets-by-rule-response-structure
- name: Amazon EventBridge Put Events Request Structure
  property_count: 1
  slug: amazon-eventbridge-put-events-request-structure
- name: Amazon EventBridge Put Events Response Structure
  property_count: 2
  slug: amazon-eventbridge-put-events-response-structure
- name: Amazon EventBridge Put Rule Request Structure
  property_count: 8
  slug: amazon-eventbridge-put-rule-request-structure
- name: Amazon EventBridge Put Rule Response Structure
  property_count: 1
  slug: amazon-eventbridge-put-rule-response-structure
- name: Amazon EventBridge Put Targets Request Structure
  property_count: 3
  slug: amazon-eventbridge-put-targets-request-structure
- name: Amazon EventBridge Put Targets Response Structure
  property_count: 2
  slug: amazon-eventbridge-put-targets-response-structure
- name: Amazon EventBridge Remove Targets Request Structure
  property_count: 4
  slug: amazon-eventbridge-remove-targets-request-structure
- name: Amazon EventBridge Remove Targets Response Structure
  property_count: 2
  slug: amazon-eventbridge-remove-targets-response-structure
- name: Amazon EventBridge Rule Structure
  property_count: 8
  slug: amazon-eventbridge-rule-structure
- name: Amazon EventBridge Target Structure
  property_count: 6
  slug: amazon-eventbridge-target-structure
jsonld:
- class_count: 5
  name: Amazon Eventbridge Context
  property_count: 9
  slug: amazon-eventbridge-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring OAuth; 8 tools listed.
  name: AWS MCP Server (covers Amazon EventBridge)
  slug: aws-mcp-server-covers-amazon-eventbridge
modified: '2026-09-16'
name: Amazon EventBridge
nav: Providers
network: true
overview: 'Amazon EventBridge is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Archives API, Event Buses API, Events API, and 9 more. Tagged areas include Amazon Web Services, Event Bus, Event-Driven, Event, and Integration.


  The Amazon EventBridge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Amazon EventBridge''s developer surface includes CLI, API reference, getting-started guide, authentication, developer portal, documentation, engineering blog, and 63 more developer resources.'
plans:
- name: Amazon EventBridge Plans Pricing
  plan_count: 11
  slug: amazon-eventbridge-plans-pricing
- name: Amazon EventBridge Price Estimates
  plan_count: 0
  slug: amazon-eventbridge-price-estimates
random_paper: 18
rate_limits:
- limit_count: 8
  name: Amazon EventBridge Rate Limits
  slug: amazon-eventbridge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Amazon EventBridge — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: amazon-eventbridge-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EventBridge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-eventbridge-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon EventBridge API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: amazon-eventbridge-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon EventBridge API Rules
  rule_count: 25
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 14
  slug: amazon-eventbridge-spectral-rules
score:
  band: exemplar
  composite: 79.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 75.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.07
  coverage:
    artifact_dirs: 46
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 79.6
    developer_ergonomics: 82.0
    discoverability: 91.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-eventbridge/amazon-eventbridge-2026-06-20T171644.png
security:
- kind: authentication
  name: Amazon EventBridge Authentication
  slug: amazon-eventbridge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EventBridge Domain Security
  slug: amazon-eventbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EventBridge Vulnerability Disclosure
  slug: amazon-eventbridge-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EventBridge Trust Center
  slug: amazon-eventbridge-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: archive-and-replay
  slug: amazon-eventbridge-archive-and-replay
  url: https://artifacts.apis.io/amazon-eventbridge/skills/amazon-eventbridge-archive-and-replay.md
- name: decommission-rule
  slug: amazon-eventbridge-decommission-rule
  url: https://artifacts.apis.io/amazon-eventbridge/skills/amazon-eventbridge-decommission-rule.md
- name: route-events-to-targets
  slug: amazon-eventbridge-route-events-to-targets
  url: https://artifacts.apis.io/amazon-eventbridge/skills/amazon-eventbridge-route-events-to-targets.md
slug: amazon-eventbridge
tags:
- Amazon Web Services
- Event Bus
- Event-Driven
- Event
- Integration
- Serverless
use_cases:
- description: Decouple microservices by routing events through a central event bus
  name: Microservices Decoupling
- description: React to CloudWatch alarms and AWS service events in real time
  name: Application Monitoring
- description: Receive and process events from SaaS applications without polling
  name: SaaS Event Processing
- description: Route events across AWS accounts and regions for enterprise architectures
  name: Multi-Account Event Routing
website: https://aws.amazon.com/eventbridge/
---
