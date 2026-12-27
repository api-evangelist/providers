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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: ASAPP Agentic Access
  operation_count: 81
  slug: asapp-agentic-access
  summary_line: 81 operations · 41 acting · 1 human-in-the-loop
api_count: 13
apis:
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Improve agent productivity with AutoCompose API
  name: ASAPP AutoCompose API
  phrasing_intents:
  - id: getSuggestions
    intent: Get next-agent message suggestions
    question: How does AutoCompose suggest the next agent reply in a conversation?
  - id: getEvaluation
    intent: Check text for profanity
    question: How do I check a message for profanity before sending it?
  - id: getSpellingCorrection
    intent: Spell-check a typed message
    question: How do I catch spelling mistakes as an agent types a message?
  - id: createMessageSentEvent
    intent: Record a message sent with AutoCompose
    question: How do I log that an agent sent a message with AutoCompose suggestions?
  - id: createMessageAnalyticEvent
    intent: Record a message composition action
    question: How do I tell AutoCompose I inserted a suggested phrase?
  - id: getSettings
    intent: Get AutoCompose settings for an agent
    question: Which AutoCompose features are disabled for a given agent?
  - id: getGlobalResponses
    intent: List a company's global responses
    question: What global responses are saved across my company?
  - id: getCustomResponseCollection
    intent: List an agent's custom responses
    question: What custom responses has this agent saved?
  phrasing_ops: 18
  slug: asapp-autocompose-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Endpoints for summarizing conversations and retrieving structured data
  name: ASAPP AutoSummary API
  phrasing_intents:
  - id: getIntent
    intent: Get the intent of a conversation
    question: What is the main intent behind a conversation?
  - id: createIntent
    intent: Create a conversation intent
    question: How do I set the intent of a conversation?
  - id: getFreeTextSummary
    intent: Get a free-text summary of a conversation (deprecated)
    question: Can I still get a free-text summary of a conversation with the older GET endpoint?
  - id: createFeedbackEvent
    intent: Submit feedback on a free-text summary
    question: How do I give feedback on a conversation summary?
  - id: retrieveFreeTextSummary
    intent: Retrieve a free-text summary of a conversation
    question: How do I get a concise summary of a conversation?
  - id: retrieveStructuredData
    intent: Retrieve structured data about a conversation
    question: What structured data is already known about a conversation?
  phrasing_ops: 6
  slug: asapp-autosummary-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Get streaming URL to transcribe audio
  name: ASAPP AutoTranscribe API
  phrasing_intents:
  - id: getStreamingUrl
    intent: Get a real-time audio transcription stream
    question: How do I stream audio for real-time transcription?
  phrasing_ops: 1
  slug: asapp-autotranscribe-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Operations for controlling AutoTranscribe Media Gateway transcription and streaming
  name: ASAPP AutoTranscribe Media Gateway API
  phrasing_intents:
  - id: startStreaming
    intent: Start auto-transcribing a call
    question: How do I start transcription for a call that's already in progress?
  - id: stopStreaming
    intent: Stop auto-transcribing a call
    question: How do I stop transcription mid-call?
  - id: getTwilioMediaStreams
    intent: Get the Twilio media stream URL
    question: Where do I send the Twilio media stream for transcription?
  phrasing_ops: 3
  slug: asapp-autotranscribe-media-gateway-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Operations to manage ASAPP configurations
  name: ASAPP Configuration API
  phrasing_intents:
  - id: getCustomVocabularyConfigurations
    intent: List custom vocabularies
    question: Which custom vocabularies have I added to improve transcription accuracy?
  - id: postCustomVocabularyConfiguration
    intent: Add a custom vocabulary
    question: How do I teach the transcription service to recognize a technical term like IEEE?
  - id: getCustomVocabularyConfiguration
    intent: Get a custom vocabulary
    question: What phrases and pronunciations are in one custom vocabulary?
  - id: deleteCustomVocabularyConfiguration
    intent: Delete a custom vocabulary
    question: Can I remove a custom vocabulary I no longer need?
  - id: listRedactionEntities
    intent: List redaction entities
    question: Which sensitive data types can be redacted across my redaction policies?
  - id: getRedactionEntity
    intent: Get a redaction entity
    question: Which policies are enabled for one redaction entity?
  - id: updateRedactionEntity
    intent: Update a redaction entity's policies
    question: Can I disable redaction for customer-facing content only, leaving the rest on?
  - id: getStructuredDataFields
    intent: List structured data fields
    question: Which structured data fields are configured for extracting information from conversations?
  phrasing_ops: 17
  slug: asapp-configuration-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Operations to send conversational inputs to ASAPP AI services
  name: ASAPP Conversations API
  phrasing_intents:
  - id: createOrUpdateConversation
    intent: Create or update a conversation
    question: How do I start a conversation with a customer and assign an agent?
  - id: getConversations
    intent: Find a conversation by external ID
    question: How do I find the conversation ID for a customer using my own external ID?
  - id: getConversation
    intent: Get a conversation's details
    question: Who are the participants in a conversation and what metadata does it carry?
  - id: createMessage
    intent: Add a message to a conversation
    question: How do I record a new message in a conversation?
  - id: getMessages
    intent: List messages in a conversation
    question: What has been said in a conversation so far?
  - id: getMessage
    intent: Get one message from a conversation
    question: What does a single message in a conversation say?
  - id: createBatchMessages
    intent: Add several messages to a conversation at once
    question: How do I import a batch of messages into a conversation?
  - id: getMessagesByExternalId
    intent: List messages by my external ID
    question: Can I get all messages from a conversation using my own external ID?
  phrasing_ops: 9
  slug: asapp-conversations-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: end the connection of a call with GenAgent
  name: ASAPP Disengage API
  phrasing_intents:
  - id: disengage
    intent: Disengage GenAgent from a conversation
    question: How do I stop GenAgent from a call?
  phrasing_ops: 1
  slug: asapp-disengage-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: establish the connection of a call with GenAgent
  name: ASAPP Engage API
  phrasing_intents:
  - id: engage
    intent: Start a GenAgent conversation
    question: How do I start a GenAgent conversation for a call?
  phrasing_ops: 1
  slug: asapp-engage-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: API to get client exports
  name: ASAPP File Exporter API
  phrasing_intents:
  - id: listFeeds
    intent: List file export feeds
    question: Which file export feeds are available for my company?
  - id: listFeedVersions
    intent: List versions of a file export feed
    question: What versions exist for a given file export feed?
  - id: listFeedFormats
    intent: List formats a feed version can be exported in
    question: Which file formats can a feed version be exported as?
  - id: listFeedDates
    intent: List dates a feed version is available for
    question: On which dates is a feed version available for export?
  - id: listFeedIntervals
    intent: List intervals a feed date is split into
    question: How are the data for a feed date split into intervals?
  - id: listFeedFiles
    intent: List files for a feed interval
    question: Which files are available for a feed interval?
  - id: listFeedFile
    intent: Get a file URL for a feed interval
    question: How do I get a download link for a feed file?
  phrasing_ops: 7
  slug: asapp-file-exporter-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Operations to send messages and trigger GenerativeAgent to respond or query the current state
  name: ASAPP GenerativeAgent API
  phrasing_intents:
  - id: postAnalyze
    intent: Analyze a customer's message with GenerativeAgent
    question: How does GenerativeAgent analyze a customer's message after a live agent drops out?
  - id: postStreams
    intent: Create a streaming URL for event streaming
    question: How do I get a streaming URL for event streaming before calling other endpoints?
  - id: getState
    intent: Get the generative agent's state for a conversation
    question: What state is the generative agent in for a given conversation?
  - id: createCallTransfer
    intent: Transfer a call to the generative agent
    question: How do I transfer a call from my IVR or contact center to GenerativeAgent?
  - id: getCallTransfer
    intent: Get a call transfer record
    question: What is the status of a specific call transfer?
  - id: lookupCallTransfer
    intent: Match a phone number to a call transfer
    question: How does the system match an incoming phone number to a call transfer?
  - id: completeCallTransfer
    intent: Release a phone number after a call transfer
    question: How do I release a temporary phone number back to the pool after a call transfer?
  phrasing_ops: 7
  slug: asapp-generativeagent-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: Operations to ensure that ASAPP APIs are up and running.
  name: ASAPP Health Check API
  phrasing_intents:
  - id: getV1Health
    intent: Check the API platform's health
    question: Is the ASAPP API platform up right now?
  phrasing_ops: 1
  slug: asapp-health-check-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: The Knowledge Base API from ASAPP — 3 operation(s) for knowledge base.
  name: ASAPP Knowledge Base API
  phrasing_intents:
  - id: createSubmission
    intent: Submit a new article or edit
    question: How do I add a new article to the knowledge base?
  - id: getSubmission
    intent: Get a knowledge base submission
    question: What is the status of a knowledge base submission I created?
  - id: getArticle
    intent: Get a published knowledge base article
    question: Is a particular knowledge base article approved yet?
  phrasing_ops: 3
  slug: asapp-knowledge-base-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: API to submit entity's attributes to ASAPP
  name: ASAPP Metadata API
  phrasing_intents:
  - id: singleAgentMetadata
    intent: Add one agent's metadata
    question: How do I record an agent's job title and shift for AutoCompose suggestions?
  - id: manyAgentMetadata
    intent: Add many agents' metadata in one request
    question: Can I bulk-load metadata for several agents in a single request?
  - id: singleConvoMetadata
    intent: Add one conversation's metadata
    question: How do I tag a conversation with its campaign and device type?
  - id: manyConversationMetadata
    intent: Add many conversations' metadata in one request
    question: Can I bulk-load metadata for several conversations at once?
  - id: singleCustomerMetadata
    intent: Add one customer's metadata
    question: How do I record a customer's phone number and address for AutoCompose?
  - id: manyCustomerMetadata
    intent: Add many customers' metadata in one request
    question: Can I bulk-load customer metadata for several customers?
  phrasing_ops: 6
  slug: asapp-metadata-api
