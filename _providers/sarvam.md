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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Sarvam Agentic Access
  operation_count: 28
  slug: sarvam-agentic-access
  summary_line: 28 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The pronunciationDictionary API from Sarvam — 2 operation(s) for pronunciationdictionary.
  name: Sarvam Pronunciation Dictionary API
  phrasing_intents:
  - id: create
    intent: Create a pronunciation dictionary
    question: How do I upload a custom pronunciation dictionary for a language?
  - id: list
    intent: List my pronunciation dictionaries
    question: Which pronunciation dictionaries have I saved?
  - id: update
    intent: Update a pronunciation dictionary
    question: How do I change the pronunciation of a word in a dictionary?
  - id: delete
    intent: Delete a pronunciation dictionary
    question: How do I remove a pronunciation dictionary I no longer use?
  - id: get
    intent: Get a pronunciation dictionary's mappings
    question: What pronunciations does a specific dictionary contain?
  phrasing_ops: 5
  slug: sarvam-pronunciationdictionary-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The speechToTextJob API from Sarvam — 5 operation(s) for speechtotextjob.
  name: Sarvam Speech To Text Job API
  phrasing_intents:
  - id: initialise
    intent: Start a bulk speech-to-text job
    question: How do I kick off a batch of audio files for speech-to-text transcription?
  - id: get-upload-links
    intent: Get upload links for a bulk job
    question: How do I upload audio files to a bulk transcription job?
  - id: start
    intent: Start processing a bulk transcription job
    question: How do I start processing a bulk speech-to-text job after uploading all files?
  - id: get-status
    intent: Check a bulk transcription job's status
    question: Has my bulk speech-to-text job finished yet?
  - id: get-download-links
    intent: Get download links for a completed bulk job
    question: How do I download the transcriptions from a completed bulk job?
  phrasing_ops: 5
  slug: sarvam-speechtotextjob-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The speechToTextTranslateJob API from Sarvam — 5 operation(s) for speechtotexttranslatejob.
  name: Sarvam Speech To Text Translate Job API
  phrasing_intents:
  - id: initialise
    intent: Start a bulk speech-to-text translation job
    question: How do I kick off a batch of audio files for speech-to-text and translation?
  - id: get-upload-links
    intent: Get upload URLs for a translation job
    question: How do I upload my audio files to a speech-to-text translation job?
  - id: start
    intent: Start processing a translation job
    question: How do I begin processing a speech-to-text translation job after uploading files?
  - id: get-status
    intent: Check a translation job's status
    question: Has my bulk speech-to-text translation job finished yet?
  - id: get-download-links
    intent: Get download URLs for a translation job
    question: How do I download the translated transcripts from a completed job?
  phrasing_ops: 5
  slug: sarvam-speechtotexttranslatejob-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The text API from Sarvam — 3 operation(s) for text.
  name: Sarvam Text API
  phrasing_intents:
  - id: translate
    intent: Translate text between languages
    question: How do I translate a sentence from Hindi to English?
  - id: transliterate
    intent: Transliterate text from one script to another
    question: How do I write a Hindi word in Latin letters?
  - id: identify-language
    intent: Identify the language and script of text
    question: Which language and script is a given text written in?
  phrasing_ops: 3
  slug: sarvam-text-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The Chat Completions API from Sarvam — 1 operation(s) for chat completions.
  name: Sarvam Chat Completions API
  phrasing_intents:
  - id: completions
    intent: Chat with a language model
    question: How do I send a chat message to a model and get a reply?
  phrasing_ops: 1
  slug: sarvam-chat-completions-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The Document Intelligence API from Sarvam — 5 operation(s) for document intelligence.
  name: Sarvam Document Intelligence API
  phrasing_intents:
  - id: initialise
    intent: Create a document digitization job
    question: How do I start digitizing a scanned document with Document Intelligence?
  - id: get-upload-links
    intent: Get upload URLs for a digitization job
    question: Where do I upload the PDF or ZIP for a digitization job?
  - id: start
    intent: Start processing a digitization job
    question: How do I kick off processing once my document is uploaded?
  - id: get-status
    intent: Check a digitization job's status
    question: Is my digitized document ready yet?
  - id: get-download-links
    intent: Get download URLs for digitization output
    question: Where do I download the digitized output after processing?
  phrasing_ops: 5
  slug: sarvam-document-intelligence-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The Speech To Text API from Sarvam — 2 operation(s) for speech to text.
  name: Sarvam Speech To Text API
  phrasing_intents:
  - id: transcribe
    intent: Transcribe speech to text in Indian languages
    question: How do I turn a spoken audio recording into text in Hindi or Tamil?
  - id: translate
    intent: Transcribe and translate speech to English
    question: Can I get an English translation of a spoken Indian language audio?
  phrasing_ops: 2
  slug: sarvam-speech-to-text-api
- baseURL: https://api.sarvam.ai
  baseurl_source: declared
  description: The Text To Speech API from Sarvam — 2 operation(s) for text to speech.
  name: Sarvam Text To Speech API
  phrasing_intents:
  - id: convert
    intent: Convert text to base64 audio
    question: How do I turn a script into spoken audio and get it back as base64?
  - id: convert-stream
    intent: Stream spoken audio for real-time playback
    question: Can I stream text-to-speech audio so it plays as it's generated?
  phrasing_ops: 2
  slug: sarvam-text-to-speech-api
artifact_total: 28
asyncapis:
- description: ''
  name: Endpoints
  slug: sarvam-streaming-asyncapi
collections:
- collection_type: open
  name: Endpoints chat API
  slug: open-sarvam-chat-api
