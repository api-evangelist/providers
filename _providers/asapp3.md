---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Asapp3 Agentic Access
  operation_count: 56
  slug: asapp3-agentic-access
  summary_line: 56 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Improve agent productivity with AutoCompose API
  name: Asapp3 Auto Compose API
  phrasing_intents:
  - id: getSuggestions
    intent: Get next-message suggestions for a conversation
    question: How do I get suggestions for the agent's next message in a conversation?
  - id: getEvaluation
    intent: Check text for profanity
    question: Can I check a message for profanity before sending it?
  - id: getSpellingCorrection
    intent: Spell-check a word as it's typed
    question: How do I catch a misspelled word while an agent is typing a message?
  - id: createMessageSentEvent
    intent: Track a sent message with its AutoCompose usage
    question: How can I send a usage analytics event for a message an agent sent with AutoCompose?
  - id: createMessageAnalyticEvent
    intent: Record a message-composing analytic event
    question: What can I send to track when an agent picks an AutoCompose suggestion?
  - id: getSettings
    intent: Get AutoCompose settings for an agent
    question: Are any AutoCompose features disabled for an agent?
  - id: getGlobalResponses
    intent: List a company's global responses
    question: What global responses does our company have?
  - id: getCustomResponseCollection
    intent: List an agent's custom responses
    question: What custom responses has this agent saved?
  phrasing_ops: 18
  slug: asapp3-autocompose-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Endpoints for summarizing conversations and retrieving structured data
  name: Asapp3 Auto Summary API
  phrasing_intents:
  - id: getIntent
    intent: Get a conversation's primary intent
    question: What is the main intent behind a conversation?
  - id: getFreeTextSummary
    intent: Get a deprecated free-text summary
    question: Can I still fetch a free-text summary with the deprecated endpoint?
  - id: createFeedbackEvent
    intent: Submit feedback on a summary
    question: How do I send feedback on a generated conversation summary?
  - id: retrieveFreeTextSummary
    intent: Summarize a conversation as plain text
    question: Can I get a short plain-text summary of a conversation?
  - id: retrieveStructuredData
    intent: Get structured data about a conversation
    question: What structured data is known about a conversation?
  phrasing_ops: 5
  slug: asapp3-autosummary-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Get streaming URL to transcribe audio
  name: Asapp3 Auto Transcribe API
  phrasing_intents:
  - id: getStreamingUrl
    intent: Get a websocket URL for real-time transcription
    question: How do I send live audio from a call to ASAPP for real-time transcription?
  phrasing_ops: 1
  slug: asapp3-autotranscribe-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Operations for controlling AutoTranscribe Media Gateway transcription and streaming
  name: Asapp3 AutoTranscribe Media Gateway API
  phrasing_intents:
  - id: startStreaming
    intent: Start transcription for a call
    question: How do I start real-time transcription for a call?
  - id: stopStreaming
    intent: Stop transcription for a call
    question: How do I stop transcription mid-call?
  - id: getTwilioMediaStreams
    intent: Get the Twilio media stream URL
    question: Where should I send the Twilio media stream for transcription?
  phrasing_ops: 3
  slug: asapp3-autotranscribe-media-gateway-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Operations to send conversational inputs to ASAPP AI services
  name: Asapp3 Conversations API
  phrasing_intents:
  - id: createOrUpdateConversation
    intent: Create or update a conversation
    question: How do I start a new conversation with a customer?
  - id: getConversations
    intent: Find a conversation by external ID
    question: How do I find a conversation when I only have my own external ID for it?
  - id: getConversation
    intent: Get a conversation's details
    question: What participants and metadata does a conversation have?
  - id: createMessage
    intent: Add a message to a conversation
    question: How do I record a new message in a conversation?
  - id: getMessages
    intent: List the messages in a conversation
    question: What has been said in a conversation so far?
  - id: getMessage
    intent: Get one message from a conversation
    question: What does a specific message in a conversation say?
  - id: createBatchMessages
    intent: Add several messages to a conversation at once
    question: How do I import a batch of messages into a conversation?
  - id: getMessagesByExternalId
    intent: List messages by my external ID
    question: How do I get all messages from a conversation when I only have my external ID?
  phrasing_ops: 9
  slug: asapp3-conversations-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: API to get client exports
  name: Asapp3 File Exporter API
  phrasing_intents:
  - id: listFeeds
    intent: List file export feeds
    question: Which file export feeds are available for my company?
  - id: listFeedVersions
    intent: List versions of a file export feed
    question: What versions exist for a given file export feed?
  - id: listFeedFormats
    intent: List formats a feed version can be exported in
    question: Which export formats are available for a feed version?
  - id: listFeedDates
    intent: List dates a feed version is available for
    question: On which dates is a feed version available for export?
  - id: listFeedIntervals
    intent: List intervals a feed version is available for
    question: What time intervals does a feed version cover?
  - id: listFeedFiles
    intent: List files in a feed export
    question: Which files are in a feed export for a date and interval?
  - id: listFeedFile
    intent: Get a file from a feed export
    question: How do I download a file from a feed export?
  phrasing_ops: 7
  slug: asapp3-file-exporter-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Operations to send messages and trigger GenerativeAgent to respond or query the current state
  name: Asapp3 Generative Agent API
  phrasing_intents:
  - id: postAnalyze
    intent: Trigger a bot reply to a customer message
    question: How does the bot generate a reply after a customer message?
  - id: postStreams
    intent: Get a streaming URL for bot events
    question: How do I start a streaming connection for bot replies?
  - id: getState
    intent: Get the bot's state for a conversation
    question: What state is the generative agent in for a conversation?
  phrasing_ops: 3
  slug: asapp3-generativeagent-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Operations to ensure that ASAPP APIs are up and running.
  name: Asapp3 Health Check API
  phrasing_intents:
  - id: getV1Health
    intent: Check the API platform's health
    question: Is the ASAPP API platform up and running?
  phrasing_ops: 1
  slug: asapp3-health-check-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: Operations to submit and retrieve Articles to the GenerativeAgent Knowledge Base.
  name: Asapp3 Knowledge Base API
  phrasing_intents:
  - id: createSubmission
    intent: Submit a new article or update
    question: How do I add a new article to the knowledge base through the API?
  - id: getSubmission
    intent: Get a knowledge base submission
    question: What's the status of a knowledge base submission I created?
  - id: getArticle
    intent: Get a published knowledge base article
    question: Is a particular knowledge base article approved yet?
  phrasing_ops: 3
  slug: asapp3-knowledge-base-api
