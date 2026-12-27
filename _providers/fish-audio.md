---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Fish Audio Agentic Access
  operation_count: 63
  slug: fish-audio-agentic-access
  summary_line: 63 operations · 33 acting
api_count: 4
apis:
- baseURL: https://api.fish.audio
  baseurl_source: declared
  conformant_ops: 0
  description: The Model API from Fish Audio — 2 operation(s) for model.
  name: Fish Audio Model API
  slug: fish-audio-model-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Wallet API from Fish Audio — 2 operation(s) for wallet.
  name: Fish Audio Wallet API
  slug: fish-audio-wallet-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Sessions API from Fish Audio — 4 operation(s) for agent sessions.
  name: Fish Audio Agent Sessions API
  slug: fish-audio-agent-sessions-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Tests API from Fish Audio — 9 operation(s) for agent tests.
  name: Fish Audio Agent Tests API
  slug: fish-audio-agent-tests-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Tools API from Fish Audio — 3 operation(s) for agent tools.
  name: Fish Audio Agent Tools API
  slug: fish-audio-agent-tools-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agents API from Fish Audio — 7 operation(s) for agents.
  name: Fish Audio Agents API
  slug: fish-audio-agents-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Knowledge Sources API from Fish Audio — 3 operation(s) for knowledge sources.
  name: Fish Audio Knowledge Sources API
  slug: fish-audio-knowledge-sources-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The OpenAPI v1 API from Fish Audio — 5 operation(s) for openapi v1.
  name: Fish Audio OpenAPI v1 API
  slug: fish-audio-openapi-v1-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Phone Calls API from Fish Audio — 1 operation(s) for phone calls.
  name: Fish Audio Phone Calls API
  slug: fish-audio-phone-calls-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Phone Numbers API from Fish Audio — 3 operation(s) for phone numbers.
  name: Fish Audio Phone Numbers API
  slug: fish-audio-phone-numbers-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent Background Sounds API from Fish Audio, for agent background sounds.
  name: Fish Audio Agent Background Sounds API
  slug: fish-audio-agent-background-sounds-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Agent LLM Models API from Fish Audio, for agent llm models.
  name: Fish Audio Agent LLM Models API
  slug: fish-audio-agent-llm-models-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Audit Logs API from Fish Audio, for audit logs.
  name: Fish Audio Audit Logs API
  slug: fish-audio-audit-logs-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Auth API from Fish Audio, for auth.
  name: Fish Audio Auth API
  slug: fish-audio-auth-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Integrations API from Fish Audio, for integrations.
  name: Fish Audio Integrations API
  slug: fish-audio-integrations-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Knowledge Folders API from Fish Audio, for knowledge folders.
  name: Fish Audio Knowledge Folders API
  slug: fish-audio-knowledge-folders-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Pronunciation Dictionaries API from Fish Audio, for pronunciation dictionaries.
  name: Fish Audio Pronunciation Dictionaries API
  slug: fish-audio-pronunciation-dictionaries-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Templates API from Fish Audio, for templates.
  name: Fish Audio Templates API
  slug: fish-audio-templates-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The Open API API from Fish Audio — 2 operation(s) for open api.
  name: Fish Audio Open API
  slug: fish-audio-open-api-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The ASR API from Fish Audio, for asr.
  name: Fish Audio ASR API
  slug: fish-audio-asr-api
- baseURL: https://api.fish.audio
  baseurl_source: declared
  description: The TTS API from Fish Audio, for tts.
  name: Fish Audio TTS API
  slug: fish-audio-tts-api
artifact_total: 103
asyncapis:
- description: ''
  name: Fish Audio Webhooks
  slug: fish-audio-webhooks
collections:
- collection_type: open
  name: Fish Audio Asr API
  slug: open-fish-audio-asr-api
- collection_type: open
  name: Fish Audio Asr Model API
  slug: open-fish-audio-model-api
- collection_type: open
  name: Fish Audio Asr Tts API
  slug: open-fish-audio-tts-api
- collection_type: open
  name: Fish Audio Asr Wallet API
  slug: open-fish-audio-wallet-api
- collection_type: open
  name: Fish Audio API
  slug: open-fish-audio
common:
- group: design
  href: https://artifacts.apis.io/fish-audio/rules/fish-audio-rules.yml
  title: ''
  type: Spectral
  url: rules/fish-audio-rules.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/json-ld/fish-audio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fish-audio-context.jsonld