- baseURL: https://api.asapp.com
  baseurl_source: declared
  description: The Twilio Media Stream API from ASAPP — 1 operation(s) for twilio media stream.
  name: ASAPP Twilio Media Stream API
  phrasing_intents:
  - id: getTwilioMediaStreams
    intent: Get the media stream URL for a voice agent
    question: Where should I send the media stream for a voice agent?
  phrasing_ops: 1
  slug: asapp-twilio-media-stream-api
artifact_total: 39
asyncapis:
- description: ''
  name: Asapp Realtime Events Webhooks
  slug: asapp-realtime-events-webhooks
collections:
- collection_type: open
  name: AutoCompose API
  slug: open-asapp-autocompose-api
- collection_type: open
  name: AutoCompose AutoSummary API
  slug: open-asapp-autosummary-api
- collection_type: open
  name: AutoCompose AutoTranscribe API
  slug: open-asapp-autotranscribe-api
- collection_type: open
  name: AutoCompose AutoTranscribe Media Gateway API
  slug: open-asapp-autotranscribe-media-gateway-api
- collection_type: open
  name: AutoCompose Configuration API
  slug: open-asapp-configuration-api
- collection_type: open
  name: AutoCompose Conversations API
  slug: open-asapp-conversations-api
- collection_type: open
  name: AutoCompose Disengage API
  slug: open-asapp-disengage-api
