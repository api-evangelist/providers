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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: AssemblyAI Agentic Access
  operation_count: 16
  slug: assemblyai-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.assemblyai.com
  baseurl_source: declared
  description: Asynchronous pre-recorded speech-to-text. Upload or reference audio by URL, submit a transcription job with options such as speaker labels, language detection and PII redaction, then poll or receive a
  name: AssemblyAI Transcript API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a media file for transcription
    question: How do I upload an audio or video file so it can be transcribed?
  - id: createTranscript
    intent: Transcribe an audio file from a URL
    question: How do I transcribe a podcast episode from a URL?
  - id: listTranscripts
    intent: List my transcripts
    question: Which of my transcripts have finished?
  - id: getTranscript
    intent: Get a transcript's text
    question: What does the full transcript say?
  - id: deleteTranscript
    intent: Delete a transcript
    question: How do I permanently remove a transcript?
  - id: getSubtitles
    intent: Export a transcript as SRT or VTT
    question: How do I get closed captions for a video?
  - id: getTranscriptSentences
    intent: Split a transcript into sentences
    question: How do I read a transcript sentence by sentence?
  - id: getTranscriptParagraphs
    intent: Split a transcript into paragraphs
    question: How do I group a transcript into paragraphs?
  phrasing_ops: 10
  slug: assemblyai-transcript-api
- description: Official hosted Model Context Protocol server (Streamable HTTP) that lets AI clients submit transcriptions of public audio URLs, read and delete transcripts, run Speech Understanding and summarize com
  name: AssemblyAI MCP Server
  slug: assemblyai-mcp-server
artifact_total: 38
asyncapis:
- description: AssemblyAI Streaming Speech-to-Text API
  name: AssemblyAI Streaming Speech-to-Text API
  slug: assemblyai-asyncapi
collections:
- collection_type: open
  name: AssemblyAI LeMUR API
  slug: open-assemblyai-lemur-api
- collection_type: open
  name: AssemblyAI LeMUR Streaming API
  slug: open-assemblyai-streaming-api
- collection_type: open
  name: AssemblyAI LeMUR Transcript API
  slug: open-assemblyai-transcript-api
common:
- group: design
  href: https://artifacts.apis.io/assemblyai/conventions/assemblyai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/assemblyai-conventions.yml
- group: build
  href: https://artifacts.apis.io/assemblyai/mcp/assemblyai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/assemblyai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/assemblyai/mcp/assemblyai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/assemblyai-mcp.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/rules/assemblyai-rules.yml
  title: ''
  type: Spectral
  url: rules/assemblyai-rules.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/rules/assemblyai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/assemblyai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/json-ld/assemblyai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assemblyai-context.jsonld
- group: design
  href: https://artifacts.apis.io/assemblyai/vocabulary/assemblyai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assemblyai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/assemblyai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/data-model/assemblyai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assemblyai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/assemblyai/changelog/assemblyai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/assemblyai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.assemblyai.com/security
- group: auth
  href: https://artifacts.apis.io/assemblyai/authentication/assemblyai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assemblyai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.assemblyai.com/docs/getting-started/model-versions-and-deprecations
- group: design
  href: https://artifacts.apis.io/assemblyai/lifecycle/assemblyai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/assemblyai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/errors/assemblyai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assemblyai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assemblyai/conformance/assemblyai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assemblyai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assemblyai/llms/assemblyai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assemblyai-llms.txt
- group: other
  href: https://artifacts.apis.io/assemblyai/a2a/assemblyai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/assemblyai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/assemblyai/well-known/assemblyai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assemblyai-well-known.yml
- group: other
  href: https://artifacts.apis.io/assemblyai/hosts/assemblyai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assemblyai-hosts.yml
- group: build
  href: https://artifacts.apis.io/assemblyai/integrations/assemblyai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assemblyai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assemblyai/vendors/assemblyai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assemblyai-vendors.yml
- group: build
  href: https://artifacts.apis.io/assemblyai/packages/assemblyai-packages.yml
  title: ''
  type: Packages
  url: packages/assemblyai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assemblyai.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.assemblyai.com/
- group: auth
  title: ''
  type: Security
  url: https://www.assemblyai.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.assemblyai.com/playground
- group: build
  title: ''
  type: SDKs
  url: https://www.assemblyai.com/topic/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assemblyai.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.assemblyai.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.assemblyai.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.assemblyai.com/docs/getting-started/models
- group: docs
  title: ''
  type: APIReference
  url: https://www.assemblyai.com/llms.txt
- group: other
  href: https://artifacts.apis.io/assemblyai/capabilities/assemblyai-capability-edges.yml
  title: AssemblyAI Business Capability Map
  type: CapabilityMap
  url: capabilities/assemblyai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/assemblyai/rate-limits/assemblyai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assemblyai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assemblyai/finops/assemblyai-finops.yml
  title: ''
  type: FinOps
  url: finops/assemblyai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/assemblyai/plans/assemblyai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assemblyai-plans-pricing.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.assemblyai.com/legal/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.assemblyai.com/docs/pre-recorded-audio/select-the-region
- group: company
  title: ''
  type: Website
  url: https://www.assemblyai.com/
- group: agent
  href: https://artifacts.apis.io/assemblyai/agentic-access/assemblyai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assemblyai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/assemblyai/security/assemblyai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/assemblyai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/assemblyai/security/assemblyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assemblyai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assemblyai
- group: start
  title: AssemblyAI Website
  type: Portal
  url: https://www.assemblyai.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://www.assemblyai.com/docs/
- group: company
  title: Blog
  type: Blog
  url: https://www.assemblyai.com/blog
