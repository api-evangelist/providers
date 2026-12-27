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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Cartesia Agentic Access
  operation_count: 87
  slug: cartesia-ai-agentic-access
  summary_line: 87 operations · 49 acting
api_count: 1
apis:
- baseURL: wss://api.cartesia.ai
  baseurl_source: declared
  description: 'Bidirectional, multiplexed WebSocket at wss://api.cartesia.ai/tts/websocket for realtime speech generation. Clients send JSON generation requests keyed by a context_id (continuing a context preserves '
  name: Cartesia TTS WebSocket API
  slug: cartesia-ai-tts-websocket-api
- baseURL: wss://api.cartesia.ai
  baseurl_source: declared
  description: Realtime transcription over WebSocket at wss://api.cartesia.ai/stt/websocket. Clients stream raw binary audio in 100ms chunks and issue finalize/close text commands; the server returns incremental and
  name: Cartesia STT WebSocket API
  slug: cartesia-ai-stt-websocket-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Voice agent configuration and public templates.
  name: Cartesia Agents API
  slug: cartesia-ai-agents-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Standard API key metadata.
  name: Cartesia API Keys API
  slug: cartesia-ai-api-keys-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Short-lived, scoped access token generation.
  name: Cartesia Auth API
  slug: cartesia-ai-auth-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Outbound call placement, batching, and history.
  name: Cartesia Calls API
  slug: cartesia-ai-calls-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Audio/text collections used to build custom fine-tunes and voices.
  name: Cartesia Datasets API
  slug: cartesia-ai-datasets-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Agent deployment inspection.
  name: Cartesia Deployments API
  slug: cartesia-ai-deployments-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Generate audio that smoothly connects two existing audio segments.
  name: Cartesia Infill API
  slug: cartesia-ai-infill-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Documents and folders used by agents.
  name: Cartesia Knowledge Base API
  slug: cartesia-ai-knowledge-base-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: LLM-as-a-judge quality metrics for agents.
  name: Cartesia Metrics API
  slug: cartesia-ai-metrics-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Telephony number provisioning and import.
  name: Cartesia Phone Numbers API
  slug: cartesia-ai-phone-numbers-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Custom pronunciation overrides referenced by TTS requests.
  name: Cartesia Pronunciation Dictionaries API
  slug: cartesia-ai-pronunciation-dictionaries-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Linked telephony provider accounts.
  name: Cartesia Providers API
  slug: cartesia-ai-providers-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Batch transcription of an audio file of any length.
  name: Cartesia Speech-to-Text API
  slug: cartesia-ai-speech-to-text-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: API health and version.
  name: Cartesia Status API
  slug: cartesia-ai-status-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Single-shot and streamed speech generation over plain HTTP.
  name: Cartesia Text-to-Speech API
  slug: cartesia-ai-text-to-speech-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Credit and agent usage reporting.
  name: Cartesia Usage API
  slug: cartesia-ai-usage-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Transform speech into a different target voice.
  name: Cartesia Voice Changer API
  slug: cartesia-ai-voice-changer-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Voice catalog management and voice cloning.
  name: Cartesia Voices API
  slug: cartesia-ai-voices-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: Webhook endpoint registration.
  name: Cartesia Webhooks API
  slug: cartesia-ai-webhooks-api
- baseURL: https://api.cartesia.ai
  baseurl_source: declared
  description: The STT API from Cartesia — 1 operation(s) for stt.
  name: Cartesia STT API
  slug: cartesia-ai-stt-api
artifact_total: 82
asyncapis:
- description: 'AsyncAPI 2.6 description of Cartesia''s **documented public WebSocket API**. Unlike most providers in this catalog, Cartesia publishes a real, bidirectional WebSocket protocol - not Server-Sent Events '
  name: Cartesia Realtime WebSocket API (TTS + STT)
  slug: cartesia-ai-asyncapi
- description: ''
  name: Cartesia Ai Webhooks
  slug: cartesia-ai-webhooks
collections:
- collection_type: open
  name: Cartesia Agents API
  slug: open-cartesia-ai-agents-api
- collection_type: open
  name: Cartesia Agents API Keys API
  slug: open-cartesia-ai-api-keys-api
- collection_type: open
  name: Cartesia Agents Auth API
  slug: open-cartesia-ai-auth-api
- collection_type: open
  name: Cartesia Agents Calls API
  slug: open-cartesia-ai-calls-api
- collection_type: open
  name: Cartesia Agents Datasets API
  slug: open-cartesia-ai-datasets-api
- collection_type: open
  name: Cartesia Agents Deployments API
  slug: open-cartesia-ai-deployments-api
