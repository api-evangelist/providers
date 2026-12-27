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
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Ably Agentic Access
  operation_count: 44
  slug: ably-agentic-access
  summary_line: 44 operations · 25 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The apps API from Ably — 3 operation(s) for apps.
  name: Ably Apps API
  phrasing_intents:
  - id: getAccountsByAccountIdApps
    intent: List an account's apps
    question: Which Ably applications belong to my account?
  - id: postAccountsByAccountIdApps
    intent: Create an app
    question: How do I create a new Ably application?
  - id: patchAppsById
    intent: Update an app
    question: Can I disable an existing app?
  - id: deleteAppsById
    intent: Delete an app
    question: How do I delete an application?
  - id: postAppsByIdPkcs12
    intent: Upload an APNs .p12 file to an app
    question: How do I upload an Apple Push Notification .p12 file to an app?
  phrasing_ops: 5
  slug: ably-apps-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  description: The Authentication API from Ably — 1 operation(s) for authentication.
  name: Ably Authentication API
  phrasing_intents:
  - id: requestAccessToken
    intent: Request an access token for a key
    question: How do I get an access token for a client to use Ably?
  phrasing_ops: 1
  slug: ably-authentication-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  description: The History API from Ably — 2 operation(s) for history.
  name: Ably History API
  phrasing_intents:
  - id: getMessagesByChannel
    intent: Get a channel's message history
    question: How do I replay the message history of a channel?
  - id: getPresenceHistoryOfChannel
    intent: Get a channel's presence history
    question: How do I see who joined and left a channel over time?
  phrasing_ops: 2
  slug: ably-history-api
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The keys API from Ably — 3 operation(s) for keys.
  name: Ably Keys API
  phrasing_intents:
  - id: getAppsByAppIdKeys
    intent: List an app's API keys
    question: Which API keys exist for my application?
  - id: postAppsByAppIdKeys
    intent: Create an API key for an app
    question: How do I create a new API key for my application?
  - id: patchAppsByAppIdKeysByKeyId
    intent: Update an API key
    question: Can I rotate the capability of an existing app key?
  - id: postAppsByAppIdKeysByKeyIdRevoke
    intent: Revoke an API key
    question: How do I permanently delete an API key?
  phrasing_ops: 4
  slug: ably-keys-api
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The namespaces API from Ably — 2 operation(s) for namespaces.
  name: Ably Namespaces API
  phrasing_intents:
  - id: getAppsByAppIdNamespaces
    intent: List namespaces on an app
    question: Which namespaces exist on my Ably application?
  - id: postAppsByAppIdNamespaces
    intent: Create a namespace on an app
    question: How do I create a new namespace on my application?
  - id: patchAppsByAppIdNamespacesByNamespaceId
    intent: Update a namespace on an app
    question: How do I change the batching settings on an existing namespace?
  - id: deleteAppsByAppIdNamespacesByNamespaceId
    intent: Delete a namespace from an app
    question: Can I delete a namespace I no longer use on my application?
  phrasing_ops: 4
  slug: ably-namespaces-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  description: The Publishing API from Ably — 1 operation(s) for publishing.
  name: Ably Publishing API
  phrasing_intents:
  - id: publishMessagesToChannel
    intent: Publish a message to a channel
    question: How do I send a message to a channel through the REST API?
  phrasing_ops: 1
  slug: ably-publishing-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  description: The Push API from Ably — 6 operation(s) for push.
  name: Ably Push API
  phrasing_intents:
  - id: getRegisteredPushDevices
    intent: List devices registered for push notifications
    question: Which devices are registered to receive push notifications?
  - id: registerPushDevice
    intent: Register a device for push notifications
    question: How do I register a device so it can receive push notifications?
  - id: unregisterAllPushDevices
    intent: Unregister push devices for a client
    question: How do I stop all push notifications for a client?
  - id: getPushDeviceDetails
    intent: Get a registered push device's details
    question: What platform and form factor is a registered push device?
  - id: putPushDeviceDetails
    intent: Replace a push device registration
    question: Can I overwrite a push device registration entirely?
  - id: patchPushDeviceDetails
    intent: Update fields on a push device registration
    question: Can I change only the recipient details of a registered push device?
  - id: unregisterPushDevice
    intent: Unregister one push device
    question: How do I stop a single device from receiving push notifications?
  - id: updatePushDeviceDetails
    intent: Reset a registered device's update token
    question: How do I get a fresh update token for a registered push device?
  phrasing_ops: 13
  slug: ably-push-api
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The queues API from Ably — 2 operation(s) for queues.
  name: Ably Queues API
  phrasing_intents:
  - id: getAppsByAppIdQueues
    intent: List an application's queues
    question: Which queues exist in my Ably application?
  - id: postAppsByAppIdQueues
    intent: Create a message queue
    question: How do I create a new queue to hold messages for my app?
  - id: deleteAppsByAppIdQueuesByQueueId
    intent: Delete a queue
    question: Can I delete a queue I no longer need?
  phrasing_ops: 3
  slug: ably-queues-api
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The rules API from Ably — 2 operation(s) for rules.
  name: Ably Rules API
  phrasing_intents:
  - id: getAppsByAppIdRules
    intent: List an application's rules
    question: What rules are configured on my application?
  - id: postAppsByAppIdRules
    intent: Create a rule on an application
    question: How do I add a new rule to an application?
  - id: getAppsByAppIdRulesByRuleId
    intent: Get one rule on an application
    question: How do I read a single rule on my application?
  - id: patchAppsByAppIdRulesByRuleId
    intent: Update a rule on an application
    question: How do I change an existing rule on my application?
  - id: deleteAppsByAppIdRulesByRuleId
    intent: Delete a rule from an application
    question: How do I remove a rule from my application?
  phrasing_ops: 5
  slug: ably-rules-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from Ably — 2 operation(s) for stats.
  name: Ably Stats API
  phrasing_intents:
  - id: getStats
    intent: Get application usage statistics
    question: How much has my application used in messages and bandwidth this month?
  - id: getTime
    intent: Get the service time
    question: What time is the Ably service currently on?
  phrasing_ops: 2
  slug: ably-stats-api
