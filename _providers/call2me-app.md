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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 166
  human_in_the_loop: 7
  name: Call2Me Agentic Access
  operation_count: 285
  slug: call2me-app-agentic-access
  summary_line: 285 operations · 166 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Agent Wizard API from Call2Me — 6 operation(s) for agent wizard.
  name: Call2Me Agent Wizard API
  slug: call2me-app-agent-wizard-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: 'Create and manage voice AI agents. An agent is the personality, voice and behavior of your AI — system prompt, model, language, voice, function-calling tools and (optionally) a knowledge base. You''ll '
  name: Call2Me Agents API
  slug: call2me-app-agents-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Manage API keys used to authenticate against this API. Keys are workspace-scoped; rotate or revoke any time.
  name: Call2Me API Keys API
  slug: call2me-app-api-keys-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Audio API from Call2Me — 2 operation(s) for audio.
  name: Call2Me Audio API
  slug: call2me-app-audio-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Authentication API from Call2Me — 15 operation(s) for authentication.
  name: Call2Me Authentication API
  slug: call2me-app-authentication-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Place outbound phone calls and inspect call history. `POST /v1/calls` starts an outbound call given an `agent_id`, a `from_number` and a `to_number`; the platform handles dialing, the AI conversation,
  name: Call2Me Calls API
  slug: call2me-app-calls-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Chats API from Call2Me — 3 operation(s) for chats.
  name: Call2Me Chats API
  slug: call2me-app-chats-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Contact API from Call2Me — 1 operation(s) for contact.
  name: Call2Me Contact API
  slug: call2me-app-contact-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Copilot API from Call2Me — 6 operation(s) for copilot.
  name: Call2Me Copilot API
  slug: call2me-app-copilot-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Demo API from Call2Me — 1 operation(s) for demo.
  name: Call2Me Demo API
  slug: call2me-app-demo-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Demo Numbers API from Call2Me — 5 operation(s) for demo numbers.
  name: Call2Me Demo Numbers API
  slug: call2me-app-demo-numbers-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The End Users API from Call2Me — 1 operation(s) for end users.
  name: Call2Me End Users API
  slug: call2me-app-end-users-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Events API from Call2Me — 1 operation(s) for events.
  name: Call2Me Events API
  slug: call2me-app-events-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Exchange Rate API from Call2Me — 1 operation(s) for exchange rate.
  name: Call2Me Exchange Rate API
  slug: call2me-app-exchange-rate-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Extensions API from Call2Me — 17 operation(s) for extensions.
  name: Call2Me Extensions API
  slug: call2me-app-extensions-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Functions API from Call2Me — 1 operation(s) for functions.
  name: Call2Me Functions API
  slug: call2me-app-functions-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  conformant_ops: 1
  description: API health and status endpoints — useful for monitors and load balancers.
  name: Call2Me Health API
  slug: call2me-app-health-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Internal API from Call2Me — 32 operation(s) for internal.
  name: Call2Me Internal API
  slug: call2me-app-internal-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Interpreters API from Call2Me — 13 operation(s) for interpreters.
  name: Call2Me Interpreters API
  slug: call2me-app-interpreters-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Upload documents (PDF, DOCX, TXT, MD) and URLs to give an agent domain-specific context. Vector search via pgvector + OpenAI embeddings; agents retrieve relevant chunks during conversation to answer f
  name: Call2Me Knowledge Base API
  slug: call2me-app-knowledge-base-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The LiveKit API from Call2Me — 3 operation(s) for livekit.
  name: Call2Me Live Kit API
  slug: call2me-app-livekit-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The LLM API from Call2Me — 1 operation(s) for llm.
  name: Call2Me LLM API
  slug: call2me-app-llm-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Newsletter API from Call2Me — 1 operation(s) for newsletter.
  name: Call2Me Newsletter API
  slug: call2me-app-newsletter-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Notifications API from Call2Me — 3 operation(s) for notifications.
  name: Call2Me Notifications API
  slug: call2me-app-notifications-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Payments API from Call2Me — 11 operation(s) for payments.
  name: Call2Me Payments API
  slug: call2me-app-payments-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Provision and assign phone numbers. Buy from supported regions, connect a SIP trunk for BYOC, or reserve a temporary demo number. Numbers can be assigned to a specific agent for inbound routing.
  name: Call2Me Phone Numbers API
  slug: call2me-app-phone-numbers-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Phone Provisioning API from Call2Me — 6 operation(s) for phone provisioning.
  name: Call2Me Phone Provisioning API
  slug: call2me-app-phone-provisioning-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from Call2Me — 1 operation(s) for pricing.
  name: Call2Me Pricing API
  slug: call2me-app-pricing-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Referrals API from Call2Me — 10 operation(s) for referrals.
  name: Call2Me Referrals API
  slug: call2me-app-referrals-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: One-shot or recurring scheduled outbound calls. Use this for follow-ups, reminders, periodic check-ins. Recurrence supports daily/weekly/monthly cron-style rules.
  name: Call2Me Schedules API
  slug: call2me-app-schedules-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The SIP API from Call2Me — 4 operation(s) for sip.
  name: Call2Me SIP API
  slug: call2me-app-sip-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The SIP Trunks API from Call2Me — 4 operation(s) for sip trunks.
  name: Call2Me SIP Trunks API
  slug: call2me-app-sip-trunks-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The SMS API from Call2Me — 1 operation(s) for sms.
  name: Call2Me SMS API
  slug: call2me-app-sms-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Stats API from Call2Me — 1 operation(s) for stats.
  name: Call2Me Stats API
  slug: call2me-app-stats-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Unsubscribe API from Call2Me — 1 operation(s) for unsubscribe.
  name: Call2Me Unsubscribe API
  slug: call2me-app-unsubscribe-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Users API from Call2Me — 16 operation(s) for users.
  name: Call2Me Users API
  slug: call2me-app-users-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Voice Sessions API from Call2Me — 2 operation(s) for voice sessions.
  name: Call2Me Voice Sessions API
  slug: call2me-app-voice-sessions-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Browse available TTS voices from OpenAI, ElevenLabs, Cartesia and MiniMax. Filter by language, gender or provider; preview audio samples; reference a voice's `voice_id` when creating an agent.
  name: Call2Me Voices API
  slug: call2me-app-voices-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Wallet balance, transaction history and top-ups. Calls, TTS and STT usage are billed per-minute against this balance.
  name: Call2Me Wallet API
  slug: call2me-app-wallet-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The WebCall API from Call2Me — 4 operation(s) for webcall.
  name: Call2Me Web Call API
  slug: call2me-app-webcall-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The WebCallPublic API from Call2Me — 2 operation(s) for webcallpublic.
  name: Call2Me Web Call Public API
  slug: call2me-app-webcallpublic-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: The Webhooks API from Call2Me — 1 operation(s) for webhooks.
  name: Call2Me Webhooks API
  slug: call2me-app-webhooks-api
