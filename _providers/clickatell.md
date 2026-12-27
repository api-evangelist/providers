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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Clickatell Agentic Access
  operation_count: 29
  slug: clickatell-agentic-access
  summary_line: 29 operations · 20 acting
api_count: 7
apis:
- baseURL: https://chat2pay-service.clickatell.com
  baseurl_source: declared
  description: The Chat 2 Pay API API from Clickatell — 8 operation(s) for chat 2 pay api.
  name: Clickatell Chat 2 Pay API
  phrasing_intents:
  - id: updateIntegrationStatus
    intent: Enable or disable Chat 2 Pay integration
    question: How do I disable Chat 2 Pay for my application?
  - id: reverseTransaction
    intent: Reverse an authorization or void a capture
    question: Can I reverse a payment authorization made through Chat 2 Pay?
  - id: capturePayment
    intent: Capture an authorized payment amount
    question: How do I capture the amount of a payment authorization?
  - id: createPayByLinkTransactionLog
    intent: Send a payment link to a customer
    question: How do I send a payment link to a customer over WhatsApp or SMS?
  - id: createPaymentReceipt
    intent: Send a receipt link to a customer
    question: How do I send my customer a link to their order receipt?
  - id: cancelLink
    intent: Cancel a payment link
    question: Can I cancel a payment link before it's clicked?
  - id: getTransactionStatus
    intent: Get a payment link's status
    question: Has the customer paid the amount on a payment link?
  - id: getConfigSettings
    intent: Get Chat 2 Pay configuration
    question: What configuration is set up for my Chat 2 Pay product?
  phrasing_ops: 8
  slug: clickatell-chat-2-pay-api-api
- baseURL: https://your-server.com
  baseurl_source: declared
  description: The Chat 2 Pay API Client Callbacks API from Clickatell — 3 operation(s) for chat 2 pay api client callbacks.
  name: Clickatell Chat 2 Pay API Client Callbacks API
  phrasing_intents:
  - id: testTransactionStatusChangeNotification
    intent: Receive payment link status change notifications
    question: What status changes does the payment link status change callback report?
  - id: testPaymentStatusChangeNotification
    intent: Receive a payment status change notification
    question: What does a payment status change notification include when a payment is captured or reversed?
  - id: testConfigChangeNotification
    intent: Receive Chat 2 Pay configuration change notifications
    question: What happens when a currency is removed from Chat 2 Pay?
  phrasing_ops: 3
  slug: clickatell-chat-2-pay-api-client-callbacks-api
- baseURL: https://flow-callback.clickatell.com
  baseurl_source: declared
  description: The External Link Callback API from Clickatell — 1 operation(s) for external link callback.
  name: Clickatell External Link Callback API
  phrasing_intents:
  - id: postCallback
    intent: Send a user to an external link
    question: How do I send a user to an external web page from a Flow conversation?
  phrasing_ops: 1
  slug: clickatell-external-link-callback-api
- baseURL: https://platform.clickatell.com
  baseurl_source: declared
  description: The One API API from Clickatell — 6 operation(s) for one api.
  name: Clickatell One API
  phrasing_intents:
  - id: messageStatus
    intent: Check the status of a sent message
    question: Has the message I sent been delivered to each channel?
  - id: sendMessages
    intent: Send a text message
    question: How do I send a text message to a customer?
  - id: sendBusinessStatusNotification
    intent: Send a business read receipt
    question: How do I confirm a message was read by the business?
  - id: getMetadata
    intent: Get metadata for an uploaded media file
    question: What is the size and type of a media file I uploaded?
  - id: downloadFile
    intent: Download an uploaded media file
    question: How do I download a media file I uploaded?
  - id: uploadFile
    intent: Upload a media file
    question: How do I upload a photo or video for sending?
  - id: accountMessagingBalance
    intent: Check my messaging account balance
    question: How much credit is left on my messaging account?
  phrasing_ops: 7
  slug: clickatell-one-api-api