- baseURL: https://rest.ably.io
  baseurl_source: declared
  description: The Status API from Ably — 3 operation(s) for status.
  name: Ably Status API
  phrasing_intents:
  - id: getPresenceOfChannel
    intent: Get presence on a channel
    question: Who is currently connected to a channel?
  - id: getMetadataOfChannel
    intent: Get a channel's metadata
    question: What is the current state of a channel?
  - id: getMetadataOfAllChannels
    intent: List active channels of the app
    question: Which channels are active in my application right now?
  phrasing_ops: 3
  slug: ably-status-api
- baseURL: https://control.ably.net/v1
  baseurl_source: contract
  description: The tokens API from Ably — 1 operation(s) for tokens.
  name: Ably Tokens API
  phrasing_intents:
  - id: getMe
    intent: Get the current user's token details
    question: Which token is my current user authenticated with?
  phrasing_ops: 1
  slug: ably-tokens-api
artifact_total: 130
asyncapis:
- description: AsyncAPI 3.0 description of the Ably realtime messaging surface. Ably exposes pub/sub channels, presence, push notifications, and history over a native WebSocket-based protocol, with additional access
  name: Ably Realtime Protocol
  slug: ably-asyncapi
collections:
- collection_type: open
  name: Control API v1 apps API
  slug: open-ably-apps-api
- collection_type: open
  name: Control API v1 apps Authentication API
  slug: open-ably-authentication-api
- collection_type: open
  name: Control API v1
  slug: open-ably-control-api
- collection_type: open
  name: Control API v1 apps History API
  slug: open-ably-history-api
- collection_type: open
  name: Control API v1 apps keys API
  slug: open-ably-keys-api
- collection_type: open
  name: Control API v1 apps namespaces API
  slug: open-ably-namespaces-api
- collection_type: open
  name: Platform API
  slug: open-ably-platform-api
- collection_type: open
  name: Control API v1 apps Publishing API
  slug: open-ably-publishing-api
- collection_type: open
  name: Control API v1 apps Push API
  slug: open-ably-push-api
- collection_type: open
  name: Control API v1 apps queues API
  slug: open-ably-queues-api
- collection_type: open
  name: Control API v1 apps rules API
  slug: open-ably-rules-api
- collection_type: open
  name: Control API v1 apps Stats API
  slug: open-ably-stats-api
- collection_type: open
  name: Control API v1 apps Status API
  slug: open-ably-status-api
- collection_type: open
  name: Control API v1 apps tokens API
  slug: open-ably-tokens-api
common:
- group: design
  href: https://artifacts.apis.io/ably/rules/ably-rules.yml
  title: ''
  type: Spectral
  url: rules/ably-rules.yml
