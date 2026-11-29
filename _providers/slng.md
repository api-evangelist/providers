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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: SLNG Agentic Access
  operation_count: 43
  slug: slng-agentic-access
  summary_line: 43 operations · 31 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Inspect the authenticated account and organization.
  name: SLNG Account API
  slug: slng-account-api
- baseURL: https://api.agents.slng.ai
  baseurl_source: contract
  description: Voice agent CRUD.
  name: SLNG Agents API
  slug: slng-agents-api
- baseURL: https://api.agents.slng.ai
  baseurl_source: contract
  description: Call dispatch and status.
  name: SLNG Calls API
  slug: slng-calls-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Discover and inspect available models in the SLNG catalog.
  name: SLNG Catalog API
  slug: slng-catalog-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Deepgram Aura 2 for conversational voice agents.
  name: SLNG Deepgram Aura 2 API
  slug: slng-deepgram-aura-2-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Deepgram Nova 3 with VAD and speaker diarization.
  name: SLNG Deepgram Nova 3 API
  slug: slng-deepgram-nova-3-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Inworld Max 1.5 for multilingual, expressive synthesis.
  name: SLNG Inworld Max 1.5 API
  slug: slng-inworld-max-1-5-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Orpheus TTS with emotion control.
  name: SLNG Orpheus English API
  slug: slng-orpheus-english-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Manage reusable pronunciation rewrite dictionaries for TTS.
  name: SLNG Pronunciation dictionaries API
  slug: slng-pronunciation-dictionaries-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Rime Arcana v2 TTS with multi-language support.
  name: SLNG Rime Arcana v2 API
  slug: slng-rime-arcana-v2-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Rime Arcana v3 TTS with multilingual support (English, Hindi).
  name: SLNG Rime Arcana v3 API
  slug: slng-rime-arcana-v3-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Rime Coda TTS for Bahasa Indonesian.
  name: SLNG Rime Coda API
  slug: slng-rime-coda-api
- baseURL: https://api.agents.slng.ai
  baseurl_source: contract
  description: Web (non-telephony) sessions.
  name: SLNG Sessions API
  slug: slng-sessions-api
- baseURL: https://api.batch.slng.ai
  baseurl_source: contract
  description: Create and manage asynchronous transcription jobs.
  name: SLNG Speechmatics API
  slug: slng-speechmatics-api
- baseURL: https://api.slng.ai
  baseurl_source: declared
  description: Whisper Large v3 with 99+ language support.
  name: SLNG Whisper Large v3 API
  slug: slng-whisper-large-v3-api
artifact_total: 60
asyncapis:
- description: SLNG Gateway API
  name: SLNG Gateway API - SLNG (WebSocket)
  slug: slng-slng-asyncapi
- description: SLNG Gateway API
  name: SLNG Gateway API - SLNG STT
  slug: slng-stt-slng-asyncapi
- description: SLNG Gateway API
  name: SLNG Gateway API - SLNG TTS
  slug: slng-tts-slng-asyncapi
collections:
- collection_type: postman
  name: SLNG Voice Agents Account API
  slug: postman-slng-account-api
- collection_type: postman
  name: SLNG Voice Account Agents API
  slug: postman-slng-agents-api
- collection_type: postman
  name: SLNG Voice Agents Account Calls API
  slug: postman-slng-calls-api
- collection_type: postman
  name: SLNG Voice Agents Account Catalog API
  slug: postman-slng-catalog-api
- collection_type: postman
  name: SLNG Voice Agents Account Deepgram Aura 2 API
  slug: postman-slng-deepgram-aura-2-api
- collection_type: postman
  name: SLNG Voice Agents Account Deepgram Nova 3 API
  slug: postman-slng-deepgram-nova-3-api
- collection_type: postman
  name: SLNG Voice Agents Account Inworld Max 1.5 API
  slug: postman-slng-inworld-max-1-5-api
- collection_type: postman
  name: SLNG Voice Agents Account Orpheus English API
  slug: postman-slng-orpheus-english-api