- group: design
  href: https://artifacts.apis.io/fish-audio/vocabulary/fish-audio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fish-audio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fish-audio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/asyncapi/fish-audio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fish-audio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/data-model/fish-audio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fish-audio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fish-audio/changelog/fish-audio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fish-audio-changelog.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/conventions/fish-audio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fish-audio-conventions.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/conventions/fish-audio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fish-audio-conventions.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/errors/fish-audio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fish-audio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fish-audio/conformance/fish-audio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fish-audio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fish-audio/llms/fish-audio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fish-audio-llms.txt
- group: other
  href: https://artifacts.apis.io/fish-audio/a2a/fish-audio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fish-audio-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fish-audio/mcp/fish-audio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fish-audio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fish-audio/well-known/fish-audio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fish-audio-well-known.yml
- group: other
  href: https://artifacts.apis.io/fish-audio/hosts/fish-audio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fish-audio-hosts.yml
- group: build
  href: https://artifacts.apis.io/fish-audio/integrations/fish-audio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fish-audio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fish-audio/vendors/fish-audio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fish-audio-vendors.yml
- group: build
  href: https://artifacts.apis.io/fish-audio/packages/fish-audio-packages.yml
  title: ''
  type: Packages
  url: packages/fish-audio-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fish.audio/terms
- group: start
  title: ''
  type: SignUp
  url: https://fish.audio/auth/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fish.audio/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fish.audio/developer-guide/resources/agent-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fish.audio/api-reference/introduction
- group: other
  href: https://artifacts.apis.io/fish-audio/capabilities/fish-audio-capability-edges.yml
  title: Fish Audio Business Capability Map
  type: CapabilityMap
  url: capabilities/fish-audio-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fish-audio/plans/fish-audio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fish-audio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fish-audio/rate-limits/fish-audio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fish-audio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fish-audio/finops/fish-audio-finops.yml
  title: ''
  type: FinOps
  url: finops/fish-audio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fish.audio/blog/
- group: agent
  href: https://artifacts.apis.io/fish-audio/agentic-access/fish-audio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fish-audio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fish-audio/security/fish-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fish-audio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fish-audio/authentication/fish-audio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fish-audio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fish.audio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fish.audio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fish.audio/go-api
- group: other
  title: ''
  type: Playground
  url: https://fish.audio/discovery
- group: commercial
  title: ''
  type: Pricing
  url: https://fish.audio/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fishaudio
- group: other
  title: ''
  type: OpenSourceModel
  url: https://github.com/fishaudio/fish-speech
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Es5qTB9BcN
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FishAudio
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fish.audio/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fishaudio/fish-audio-hermes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fishaudio/fish-audio-plugin
created: '2026-05-23'
description: Fish Audio is an AI‑driven voice platform that provides a comprehensive suite of speech technologies, including high‑quality text‑to‑speech, voice cloning, speech‑to‑text, voice transformation, and audio storytelling. The service hosts a library of over two million synthetic voices spanning more than thirty languages and dialects, built on the open‑source Fish Speech model and the proprietary Fish Audio S2‑Pro model. Developers can access a public REST API at api.fish.audio, with official SDKs for Python, Go, and TypeScript, enabling ultra‑low‑latency streaming, fine‑grained emotion control, and flexible pay‑as‑you‑go pricing for both prototype experimentation and production workloads.
finops:
- has_sources: false
  method: generated
  name: Fish Audio Finops
  primary_unit: ''
  service_category: API
  slug: fish-audio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fish-audio.png
json_schemas:
- name: AgentBackgroundSoundEntity
  property_count: 5
  slug: fish-audio-agent-background-sound-entity
- name: AgentConversationConfig
  property_count: 19
  slug: fish-audio-agent-conversation-config
- name: AgentSessionCreatePayload
  property_count: 12
  slug: fish-audio-agent-session-create-payload
- name: AgentSessionKeypadMenu
  property_count: 7
  slug: fish-audio-agent-session-keypad-menu
- name: AgentSessionSummary
  property_count: 34
  slug: fish-audio-agent-session-summary
- name: AgentSessionToolResultItem
  property_count: 11
  slug: fish-audio-agent-session-tool-result-item
- name: AgentSessionTransferItem
  property_count: 22
  slug: fish-audio-agent-session-transfer-item