- baseURL: https://api.call2me.app
  baseurl_source: declared
  description: Embeddable chat/voice widgets you can drop into a website. Each widget is bound to an agent and produces a `<script>` snippet plus optional domain allow-list.
  name: Call2Me Widgets API
  slug: call2me-app-widgets-api
artifact_total: 120
asyncapis:
- description: ''
  name: Call2Me App Webhooks
  slug: call2me-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/call2me-app/capabilities/call2me-app-capability-edges.yml
  title: Call2Me Business Capability Map
  type: CapabilityMap
  url: capabilities/call2me-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/call2me-app/agentic-access/call2me-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/call2me-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/call2me-app/rate-limits/call2me-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/call2me-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/call2me-app/plans/call2me-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/call2me-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/rules/call2me-app-rules.yml
  title: ''
  type: Spectral
  url: rules/call2me-app-rules.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/json-ld/call2me-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/call2me-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/call2me-app/vocabulary/call2me-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/call2me-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/call2me-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/asyncapi/call2me-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/call2me-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/data-model/call2me-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/call2me-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://call2me.app/docs/security
- group: auth
  href: https://artifacts.apis.io/call2me-app/authentication/call2me-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/call2me-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/errors/call2me-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/call2me-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/call2me-app/conformance/call2me-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/call2me-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/call2me-app/llms/call2me-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/call2me-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/call2me-app/well-known/call2me-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/call2me-app-security.txt
- group: agent
  href: https://artifacts.apis.io/call2me-app/well-known/call2me-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/call2me-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/call2me-app/hosts/call2me-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/call2me-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/call2me-app/vendors/call2me-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/call2me-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://call2me.app/terms/
- group: start
  title: ''
  type: SignUp
  url: https://dash.call2me.app/signup
- group: build
  title: ''
  type: SDKs
  url: https://call2me.app/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://call2me.app/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/call2me-app
- group: company
  title: ''
  type: Blog
  url: https://call2me.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://call2me.app/guides/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://call2me.app/docs/api-reference/
