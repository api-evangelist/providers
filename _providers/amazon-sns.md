---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Amazon SNS Agentic Access
  operation_count: 45
  slug: amazon-sns-agentic-access
  summary_line: 45 operations · 29 acting
api_count: 8
apis:
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Amazon SNS Amazon Simple Notification Service (SNS) API API from Amazon SNS — 3 operation(s) for amazon sns amazon simple notification service (sns) api.
  name: Amazon SNS Amazon SNS Amazon Simple Notification Service (SNS) API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an SNS topic
    question: Which tags are attached to my SNS topic?
  - id: TagResource
    intent: Tag an SNS topic
    question: How do I add tags to an SNS topic?
  - id: UntagResource
    intent: Remove tags from an SNS topic
    question: How do I remove tags from an SNS topic?
  phrasing_ops: 3
  slug: amazon-sns-amazon-sns-amazon-simple-notification-service-sns-api-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing platform applications used for mobile push notifications via APNs, FCM, and other push services.
  name: Amazon SNS Platform Applications API
  phrasing_intents:
  - id: CreatePlatformApplication
    intent: Create a mobile push platform application
    question: How do I register my mobile app with Apple Push Notifications through SNS?
  - id: DeletePlatformApplication
    intent: Delete a mobile push platform application
    question: How do I remove a platform application I no longer use for push notifications?
  - id: ListPlatformApplications
    intent: List mobile push platform applications
    question: Which platform applications do I have set up for mobile push notifications?
  phrasing_ops: 3
  slug: amazon-sns-platform-applications-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for publishing messages to SNS topics or directly to endpoints. Messages can be plain text or structured JSON for per-protocol delivery.
  name: Amazon SNS Publishing API
  phrasing_intents:
  - id: Publish
    intent: Publish a message to a topic or phone number
    question: How do I send a text message to a phone number with SNS?
  - id: PublishBatch
    intent: Publish up to ten messages to a topic
    question: Can I publish several messages to a topic in one batch?
  phrasing_ops: 2
  slug: amazon-sns-publishing-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing SMS messaging attributes and phone number opt-out lists.
  name: Amazon SNS SMS API
  phrasing_intents:
  - id: CheckIfPhoneNumberIsOptedOut
    intent: Check whether a phone number is opted out of SMS
    question: Is a particular phone number opted out of receiving SMS messages from my account?
  - id: GetSMSAttributes
    intent: Get SMS sending settings
    question: What are my SMS sending settings, like the monthly spend limit?
  phrasing_ops: 2
  slug: amazon-sns-sms-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for subscribing endpoints to topics, confirming subscriptions, listing subscriptions, and unsubscribing. Subscriptions define which endpoints receive messages published to a topic.
  name: Amazon SNS Subscriptions API
  phrasing_intents:
  - id: ListSubscriptions
    intent: List my SNS subscriptions
    question: Which SNS subscriptions exist on my account?
  - id: ListSubscriptionsByTopic
    intent: List subscriptions to a topic
    question: Who is subscribed to a particular SNS topic?
  - id: ConfirmSubscription
    intent: Confirm a subscription token
    question: How do I confirm an endpoint's subscription to a topic?
  - id: Subscribe
    intent: Subscribe an endpoint to a topic
    question: How do I subscribe an HTTP or email endpoint to an SNS topic?
  - id: Unsubscribe
    intent: Unsubscribe a subscription
    question: How do I delete a subscription?
  - id: GetSubscriptionAttributes
    intent: Get a subscription's attributes
    question: What attributes does a subscription have?
  - id: SetSubscriptionAttributes
    intent: Set a subscription attribute
    question: How do I change a subscription's attributes?
  phrasing_ops: 7
  slug: amazon-sns-subscriptions-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for creating, listing, configuring, and deleting SNS topics. Topics are communication channels to which messages are published and from which notifications are delivered to subscribers.
  name: Amazon SNS Topics API
  phrasing_intents:
  - id: CreateTopic
    intent: Create a topic
    question: How do I create a topic to publish notifications to?
  - id: DeleteTopic
    intent: Delete a topic
    question: How do I delete a topic and all its subscriptions?
  - id: ListTopics
    intent: List my topics
    question: Which topics have I created?
  - id: GetTopicAttributes
    intent: Get a topic's attributes
    question: What attributes does a topic have?
  - id: SetTopicAttributes
    intent: Set a topic attribute
    question: How do I change a topic's policy or delivery policy?
  phrasing_ops: 5
  slug: amazon-sns-topics-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sns Operations API from Amazon SNS — 24 operation(s) for sns operations.
  name: Amazon SNS Sns Operations API
  phrasing_intents:
  - id: CheckIfPhoneNumberIsOptedOut
    intent: Check whether a phone number is opted out of SMS
    question: Is a particular phone number opted out of receiving SMS messages from my account?
  - id: ConfirmSubscription
    intent: Confirm a subscription to a topic
    question: How do I confirm a subscription after receiving the confirmation token?
  - id: OptInPhoneNumber
    intent: Opt a phone number back in for SMS
    question: Can I send SMS messages to a number that opted out?
  - id: Publish
    intent: Publish a message to a topic, phone number or endpoint
    question: How do I send a message to an SNS topic?
  - id: PublishBatch
    intent: Publish up to ten messages to a topic in one batch
    question: Can I publish several messages to a topic in a single request?
  - id: Subscribe
    intent: Subscribe an endpoint to a topic
    question: How do I subscribe an email address to a topic?
  - id: Unsubscribe
    intent: Unsubscribe an endpoint from a topic
    question: How do I stop an email address from receiving topic messages?
  - id: VerifySMSSandboxPhoneNumber
    intent: Verify a phone number in the SMS sandbox
    question: How do I verify a destination phone number for SMS sandbox testing?
  phrasing_ops: 25
  slug: amazon-sns-operations-api