- name: AgentTemplateLocaleText
  property_count: 7
  slug: fish-audio-agent-template-locale-text
- name: AgentWebhookArgumentPayload
  property_count: 2
  slug: fish-audio-agent-webhook-argument-payload
- name: AgentWebhookMockResponsePayload
  property_count: 4
  slug: fish-audio-agent-webhook-mock-response-payload
- name: AuditLogV1Event
  property_count: 17
  slug: fish-audio-audit-log-v1-event
- name: AuthorEntity
  property_count: 3
  slug: fish-audio-author-entity
- name: CreateEphemeralTokenRequest
  property_count: 6
  slug: fish-audio-create-ephemeral-token-request
- name: IntegrationCredentialReplacePayload
  property_count: 1
  slug: fish-audio-integration-credential-replace-payload
- name: LLMMessageUsage
  property_count: 11
  slug: fish-audio-llmmessage-usage
- name: ModelEntity
  property_count: 33
  slug: fish-audio-model-entity
- name: ModelQualityEntity
  property_count: 3
  slug: fish-audio-model-quality-entity
- name: PhoneCallCreatePayload
  property_count: 8
  slug: fish-audio-phone-call-create-payload
- name: PronunciationDictionaryUpdatePayload
  property_count: 2
  slug: fish-audio-pronunciation-dictionary-update-payload
- name: PronunciationDictionaryV1CompareRow
  property_count: 11
  slug: fish-audio-pronunciation-dictionary-v1-compare-row
- name: PronunciationDictionaryV1Entity
  property_count: 9
  slug: fish-audio-pronunciation-dictionary-v1-entity
- name: PronunciationDictionaryV1Item
  property_count: 4
  slug: fish-audio-pronunciation-dictionary-v1-item
- name: PronunciationDictionaryV1VersionEntity
  property_count: 9
  slug: fish-audio-pronunciation-dictionary-v1-version-entity
- name: PronunciationDictionaryVersionCreatePayload
  property_count: 3
  slug: fish-audio-pronunciation-dictionary-version-create-payload
- name: PublicAgentAsrConfig
  property_count: 4
  slug: fish-audio-public-agent-asr-config
- name: PublicAgentConfigEntity
  property_count: 14
  slug: fish-audio-public-agent-config-entity
- name: PublicAgentConfigPatchPayload
  property_count: 11
  slug: fish-audio-public-agent-config-patch-payload
- name: PublicAgentEntity
  property_count: 11
  slug: fish-audio-public-agent-entity
- name: PublicAgentTemplateContent
  property_count: 2
  slug: fish-audio-public-agent-template-content
- name: PublicAgentTemplateField
  property_count: 2
  slug: fish-audio-public-agent-template-field
- name: PublicAgentTemplateSummary
  property_count: 7
  slug: fish-audio-public-agent-template-summary
- name: PublicAgentTestBatchSummary
  property_count: 12
  slug: fish-audio-public-agent-test-batch-summary
- name: PublicAgentTestCreatePayload
  property_count: 12
  slug: fish-audio-public-agent-test-create-payload
- name: PublicAgentTestRun
  property_count: 22
  slug: fish-audio-public-agent-test-run
- name: PublicAgentTestRunSummary
  property_count: 13
  slug: fish-audio-public-agent-test-run-summary
- name: PublicAgentTestTool
  property_count: 9
  slug: fish-audio-public-agent-test-tool
- name: PublicAgentTestUpdatePayload
  property_count: 11
  slug: fish-audio-public-agent-test-update-payload
- name: PublicAgentToolCreatePayload
  property_count: 14
  slug: fish-audio-public-agent-tool-create-payload
- name: PublicAgentToolSummary
  property_count: 10
  slug: fish-audio-public-agent-tool-summary
- name: PublicAgentToolUpdatePayload
  property_count: 16
  slug: fish-audio-public-agent-tool-update-payload
- name: PublicAgentUpdatePayload
  property_count: 6
  slug: fish-audio-public-agent-update-payload
- name: PublicDependentAgent
  property_count: 2
  slug: fish-audio-public-dependent-agent
- name: PublicIntegrationAttachPayload
  property_count: 4
  slug: fish-audio-public-integration-attach-payload
- name: PublicIntegrationConnectionCreate
  property_count: 4
  slug: fish-audio-public-integration-connection-create