- collection_type: postman
  name: SLNG Voice Agents Account Pronunciation dictionaries API
  slug: postman-slng-pronunciation-dictionaries-api
- collection_type: postman
  name: SLNG Voice Agents Account Rime Arcana v2 API
  slug: postman-slng-rime-arcana-v2-api
- collection_type: postman
  name: SLNG Voice Agents Account Rime Arcana v3 API
  slug: postman-slng-rime-arcana-v3-api
- collection_type: postman
  name: SLNG Voice Agents Account Rime Coda API
  slug: postman-slng-rime-coda-api
- collection_type: postman
  name: SLNG Voice Agents Account Sessions API
  slug: postman-slng-sessions-api
- collection_type: postman
  name: SLNG Voice Agents Account Speechmatics API
  slug: postman-slng-speechmatics-api
- collection_type: postman
  name: SLNG Voice Agents Account Whisper Large v3 API
  slug: postman-slng-whisper-large-v3-api
- collection_type: open
  name: SLNG Voice Agents Account API
  slug: open-slng-account-api
- collection_type: open
  name: SLNG Voice Account Agents API
  slug: open-slng-agents-api
- collection_type: open
  name: SLNG Voice Agents Account Calls API
  slug: open-slng-calls-api
- collection_type: open
  name: SLNG Voice Agents Account Catalog API
  slug: open-slng-catalog-api
- collection_type: open
  name: SLNG Voice Agents Account Deepgram Aura 2 API
  slug: open-slng-deepgram-aura-2-api
- collection_type: open
  name: SLNG Voice Agents Account Deepgram Nova 3 API
  slug: open-slng-deepgram-nova-3-api
- collection_type: open
  name: SLNG Voice Agents Account Inworld Max 1.5 API
  slug: open-slng-inworld-max-1-5-api
- collection_type: open
  name: SLNG Voice Agents Account Orpheus English API
  slug: open-slng-orpheus-english-api
- collection_type: open
  name: SLNG Voice Agents Account Pronunciation dictionaries API
  slug: open-slng-pronunciation-dictionaries-api
- collection_type: open
  name: SLNG Voice Agents Account Rime Arcana v2 API
  slug: open-slng-rime-arcana-v2-api
- collection_type: open
  name: SLNG Voice Agents Account Rime Arcana v3 API
  slug: open-slng-rime-arcana-v3-api
- collection_type: open
  name: SLNG Voice Agents Account Rime Coda API
  slug: open-slng-rime-coda-api
- collection_type: open
  name: SLNG Voice Agents Account Sessions API
  slug: open-slng-sessions-api
- collection_type: open
  name: SLNG Voice Agents Account Speechmatics API
  slug: open-slng-speechmatics-api
- collection_type: open
  name: SLNG Voice Agents Account Whisper Large v3 API
  slug: open-slng-whisper-large-v3-api
common:
- group: other
  href: https://artifacts.apis.io/slng/capabilities/slng-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/slng-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/slng/plans/slng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slng-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.slng.ai/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/slng/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.slng.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.slng.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.slng.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slng.ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://slng.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slng-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.slng.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://slng.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slng.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slng.ai/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@slng.ai
- group: operate
  href: https://artifacts.apis.io/slng/changelog/slng-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slng-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.slng.ai
- group: auth
  href: https://artifacts.apis.io/slng/security/slng-trust-center.yml
  title: ''
  type: Compliance
  url: security/slng-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/slng/authentication/slng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slng-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slng/security/slng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slng-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/slng/agentic-access/slng-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slng-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/slng/packages/slng-packages.yml
  title: ''
  type: Packages
  url: packages/slng-packages.yml
- group: build
  href: https://artifacts.apis.io/slng/packages/slng-packages.yml
  title: ''
  type: SDKs
  url: packages/slng-packages.yml
- group: build
  href: https://artifacts.apis.io/slng/cli/slng-cli.yml
  title: ''
  type: CLI
  url: cli/slng-cli.yml