- baseURL: https://sns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Sns Sms Sandbox Phone Number API from Amazon SNS — 3 operation(s) for sns sms sandbox phone number.
  name: Amazon SNS Sns Sms Sandbox Phone Number API
  slug: amazon-sns-sms-sandbox-phone-number-api
artifact_total: 169
asyncapis:
- description: 'Amazon Simple Notification Service (SNS) delivers notifications to subscribed endpoints when messages are published to topics. This AsyncAPI specification describes the notification messages that SNS '
  name: Amazon SNS Notifications
  slug: amazon-sns-notifications-asyncapi
collections:
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=ListTagsForResource API
  slug: postman-amazon-sns-action-listtagsforresource-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=TagResource API
  slug: postman-amazon-sns-action-tagresource-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=UntagResource API
  slug: postman-amazon-sns-action-untagresource-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Platform Applications API
  slug: postman-amazon-sns-platform-applications-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Publishing API
  slug: postman-amazon-sns-publishing-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource SMS API
  slug: postman-amazon-sns-sms-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Subscriptions API
  slug: postman-amazon-sns-subscriptions-api
- collection_type: postman
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Topics API
  slug: postman-amazon-sns-topics-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=ListTagsForResource API
  slug: open-amazon-sns-action-listtagsforresource-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=TagResource API
  slug: open-amazon-sns-action-tagresource-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource ?Action=UntagResource API
  slug: open-amazon-sns-action-untagresource-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) API
  slug: open-amazon-sns-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Platform Applications API
  slug: open-amazon-sns-platform-applications-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Publishing API
  slug: open-amazon-sns-publishing-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource SMS API
  slug: open-amazon-sns-sms-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Subscriptions API
  slug: open-amazon-sns-subscriptions-api
- collection_type: open
  name: Amazon SNS Amazon Simple Notification Service (SNS) ?Action=ListTagsForResource ?Action=ListTagsForResource Topics API
  slug: open-amazon-sns-topics-api
