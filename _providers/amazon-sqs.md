---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Amazon SQS Agentic Access
  operation_count: 23
  slug: amazon-sqs-agentic-access
  summary_line: 23 operations · 16 acting
api_count: 4
apis:
- baseURL: https://sqs.{region}.amazonaws.com/
  baseurl_source: declared
  description: Operations for sending, receiving, and deleting messages in SQS queues
  name: Amazon SQS Messages API
  phrasing_intents:
  - id: post#DeleteMessage
    intent: Delete a received message from a queue
    question: How do I remove a message from a queue after I've received it?
  - id: post#SendMessage
    intent: Send a message to a queue
    question: How do I send a text message into an Amazon SQS queue?
  - id: post#CancelMessageMoveTask
    intent: Cancel a running message move task
    question: Can I stop a message redrive task that is still running?
  - id: post#ListMessageMoveTasks
    intent: List message move tasks for a queue
    question: Which message move tasks are currently running on a dead-letter queue?
  - id: post#StartMessageMoveTask
    intent: Move messages from a dead-letter queue to another queue
    question: How do I redrive messages from a dead-letter queue back to their source queue?
  - id: post#ChangeMessageVisibility
    intent: Extend a message's visibility timeout
    question: How do I keep a received message locked from other consumers for longer?
  - id: post#ChangeMessageVisibilityBatch
    intent: Change visibility timeout for several messages at once
    question: Can I change the visibility timeout of many messages in one request?
  - id: post#ReceiveMessage
    intent: Receive messages from a queue
    question: How do I fetch the next batch of messages from a queue?
  phrasing_ops: 10
  slug: amazon-sqs-messages-api
- baseURL: https://sqs.{region}.amazonaws.com/
  baseurl_source: declared
  description: Operations for managing queue access permissions
  name: Amazon SQS Permissions API
  phrasing_intents:
  - id: post#AddPermission
    intent: Grant a principal access to a queue
    question: How do I let another AWS account read messages from my queue?
  - id: post#RemovePermission
    intent: Revoke a principal's access to a queue
    question: How do I stop a principal from accessing my queue?
  phrasing_ops: 2
  slug: amazon-sqs-permissions-api
- baseURL: https://sqs.{region}.amazonaws.com/
  baseurl_source: declared
  description: Operations for creating, managing, and deleting SQS queues
  name: Amazon SQS Queues API
  phrasing_intents:
  - id: post#CreateQueue
    intent: Create an SQS queue
    question: How do I create a new standard or FIFO queue in SQS?
  - id: post#DeleteQueue
    intent: Delete an SQS queue
    question: How do I delete an SQS queue and its messages?
  - id: post#ListQueues
    intent: List my SQS queues
    question: Which SQS queues do I have in this region?
  - id: TagQueue
    intent: Tag an SQS queue
    question: How do I add cost allocation tags to an SQS queue?
  - id: UntagQueue
    intent: Remove tags from an SQS queue
    question: How do I remove cost allocation tags from a queue?
  - id: post#PurgeQueue
    intent: Purge all messages from a queue
    question: How do I clear every message out of an SQS queue at once?
  - id: post#GetQueueAttributes
    intent: Get attributes of an SQS queue
    question: What are the attributes of a given SQS queue?
  - id: post#SetQueueAttributes
    intent: Set attributes on an SQS queue
    question: How do I change a queue's policy or retention period?
  phrasing_ops: 10
  slug: amazon-sqs-queues-api
- baseURL: https://sqs.{region}.amazonaws.com/
  baseurl_source: declared
  description: The Tags API from Amazon SQS — 1 operation(s) for tags.
  name: Amazon SQS Tags API
  phrasing_intents:
  - id: post#ListQueueTags
    intent: List cost allocation tags on a queue
    question: Which cost allocation tags are on a given SQS queue?
  phrasing_ops: 1
  slug: amazon-sqs-tags-api
artifact_total: 121
asyncapis:
- description: AsyncAPI specification for Amazon SQS event-driven messaging patterns. Amazon SQS provides reliable, highly-scalable hosted queues for storing messages as they travel between applications or microserv
  name: Amazon Simple Queue Service (SQS) Event Source Mapping
  slug: amazon-sqs-asyncapi
collections:
- collection_type: postman
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages API
  slug: postman-amazon-sqs-messages-api