- collection_type: open
  name: Cartesia Agents Infill API
  slug: open-cartesia-ai-infill-api
- collection_type: open
  name: Cartesia Agents Knowledge Base API
  slug: open-cartesia-ai-knowledge-base-api
- collection_type: open
  name: Cartesia Agents Metrics API
  slug: open-cartesia-ai-metrics-api
- collection_type: open
  name: Cartesia Agents Phone Numbers API
  slug: open-cartesia-ai-phone-numbers-api
- collection_type: open
  name: Cartesia Agents Pronunciation Dictionaries API
  slug: open-cartesia-ai-pronunciation-dictionaries-api
- collection_type: open
  name: Cartesia Agents Providers API
  slug: open-cartesia-ai-providers-api
- collection_type: open
  name: Cartesia Agents Speech-to-Text API
  slug: open-cartesia-ai-speech-to-text-api
- collection_type: open
  name: Cartesia Agents Status API
  slug: open-cartesia-ai-status-api
- collection_type: open
  name: Cartesia Auth STT API
  slug: open-cartesia-ai-stt-api
- collection_type: open
  name: Cartesia Agents Text-to-Speech API
  slug: open-cartesia-ai-text-to-speech-api
- collection_type: open
  name: Cartesia Auth TTS API
  slug: open-cartesia-ai-tts-api
- collection_type: open
  name: Cartesia Agents Usage API
  slug: open-cartesia-ai-usage-api
- collection_type: open
  name: Cartesia Agents Voice Changer API
  slug: open-cartesia-ai-voice-changer-api
- collection_type: open
  name: Cartesia Agents Voices API
  slug: open-cartesia-ai-voices-api
- collection_type: open
  name: Cartesia Agents Webhooks API
  slug: open-cartesia-ai-webhooks-api
- collection_type: open
  name: Cartesia API
  slug: open-cartesia-ai
- collection_type: open
  name: Cartesia API
  slug: open-cartesia
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cartesia.ai/legal/terms
- group: design
  href: https://artifacts.apis.io/cartesia-ai/rules/cartesia-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cartesia-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cartesia-ai/rules/cartesia-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cartesia-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cartesia-ai/json-ld/cartesia-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cartesia-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cartesia-ai/vocabulary/cartesia-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cartesia-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cartesia-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cartesia-ai/asyncapi/cartesia-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cartesia-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cartesia-ai/data-model/cartesia-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cartesia-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cartesia-ai/changelog/cartesia-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cartesia-ai-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.cartesia.ai
- group: design
  href: https://artifacts.apis.io/cartesia-ai/errors/cartesia-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cartesia-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cartesia-ai/conformance/cartesia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartesia-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cartesia-ai/llms/cartesia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartesia-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cartesia-ai/mcp/cartesia-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cartesia-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cartesia-ai/well-known/cartesia-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartesia-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/cartesia-ai/well-known/cartesia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartesia-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cartesia-ai/well-known/cartesia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartesia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartesia-ai/hosts/cartesia-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartesia-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cartesia-ai/integrations/cartesia-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cartesia-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cartesia-ai/vendors/cartesia-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartesia-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cartesia-ai/packages/cartesia-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cartesia-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cartesia-ai/packages/cartesia-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cartesia-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cartesia.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cartesia.ai/changelog/2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cartesia.ai/get-started/realtime-text-to-speech-quickstart
- group: auth
  href: https://artifacts.apis.io/cartesia-ai/security/cartesia-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cartesia-ai-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/cartesia-ai/capabilities/cartesia-ai-capability-edges.yml
  title: Cartesia Business Capability Map
  type: CapabilityMap
  url: capabilities/cartesia-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cartesia-ai/agentic-access/cartesia-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cartesia-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cartesia-ai/security/cartesia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartesia-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cartesia-ai/authentication/cartesia-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cartesia-ai-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://cartesia.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cartesia-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cartesia-ai
- group: company
  title: ''
  type: Website
  url: https://cartesia.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cartesia.ai
- group: commercial
  href: https://artifacts.apis.io/cartesia-ai/plans/cartesia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cartesia-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cartesia-ai/rate-limits/cartesia-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cartesia-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cartesia-ai/finops/cartesia-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/cartesia-ai-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cartesia.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cartesia.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/cartesia
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cartesia.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/cartesia-ai/privacy/cartesia-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cartesia-ai-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cartesia-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cartesia-ai/cookbook
coverage:
  checked: '2026-12-08'
  detail: OpenAPI spec URLs redirect to a sign‑in page, requiring authentication to view the contract.
  evidence:
  - status: 200
    url: https://docs.cartesia.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-02'