common:
- group: agent
  href: https://artifacts.apis.io/amazon-sns/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/conventions/amazon-sns-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-sns-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/conventions/amazon-sns-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-sns-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/lifecycle/amazon-sns-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-sns-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/rules/amazon-sns-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sns-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/rules/amazon-sns-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sns-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/rules/amazon-sns-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sns-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/rules/amazon-sns-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-sns-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/json-ld/amazon-sns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-sns-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-sns/vocabulary/amazon-sns-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-sns-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/amazon-sns/asyncapi/amazon-sns-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/amazon-sns-notifications-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/data-model/amazon-sns-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-sns-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-sns/cli/amazon-sns-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-sns-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/errors/amazon-sns-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-sns-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/errors/amazon-sns-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-sns-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-sns/conformance/amazon-sns-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-sns-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-sns/llms/amazon-sns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-sns-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-sns/mcp/amazon-sns-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-sns-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sns/well-known/amazon-sns-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-sns-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-sns/well-known/amazon-sns-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-sns-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-sns/hosts/amazon-sns-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-sns-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-sns/integrations/amazon-sns-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-sns-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-sns/vendors/amazon-sns-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-sns-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-sns/packages/amazon-sns-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-sns-packages.yml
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
  url: https://developer.amazon.com/frustration-free-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: other
  href: https://artifacts.apis.io/amazon-sns/capabilities/amazon-sns-capability-edges.yml
  title: Amazon SNS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-sns-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sns/plans/amazon-sns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-sns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-sns/rate-limits/amazon-sns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-sns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-sns/finops/amazon-sns-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-sns-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/sns/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/awsdocs/amazon-sns-developer-guide/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/awsdocs/amazon-sns-developer-guide/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/awsdocs/amazon-sns-developer-guide/blob/archived/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/awsdocs/amazon-sns-developer-guide/blob/archived/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-sns/overview
- group: agent
  href: https://artifacts.apis.io/amazon-sns/agentic-access/amazon-sns-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-sns-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sns/security/amazon-sns-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-sns-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sns/security/amazon-sns-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-sns-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sns/security/amazon-sns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-sns-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-sns/authentication/amazon-sns-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-sns-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/messaging-and-targeting/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/sns/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/services-in-scope/
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://aws.amazon.com/premiumsupport/knowledge-center/#Amazon_Simple_Notification_Service
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/awsdocs/amazon-sns-developer-guide
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-sns/terms/amazon-sns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-sns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-sns/compliance/amazon-sns-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-sns-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-sns/eligibility/amazon-sns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-sns-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-sns/ai-preferences/amazon-sns-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-sns-ai-preferences.yml
created: '2024-01-01'
description: Amazon Simple Notification Service (SNS) is a fully managed messaging service for both application-to-application (A2A) and application-to-person (A2P) communication. It enables pub/sub, SMS, email, and mobile push notifications.
examples:
- key_count: 1
  name: Amazon SNS Check If Phone Number Is Opted Out Response Example
  slug: amazon-sns-check-if-phone-number-is-opted-out-response-example
- key_count: 1
  name: Amazon SNS Confirm Subscription Response Example
  slug: amazon-sns-confirm-subscription-response-example
- key_count: 1
  name: Amazon SNS Create Platform Application Response Example
  slug: amazon-sns-create-platform-application-response-example
- key_count: 1
  name: Amazon SNS Create Topic Response Example
  slug: amazon-sns-create-topic-response-example
- key_count: 0
  name: Amazon SNS Delete Topic Response Example
  slug: amazon-sns-delete-topic-response-example
- key_count: 2
  name: Amazon SNS Error Response Example
  slug: amazon-sns-error-response-example
- key_count: 1
  name: Amazon SNS Get Sms Attributes Response Example
  slug: amazon-sns-get-sms-attributes-response-example
- key_count: 1
  name: Amazon SNS Get Subscription Attributes Response Example
  slug: amazon-sns-get-subscription-attributes-response-example
- key_count: 1
  name: Amazon SNS Get Topic Attributes Response Example
  slug: amazon-sns-get-topic-attributes-response-example
- key_count: 1
  name: Amazon SNS List Subscriptions By Topic Response Example
  slug: amazon-sns-list-subscriptions-by-topic-response-example
