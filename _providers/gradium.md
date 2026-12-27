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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: The metering API from Gradium — 1 operation(s) for metering.
  name: Gradium Metering API
  phrasing_intents:
  - id: get_credits_usages_credits_get
    intent: Check my credit balance
    question: How many credits do I have left on my subscription?
  phrasing_ops: 1
  slug: gradium-metering-api
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: Manage pronunciation dictionaries for custom text rewriting
  name: Gradium Pronunciations API
  phrasing_intents:
  - id: create_pronunciation_dictionary_pronunciations__post
    intent: Create a pronunciation dictionary
    question: How do I add a custom pronunciation dictionary for a language?
  - id: list_pronunciation_dictionaries_pronunciations__get
    intent: List pronunciation dictionaries
    question: Which pronunciation dictionaries exist for my organization?
  - id: get_pronunciation_dictionary_pronunciations__uid__get
    intent: Get a pronunciation dictionary
    question: What rules are in a particular pronunciation dictionary?
  - id: update_pronunciation_dictionary_pronunciations__uid__put
    intent: Update a pronunciation dictionary
    question: Can I change the rules in an existing pronunciation dictionary?
  - id: delete_pronunciation_dictionary_pronunciations__uid__delete
    intent: Delete a pronunciation dictionary
    question: How do I remove a pronunciation dictionary I no longer need?
  phrasing_ops: 5
  slug: gradium-pronunciations-api
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: The S2S API from Gradium — 1 operation(s) for s2s.
  name: Gradium S2S API
  phrasing_intents:
  - id: getSpeechS2s
    intent: Transcribe and translate speech in real time
    question: Can I stream live audio for real-time transcription and translation?
  phrasing_ops: 1
  slug: gradium-s2s-api
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: Speech-to-Text endpoints for converting audio to text
  name: Gradium STT API
  phrasing_intents:
  - id: getSpeechAsr
    intent: Stream live speech-to-text over WebSocket
    question: Can I send audio to STT in real time over a WebSocket?
  - id: postPostSpeechAsr
    intent: Transcribe a short audio clip to text
    question: How do I transcribe a one-second snippet of speech to text?
  phrasing_ops: 2
  slug: gradium-stt-api
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: Text-to-Speech endpoints for converting text to audio
  name: Gradium TTS API
  phrasing_intents:
  - id: getSpeechTts
    intent: Stream text to speech over WebSocket
    question: How do I get low-latency speech from text with a WebSocket stream?
  - id: postPostSpeechTts
    intent: Convert text to speech in one HTTP POST
    question: Can I send text to speech and get audio back in a single POST request?
  phrasing_ops: 2
  slug: gradium-tts-api
- baseURL: https://api.gradium.ai/api
  baseurl_source: declared
  description: Manage custom voice clones
  name: Gradium Voices API
  phrasing_intents:
  - id: create_voice_voices__post
    intent: Create a custom voice from audio
    question: How do I train a new custom voice from my own audio?
  - id: get_voices_voices__get
    intent: List custom voices
    question: Which custom voices has my organization uploaded?
  - id: get_voice_voices__voice_uid__get
    intent: Get a custom voice
    question: What language and tags does one of my custom voices have?
  - id: update_voice_voices__voice_uid__put
    intent: Update a custom voice
    question: How do I change the rank or tags of a custom voice?
  - id: delete_voice_voices__voice_uid__delete
    intent: Delete a custom voice
    question: How do I remove a custom voice I no longer use?
  phrasing_ops: 5
  slug: gradium-voices-api
artifact_total: 23
asyncapis:
- description: AsyncAPI capture of Gradium's real-time speech WebSocket surface (TTS, STT, and Speech-to-Speech). Generated by API Evangelist from the documented WebSocket lifecycle and message shapes — Gradium does
  name: Gradium Speech Streaming API
  slug: gradium-speech-asyncapi
collections:
- collection_type: open
  name: Gradium metering API
  slug: open-gradium-metering-api
- collection_type: open
  name: Gradium metering Pronunciations API
  slug: open-gradium-pronunciations-api
- collection_type: open
  name: Gradium metering S2S API
  slug: open-gradium-s2s-api
- collection_type: open
  name: Gradium metering STT API
  slug: open-gradium-stt-api
- collection_type: open
  name: Gradium metering TTS API
  slug: open-gradium-tts-api
- collection_type: open
  name: Gradium metering Voices API
  slug: open-gradium-voices-api
common:
- group: commercial
  href: https://artifacts.apis.io/gradium/plans/gradium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gradium-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://gradium.ai/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://gradium.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gradium.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gradium.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gradium.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gradium.ai/guides/installation
- group: docs
  href: https://artifacts.apis.io/gradium/openapi/_original/gradium-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/gradium-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/gradium/llms/gradium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gradium-llms.txt
- group: build
  href: https://artifacts.apis.io/gradium/packages/gradium-packages.yml
  title: ''
  type: SDKs
  url: packages/gradium-packages.yml