- name: PublicIntegrationConnection
  property_count: 16
  slug: fish-audio-public-integration-connection
- name: PublicIntegrationConnectionUpdate
  property_count: 2
  slug: fish-audio-public-integration-connection-update
- name: PublicIntegrationProvider
  property_count: 9
  slug: fish-audio-public-integration-provider
- name: PublicKnowledgeFolderPayload
  property_count: 1
  slug: fish-audio-public-knowledge-folder-payload
- name: PublicKnowledgeFolder
  property_count: 5
  slug: fish-audio-public-knowledge-folder
- name: PublicKnowledgeSourceSummary
  property_count: 10
  slug: fish-audio-public-knowledge-source-summary
- name: PublicLLMModel
  property_count: 7
  slug: fish-audio-public-llmmodel
- name: PublicPhoneNumberEntity
  property_count: 25
  slug: fish-audio-public-phone-number-entity
- name: PublicPhoneNumberPurchasePayload
  property_count: 4
  slug: fish-audio-public-phone-number-purchase-payload
- name: PublicPhoneNumberUpdatePayload
  property_count: 4
  slug: fish-audio-public-phone-number-update-payload
- name: PublicSipNumberImportPayload
  property_count: 12
  slug: fish-audio-public-sip-number-import-payload
- name: PublicToolHeader
  property_count: 4
  slug: fish-audio-public-tool-header
- name: RevokeCredentials
  property_count: 3
  slug: fish-audio-revoke-credentials
- name: SampleEntity
  property_count: 4
  slug: fish-audio-sample-entity
- name: TTSLiveFinishEvent
  property_count: 4
  slug: fish-audio-ttslive-finish-event
- name: TTSLiveWithTimestampAudioEvent
  property_count: 7
  slug: fish-audio-ttslive-with-timestamp-audio-event
- name: TTSRequest
  property_count: 21
  slug: fish-audio-ttsrequest
- name: TTSStreamWithTimestampRequest
  property_count: 21
  slug: fish-audio-ttsstream-with-timestamp-request
- name: VoiceDesignCandidate
  property_count: 8
  slug: fish-audio-voice-design-candidate
- name: VoiceDesignRequest
  property_count: 9
  slug: fish-audio-voice-design-request
jsonld:
- class_count: 120
  name: Fish Audio Context
  property_count: 333
  slug: fish-audio-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fish.audio over HTTP.
  name: Fish Audio MCP Server
  slug: fish-audio
modified: '2026-10-06'
name: Fish Audio
nav: Providers
network: true
overview: 'Fish Audio publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Model API, Wallet API, Agent Sessions API, and 18 more. Tagged areas include Voice, Text-to-Speech, Speech-to-Text, Voice Cloning, and Audio.


  The Fish Audio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fish Audio''s developer surface includes changelog, signup flow, getting-started guide, API reference, engineering blog, authentication, documentation, and 37 more developer resources.'
plans:
- name: Fish Audio Plans Pricing
  plan_count: 1
  slug: fish-audio-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Fish Audio Rate Limits
  slug: fish-audio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fish Audio API Rules
  rule_count: 60
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 20
  slug: fish-audio-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 17.9
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.36
  coverage:
    artifact_dirs: 36
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 81.4
    developer_ergonomics: 59.9
    discoverability: 80.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fish-audio/fish-audio-2026-06-20T181249.png
security:
- kind: authentication
  name: Fish Audio Authentication
  slug: fish-audio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fish Audio Domain Security
  slug: fish-audio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fish-audio-agent-session-lifecycle
  slug: fish-audio-agent-session-lifecycle
  url: https://artifacts.apis.io/fish-audio/skills/fish-audio-agent-session-lifecycle.md
- name: fish-audio-create-and-retrieve-tool
  slug: fish-audio-create-and-retrieve-tool
  url: https://artifacts.apis.io/fish-audio/skills/fish-audio-create-and-retrieve-tool.md
- name: fish-audio-create-configure-publish-agent
  slug: fish-audio-create-configure-publish-agent
  url: https://artifacts.apis.io/fish-audio/skills/fish-audio-create-configure-publish-agent.md
slug: fish-audio
tags:
- Voice
- Text-to-Speech
- Speech-to-Text
- Voice Cloning
- Audio
- Generative AI
- Multilingual
- Streaming
- SDK
- Open Source
website: https://fish.audio
---