- key_count: 1
  name: Amazon SNS List Subscriptions Response Example
  slug: amazon-sns-list-subscriptions-response-example
- key_count: 1
  name: Amazon SNS List Tags For Resource Response Example
  slug: amazon-sns-list-tags-for-resource-response-example
- key_count: 1
  name: Amazon SNS List Topics Response Example
  slug: amazon-sns-list-topics-response-example
- key_count: 3
  name: Amazon SNS Message Attribute Value Example
  slug: amazon-sns-message-attribute-value-example
- key_count: 7
  name: Amazon SNS Publish Batch Request Entry Example
  slug: amazon-sns-publish-batch-request-entry-example
- key_count: 1
  name: Amazon SNS Publish Batch Response Example
  slug: amazon-sns-publish-batch-response-example
- key_count: 1
  name: Amazon SNS Publish Response Example
  slug: amazon-sns-publish-response-example
- key_count: 1
  name: Amazon SNS Response Metadata Example
  slug: amazon-sns-response-metadata-example
- key_count: 0
  name: Amazon SNS Set Subscription Attributes Response Example
  slug: amazon-sns-set-subscription-attributes-response-example
- key_count: 0
  name: Amazon SNS Set Topic Attributes Response Example
  slug: amazon-sns-set-topic-attributes-response-example
- key_count: 1
  name: Amazon SNS Subscribe Response Example
  slug: amazon-sns-subscribe-response-example
- key_count: 5
  name: Amazon SNS Subscription Member Example
  slug: amazon-sns-subscription-member-example
- key_count: 2
  name: Amazon SNS Tag Example
  slug: amazon-sns-tag-example
- key_count: 0
  name: Amazon SNS Tag Resource Response Example
  slug: amazon-sns-tag-resource-response-example
- key_count: 1
  name: Amazon SNS Topic Member Example
  slug: amazon-sns-topic-member-example
- key_count: 0
  name: Amazon SNS Unsubscribe Response Example
  slug: amazon-sns-unsubscribe-response-example
- key_count: 0
  name: Amazon SNS Untag Resource Response Example
  slug: amazon-sns-untag-resource-response-example
features:
- description: Fan-out messages to multiple subscribers through topics supporting HTTP/S, email, SQS, Lambda, and SMS protocols.
  name: Pub/Sub Messaging
- description: Strict message ordering and exactly-once delivery for use cases requiring sequence-preserving fan-out.
  name: FIFO Topics
- description: Subscription filter policies enabling subscribers to receive only the messages relevant to them.
  name: Message Filtering
- description: Cross-platform mobile push via APNs, FCM, and other push services through platform applications.
  name: Mobile Push Notifications
- description: Direct SMS text messaging to phone numbers worldwide with support for transactional and promotional messages.
  name: SMS Messaging
- description: Capture undeliverable messages for analysis and reprocessing to ensure no messages are lost.
  name: Dead-Letter Queues
finops:
- has_sources: true
  method: derived
  name: Amazon SNS Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-sns-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Fan out SNS messages to SQS queues for reliable asynchronous processing across multiple consumers.
  name: Amazon SQS
- description: Invoke Lambda functions directly from SNS notifications for serverless event processing.
  name: AWS Lambda
- description: Route SNS events through EventBridge for complex event-driven routing and filtering.
  name: Amazon EventBridge
- description: Define and manage SNS topics and subscriptions as infrastructure-as-code resources.
  name: AWS CloudFormation
- description: Deliver SNS messages to data lakes and analytics services through Kinesis Data Firehose.
  name: Amazon Kinesis Data Firehose
json_schemas:
- name: CheckIfPhoneNumberIsOptedOutInput
  property_count: 1
  slug: amazon-sns-check-if-phone-number-is-opted-out-input
- name: CheckIfPhoneNumberIsOptedOutResponse
  property_count: 1
  slug: amazon-sns-check-if-phone-number-is-opted-out-response
- name: ConfirmSubscriptionResponse
  property_count: 1
  slug: amazon-sns-confirm-subscription-response
- name: CreatePlatformApplicationInput
  property_count: 3
  slug: amazon-sns-create-platform-application-input