- baseURL: https://api.sandbox.asapp.com
  baseurl_source: declared
  description: API to submit entity's attributes to ASAPP
  name: Asapp3 Metadata API
  phrasing_intents:
  - id: singleAgentMetadata
    intent: Add one agent's metadata
    question: How do I record an agent's hire date and concurrency for AutoCompose suggestions?
  - id: manyAgentMetadata
    intent: Add several agent metadata records
    question: Can I bulk load metadata for many agents in one request?
  - id: singleConvoMetadata
    intent: Add one conversation's metadata
    question: How do I tag a single conversation with its line of business and device type?
  - id: manyConversationMetadata
    intent: Add several conversation metadata records
    question: Can I bulk load metadata for many conversations?
  - id: singleCustomerMetadata
    intent: Add one customer's metadata
    question: How do I record a customer's phone number and address for AutoCompose?
  - id: manyCustomerMetadata
    intent: Add several customer metadata records
    question: Can I bulk load customer metadata for many customers?
  phrasing_ops: 6
  slug: asapp3-metadata-api
artifact_total: 54
asyncapis:
- description: ''
  name: Asapp3 Webhooks
  slug: asapp3-webhooks
common:
- group: other
  href: https://artifacts.apis.io/asapp3/capabilities/asapp3-capability-edges.yml
  title: Asapp3 Business Capability Map
  type: CapabilityMap
  url: capabilities/asapp3-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asapp3/agentic-access/asapp3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asapp3-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/asapp3/rate-limits/asapp3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/asapp3-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/asapp3/rules/asapp3-rules.yml
  title: ''
  type: Spectral
  url: rules/asapp3-rules.yml