- group: design
  href: https://artifacts.apis.io/ably/rules/ably-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ably-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ably/rules/ably-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ably-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ably/json-ld/ably-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ably-context.jsonld
- group: design
  href: https://artifacts.apis.io/ably/vocabulary/ably-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ably-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ably/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ably/data-model/ably-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ably-data-model.yml
- group: build
  href: https://artifacts.apis.io/ably/cli/ably-cli.yml
  title: ''
  type: CLI
  url: cli/ably-cli.yml
- group: operate
  href: https://artifacts.apis.io/ably/changelog/ably-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ably-changelog.yml
- group: design
  href: https://artifacts.apis.io/ably/conventions/ably-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ably-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.ably.com/
- group: auth
  title: ''
  type: Security
  url: https://ably.com/disclosure
- group: operate
  href: https://artifacts.apis.io/ably/lifecycle/ably-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ably-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ably/lifecycle/ably-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ably-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ably/errors/ably-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ably-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ably/conformance/ably-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ably-conformance.yml
- group: other
  href: https://artifacts.apis.io/ably/overlays/ably-apps-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ably-apps-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ably/llms/ably-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ably-llms.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-www-security.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-voltaire-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-voltaire-security.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-security.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-rest-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-rest-security.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/ably/well-known/ably-control-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ably-control-security.txt
- group: agent
  href: https://artifacts.apis.io/ably/well-known/ably-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ably-well-known.yml
- group: other
  href: https://artifacts.apis.io/ably/hosts/ably-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ably-hosts.yml
- group: build
  href: https://artifacts.apis.io/ably/integrations/ably-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ably-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ably/vendors/ably-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ably-vendors.yml
- group: build
  href: https://artifacts.apis.io/ably/packages/ably-packages.yml
  title: ''
  type: Packages
  url: packages/ably-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://ably.com/topic/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ably.com/terms-v1
- group: operate
  title: ''
  type: Support
  url: https://ably.com/support
- group: build
  title: ''
  type: SDKs
  url: https://ably.com/chat/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ably.com/privacy
- group: start
  title: ''
  type: Login
  url: https://ably.com/login
- group: start
  title: ''
  type: SignUp
  url: https://ably.com/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://ably.com/docs/getting-started/flutter.md?source=llms.txt
- group: other
  href: https://artifacts.apis.io/ably/capabilities/ably-capability-edges.yml
  title: Ably Business Capability Map
  type: CapabilityMap
  url: capabilities/ably-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ably.com/
- group: agent
  href: https://artifacts.apis.io/ably/agentic-access/ably-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ably-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ably/security/ably-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ably-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ably/security/ably-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ably-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ably/security/ably-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ably-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ably/authentication/ably-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ably-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ably-realtime
- group: start
  title: ''
  type: Portal
  url: https://ably.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ably.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ably.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ably
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ably.com/
- group: commercial
  href: https://artifacts.apis.io/ably/plans/ably-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ably-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ably/rate-limits/ably-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ably-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ably/finops/ably-finops.yml
  title: ''
  type: FinOps
  url: finops/ably-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://ably.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://voltaire.ably.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ably/ably-ai-transport-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ably/agent-skills
created: '2026-05-08'
description: Ably is a realtime messaging platform that provides pub/sub messaging, presence, push notifications, chat, LiveSync, and AI transport over WebSocket and HTTP. It powers large‑scale applications with low latency, high reliability, and built‑in SDKs for many languages. Ably offers a public OpenAPI specification via its GitHub repository and supports features such as message history, queues, rules, and analytics. The platform is used by enterprises across finance, sports, education, and media to deliver live data streams and interactive experiences at scale.
examples:
- key_count: 6
  name: Ably Requestaccesstoken Example
  slug: ably-requestaccesstoken-example
- key_count: 6
  name: Ably Subscribepushdevicetochannel Example
  slug: ably-subscribepushdevicetochannel-example
finops:
- has_sources: true
  method: derived
  name: Ably Finops
  primary_unit: package
  service_category: ''
  slug: ably-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ably.png
json_schemas:
- name: amqp_external_rule_patch
  property_count: 5
  slug: ably-amqp-external-rule-patch
- name: amqp_external_rule_post
  property_count: 4
  slug: ably-amqp-external-rule-post
- name: amqp_external_rule_response
  property_count: 11
  slug: ably-amqp-external-rule-response
- name: amqp_rule_patch
  property_count: 5
  slug: ably-amqp-rule-patch
- name: amqp_rule_post
  property_count: 5
  slug: ably-amqp-rule-post