- name: CreatePlatformApplicationResponse
  property_count: 1
  slug: amazon-sns-create-platform-application-response
- name: CreatePlatformEndpointInput
  property_count: 4
  slug: amazon-sns-create-platform-endpoint-input
- name: CreateSMSSandboxPhoneNumberInput
  property_count: 2
  slug: amazon-sns-create-smssandbox-phone-number-input
- name: CreateSMSSandboxPhoneNumberResult
  property_count: 0
  slug: amazon-sns-create-smssandbox-phone-number-result
- name: CreateTopicInput
  property_count: 4
  slug: amazon-sns-create-topic-input
- name: CreateTopicResponse
  property_count: 1
  slug: amazon-sns-create-topic-response
- name: DeletePlatformApplicationInput
  property_count: 1
  slug: amazon-sns-delete-platform-application-input
- name: DeleteSMSSandboxPhoneNumberInput
  property_count: 1
  slug: amazon-sns-delete-smssandbox-phone-number-input
- name: DeleteSMSSandboxPhoneNumberResult
  property_count: 0
  slug: amazon-sns-delete-smssandbox-phone-number-result
- name: DeleteTopicInput
  property_count: 1
  slug: amazon-sns-delete-topic-input
- name: DeleteTopicResponse
  property_count: 0
  slug: amazon-sns-delete-topic-response
- name: ErrorResponse
  property_count: 2
  slug: amazon-sns-error-response
- name: GetSMSAttributesResponse
  property_count: 1
  slug: amazon-sns-get-sms-attributes-response
- name: GetSMSAttributesInput
  property_count: 1
  slug: amazon-sns-get-smsattributes-input
- name: GetSMSAttributesResponse
  property_count: 1
  slug: amazon-sns-get-smsattributes-response
- name: GetSubscriptionAttributesResponse
  property_count: 1
  slug: amazon-sns-get-subscription-attributes-response
- name: GetTopicAttributesResponse
  property_count: 1
  slug: amazon-sns-get-topic-attributes-response
- name: ListPlatformApplicationsInput
  property_count: 1
  slug: amazon-sns-list-platform-applications-input
- name: ListPlatformApplicationsResponse
  property_count: 2
  slug: amazon-sns-list-platform-applications-response
- name: ListSMSSandboxPhoneNumbersInput
  property_count: 2
  slug: amazon-sns-list-smssandbox-phone-numbers-input
- name: ListSMSSandboxPhoneNumbersResult
  property_count: 2
  slug: amazon-sns-list-smssandbox-phone-numbers-result
- name: ListSubscriptionsByTopicInput
  property_count: 2
  slug: amazon-sns-list-subscriptions-by-topic-input
- name: ListSubscriptionsByTopicResponse
  property_count: 1
  slug: amazon-sns-list-subscriptions-by-topic-response
- name: ListSubscriptionsInput
  property_count: 1
  slug: amazon-sns-list-subscriptions-input
- name: ListSubscriptionsResponse
  property_count: 1
  slug: amazon-sns-list-subscriptions-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-sns-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-sns-list-tags-for-resource-response
- name: ListTopicsInput
  property_count: 1
  slug: amazon-sns-list-topics-input
- name: ListTopicsResponse
  property_count: 1
  slug: amazon-sns-list-topics-response
- name: MessageAttributeValue
  property_count: 3
  slug: amazon-sns-message-attribute-value
- name: Amazon SNS Notification Message
  property_count: 0
  slug: amazon-sns-notification
- name: PublishBatchInput
  property_count: 2
  slug: amazon-sns-publish-batch-input
- name: PublishBatchRequestEntry
  property_count: 7
  slug: amazon-sns-publish-batch-request-entry
- name: PublishBatchResponse
  property_count: 1
  slug: amazon-sns-publish-batch-response
- name: PublishInput
  property_count: 9
  slug: amazon-sns-publish-input
- name: PublishResponse
  property_count: 1
  slug: amazon-sns-publish-response
- name: ResponseMetadata
  property_count: 1
  slug: amazon-sns-response-metadata