- group: build
  href: https://artifacts.apis.io/gradium/packages/gradium-packages.yml
  title: ''
  type: Packages
  url: packages/gradium-packages.yml
- group: build
  href: https://artifacts.apis.io/gradium/cli/gradium-cli.yml
  title: ''
  type: CLI
  url: cli/gradium-cli.yml
- group: agent
  href: https://artifacts.apis.io/gradium/mcp/gradium-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gradium-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gradium/authentication/gradium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gradium-authentication.yml
- group: design
  href: https://artifacts.apis.io/gradium/conventions/gradium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gradium-conventions.yml
- group: design
  href: https://artifacts.apis.io/gradium/errors/gradium-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gradium-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gradium/conformance/gradium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gradium-conformance.yml
- group: design
  href: https://artifacts.apis.io/gradium/data-model/gradium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gradium-data-model.yml
- group: other
  href: https://artifacts.apis.io/gradium/overlays/gradium-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gradium-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/gradium/asyncapi/gradium-speech-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/gradium-speech-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/gradium/lifecycle/gradium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gradium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gradium/lifecycle/gradium-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gradium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gradium/changelog/gradium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gradium-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gradium/security/gradium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradium-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gradium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.gradium.ai/guides/limits
- group: operate
  title: ''
  type: StatusPage
  url: https://gradium.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gradium.ai/
- group: start
  title: ''
  type: Sandbox
  url: https://studio.gradium.ai/
- group: company
  title: ''
  type: Blog
  url: https://gradium.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gradium-ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@gradium.ai
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/bcysuPRzXE
- group: commercial
  title: ''
  type: Pricing
  url: https://gradium.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://studio.gradium.ai/platform/subscription
- group: start
  title: ''
  type: Login
  url: https://accounts.gradium.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gradium.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gradium.ai/privacy
- group: other
  href: https://artifacts.apis.io/gradium/compliance/gradium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gradium-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gradium-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gradium-ai/gradbot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gradium-ai/examples
created: '2026-07-17'
description: Gradium is a voice AI lab (Paris and Silicon Valley) building audio language models for real-time, low-latency Text-to-Speech, Speech-to-Text, and Speech-to-Speech translation. Founded in 2025 by ex-DeepMind / Meta / Kyutai researchers (Neil Zeghidour, Olivier Teboul, Laurent Mazaré, Alexandre Défossez), Gradium exposes a developer API over REST and WebSocket featuring instant voice cloning from a 10-second sample, custom pronunciation dictionaries, sub-300ms time-to-first-token streaming, and multilingual support (English, French, German, Spanish, Portuguese). It ships first-party Python and Rust SDKs, a `gradium` CLI, and the open-source gradbot voice-agent framework, and is available on AWS Marketplace / SageMaker. Backed by a $70M seed round with participation from Amplify Partners, Eric Schmidt, and Xavier Niel.
finops:
- has_sources: true
  method: derived
  name: Gradium Finops
  primary_unit: credits
  service_category: ''
  slug: gradium-finops
  template: false
image: https://gradium.ai/assets/dots_1200.png
layout: provider
modified: '2026-10-06'
name: Gradium
nav: Providers
network: true
overview: 'Gradium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Metering API, Pronunciations API, S2S API, and 3 more. Tagged areas include Company, Artificial Intelligence, Voice AI, Text-to-Speech, and Speech-to-Text.


  The Gradium catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gradium''s developer surface includes documentation, API reference, getting-started guide, CLI, authentication, changelog, sandbox, and 35 more developer resources.'
plans:
- name: Gradium Plans Pricing
  plan_count: 6
  slug: gradium-plans-pricing
- name: Gradium Price Estimates
  plan_count: 0
  slug: gradium-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Gradium API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 1
  slug: gradium-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 17.9
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.87
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 54.8
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 55.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gradium/gradium-2026-07-25T220210.png
security:
- kind: authentication
  name: Gradium Authentication
  slug: gradium-authentication
  summary_line: apiKey/bearer-token · 2 schemes
- kind: domain-security
  name: Gradium Domain Security
  slug: gradium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Check Gradium credit balance
  slug: gradium-check-credits
  url: https://artifacts.apis.io/gradium/skills/gradium-check-credits.md
- name: Manage Gradium custom voices
  slug: gradium-manage-custom-voices
  url: https://artifacts.apis.io/gradium/skills/gradium-manage-custom-voices.md
- name: Manage Gradium pronunciation dictionaries
  slug: gradium-pronunciation-dictionaries
  url: https://artifacts.apis.io/gradium/skills/gradium-pronunciation-dictionaries.md
- name: Stream Gradium text-to-speech
  slug: gradium-stream-text-to-speech
  url: https://artifacts.apis.io/gradium/skills/gradium-stream-text-to-speech.md
slug: gradium
tags:
- Company
- Artificial Intelligence
- Voice AI
- Text-to-Speech
- Speech-to-Text
- Speech to Speech
- Voice Cloning
- Audio
- Real-Time Streaming
- WebSocket
- Developer API
- Voice Agents
- Real-Time
website: https://gradium.ai
---