- group: agent
  href: https://artifacts.apis.io/slng/mcp/slng-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/slng-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slng/llms/slng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slng-llms.txt
- group: agent
  href: https://artifacts.apis.io/slng/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slng/conventions/slng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slng-conventions.yml
- group: design
  href: https://artifacts.apis.io/slng/errors/slng-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slng-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slng/lifecycle/slng-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slng-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/slng/sandbox/slng-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/slng-sandbox.yml
- group: design
  href: https://artifacts.apis.io/slng/data-model/slng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slng-data-model.yml
- group: design
  href: https://artifacts.apis.io/slng/conformance/slng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slng-conformance.yml
- group: other
  href: https://artifacts.apis.io/slng/overlays/slng-stt-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slng-stt-overlay.yaml
- group: other
  href: https://artifacts.apis.io/slng/overlays/slng-tts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slng-tts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/slng/overlays/slng-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slng-agents-overlay.yaml
- group: other
  href: https://artifacts.apis.io/slng/overlays/slng-batch-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/slng-batch-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/slng/terms/slng-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slng-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slng/privacy/slng-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slng-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slng/compliance/slng-compliance.yml
  title: ''
  type: Attestations
  url: compliance/slng-compliance.yml
- group: other
  href: https://artifacts.apis.io/slng/eligibility/slng-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slng-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/slng/data-license/slng-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slng-data-license.yml
created: '2026-07-17'
description: SLNG is a compliance-first speech AI gateway that gives developers a single, unified API for speech-to-text, text-to-speech, and LLM-driven voice agents across 30+ models from providers like Deepgram, Rime, Cartesia, ElevenLabs, and OpenAI Whisper. The platform acts as an execution layer between an orchestrator and the models, routing each request to in-region compute across 60+ regions and 11 sovereign hubs for low latency and local data residency (GDPR), with ISO 27001 certification and HIPAA compliance. Every model is reachable over HTTP or streaming WebSocket, with bring-your-own-key billing, batch transcription, pronunciation dictionaries, and per-minute pricing. Founded in Barcelona in 2025 and backed by a pre-seed round led by Earlybird.
finops:
- has_sources: true
  method: derived
  name: SLNG Finops
  primary_unit: agent minute
  service_category: ''
  slug: slng-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slng.png
layout: provider
modified: '2026-07-21'
name: SLNG
nav: Providers
network: true
overview: 'SLNG publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Agents API, Calls API, and 12 more. Tagged areas include Company, Speech, Voice, Speech-to-Text, and Text-to-Speech.


  The SLNG catalog on APIs.io includes 3 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  SLNG''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, support, and 35 more developer resources.'
plans:
- name: SLNG Plans Pricing
  plan_count: 9
  slug: slng-plans-pricing
- name: SLNG Price Estimates
  plan_count: 0
  slug: slng-price-estimates
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SLNG API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 8
  slug: slng-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 17.9
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.71
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 92.6
    contract_governance: 18.2
    contract_quality: 62.0
    developer_ergonomics: 81.5
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 6.7
      total: 15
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
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slng/slng-2026-08-17T081926.png
security:
- kind: authentication
  name: SLNG Authentication
  slug: slng-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SLNG Domain Security
  slug: slng-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: SLNG Trust Center
  slug: slng-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: Batch transcribe audio with SLNG
  slug: slng-batch-transcribe
- name: Synthesize speech with SLNG TTS
  slug: slng-synthesize-speech
- name: Transcribe audio with SLNG STT
  slug: slng-transcribe-audio
- name: Build and dispatch a SLNG voice agent
  slug: slng-voice-agent-call
slug: slng
tags:
- Company
- Speech
- Voice
- Speech-to-Text
- Text-to-Speech
- Voice AI
- Voice Agents
- Transcription
- Speech Recognition
- Artificial Intelligence
- API Gateway
- Real-Time
website: https://www.slng.ai/
---