- name: amqp_rule_response
  property_count: 11
  slug: ably-amqp-rule-response
- name: app_patch
  property_count: 9
  slug: ably-app-patch
- name: app_pkcs12
  property_count: 2
  slug: ably-app-pkcs12
- name: app_post
  property_count: 9
  slug: ably-app-post
- name: app_response
  property_count: 7
  slug: ably-app-response
- name: aws_access_keys_response
  property_count: 2
  slug: ably-aws-access-keys-response
- name: aws_access_keys
  property_count: 3
  slug: ably-aws-access-keys
- name: aws_assume_role
  property_count: 2
  slug: ably-aws-assume-role
- name: aws_kinesis_rule_patch
  property_count: 5
  slug: ably-aws-kinesis-rule-patch
- name: aws_kinesis_rule_post
  property_count: 5
  slug: ably-aws-kinesis-rule-post
- name: aws_kinesis_rule_response
  property_count: 11
  slug: ably-aws-kinesis-rule-response
- name: aws_lambda_rule_patch
  property_count: 5
  slug: ably-aws-lambda-rule-patch
- name: aws_lambda_rule_post
  property_count: 5
  slug: ably-aws-lambda-rule-post
- name: aws_lambda_rule_response
  property_count: 11
  slug: ably-aws-lambda-rule-response
- name: aws_sqs_rule_patch
  property_count: 5
  slug: ably-aws-sqs-rule-patch
- name: aws_sqs_rule_post
  property_count: 5
  slug: ably-aws-sqs-rule-post
- name: aws_sqs_rule_response
  property_count: 11
  slug: ably-aws-sqs-rule-response
- name: azure_function_rule_patch
  property_count: 5
  slug: ably-azure-function-rule-patch
- name: azure_function_rule_post
  property_count: 5
  slug: ably-azure-function-rule-post
- name: azure_function_rule_response
  property_count: 11
  slug: ably-azure-function-rule-response
- name: ChannelDetails
  property_count: 4
  slug: ably-channel-details
- name: ChannelDetails
  property_count: 4
  slug: ably-channeldetails
- name: ChannelStatus
  property_count: 2
  slug: ably-channelstatus
- name: cloudflare_worker_rule_patch
  property_count: 5
  slug: ably-cloudflare-worker-rule-patch
- name: cloudflare_worker_rule_post
  property_count: 5
  slug: ably-cloudflare-worker-rule-post
- name: cloudflare_worker_rule_response
  property_count: 11
  slug: ably-cloudflare-worker-rule-response
- name: DeviceDetails
  property_count: 8
  slug: ably-device-details
- name: DeviceDetails
  property_count: 8
  slug: ably-devicedetails
- name: error
  property_count: 5
  slug: ably-error
- name: Extras
  property_count: 1
  slug: ably-extras
- name: google_cloud_function_rule_patch
  property_count: 5
  slug: ably-google-cloud-function-rule-patch
- name: google_cloud_function_rule_post
  property_count: 4
  slug: ably-google-cloud-function-rule-post
- name: google_cloud_function_rule_response
  property_count: 11
  slug: ably-google-cloud-function-rule-response
- name: http_rule_patch
  property_count: 5
  slug: ably-http-rule-patch
- name: http_rule_post
  property_count: 5
  slug: ably-http-rule-post
- name: http_rule_response
  property_count: 11
  slug: ably-http-rule-response
- name: ifttt_rule_patch
  property_count: 5
  slug: ably-ifttt-rule-patch
- name: ifttt_rule_post
  property_count: 5
  slug: ably-ifttt-rule-post
- name: ifttt_rule_response
  property_count: 11
  slug: ably-ifttt-rule-response
- name: ingress_postgres_outbox_rule_patch
  property_count: 3
  slug: ably-ingress-postgres-outbox-rule-patch
- name: ingress_postgres_outbox_rule_post
  property_count: 3
  slug: ably-ingress-postgres-outbox-rule-post
- name: ingress_postgres_outbox_rule_response
  property_count: 9
  slug: ably-ingress-postgres-outbox-rule-response
- name: kafka_rule_patch
  property_count: 5
  slug: ably-kafka-rule-patch
- name: kafka_rule_post
  property_count: 5
  slug: ably-kafka-rule-post
- name: kafka_rule_response
  property_count: 11
  slug: ably-kafka-rule-response
- name: key_patch
  property_count: 2
  slug: ably-key-patch
- name: key_post
  property_count: 2
  slug: ably-key-post