- collection_type: postman
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Permissions API
  slug: postman-amazon-sqs-permissions-api
- collection_type: postman
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Queues API
  slug: postman-amazon-sqs-queues-api
- collection_type: postman
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Tags API
  slug: postman-amazon-sqs-tags-api
- collection_type: open
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages API
  slug: open-amazon-sqs-messages-api
- collection_type: open
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Permissions API
  slug: open-amazon-sqs-permissions-api
- collection_type: open
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Queues API
  slug: open-amazon-sqs-queues-api
- collection_type: open
  name: Amazon SQS Amazon Simple Queue Service (SQS) Messages Tags API
  slug: open-amazon-sqs-tags-api
- collection_type: open
  name: Amazon SQS Amazon Simple Queue Service (SQS) API
  slug: open-amazon-sqs
common:
- group: other
  href: https://artifacts.apis.io/amazon-sqs/overlays/amazon-sqs-messages-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-sqs-messages-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/rules/amazon-sqs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sqs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/rules/amazon-sqs-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sqs-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/rules/amazon-sqs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sqs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/rules/amazon-sqs-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sqs-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/json-ld/amazon-sqs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-sqs-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-sqs/vocabulary/amazon-sqs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-sqs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-sqs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/amazon-sqs/asyncapi/amazon-sqs-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/amazon-sqs-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/data-model/amazon-sqs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-sqs-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-sqs/cli/amazon-sqs-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-sqs-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/conventions/amazon-sqs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-sqs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/conventions/amazon-sqs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-sqs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/lifecycle/amazon-sqs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-sqs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/errors/amazon-sqs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-sqs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/errors/amazon-sqs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-sqs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-sqs/conformance/amazon-sqs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-sqs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-sqs/llms/amazon-sqs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-sqs-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/well-known/amazon-sqs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-sqs-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/well-known/amazon-sqs-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-sqs-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-sqs/well-known/amazon-sqs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-sqs-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-sqs/hosts/amazon-sqs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-sqs-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-sqs/integrations/amazon-sqs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amazon-sqs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-sqs/vendors/amazon-sqs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-sqs-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-sqs/packages/amazon-sqs-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-sqs-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: build
  title: ''
  type: SDKs
  url: https://github.com/aws/aws-sdk-net/tree/master/sdk/test/IntegrationTests
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: commercial
  href: https://artifacts.apis.io/amazon-sqs/plans/amazon-sqs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-sqs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-sqs/rate-limits/amazon-sqs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-sqs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sqs/finops/amazon-sqs-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-sqs-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/sqs/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-sqs/overview
- group: agent
  href: https://artifacts.apis.io/amazon-sqs/agentic-access/amazon-sqs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-sqs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/security/amazon-sqs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-sqs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/security/amazon-sqs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-sqs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/security/amazon-sqs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-sqs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sqs/authentication/amazon-sqs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-sqs-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/sqs/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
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
  url: https://console.aws.amazon.com/support/home
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: build
  title: ''
  type: CodeExamples
  url: https://docs.aws.amazon.com/code-library/latest/ug/sqs_code_examples.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/awsdocs/aws-doc-sdk-examples
- group: commercial
  href: https://artifacts.apis.io/amazon-sqs/terms/amazon-sqs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-sqs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-sqs/privacy/amazon-sqs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-sqs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-sqs/compliance/amazon-sqs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-sqs-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-sqs/eligibility/amazon-sqs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-sqs-eligibility.yml
created: '2024-01-01'
description: Amazon Simple Queue Service (Amazon SQS) is a fully managed message queuing service that lets customers send, store, and receive messages between software components at any volume. It is used by organizations to decouple microservices, distributed systems, and serverless applications, providing reliable, scalable, and secure message delivery without requiring infrastructure management.
examples:
- key_count: 4
  name: Amazon SQS Batch Result Error Entry Example
  slug: amazon-sqs-batch-result-error-entry-example
- key_count: 1
  name: Amazon SQS Cancel Message Move Task Response Example
  slug: amazon-sqs-cancel-message-move-task-response-example
- key_count: 1
  name: Amazon SQS Change Message Visibility Batch Response Example
  slug: amazon-sqs-change-message-visibility-batch-response-example
- key_count: 1
  name: Amazon SQS Create Queue Response Example
  slug: amazon-sqs-create-queue-response-example