- collection_type: open
  name: AutoCompose Engage API
  slug: open-asapp-engage-api
- collection_type: open
  name: AutoCompose File Exporter API
  slug: open-asapp-file-exporter-api
- collection_type: open
  name: AutoCompose GenerativeAgent API
  slug: open-asapp-generativeagent-api
- collection_type: open
  name: AutoCompose Health Check API
  slug: open-asapp-health-check-api
- collection_type: open
  name: AutoCompose Knowledge Base API
  slug: open-asapp-knowledge-base-api
- collection_type: open
  name: AutoCompose Metadata API
  slug: open-asapp-metadata-api
- collection_type: open
  name: AutoCompose Twilio Media Stream API
  slug: open-asapp-twilio-media-stream-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.asapp.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/asapp/capabilities/asapp-capability-edges.yml
  title: ASAPP Business Capability Map
  type: CapabilityMap
  url: capabilities/asapp-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/asapp/overlays/asapp-autosummary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/asapp-autosummary-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.asapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asapp.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asapp.com/apis/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asapp.com/getting-started/developers
- group: auth
  href: https://artifacts.apis.io/asapp/authentication/asapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asapp-authentication.yml
- group: design
  href: https://artifacts.apis.io/asapp/conventions/asapp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asapp-conventions.yml
