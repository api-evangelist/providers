---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: AssemblyAI Agentic Access
  operation_count: 16
  slug: assemblyai-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.assemblyai.com
  baseurl_source: declared
  description: Transcript related operations
  name: AssemblyAI Transcript API
  slug: assemblyai-transcript-api
artifact_total: 27
asyncapis:
- description: AsyncAPI specification for the AssemblyAI Universal Streaming Speech-to-Text WebSocket API (v3). Clients open a WebSocket to `wss://streaming.assemblyai.com/v3/ws`, send raw binary PCM audio frames, a
  name: AssemblyAI Universal Streaming Speech-to-Text API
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
- group: other
  href: https://artifacts.apis.io/assemblyai/capabilities/assemblyai-capability-edges.yml
  title: ''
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
  title: ''
  type: AgentSkills
  url: https://github.com/AssemblyAI/assemblyai-skill
- group: other
  href: https://artifacts.apis.io/assemblyai/compliance/assemblyai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/assemblyai-compliance.yml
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
layout: provider
modified: '2026-05-19'
name: AssemblyAI
nav: Providers
network: true
overview: 'AssemblyAI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Transcript API. Tagged areas include Artificial Intelligence, Audio, Speech, Transcription, and Speech-to-Text.


  The AssemblyAI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AssemblyAI''s developer surface includes developer portal, documentation, engineering blog, signup flow, pricing, and 14 more developer resources.'
plans:
- name: AssemblyAI Plans Pricing
  plan_count: 9
  slug: assemblyai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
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
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 11.4
    contract_quality: 60.6
    developer_ergonomics: 46.9
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assemblyai/assemblyai-2026-06-20T172502.png
security:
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