- group: auth
  href: https://artifacts.apis.io/call2me-app/security/call2me-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/call2me-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/call2me-app/security/call2me-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/call2me-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://call2me.app/
- group: docs
  title: ''
  type: Documentation
  url: https://call2me.app/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://call2me.app/pricing/
- group: commercial
  href: https://artifacts.apis.io/call2me-app/terms/call2me-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/call2me-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/call2me-app/privacy/call2me-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/call2me-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/call2me-app/eligibility/call2me-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/call2me-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/call2me-app/data-license/call2me-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/call2me-app-data-license.yml
created: '2026-11-03'
description: Call2Me provides a live AI interpreter and voice agents for phone calls, enabling real‑time translation and automated call handling. Users can start for free, paying as low as $0.25 per minute. The platform supports bidirectional communication, multiple languages, and 24/7 availability, targeting businesses, legal, and healthcare sectors.
finops:
- has_sources: true
  method: derived
  name: Call2Me Finops
  primary_unit: ''
  service_category: ''
  slug: call2me-app-finops
  template: true
image: https://call2me.app/opengraph-image?ef6f54b3bb7daaa2
json_schemas:
- name: AcceptInviteRequest
  property_count: 3
  slug: call2me-app-accept-invite-request
- name: Agent
  property_count: 41
  slug: call2me-app-agent
- name: APIKeyInfo
  property_count: 10
  slug: call2me-app-apikey-info
- name: APIKeyResponse
  property_count: 9
  slug: call2me-app-apikey-response
- name: AskRequest
  property_count: 3
  slug: call2me-app-ask-request
- name: AuthResponse
  property_count: 5
  slug: call2me-app-auth-response
- name: Body_speech_to_text_v1_audio_stt_post
  property_count: 3
  slug: call2me-app-body-speech-to-text-v1-audio-stt-post
- name: Call
  property_count: 18
  slug: call2me-app-call
- name: CreateCallRequest
  property_count: 7
  slug: call2me-app-call2me-core-models-call-create-call-request
- name: CallbackNotifyRequest
  property_count: 7
  slug: call2me-app-callback-notify-request
- name: ChatSession
  property_count: 15
  slug: call2me-app-chat-session
- name: ContactRequest
  property_count: 5
  slug: call2me-app-contact-request
- name: ContactResponse
  property_count: 2
  slug: call2me-app-contact-response
- name: CopilotSession
  property_count: 7
  slug: call2me-app-copilot-session
- name: CreateAgentRequest
  property_count: 35
  slug: call2me-app-create-agent-request
- name: CreateAPIKeyRequest
  property_count: 5
  slug: call2me-app-create-apikey-request
- name: CreateKnowledgeBaseRequest
  property_count: 5
  slug: call2me-app-create-knowledge-base-request
- name: DemoCallRequest
  property_count: 4
  slug: call2me-app-demo-call-request
- name: DemoCallResponse
  property_count: 3
  slug: call2me-app-demo-call-response
- name: DispatchRequest
  property_count: 2
  slug: call2me-app-dispatch-request
- name: EligibilityResponse
  property_count: 5
  slug: call2me-app-eligibility-response
- name: EndRequest
  property_count: 3
  slug: call2me-app-end-request
- name: ExecuteFunctionRequest
  property_count: 5
  slug: call2me-app-execute-function-request
- name: ExecuteFunctionResponse
  property_count: 4
  slug: call2me-app-execute-function-response
- name: HealthResponse
  property_count: 5
  slug: call2me-app-health-response
- name: HeartbeatRequest
  property_count: 3
  slug: call2me-app-heartbeat-request
- name: IncomingEvent
  property_count: 8
  slug: call2me-app-incoming-event
- name: InternalScheduleRequest
  property_count: 7
  slug: call2me-app-internal-schedule-request
- name: InterpreterCreate
  property_count: 7
  slug: call2me-app-interpreter-create
- name: InterpreterResponse
  property_count: 14
  slug: call2me-app-interpreter-response
- name: InterpreterUpdate
  property_count: 9
  slug: call2me-app-interpreter-update
- name: InviteInfoResponse
  property_count: 5
  slug: call2me-app-invite-info-response
- name: JoinRequest
  property_count: 7
  slug: call2me-app-join-request
- name: KnowledgeBase
  property_count: 10
  slug: call2me-app-knowledge-base
- name: MessageRequest
  property_count: 1
  slug: call2me-app-message-request