- group: design
  href: https://artifacts.apis.io/asapp/errors/asapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asapp/data-model/asapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asapp-data-model.yml
- group: design
  href: https://artifacts.apis.io/asapp/lifecycle/asapp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asapp-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asapp.com
- group: operate
  href: https://artifacts.apis.io/asapp/changelog/asapp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asapp-changelog.yml
- group: start
  href: https://artifacts.apis.io/asapp/sandbox/asapp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/asapp-sandbox.yml
- group: build
  href: https://artifacts.apis.io/asapp/packages/asapp-packages.yml
  title: ''
  type: Packages
  url: packages/asapp-packages.yml
- group: build
  href: https://artifacts.apis.io/asapp/packages/asapp-packages.yml
  title: ''
  type: SDKs
  url: packages/asapp-packages.yml
- group: design
  href: https://artifacts.apis.io/asapp/components/asapp-components.yml
  title: ''
  type: Components
  url: components/asapp-components.yml
- group: agent
  href: https://artifacts.apis.io/asapp/mcp/asapp-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/asapp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/asapp/well-known/asapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asapp-well-known.yml
- group: design
  href: https://artifacts.apis.io/asapp/conformance/asapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asapp-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.asapp.com/
- group: design
  href: https://artifacts.apis.io/asapp/asyncapi/asapp-realtime-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/asapp-realtime-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/asapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/asapp/llms/asapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asapp-llms.txt
- group: agent
  href: https://artifacts.apis.io/asapp/agentic-access/asapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/asapp/security/asapp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asapp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asapp/security/asapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asapp-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.asapp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asapp.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.asapp.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://docs.asapp.com/support
- group: company
  title: ''
  type: Website
  url: https://www.asapp.com
- group: other
  href: https://artifacts.apis.io/asapp/privacy/asapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asapp-privacy-policy.yml
created: '2026-07-17'
description: ASAPP is an AI-native customer experience (CX) company whose platform, ASAPP CXP, automates and augments contact-center interactions across voice and chat. Its flagship GenerativeAgent resolves customer issues autonomously while keeping a human in the loop (HILA), backed by AI productivity tools (AutoCompose agent suggestions, AI Summary, AI Transcribe), a Knowledge Base, Digital Agent Desk, and Insights. ASAPP exposes a REST API platform (api.asapp.com) covering Conversations, Messages, GenerativeAgent, AutoSummary, AutoCompose, AutoTranscribe, Knowledge Base, Metadata Ingestion, File Exporter, Partner Configuration, and a webhook-based Real-Time Event API, secured with API Id + API Secret credentials. Backed by Emergence Capital. Enriched from the provider's public developer docs.
image: https://www.asapp.com/favicon.ico
json_schemas:
- name: Asapp Messaging Feeds
  property_count: 0
  slug: asapp-messaging-feeds
layout: provider
modified: '2026-10-06'
name: ASAPP
nav: Providers
network: true
overview: 'ASAPP publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including AutoCompose API, AutoSummary API, AutoTranscribe API, and 11 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, Contact Center, and Customer Experience.


  The ASAPP catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ASAPP''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 27 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ASAPP API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 13
  slug: asapp-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.21
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/asapp/asapp-2026-07-25T201402.png
security:
- kind: authentication
  name: ASAPP Authentication
  slug: asapp-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ASAPP Domain Security
  slug: asapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ASAPP Trust Center
  slug: asapp-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: Get agent reply suggestions with AutoCompose
  slug: asapp-autocompose-suggest
  url: https://artifacts.apis.io/asapp/skills/asapp-autocompose-suggest.md
- name: Run GenerativeAgent on a conversation
  slug: asapp-generativeagent-respond
  url: https://artifacts.apis.io/asapp/skills/asapp-generativeagent-respond.md
- name: Add knowledge base content via API
  slug: asapp-knowledge-base-submit
  url: https://artifacts.apis.io/asapp/skills/asapp-knowledge-base-submit.md
- name: Summarize a conversation with AI Summary
  slug: asapp-summarize-conversation
  url: https://artifacts.apis.io/asapp/skills/asapp-summarize-conversation.md
slug: asapp
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Contact Center
- Customer Experience
- Customer Service
- Generative AI
- Agent Assist
- Speech Recognition
- Knowledge Base
website: https://www.asapp.com
---