- group: start
  title: Sign Up
  type: Signup
  url: https://www.assemblyai.com/dashboard/signup
- group: start
  title: Login
  type: Login
  url: https://www.assemblyai.com/dashboard/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.assemblyai.com/pricing
- group: build
  title: AssemblyAI GitHub Organization
  type: GitHubOrganization
  url: https://github.com/AssemblyAI
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.assemblyai.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/AssemblyAI/assemblyai-skill
- group: other
  href: https://artifacts.apis.io/assemblyai/compliance/assemblyai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assemblyai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/assemblyai/assemblyai-livekit-reference-voice-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/assemblyai/assemblyai-pipecat-reference-voice-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/assemblyai/assemblyai-mcp
created: '2024-06-06'
description: Built by AI experts, AssemblyAI's Speech AI models include accurate speech-to-text for voice data (such as calls, virtual meetings, and podcasts), speaker detection, sentiment analysis, chapter detection, PII redaction, and more. AssemblyAI provides powerful APIs for transcribing and understanding audio data at scale. The platform supports real-time streaming transcription via WebSocket, asynchronous batch transcription, and audio intelligence features including summarization, auto chapters, entity detection, and content safety filtering. SDKs are available for Python, Node.js, Ruby, Java, and Go.
features:
- description: High-accuracy transcription of audio files and streams using AssemblyAI's Universal-2 model with support for 99+ languages and custom vocabulary.
  name: Speech-to-Text Transcription
- description: WebSocket-based streaming transcription for live audio with partial results and final transcripts, supporting call centers, live captioning, and voice applications.
  name: Real-Time Streaming Transcription
- description: Automatic speaker detection and labeling that identifies who said what in multi-speaker recordings.
  name: Speaker Diarization
- description: Advanced understanding features including sentiment analysis, summarization, auto chapters, entity detection, content safety filtering, and PII redaction.
  name: Audio Intelligence
- description: LeMUR (Leveraging Large Language Models for Understanding Recordings) enables asking questions of audio transcripts using a conversational AI interface built on top of transcriptions.
  name: LeMUR
finops:
- has_sources: true
  method: derived
  name: AssemblyAI Finops
  primary_unit: hour of audio
  service_category: ''
  slug: assemblyai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assemblyai.png
integrations:
- description: Integration with Twilio Media Streams for transcribing phone calls in real-time using AssemblyAI's streaming API.
  name: Twilio
- description: Integration with Zoom recordings for batch transcription and meeting intelligence processing.
  name: Zoom
- description: Official Python SDK for AssemblyAI available on PyPI (assemblyai) for easy integration in Python applications.
  name: Python SDK
- description: Official Node.js SDK for AssemblyAI available on npm (@assemblyai/sdk) for JavaScript and TypeScript applications.
  name: Node.js SDK
json_schemas:
- name: ParagraphsResponse
  property_count: 4
  slug: assemblyai-paragraphs-response
- name: SentencesResponse
  property_count: 4
  slug: assemblyai-sentences-response
- name: TranscriptList
  property_count: 2
  slug: assemblyai-transcript-list
- name: TranscriptParams
  property_count: 49
  slug: assemblyai-transcript-params
- name: Transcript
  property_count: 74
  slug: assemblyai-transcript
- name: WordSearchResponse
  property_count: 3
  slug: assemblyai-word-search-response
jsonld:
- class_count: 54
  name: Assemblyai Context
  property_count: 126
  slug: assemblyai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.assemblyai.com requiring OAuth; 7 tools listed.
  name: AssemblyAI MCP Server
  slug: assemblyai-mcp-server
modified: '2026-05-19'
name: AssemblyAI
nav: Providers
network: true
overview: 'AssemblyAI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Transcript API, and 1 more. Tagged areas include Artificial Intelligence, Audio, Speech, Transcription, and Speech-to-Text.


  The AssemblyAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  AssemblyAI''s developer surface includes changelog, authentication, support, sandbox, getting-started guide, API reference, developer portal, and 50 more developer resources.'
plans:
- name: AssemblyAI Plans Pricing
  plan_count: 8
  slug: assemblyai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: AssemblyAI Rate Limits
  slug: assemblyai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: AssemblyAI — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: assemblyai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: AssemblyAI API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: assemblyai-rules
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 17.9
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.38
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 59.9
    discoverability: 86.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assemblyai/assemblyai-2026-06-20T172502.png
security:
- kind: authentication
  name: AssemblyAI Authentication
  slug: assemblyai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AssemblyAI Domain Security
  slug: assemblyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AssemblyAI Trust Center
  slug: assemblyai-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 1
skills:
- name: assemblyai
  slug: assemblyai
slug: assemblyai
tags:
- Artificial Intelligence
- Audio
- Speech
- Transcription
- Speech-to-Text
- Voice
- Real-Time
- Voice AI
use_cases:
- description: Customer service teams transcribe and analyze customer calls for quality assurance, compliance, agent coaching, and sentiment analysis.
  name: Call Center Analytics
- description: Enterprises transcribe virtual meetings (Zoom, Teams, Meet) to generate summaries, action items, and searchable archives.
  name: Meeting Intelligence
- description: Podcast producers transcribe episodes for SEO, accessibility, show notes, and content repurposing.
  name: Podcast Processing
- description: Developers build voice-powered applications using real-time streaming transcription for voice commands, dictation, and conversation interfaces.
  name: Voice Application Development
- description: Legal and compliance teams transcribe depositions, hearings, and recorded communications with PII redaction and timestamped transcripts.
  name: Compliance and Legal
website: https://www.assemblyai.com/
---