description: Cartesia builds real-time voice AI - the Sonic family of text-to-speech models, Ink speech-to-text models, and a Voice Agents platform for building and deploying telephone and web voice agents. The core generation surface is exposed both as REST (bytes and Server-Sent Events) and as a low-latency, bidirectional WebSocket protocol at wss://api.cartesia.ai for streaming TTS and STT with multiplexed contexts, word/phoneme timestamps, and mid-stream flush and cancel.
finops:
- has_sources: true
  method: generated
  name: Cartesia Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: cartesia-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cartesia-ai.png
json_schemas:
- name: Agent
  property_count: 7
  slug: cartesia-ai-agent
- name: ApiKey
  property_count: 5
  slug: cartesia-ai-api-key
- name: CallBatch
  property_count: 7
  slug: cartesia-ai-call-batch
- name: Call
  property_count: 7
  slug: cartesia-ai-call
- name: DatasetFile
  property_count: 5
  slug: cartesia-ai-dataset-file
- name: Dataset
  property_count: 4
  slug: cartesia-ai-dataset
- name: DeleteResponse
  property_count: 2
  slug: cartesia-ai-delete-response
- name: Deployment
  property_count: 4
  slug: cartesia-ai-deployment
- name: Document
  property_count: 5
  slug: cartesia-ai-document
- name: Folder
  property_count: 4
  slug: cartesia-ai-folder
- name: GetVoicesResponse
  property_count: 3
  slug: cartesia-ai-get-voices-response
- name: Metric
  property_count: 4
  slug: cartesia-ai-metric
- name: PhoneNumber
  property_count: 5
  slug: cartesia-ai-phone-number
- name: PronunciationDictionary
  property_count: 4
  slug: cartesia-ai-pronunciation-dictionary
- name: Provider
  property_count: 3
  slug: cartesia-ai-provider
- name: TranscriptResponse
  property_count: 6
  slug: cartesia-ai-transcript-response
- name: TtsRequest
  property_count: 7
  slug: cartesia-ai-tts-request
- name: VoiceChangerRequest
  property_count: 6
  slug: cartesia-ai-voice-changer-request
- name: VoiceMetadata
  property_count: 11
  slug: cartesia-ai-voice-metadata
- name: Webhook
  property_count: 4
  slug: cartesia-ai-webhook
jsonld:
- class_count: 25
  name: Cartesia Ai Context
  property_count: 67
  slug: cartesia-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cartesia.ai over HTTP; 3 tools listed.
  name: Cartesia MCP Server
  slug: cartesia-ai
modified: '2026-08-08'
name: Cartesia
nav: Providers
network: true
overview: 'Cartesia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including TTS WebSocket API, STT WebSocket API, Agents API, and 19 more. Tagged areas include Artificial Intelligence, Voice AI, Text-to-Speech, Speech-to-Text, and Real-Time.


  The Cartesia catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cartesia''s developer surface includes changelog, getting-started guide, authentication, engineering blog, documentation, pricing, and 39 more developer resources.'
plans:
- name: Cartesia Plans Pricing
  plan_count: 5
  slug: cartesia-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 15
  name: Cartesia Rate Limits
  slug: cartesia-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Cartesia — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: cartesia-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Cartesia API Rules
  rule_count: 67
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 18
  slug: cartesia-ai-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 17.9
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 57.1
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cartesia-ai/cartesia-ai-2026-07-25T204650.png
security:
- kind: authentication
  name: Cartesia Authentication
  slug: cartesia-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cartesia Domain Security
  slug: cartesia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cartesia Vulnerability Disclosure
  slug: cartesia-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: cartesia-ai-add-metric-to-agent
  slug: cartesia-ai-add-metric-to-agent
  url: https://artifacts.apis.io/cartesia-ai/skills/cartesia-ai-add-metric-to-agent.md
- name: cartesia-ai-create-and-manage-call
  slug: cartesia-ai-create-and-manage-call
  url: https://artifacts.apis.io/cartesia-ai/skills/cartesia-ai-create-and-manage-call.md
- name: cartesia-ai-create-dataset-with-file
  slug: cartesia-ai-create-dataset-with-file
  url: https://artifacts.apis.io/cartesia-ai/skills/cartesia-ai-create-dataset-with-file.md
- name: cartesia-ai-manage-webhooks
  slug: cartesia-ai-manage-webhooks
  url: https://artifacts.apis.io/cartesia-ai/skills/cartesia-ai-manage-webhooks.md
slug: cartesia-ai
tags:
- Artificial Intelligence
- Voice AI
- Text-to-Speech
- Speech-to-Text
- Real-Time
- WebSocket
- Voice Cloning
- Voice Agents
- Voice
website: https://cartesia.ai/
---