- collection_type: open
  name: Endpoints chat documentIntelligence API
  slug: open-sarvam-documentintelligence-api
- collection_type: open
  name: Endpoints chat pronunciationDictionary API
  slug: open-sarvam-pronunciationdictionary-api
- collection_type: open
  name: Endpoints chat speechToText API
  slug: open-sarvam-speechtotext-api
- collection_type: open
  name: Endpoints chat speechToTextJob API
  slug: open-sarvam-speechtotextjob-api
- collection_type: open
  name: Endpoints chat speechToTextTranslateJob API
  slug: open-sarvam-speechtotexttranslatejob-api
- collection_type: open
  name: Endpoints chat text API
  slug: open-sarvam-text-api
- collection_type: open
  name: Endpoints chat textToSpeech API
  slug: open-sarvam-texttospeech-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.sarvam.ai/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sarvam.ai/rss.xml
- group: commercial
  href: https://artifacts.apis.io/sarvam/plans/sarvam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sarvam-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.sarvam.ai/
- group: other
  href: https://artifacts.apis.io/sarvam/capabilities/sarvam-capability-edges.yml
  title: Sarvam Business Capability Map
  type: CapabilityMap
  url: capabilities/sarvam-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sarvam.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sarvam.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sarvam.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sarvam.ai/api/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.sarvam.ai/api/getting-started/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.sarvam.ai
- group: operate
  title: ''
  type: Support
  url: https://docs.sarvam.ai/api/getting-started/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sarvamai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sarvam.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sarvam.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sarvam.ai
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.sarvam.ai/api/getting-started/changelog
- group: operate
  href: https://artifacts.apis.io/sarvam/changelog/sarvam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sarvam-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sarvam/authentication/sarvam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sarvam-authentication.yml
- group: build
  href: https://artifacts.apis.io/sarvam/packages/sarvam-packages.yml
  title: ''
  type: Packages
  url: packages/sarvam-packages.yml
- group: build
  href: https://artifacts.apis.io/sarvam/packages/sarvam-packages.yml
  title: ''
  type: SDKs
  url: packages/sarvam-packages.yml
- group: agent
  href: https://artifacts.apis.io/sarvam/mcp/sarvam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sarvam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sarvam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sarvam/llms/sarvam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sarvam-llms.txt
- group: other
  href: https://artifacts.apis.io/sarvam/overlays/sarvam-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sarvam-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sarvam/conformance/sarvam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sarvam-conformance.yml
- group: design
  href: https://artifacts.apis.io/sarvam/errors/sarvam-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sarvam-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sarvam/lifecycle/sarvam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sarvam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sarvam/conventions/sarvam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sarvam-conventions.yml
- group: design
  href: https://artifacts.apis.io/sarvam/data-model/sarvam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sarvam-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sarvam/security/sarvam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sarvam-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sarvam/agentic-access/sarvam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sarvam-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sarvam/terms/sarvam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sarvam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sarvam/privacy/sarvam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sarvam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sarvam/eligibility/sarvam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sarvam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sarvam/ai-preferences/sarvam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sarvam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sarvam/data-license/sarvam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sarvam-data-license.yml
created: '2026-07-17'
description: Sarvam AI is an Indian-language AI platform offering a unified REST and WebSocket API across speech-to-text (Saaras / Saarika), text-to-speech (Bulbul, 30+ voices), translation and transliteration (Mayura / Sarvam-Translate) for 22 Indian languages, multilingual chat completion (Sarvam-30B and Sarvam-105B, OpenAI-compatible), and document digitization (Sarvam Vision). The API is authenticated with an api-subscription-key header, billed in Indian Rupees with ₹100 free credits on signup, and shipped with official Python and JavaScript SDKs, published OpenAPI and AsyncAPI specs, a documentation MCP server, a status page, and a dated changelog. Sarvam is backed by Bessemer Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Sarvam Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: sarvam-finops
  template: false
image: https://avatars.githubusercontent.com/u/139587482?v=4
layout: provider
mcp_servers:
- description: Sarvam's official hosted MCP server exposing live documentation search for AI clients (Claude Code, Cursor, etc.). Advertised across the docs and in llms.txt.
  name: Sarvam MCP Server
  slug: sarvam-docs
modified: '2026-10-06'
name: Sarvam
nav: Providers
network: true
overview: 'Sarvam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Pronunciation Dictionary API, Speech To Text Job API, Speech To Text Translate Job API, and 5 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Speech-to-Text, and Text-to-Speech.


  The Sarvam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sarvam''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: Sarvam Plans Pricing
  plan_count: 19
  slug: sarvam-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Sarvam API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: sarvam-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.53
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sarvam/sarvam-2026-08-17T081726.png
security:
- kind: authentication
  name: Sarvam Authentication
  slug: sarvam-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sarvam Domain Security
  slug: sarvam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Chat completion with Sarvam LLMs
  slug: sarvam-chat-completion
  url: https://artifacts.apis.io/sarvam/skills/sarvam-chat-completion.md
- name: Synthesize speech from text
  slug: sarvam-text-to-speech
  url: https://artifacts.apis.io/sarvam/skills/sarvam-text-to-speech.md
- name: Transcribe Indian-language speech
  slug: sarvam-transcribe-speech
  url: https://artifacts.apis.io/sarvam/skills/sarvam-transcribe-speech.md
- name: Translate and transliterate text
  slug: sarvam-translate-text
  url: https://artifacts.apis.io/sarvam/skills/sarvam-translate-text.md
slug: sarvam
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Speech-to-Text
- Text-to-Speech
- Translation
- LLM
- Document Intelligence
- Indian Languages
- Voice
- Real-Time
website: https://www.sarvam.ai/
---