- name: SetPlatformApplicationAttributesInput
  property_count: 2
  slug: amazon-sns-set-platform-application-attributes-input
- name: SetSubscriptionAttributesInput
  property_count: 3
  slug: amazon-sns-set-subscription-attributes-input
- name: SetSubscriptionAttributesResponse
  property_count: 0
  slug: amazon-sns-set-subscription-attributes-response
- name: SetTopicAttributesInput
  property_count: 3
  slug: amazon-sns-set-topic-attributes-input
- name: SetTopicAttributesResponse
  property_count: 0
  slug: amazon-sns-set-topic-attributes-response
- name: SubscribeInput
  property_count: 5
  slug: amazon-sns-subscribe-input
- name: SubscribeResponse
  property_count: 1
  slug: amazon-sns-subscribe-response
- name: SubscriptionMember
  property_count: 5
  slug: amazon-sns-subscription-member
- name: TagResourceRequest
  property_count: 2
  slug: amazon-sns-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-sns-tag-resource-response
- name: Tag
  property_count: 2
  slug: amazon-sns-tag
- name: TopicMember
  property_count: 1
  slug: amazon-sns-topic-member
- name: UnsubscribeResponse
  property_count: 0
  slug: amazon-sns-unsubscribe-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-sns-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-sns-untag-resource-response
json_structures:
- name: Amazon SNS Check If Phone Number Is Opted Out Response Structure
  property_count: 1
  slug: amazon-sns-check-if-phone-number-is-opted-out-response-structure
- name: Amazon SNS Confirm Subscription Response Structure
  property_count: 1
  slug: amazon-sns-confirm-subscription-response-structure
- name: Amazon SNS Create Platform Application Response Structure
  property_count: 1
  slug: amazon-sns-create-platform-application-response-structure
- name: Amazon SNS Create Topic Response Structure
  property_count: 1
  slug: amazon-sns-create-topic-response-structure
- name: Amazon SNS Delete Topic Response Structure
  property_count: 0
  slug: amazon-sns-delete-topic-response-structure
- name: Amazon SNS Error Response Structure
  property_count: 2
  slug: amazon-sns-error-response-structure
- name: Amazon SNS Get Sms Attributes Response Structure
  property_count: 1
  slug: amazon-sns-get-sms-attributes-response-structure
- name: Amazon SNS Get Subscription Attributes Response Structure
  property_count: 1
  slug: amazon-sns-get-subscription-attributes-response-structure
- name: Amazon SNS Get Topic Attributes Response Structure
  property_count: 1
  slug: amazon-sns-get-topic-attributes-response-structure
- name: Amazon SNS List Subscriptions By Topic Response Structure
  property_count: 1
  slug: amazon-sns-list-subscriptions-by-topic-response-structure
- name: Amazon SNS List Subscriptions Response Structure
  property_count: 1
  slug: amazon-sns-list-subscriptions-response-structure
- name: Amazon SNS List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-sns-list-tags-for-resource-response-structure
- name: Amazon SNS List Topics Response Structure
  property_count: 1
  slug: amazon-sns-list-topics-response-structure
- name: Amazon SNS Message Attribute Value Structure
  property_count: 3
  slug: amazon-sns-message-attribute-value-structure
- name: Amazon SNS Publish Batch Request Entry Structure
  property_count: 7
  slug: amazon-sns-publish-batch-request-entry-structure
- name: Amazon SNS Publish Batch Response Structure
  property_count: 1
  slug: amazon-sns-publish-batch-response-structure
- name: Amazon SNS Publish Response Structure
  property_count: 1
  slug: amazon-sns-publish-response-structure
- name: Amazon SNS Response Metadata Structure
  property_count: 1
  slug: amazon-sns-response-metadata-structure
- name: Amazon SNS Set Subscription Attributes Response Structure
  property_count: 0
  slug: amazon-sns-set-subscription-attributes-response-structure
- name: Amazon SNS Set Topic Attributes Response Structure
  property_count: 0
  slug: amazon-sns-set-topic-attributes-response-structure