- baseURL: http://customer-server
  baseurl_source: contract
  description: '<b>Forward Compatibility</b><br>While the basic callback structure will remain constant:<br><pre> { "integrationId": "string", "integrationName": "string", "event": {} }</pre>There are constant additi'
  name: Clickatell One API Client Callbacks API
  phrasing_intents:
  - id: sendPostOmniReplyCallback
    intent: Handle a customer's One API reply callback
    question: What does a customer's One API reply callback contain?
  - id: sendPostOmniStatusCallback
    intent: Handle a customer's One API status callback
    question: What does a customer's One API status callback contain?
  phrasing_ops: 2
  slug: clickatell-one-api-client-callbacks-api
- baseURL: https://platform.clickatell.com
  baseurl_source: declared
  description: The SMS API API from Clickatell — 3 operation(s) for sms api.
  name: Clickatell SMS API
  phrasing_intents:
  - id: sendMessageREST_1
    intent: Send an SMS via the REST integration
    question: How do I send an SMS using the REST integration?
  - id: sendBulkMessageREST
    intent: Send a batch of SMS messages
    question: Can I send many SMS messages in one request?
  - id: sendMessageHTTP
    intent: Send an SMS via the HTTP integration
    question: How do I send an SMS using the HTTP integration?
  phrasing_ops: 3
  slug: clickatell-sms-api-api
- baseURL: http://customer-server
  baseurl_source: contract
  description: The SMS Client Callbacks API from Clickatell — 2 operation(s) for sms client callbacks.
  name: Clickatell SMS Client Callbacks API
  phrasing_intents:
  - id: sendGetSmsStatusCallback
    intent: Get SMS delivery status via GET
    question: Can I check whether an SMS was delivered using a GET request?
  - id: sendPostSmsStatusCallback
    intent: Post SMS delivery status
    question: How do I send a delivery receipt back to Clickatell?
  - id: sendGetSmsReplyCallback
    intent: Get an SMS reply via GET
    question: Can I read an inbound SMS reply with a GET request?
  - id: sendPostSmsReplyCallback
    intent: Post an SMS reply
    question: How do I send an inbound SMS reply back to Clickatell?
  phrasing_ops: 4
  slug: clickatell-sms-client-callbacks-api
- baseURL: https://flow-callback.clickatell.com
  baseurl_source: declared
  description: The Wait for Callback API from Clickatell — 1 operation(s) for wait for callback.
  name: Clickatell Wait for Callback API
  phrasing_intents:
  - id: postChatCallback
    intent: Wait for a callback from an external system
    question: How do I pause a chat flow until an external system sends a callback?
  phrasing_ops: 1
  slug: clickatell-wait-for-callback-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/clickatell/capabilities/clickatell-capability-edges.yml
  title: Clickatell Business Capability Map
  type: CapabilityMap
  url: capabilities/clickatell-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/clickatell/integrations/clickatell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clickatell-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/clickatell/agentic-access/clickatell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clickatell-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/clickatell/rules/clickatell-rules.yml
  title: ''
  type: Spectral
  url: rules/clickatell-rules.yml
- group: design
  href: https://artifacts.apis.io/clickatell/json-ld/clickatell-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clickatell-context.jsonld
- group: design
  href: https://artifacts.apis.io/clickatell/vocabulary/clickatell-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clickatell-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clickatell/data-model/clickatell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clickatell-data-model.yml
- group: design
  href: https://artifacts.apis.io/clickatell/errors/clickatell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clickatell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clickatell/conformance/clickatell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clickatell-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clickatell/llms/clickatell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickatell-llms.txt
- group: agent
  href: https://artifacts.apis.io/clickatell/well-known/clickatell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clickatell-well-known.yml
- group: other
  href: https://artifacts.apis.io/clickatell/hosts/clickatell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickatell-hosts.yml
- group: other
  href: https://artifacts.apis.io/clickatell/vendors/clickatell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clickatell-vendors.yml
- group: build
  href: https://artifacts.apis.io/clickatell/packages/clickatell-packages.yml
  title: ''
  type: SDKs
  url: packages/clickatell-packages.yml
- group: build
  href: https://artifacts.apis.io/clickatell/packages/clickatell-packages.yml
  title: ''
  type: Packages
  url: packages/clickatell-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.clickatell.com/whatsapp/getting-started/whatsapp