- group: design
  href: https://artifacts.apis.io/asapp3/json-ld/asapp3-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asapp3-context.jsonld
- group: design
  href: https://artifacts.apis.io/asapp3/vocabulary/asapp3-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asapp3-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asapp3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/asapp3/asyncapi/asapp3-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asapp3-webhooks.yml
- group: design
  href: https://artifacts.apis.io/asapp3/data-model/asapp3-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asapp3-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.asapp.com/
- group: auth
  href: https://artifacts.apis.io/asapp3/authentication/asapp3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asapp3-authentication.yml
- group: design
  href: https://artifacts.apis.io/asapp3/errors/asapp3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asapp3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asapp3/conformance/asapp3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asapp3-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asapp3/llms/asapp3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asapp3-llms.txt
- group: other
  href: https://artifacts.apis.io/asapp3/a2a/asapp3-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/asapp3-a2a.yml
- group: auth
  href: https://artifacts.apis.io/asapp3/well-known/asapp3-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/asapp3-status-security.txt
- group: agent
  href: https://artifacts.apis.io/asapp3/well-known/asapp3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asapp3-well-known.yml
- group: other
  href: https://artifacts.apis.io/asapp3/hosts/asapp3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asapp3-hosts.yml
- group: other
  href: https://artifacts.apis.io/asapp3/vendors/asapp3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asapp3-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.asapp.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asapp.com/access/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asapp.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.asapp.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asappinc
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.asapp.com/releases/overview
- group: company
  title: ''
  type: Blog
  url: https://www.asapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asapp.com/generativeagent/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.asapp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asapp.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/asapp3/security/asapp3-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asapp3-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asapp3/security/asapp3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asapp3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asapp.com
- group: other
  href: https://artifacts.apis.io/asapp3/privacy/asapp3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asapp3-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.asapp.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.asapp.com/.well-known/skills/index.json
created: '2026-09-26'
description: ASAPP (formerly Asapp3) is a leading AI‑powered customer experience platform for enterprise contact centers. It provides generative AI agents, human‑in‑the‑loop workflows, and real‑time interaction intelligence to automate and augment customer service across voice, digital and human channels. The platform integrates with existing systems, offers safety and security guardrails, and is backed by extensive AI research and patents, serving industries such as finance, healthcare, retail, and telecommunications.
image: https://cdn.prod.website-files.com/6436aca7069acc764910d397/685d7d32c1b63f6563bf2fd7_Primary%20Opengraph.png
json_schemas:
- name: AgentMetadata
  property_count: 22
  slug: asapp3-agent-metadata
- name: Article
  property_count: 14
  slug: asapp3-article
- name: AuthObject
  property_count: 3
  slug: asapp3-auth-object
- name: ConversationMetadata
  property_count: 18
  slug: asapp3-conversation-metadata
- name: Conversation
  property_count: 5
  slug: asapp3-conversation
- name: FreeTextSummaryFeedback
  property_count: 3
  slug: asapp3-free-text-summary-feedback
- name: FreeTextSummaryRequest
  property_count: 0
  slug: asapp3-free-text-summary-request
- name: FreeTextSummaryResponse
  property_count: 3
  slug: asapp3-free-text-summary-response
- name: GetFeedFileRequest
  property_count: 6
  slug: asapp3-get-feed-file-request
- name: GetFeedFileResponse
  property_count: 7
  slug: asapp3-get-feed-file-response
- name: GetMessageResponse
  property_count: 5
  slug: asapp3-get-message-response
- name: GetMessagesResponse
  property_count: 1
  slug: asapp3-get-messages-response