- name: Amazon SNS Subscribe Response Structure
  property_count: 1
  slug: amazon-sns-subscribe-response-structure
- name: Amazon SNS Subscription Member Structure
  property_count: 5
  slug: amazon-sns-subscription-member-structure
- name: Amazon SNS Tag Resource Response Structure
  property_count: 0
  slug: amazon-sns-tag-resource-response-structure
- name: Amazon SNS Tag Structure
  property_count: 2
  slug: amazon-sns-tag-structure
- name: Amazon SNS Topic Member Structure
  property_count: 1
  slug: amazon-sns-topic-member-structure
- name: Amazon SNS Unsubscribe Response Structure
  property_count: 0
  slug: amazon-sns-unsubscribe-response-structure
- name: Amazon SNS Untag Resource Response Structure
  property_count: 0
  slug: amazon-sns-untag-resource-response-structure
jsonld:
- class_count: 0
  name: Amazon Sns Context
  property_count: 0
  slug: amazon-sns-context
layout: provider
mcp_servers:
- description: AWS Labs MCP server that lets generative AI models create, configure and manage SNS topics, subscriptions and SQS queues, and send/receive messages. Mutating tools are gated behind --allow-resource-cr
  name: Amazon SNS / SQS MCP Server
  slug: amazon-sns-sqs-mcp-server
modified: '2026-09-16'
name: Amazon SNS
nav: Providers
network: true
overview: 'Amazon SNS is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Amazon SNS Amazon Simple Notification Service (SNS) API, Platform Applications API, Publishing API, and 5 more. Tagged areas include Amazon Web Services, Email, Messaging, Notification, and Pub/Sub.


  The Amazon SNS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Amazon SNS''s developer surface includes CLI, signup flow, getting-started guide, documentation, authentication, engineering blog, developer console, and 52 more developer resources.'
plans:
- name: Amazon SNS Plans Pricing
  plan_count: 0
  slug: amazon-sns-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Amazon SNS Rate Limits
  slug: amazon-sns-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Amazon SNS — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: amazon-sns-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon SNS — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-sns-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon SNS API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-sns-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Amazon SNS API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 9
  slug: amazon-sns-spectral-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.44
  coverage:
    artifact_dirs: 48
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 81.2
    developer_ergonomics: 72.7
    discoverability: 80.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-sns/amazon-sns-2026-06-20T171830.png
security:
- kind: authentication
  name: Amazon SNS Authentication
  slug: amazon-sns-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amazon SNS Domain Security
  slug: amazon-sns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon SNS Vulnerability Disclosure
  slug: amazon-sns-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon SNS Trust Center
  slug: amazon-sns-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: amazon-sns-mobile-push
  slug: amazon-sns-mobile-push
  url: https://artifacts.apis.io/amazon-sns/skills/amazon-sns-mobile-push.md
- name: amazon-sns-publish-to-topic
  slug: amazon-sns-publish-to-topic
  url: https://artifacts.apis.io/amazon-sns/skills/amazon-sns-publish-to-topic.md
- name: amazon-sns-sms-sandbox
  slug: amazon-sns-sms-sandbox
  url: https://artifacts.apis.io/amazon-sns/skills/amazon-sns-sms-sandbox.md
slug: amazon-sns
tags:
- Amazon Web Services
- Email
- Messaging
- Notification
- Pub/Sub
- Push Notifications
- SMS
use_cases:
- description: Broadcast application events to multiple microservices simultaneously using pub/sub topic subscriptions.
  name: Application Event Fan-Out
- description: Send targeted push notifications to mobile applications across iOS and Android platforms.
  name: Mobile Push Campaigns
- description: Deliver operational alerts via SMS, email, and HTTP endpoints for infrastructure monitoring.
  name: Alert and Monitoring Systems
- description: Send transactional notifications for order confirmations, shipping updates, and account activity.
  name: Order Confirmation Notifications
- description: Share events across AWS accounts using SNS topic policies for multi-account architectures.
  name: Cross-Account Event Distribution
website: https://aws.amazon.com/sns/
---