- group: auth
  href: https://artifacts.apis.io/clickatell/authentication/clickatell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickatell-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clickatell/security/clickatell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickatell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clickatell.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.clickatell.com/developers-api-reference/reference/clickatell-api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.clickatell.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.clickatell.com/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clickatell.com/packages/
- group: operate
  title: ''
  type: Support
  url: https://help.clickatell.com/
- group: auth
  title: ''
  type: Security
  url: https://www.clickatell.com/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://help.clickatell.com/llms.txt
created: '2026-10-13'
description: Clickatell is a chat commerce and CPaaS company offering SMS and WhatsApp messaging (One API), the SMS API, Chat 2 Pay payments-in-chat, and Chat Flow workflow APIs for businesses.
json_schemas:
- name: DetailedWidgetConfigResponse
  property_count: 7
  slug: clickatell-detailed-widget-config-response
- name: Externallink
  property_count: 3
  slug: clickatell-externallink
- name: OmniMediaUploadResponse
  property_count: 3
  slug: clickatell-omni-media-upload-response
- name: OmniMessageListResponse
  property_count: 3
  slug: clickatell-omni-message-list-response
- name: OmniMessageStatusResponse
  property_count: 2
  slug: clickatell-omni-message-status-response
- name: OmniReplyCallbackRequest
  property_count: 3
  slug: clickatell-omni-reply-callback-request
- name: OmniStatusCallbackRequest
  property_count: 3
  slug: clickatell-omni-status-callback-request
- name: PayByLinkRequest
  property_count: 18
  slug: clickatell-pay-by-link-request
- name: PayByLinkTransactionLogResponse
  property_count: 8
  slug: clickatell-pay-by-link-transaction-log-response
- name: PaymentGatewayOperationResultResponse
  property_count: 13
  slug: clickatell-payment-gateway-operation-result-response
- name: PaymentReceiptResponse
  property_count: 6
  slug: clickatell-payment-receipt-response
- name: ReplyStatusNotificationRequest
  property_count: 1
  slug: clickatell-reply-status-notification-request
- name: SendBulkMessageRequest
  property_count: 1
  slug: clickatell-send-bulk-message-request
- name: SendMessageRequest
  property_count: 9
  slug: clickatell-send-message-request
- name: SendMessagesListResponse
  property_count: 4
  slug: clickatell-send-messages-list-response
- name: SendOmniChannelMessagesRequest
  property_count: 1
  slug: clickatell-send-omni-channel-messages-request
- name: SendPaymentOutcomeRequest
  property_count: 12
  slug: clickatell-send-payment-outcome-request
- name: SendReplyMessageRequest
  property_count: 11
  slug: clickatell-send-reply-message-request
- name: Sms status callback
  property_count: 10
  slug: clickatell-sms-status-callback
- name: TransactionStatusEndpointResponse
  property_count: 22
  slug: clickatell-transaction-status-endpoint-response
- name: TransactionStatusNotificationResponse
  property_count: 21
  slug: clickatell-transaction-status-notification-response
- name: Waitforcallback
  property_count: 0
  slug: clickatell-waitforcallback
- name: WhatsAppNotificationListResponse
  property_count: 3
  slug: clickatell-whats-app-notification-list-response
- name: WidgetConfigResponse
  property_count: 7
  slug: clickatell-widget-config-response
jsonld:
- class_count: 93
  name: Clickatell Context
  property_count: 190
  slug: clickatell-context
layout: provider
modified: '2026-10-13'
name: Clickatell
nav: Providers
network: true
overview: 'Clickatell publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Chat 2 Pay API, Chat 2 Pay API Client Callbacks API, External Link Callback API, and 5 more. Tagged areas include Company, SMS, WhatsApp, Messaging, and CPaaS.


  The Clickatell catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clickatell''s developer surface includes getting-started guide, authentication, documentation, changelog, pricing, support, and 20 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Clickatell API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: clickatell-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 20.4
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.8
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clickatell/clickatell-2026-11-03T124408.png
security:
- kind: authentication
  name: Clickatell Authentication
  slug: clickatell-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Clickatell Domain Security
  slug: clickatell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clickatell
tags:
- Company
- SMS
- WhatsApp
- Messaging
- CPaaS
- Chat Commerce
- Payments
website: https://www.clickatell.com
---