- name: GetTwilioMediaStreamsResponse
  property_count: 1
  slug: asapp3-get-twilio-media-streams-response
- name: health-check
  property_count: 1
  slug: asapp3-health-check
- name: IntentResponse
  property_count: 2
  slug: asapp3-intent-response
- name: ListFeedFilesRequest
  property_count: 5
  slug: asapp3-list-feed-files-request
- name: ListFeedFilesResponse
  property_count: 6
  slug: asapp3-list-feed-files-response
- name: ListFeedIntervalsRequest
  property_count: 4
  slug: asapp3-list-feed-intervals-request
- name: ListFeedIntervalsResponse
  property_count: 5
  slug: asapp3-list-feed-intervals-response
- name: MessageAnalyticEvent
  property_count: 7
  slug: asapp3-message-analytic-event
- name: Message
  property_count: 3
  slug: asapp3-message
- name: MessageSentEvent
  property_count: 13
  slug: asapp3-message-sent-event
- name: StartStreamingRequest
  property_count: 8
  slug: asapp3-start-streaming-request
- name: StartStreamingResponse
  property_count: 3
  slug: asapp3-start-streaming-response
- name: StopStreamingRequest
  property_count: 2
  slug: asapp3-stop-streaming-request
- name: StopStreamingResponse
  property_count: 3
  slug: asapp3-stop-streaming-response
- name: StreamingUrl
  property_count: 1
  slug: asapp3-streaming-url
- name: StructuredDataRequest
  property_count: 0
  slug: asapp3-structured-data-request
- name: StructuredDataResponse
  property_count: 3
  slug: asapp3-structured-data-response
- name: SubmissionRequest
  property_count: 7
  slug: asapp3-submission-request
- name: TimeBasedConversation
  property_count: 6
  slug: asapp3-time-based-conversation
jsonld:
- class_count: 101
  name: Asapp3 Context
  property_count: 178
  slug: asapp3-context
layout: provider
modified: '2026-09-26'
name: Asapp3
nav: Providers
network: true
overview: 'Asapp3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auto Compose API, Auto Summary API, Auto Transcribe API, and 7 more. Tagged areas include Artificial Intelligence, Customer Experience, Enterprise, Contact Center, and Platform.


  The Asapp3 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Asapp3''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, documentation, API reference, and 28 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 2
  name: Asapp3 Rate Limits
  slug: asapp3-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Asapp3 API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 5
  slug: asapp3-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 54.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 78.4
    developer_ergonomics: 39.0
    discoverability: 85.7
    operational_transparency: 69.0
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/asapp3/asapp3-2026-10-11T100458.png
security:
- kind: authentication
  name: Asapp3 Authentication
  slug: asapp3-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Asapp3 Domain Security
  slug: asapp3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Asapp3 Trust Center
  slug: asapp3-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 5
skills:
- name: asapp3-auto-summary-workflow
  slug: asapp3-auto-summary-workflow
  url: https://artifacts.apis.io/asapp3/skills/asapp3-auto-summary-workflow.md
- name: asapp3-compose-message
  slug: asapp3-compose-message
  url: https://artifacts.apis.io/asapp3/skills/asapp3-compose-message.md
- name: asapp3-create-conversation-with-message
  slug: asapp3-create-conversation-with-message
  url: https://artifacts.apis.io/asapp3/skills/asapp3-create-conversation-with-message.md
- name: asapp3-retrieve-feed-file
  slug: asapp3-retrieve-feed-file
  url: https://artifacts.apis.io/asapp3/skills/asapp3-retrieve-feed-file.md
- name: asapp3-start-media-stream
  slug: asapp3-start-media-stream
  url: https://artifacts.apis.io/asapp3/skills/asapp3-start-media-stream.md
slug: asapp3
tags:
- Artificial Intelligence
- Customer Experience
- Enterprise
- Contact Center
- Platform
- Company
website: https://www.asapp.com
---