- key_count: 1
  name: Amazon SQS Delete Message Batch Response Example
  slug: amazon-sqs-delete-message-batch-response-example
- key_count: 2
  name: Amazon SQS Error Response Example
  slug: amazon-sqs-error-response-example
- key_count: 0
  name: Amazon SQS Generic Response Example
  slug: amazon-sqs-generic-response-example
- key_count: 1
  name: Amazon SQS Get Queue Attributes Response Example
  slug: amazon-sqs-get-queue-attributes-response-example
- key_count: 1
  name: Amazon SQS Get Queue Url Response Example
  slug: amazon-sqs-get-queue-url-response-example
- key_count: 1
  name: Amazon SQS List Dead Letter Source Queues Response Example
  slug: amazon-sqs-list-dead-letter-source-queues-response-example
- key_count: 1
  name: Amazon SQS List Message Move Tasks Response Example
  slug: amazon-sqs-list-message-move-tasks-response-example
- key_count: 1
  name: Amazon SQS List Queue Tags Response Example
  slug: amazon-sqs-list-queue-tags-response-example
- key_count: 1
  name: Amazon SQS List Queues Response Example
  slug: amazon-sqs-list-queues-response-example
- key_count: 6
  name: Amazon SQS Message Example
  slug: amazon-sqs-message-example
- key_count: 1
  name: Amazon SQS Receive Message Response Example
  slug: amazon-sqs-receive-message-response-example
- key_count: 1
  name: Amazon SQS Response Metadata Example
  slug: amazon-sqs-response-metadata-example
- key_count: 1
  name: Amazon SQS Send Message Batch Response Example
  slug: amazon-sqs-send-message-batch-response-example
- key_count: 1
  name: Amazon SQS Send Message Response Example
  slug: amazon-sqs-send-message-response-example
- key_count: 1
  name: Amazon SQS Start Message Move Task Response Example
  slug: amazon-sqs-start-message-move-task-response-example
features:
- description: Maximum throughput, best-effort ordering, and at-least-once delivery for high-volume messaging workloads.
  name: Standard Queues
- description: Exactly-once processing and strict ordering guarantees for applications requiring message sequence preservation.
  name: FIFO Queues
- description: Automatic routing of failed messages to dead-letter queues for debugging and reprocessing.
  name: Dead-Letter Queues
- description: Bulk movement of messages between queues for reprocessing dead-letter queue contents.
  name: Message Move Tasks
- description: Automatic encryption of messages at rest using AWS KMS keys for data protection.
  name: Server-Side Encryption
- description: Reduced API costs and latency by allowing consumers to wait for messages to arrive before responding.
  name: Long Polling
finops:
- has_sources: true
  method: derived
  name: Amazon SQS Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-sqs-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Automatically invoke Lambda functions when messages arrive in SQS queues for serverless processing.
  name: AWS Lambda
- description: Fan out SNS notifications to multiple SQS queues for parallel processing of published messages.
  name: Amazon SNS
- description: Route events from EventBridge to SQS queues for reliable event-driven architectures.
  name: Amazon EventBridge
- description: Provision and manage SQS queues as infrastructure-as-code using CloudFormation templates.
  name: AWS CloudFormation
- description: Create and manage SQS resources using HashiCorp Terraform infrastructure-as-code provider.
  name: Terraform
json_schemas:
- name: AddPermissionRequest
  property_count: 4
  slug: amazon-sqs-add-permission-request
- name: BatchResultErrorEntry
  property_count: 4
  slug: amazon-sqs-batch-result-error-entry
- name: CancelMessageMoveTaskResponse
  property_count: 1
  slug: amazon-sqs-cancel-message-move-task-response
- name: ChangeMessageVisibilityBatchRequest
  property_count: 2
  slug: amazon-sqs-change-message-visibility-batch-request
- name: ChangeMessageVisibilityBatchResponse
  property_count: 1
  slug: amazon-sqs-change-message-visibility-batch-response
- name: ChangeMessageVisibilityRequest
  property_count: 3
  slug: amazon-sqs-change-message-visibility-request
- name: CreateQueueRequest
  property_count: 3
  slug: amazon-sqs-create-queue-request
- name: CreateQueueResponse
  property_count: 1
  slug: amazon-sqs-create-queue-response
- name: DeleteMessageBatchResponse
  property_count: 1
  slug: amazon-sqs-delete-message-batch-response