- name: MessageResponse
  property_count: 1
  slug: call2me-app-message-response
- name: MintTokenRequest
  property_count: 3
  slug: call2me-app-mint-token-request
- name: PoolStatusResponse
  property_count: 4
  slug: call2me-app-pool-status-response
- name: QuickLoginRequest
  property_count: 3
  slug: call2me-app-quick-login-request
- name: QuickLoginResponse
  property_count: 4
  slug: call2me-app-quick-login-response
- name: RateResponse
  property_count: 7
  slug: call2me-app-rate-response
- name: ReportUsageRequest
  property_count: 18
  slug: call2me-app-report-usage-request
- name: ReservationInfo
  property_count: 8
  slug: call2me-app-reservation-info
- name: ReserveRequest
  property_count: 1
  slug: call2me-app-reserve-request
- name: SessionStartRequest
  property_count: 4
  slug: call2me-app-session-start-request
- name: SignupRequest
  property_count: 4
  slug: call2me-app-signup-request
- name: CreateCallRequest
  property_count: 10
  slug: call2me-app-src-routers-internal-create-call-request
- name: UsageStats
  property_count: 6
  slug: call2me-app-src-routers-v1-api-keys-usage-stats
- name: CreateSessionRequest
  property_count: 4
  slug: call2me-app-src-routers-v1-chats-create-session-request
- name: SendMessageRequest
  property_count: 3
  slug: call2me-app-src-routers-v1-chats-send-message-request
- name: SessionList
  property_count: 4
  slug: call2me-app-src-routers-v1-chats-session-list
- name: SessionWithMessages
  property_count: 16
  slug: call2me-app-src-routers-v1-chats-session-with-messages
- name: CreateSessionRequest
  property_count: 1
  slug: call2me-app-src-routers-v1-copilot-create-session-request
- name: SendMessageRequest
  property_count: 2
  slug: call2me-app-src-routers-v1-copilot-send-message-request
- name: SessionList
  property_count: 2
  slug: call2me-app-src-routers-v1-copilot-session-list
- name: SessionWithMessages
  property_count: 8
  slug: call2me-app-src-routers-v1-copilot-session-with-messages
- name: StartRequest
  property_count: 5
  slug: call2me-app-src-routers-v1-extensions-start-request
- name: ApplyRequest
  property_count: 1
  slug: call2me-app-src-routers-v1-wizard-apply-request
- name: StartRequest
  property_count: 2
  slug: call2me-app-src-routers-v1-wizard-start-request
- name: StartCallRequest
  property_count: 2
  slug: call2me-app-start-call-request
- name: SummarizeRequest
  property_count: 6
  slug: call2me-app-summarize-request
- name: TTSRequest
  property_count: 4
  slug: call2me-app-ttsrequest
- name: UpdateAgentRequest
  property_count: 36
  slug: call2me-app-update-agent-request
- name: UpdateCallRequest
  property_count: 9
  slug: call2me-app-update-call-request
- name: UserProfile
  property_count: 20
  slug: call2me-app-user-profile
- name: WebConfigUpdate
  property_count: 2
  slug: call2me-app-web-config-update
jsonld:
- class_count: 120
  name: Call2Me App Context
  property_count: 376
  slug: call2me-app-context
layout: provider
modified: '2026-11-03'
name: Call2Me
nav: Providers
network: true
overview: 'Call2Me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Agent Wizard API, Agents API, API Keys API, and 40 more. Tagged areas include Company, Artificial Intelligence, Voice, Interpreter, and Real-Time.


  The Call2Me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Call2Me''s developer surface includes authentication, signup flow, engineering blog, getting-started guide, API reference, documentation, pricing, and 29 more developer resources.'
plans:
- name: Call2Me Plans Pricing
  plan_count: 4
  slug: call2me-app-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Call2Me Rate Limits
  slug: call2me-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Call2Me API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 9
  slug: call2me-app-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.39
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 55.1
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/call2me-app/call2me-app-2026-12-08T195213.png
security:
- kind: authentication
  name: Call2Me Authentication
  slug: call2me-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Call2Me Domain Security
  slug: call2me-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Call2Me Vulnerability Disclosure
  slug: call2me-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: health-check
  slug: call2me-app-health-check
  url: https://artifacts.apis.io/call2me-app/skills/call2me-app-health-check.md
slug: call2me-app
tags:
- Company
- Artificial Intelligence
- Voice
- Interpreter
- Real-Time
- Payments
website: https://call2me.app/
---