- name: key_response
  property_count: 8
  slug: ably-key-response
- name: me
  property_count: 3
  slug: ably-me
- name: Message
  property_count: 8
  slug: ably-message
- name: namespace_patch
  property_count: 9
  slug: ably-namespace-patch
- name: namespace_post
  property_count: 10
  slug: ably-namespace-post
- name: namespace_response
  property_count: 12
  slug: ably-namespace-response
- name: Notification
  property_count: 5
  slug: ably-notification
- name: Occupancy
  property_count: 5
  slug: ably-occupancy
- name: PresenceMessage
  property_count: 8
  slug: ably-presence-message
- name: PresenceMessage
  property_count: 8
  slug: ably-presencemessage
- name: pulsar_rule_patch
  property_count: 5
  slug: ably-pulsar-rule-patch
- name: pulsar_rule_post
  property_count: 5
  slug: ably-pulsar-rule-post
- name: pulsar_rule_response
  property_count: 11
  slug: ably-pulsar-rule-response
- name: pulsar_token_auth
  property_count: 2
  slug: ably-pulsar-token-auth
- name: Push
  property_count: 5
  slug: ably-push
- name: queue_response
  property_count: 13
  slug: ably-queue-response
- name: queue
  property_count: 4
  slug: ably-queue
- name: Recipient
  property_count: 6
  slug: ably-recipient
- name: rule_patch
  property_count: 0
  slug: ably-rule-patch
- name: rule_post
  property_count: 0
  slug: ably-rule-post
- name: rule_response
  property_count: 0
  slug: ably-rule-response
- name: rule_source_patch
  property_count: 2
  slug: ably-rule-source-patch
- name: rule_source
  property_count: 2
  slug: ably-rule-source
- name: SignedTokenRequest
  property_count: 6
  slug: ably-signed-token-request
- name: SignedTokenRequest
  property_count: 1
  slug: ably-signedtokenrequest
- name: TokenDetails
  property_count: 5
  slug: ably-token-details
- name: TokenRequest
  property_count: 5
  slug: ably-token-request
- name: TokenDetails
  property_count: 5
  slug: ably-tokendetails
- name: TokenRequest
  property_count: 5
  slug: ably-tokenrequest
- name: unsupported_rule_response
  property_count: 11
  slug: ably-unsupported-rule-response
- name: zapier_rule_patch
  property_count: 5
  slug: ably-zapier-rule-patch
- name: zapier_rule_post
  property_count: 5
  slug: ably-zapier-rule-post
- name: zapier_rule_response
  property_count: 11
  slug: ably-zapier-rule-response
json_structures:
- name: Ably Structure
  property_count: 0
  slug: ably-structure
jsonld:
- class_count: 76
  name: Ably Context
  property_count: 98
  slug: ably-context
layout: provider
modified: '2026-05-29'
name: Ably
nav: Providers
network: true
overview: 'Ably publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Apps API, Authentication API, History API, and 9 more. Tagged areas include Real-Time, WebSocket, Pub/Sub, Messaging, and Streaming.


  The Ably catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Ably''s developer surface includes CLI, changelog, support, signup flow, getting-started guide, authentication, developer portal, and 50 more developer resources.'
plans:
- name: Ably Plans Pricing
  plan_count: 7
  slug: ably-plans-pricing
- name: Ably Price Estimates
  plan_count: 0
  slug: ably-price-estimates
random_paper: 24
rate_limits:
- limit_count: 8
  name: Ably Rate Limits
  slug: ably-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Ably — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: ably-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ably — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ably-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ably API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: ably-rules
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.62
  coverage:
    artifact_dirs: 44
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 66.9
    discoverability: 83.9
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ably/ably-2026-06-20T163221.png
security:
- kind: authentication
  name: Ably Authentication
  slug: ably-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Ably Domain Security
  slug: ably-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ably Vulnerability Disclosure
  slug: ably-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ably Trust Center
  slug: ably-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: ably-manage-keys
  slug: ably-manage-keys
  url: https://artifacts.apis.io/ably/skills/ably-manage-keys.md
- name: ably-queues-create-list-delete
  slug: ably-queues-create-list-delete
  url: https://artifacts.apis.io/ably/skills/ably-queues-create-list-delete.md
slug: ably
tags:
- Real-Time
- WebSocket
- Pub/Sub
- Messaging
- Streaming
- Push Notifications
- Chat
- Live Sync
website: https://www.ably.com/
---