- name: ErrorResponse
  property_count: 2
  slug: amazon-sqs-error-response
- name: GenericResponse
  property_count: 0
  slug: amazon-sqs-generic-response
- name: GetQueueAttributesRequest
  property_count: 2
  slug: amazon-sqs-get-queue-attributes-request
- name: GetQueueAttributesResponse
  property_count: 1
  slug: amazon-sqs-get-queue-attributes-response
- name: GetQueueUrlRequest
  property_count: 2
  slug: amazon-sqs-get-queue-url-request
- name: GetQueueUrlResponse
  property_count: 1
  slug: amazon-sqs-get-queue-url-response
- name: ListDeadLetterSourceQueuesRequest
  property_count: 3
  slug: amazon-sqs-list-dead-letter-source-queues-request
- name: ListDeadLetterSourceQueuesResponse
  property_count: 1
  slug: amazon-sqs-list-dead-letter-source-queues-response
- name: ListMessageMoveTasksResponse
  property_count: 1
  slug: amazon-sqs-list-message-move-tasks-response
- name: ListQueueTagsRequest
  property_count: 1
  slug: amazon-sqs-list-queue-tags-request
- name: ListQueueTagsResponse
  property_count: 1
  slug: amazon-sqs-list-queue-tags-response
- name: ListQueueTagsResult
  property_count: 1
  slug: amazon-sqs-list-queue-tags-result
- name: ListQueuesRequest
  property_count: 3
  slug: amazon-sqs-list-queues-request
- name: ListQueuesResponse
  property_count: 1
  slug: amazon-sqs-list-queues-response
- name: Message
  property_count: 6
  slug: amazon-sqs-message
- name: ReceiveMessageRequest
  property_count: 8
  slug: amazon-sqs-receive-message-request
- name: ReceiveMessageResponse
  property_count: 1
  slug: amazon-sqs-receive-message-response
- name: RemovePermissionRequest
  property_count: 2
  slug: amazon-sqs-remove-permission-request
- name: ResponseMetadata
  property_count: 1
  slug: amazon-sqs-response-metadata
- name: SendMessageBatchResponse
  property_count: 1
  slug: amazon-sqs-send-message-batch-response
- name: SendMessageRequest
  property_count: 7
  slug: amazon-sqs-send-message-request
- name: SendMessageResponse
  property_count: 1
  slug: amazon-sqs-send-message-response
- name: SendMessageResult
  property_count: 5
  slug: amazon-sqs-send-message-result
- name: SetQueueAttributesRequest
  property_count: 2
  slug: amazon-sqs-set-queue-attributes-request
- name: StartMessageMoveTaskRequest
  property_count: 3
  slug: amazon-sqs-start-message-move-task-request
- name: StartMessageMoveTaskResponse
  property_count: 1
  slug: amazon-sqs-start-message-move-task-response
- name: TagQueueRequest
  property_count: 2
  slug: amazon-sqs-tag-queue-request
- name: UntagQueueRequest
  property_count: 2
  slug: amazon-sqs-untag-queue-request
json_structures:
- name: Amazon SQS Batch Result Error Entry Structure
  property_count: 4
  slug: amazon-sqs-batch-result-error-entry-structure
- name: Amazon SQS Cancel Message Move Task Response Structure
  property_count: 1
  slug: amazon-sqs-cancel-message-move-task-response-structure
- name: Amazon SQS Change Message Visibility Batch Response Structure
  property_count: 1
  slug: amazon-sqs-change-message-visibility-batch-response-structure
- name: Amazon SQS Create Queue Response Structure
  property_count: 1
  slug: amazon-sqs-create-queue-response-structure
- name: Amazon SQS Delete Message Batch Response Structure
  property_count: 1
  slug: amazon-sqs-delete-message-batch-response-structure
- name: Amazon SQS Error Response Structure
  property_count: 2
  slug: amazon-sqs-error-response-structure
- name: Amazon SQS Generic Response Structure
  property_count: 0
  slug: amazon-sqs-generic-response-structure
- name: Amazon SQS Get Queue Attributes Response Structure
  property_count: 1
  slug: amazon-sqs-get-queue-attributes-response-structure
- name: Amazon SQS Get Queue Url Response Structure
  property_count: 1
  slug: amazon-sqs-get-queue-url-response-structure
