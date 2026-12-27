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
- acting_count: 1
  human_in_the_loop: 0
  name: Kotoba Agentic Access
  operation_count: 2
  slug: kotoba-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 4
apis:
- baseURL: https://api.kotobatech.ai
  baseurl_source: declared
  description: The transcriptionApi API from Kotoba — 2 operation(s) for transcriptionapi.
  name: Kotoba Transcription API
  slug: kotoba-transcriptionapi-api
artifact_total: 14
asyncapis:
- description: ''
  name: Live (WebSocket)
  slug: kotoba-asr-asyncapi
- description: ''
  name: Live (WebSocket)
  slug: kotoba-sts-asyncapi
- description: ''
  name: Live (WebSocket)
  slug: kotoba-tts-asyncapi
collections:
- collection_type: open
  name: Live (WebSocket) transcriptionApi API
  slug: open-kotoba-transcriptionapi-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kotoba-tech/kotoba-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kotoba-tech/kotoba-python/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/kotoba-tech/kotoba-python/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://kotoba.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kotoba.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kotoba.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kotoba.tech/s2t/streaming/asr/asr
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kotoba.tech/overview/introduction
- group: operate
  title: ''
  type: Support
  url: https://site.kotoba.tech/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.kotoba.tech/
- group: start
  title: ''
  type: Login
  url: https://app.kotoba.tech/
- group: company
  title: ''
  type: Blog
  url: https://site.kotoba.tech/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dashboard.kotobatech.ai/terms_en.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dashboard.kotobatech.ai/privacy_en.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kotoba-tech
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kotoba-tech/kotoba-python
- group: other
  title: ''
  type: X
  url: https://x.com/kotoba_tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kotoba-tech/
- group: auth
  href: https://artifacts.apis.io/kotoba/authentication/kotoba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kotoba-authentication.yml
- group: docs
  href: https://artifacts.apis.io/kotoba/openapi/_original/kotoba-transcription-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/kotoba-transcription-openapi-original.yml
- group: docs
  href: https://artifacts.apis.io/kotoba/asyncapi/kotoba-asr-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/kotoba-asr-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/kotoba/packages/kotoba-packages.yml
  title: ''
  type: Packages
  url: packages/kotoba-packages.yml
- group: build
  href: https://artifacts.apis.io/kotoba/packages/kotoba-packages.yml
  title: ''
  type: SDKs
  url: packages/kotoba-packages.yml
- group: agent
  href: https://artifacts.apis.io/kotoba/mcp/kotoba-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kotoba-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kotoba/llms/kotoba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kotoba-llms.txt
- group: agent
  href: https://artifacts.apis.io/kotoba/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kotoba/agentic-access/kotoba-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kotoba-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kotoba/conventions/kotoba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kotoba-conventions.yml
- group: design
  href: https://artifacts.apis.io/kotoba/errors/kotoba-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kotoba-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kotoba/data-model/kotoba-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kotoba-data-model.yml
- group: design
  href: https://artifacts.apis.io/kotoba/conformance/kotoba-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kotoba-conformance.yml
- group: design
  href: https://artifacts.apis.io/kotoba/lifecycle/kotoba-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kotoba-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kotoba/well-known/kotoba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kotoba-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kotoba/security/kotoba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kotoba-domain-security.yml
- group: other
  href: https://artifacts.apis.io/kotoba/overlays/kotoba-transcription-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kotoba-transcription-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/kotoba/terms/kotoba-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kotoba-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kotoba/privacy/kotoba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kotoba-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kotoba/eligibility/kotoba-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kotoba-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kotoba/ai-preferences/kotoba-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kotoba-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kotoba/data-license/kotoba-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kotoba-data-license.yml
created: '2026-07-17'
description: Kotoba Technologies is a Japan-founded frontier voice AI company building a foundational real-time speech model and simultaneous translation technology. Its developer platform exposes three JSON-over-WebSocket realtime capabilities — ASR (automatic speech recognition with live transcript deltas), STS (speech-to-speech translation that emits both a source transcript and synthesized target-language audio over one connection), and TTS (streaming text-to-speech) — alongside a REST transcription API for batch and offline workflows built on a submit-and-poll job model. Supported languages span English, Japanese, Korean, Chinese and Spanish. Each realtime channel is described by a published AsyncAPI 2.6.0 document and each REST surface by OpenAPI 3.1, with a first-party Python SDK, an llms.txt agent index, and a live remote MCP documentation server. The APIs are in private alpha, available to selected customers on request.
image: https://framerusercontent.com/images/7OW09ZoQn6c3oPwAHQgP3DCXI.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.kotoba.tech over HTTP; 1 tool listed.
  name: Kotoba MCP Server
  slug: kotoba-docs
modified: '2026-07-19'
name: Kotoba
nav: Providers
network: true
overview: 'Kotoba publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Transcription API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Voice, and Speech Recognition.


  The Kotoba catalog on APIs.io includes 3 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Kotoba''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 33 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Kotoba API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: kotoba-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: base
      contribution: -2.3
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.91
  coverage:
    artifact_dirs: 32
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kotoba/kotoba-2026-07-25T224316.png
security:
- kind: authentication
  name: Kotoba Authentication
  slug: kotoba-authentication
  summary_line: http/client-secret · 3 schemes
- kind: domain-security
  name: Kotoba Domain Security
  slug: kotoba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Transcribe an audio file with Kotoba (batch REST)
  slug: kotoba-batch-transcription
  url: https://artifacts.apis.io/kotoba/skills/kotoba-batch-transcription.md
- name: Stream live speech-to-text with Kotoba ASR
  slug: kotoba-live-transcription
  url: https://artifacts.apis.io/kotoba/skills/kotoba-live-transcription.md
- name: Simultaneously translate speech with Kotoba STS
  slug: kotoba-speech-translation
  url: https://artifacts.apis.io/kotoba/skills/kotoba-speech-translation.md
- name: Synthesize streaming speech with Kotoba TTS
  slug: kotoba-text-to-speech
  url: https://artifacts.apis.io/kotoba/skills/kotoba-text-to-speech.md
slug: kotoba
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Voice
- Speech Recognition
- Speech-to-Text
- Text-to-Speech
- Translation
- Real-Time
- WebSocket
- Audio
- Transcription
website: https://kotoba.tech/
---