- name: Amazon SQS List Dead Letter Source Queues Response Structure
  property_count: 1
  slug: amazon-sqs-list-dead-letter-source-queues-response-structure
- name: Amazon SQS List Message Move Tasks Response Structure
  property_count: 1
  slug: amazon-sqs-list-message-move-tasks-response-structure
- name: Amazon SQS List Queue Tags Response Structure
  property_count: 1
  slug: amazon-sqs-list-queue-tags-response-structure
- name: Amazon SQS List Queues Response Structure
  property_count: 1
  slug: amazon-sqs-list-queues-response-structure
- name: Amazon SQS Message Structure
  property_count: 6
  slug: amazon-sqs-message-structure
- name: Amazon SQS Receive Message Response Structure
  property_count: 1
  slug: amazon-sqs-receive-message-response-structure
- name: Amazon SQS Response Metadata Structure
  property_count: 1
  slug: amazon-sqs-response-metadata-structure
- name: Amazon SQS Send Message Batch Response Structure
  property_count: 1
  slug: amazon-sqs-send-message-batch-response-structure
- name: Amazon SQS Send Message Response Structure
  property_count: 1
  slug: amazon-sqs-send-message-response-structure
- name: Amazon SQS Start Message Move Task Response Structure
  property_count: 1
  slug: amazon-sqs-start-message-move-task-response-structure
jsonld:
- class_count: 0
  name: Amazon Sqs Context
  property_count: 0
  slug: amazon-sqs-context
layout: provider
modified: '2026-09-16'
name: Amazon SQS
nav: Providers
network: true
overview: 'Amazon SQS is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Messages API, Permissions API, Queues API, and 1 more. Tagged areas include Amazon Web Services, Cloud, Distributed Systems, Messaging, and Microservices.


  The Amazon SQS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Amazon SQS''s developer surface includes CLI, signup flow, getting-started guide, documentation, authentication, engineering blog, developer console, and 48 more developer resources.'
plans:
- name: Amazon SQS Plans Pricing
  plan_count: 1
  slug: amazon-sqs-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Amazon SQS Rate Limits
  slug: amazon-sqs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 37
  extends:
  - spectral:asyncapi
  name: Amazon SQS — asyncapi rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: amazon-sqs-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon SQS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-sqs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon SQS API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: amazon-sqs-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Amazon SQS API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 9
  slug: amazon-sqs-spectral-rules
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
    base: 70.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.33
  coverage:
    artifact_dirs: 48
    catalog_earned: 79.0
    catalog_earned_first_party: 16.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 76.4
    developer_ergonomics: 72.7
    discoverability: 91.1
    operational_transparency: 61.9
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
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/amazon-sqs/amazon-sqs-2026-06-20T171828.png
security:
- kind: authentication
  name: Amazon SQS Authentication
  slug: amazon-sqs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon SQS Domain Security
  slug: amazon-sqs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon SQS Vulnerability Disclosure
  slug: amazon-sqs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon SQS Trust Center
  slug: amazon-sqs-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: manage-queues
  slug: amazon-sqs-manage-queues
  url: https://artifacts.apis.io/amazon-sqs/skills/amazon-sqs-manage-queues.md
- name: redrive-dead-letter-queue
  slug: amazon-sqs-redrive-dead-letter-queue
  url: https://artifacts.apis.io/amazon-sqs/skills/amazon-sqs-redrive-dead-letter-queue.md
- name: send-and-process-messages
  slug: amazon-sqs-send-and-process-messages
  url: https://artifacts.apis.io/amazon-sqs/skills/amazon-sqs-send-and-process-messages.md
slug: amazon-sqs
tags:
- Amazon Web Services
- Cloud
- Distributed Systems
- Messaging
- Microservices
- Queues
use_cases:
- description: Decouple microservices by using SQS queues as asynchronous communication buffers between services.
  name: Microservices Decoupling
- description: Trigger AWS Lambda functions from SQS messages for event-driven serverless architectures.
  name: Serverless Event Processing
- description: Use FIFO queues to ensure ordered processing of e-commerce orders and financial transactions.
  name: Order Processing Pipelines
- description: Distribute compute-intensive tasks across multiple workers using standard queues for parallel processing.
  name: Work Queue Distribution
- description: Queue batch processing jobs and manage their execution across distributed compute resources.
  name: Batch Job Orchestration
website: https://aws.amazon.com/sqs/
---
