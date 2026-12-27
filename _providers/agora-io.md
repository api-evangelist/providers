---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: The Agora Video Calling API enables real-time, interactive video communication with sub-200ms global latency. Supports one-to-one calls, group calls, and multi-host scenarios across mobile, web, deskt
  name: Agora Video Calling API
  slug: agora-video-calling-api
- description: The Agora Voice Calling API embeds high-quality real-time voice chat into any application. Provides crystal-clear audio with AI noise suppression, echo cancellation, and adaptive bitrate, supporting v
  name: Agora Voice Calling API
  slug: agora-voice-calling-api
- description: The Agora Interactive Live Streaming API powers ultra-low latency live streaming with interactive multi-host capabilities for audiences of any size. Supports live shopping, social audio, virtual event
  name: Agora Interactive Live Streaming API
  slug: agora-interactive-live-streaming-api
- description: The Agora Broadcast Streaming API supports one-way large-scale content distribution with optimized bandwidth for audience-only scenarios such as town halls, concerts, sports broadcasts, and one-to-man
  name: Agora Broadcast Streaming API
  slug: agora-broadcast-streaming-api
- description: The Agora Signaling API (formerly Real-Time Messaging / RTM) provides real-time low-latency synchronization of metadata, presence, channel events, point-to-point messages, and stream-of-state payloads
  name: Agora Signaling API (RTM)
  slug: agora-signaling-api-rtm
- description: The Agora Conversational AI Engine enables building voice-enabled AI agents with sub-second response times by integrating any LLM, ASR, and TTS provider into Agora's real-time voice infrastructure. Su
  name: Agora Conversational AI Engine API
  slug: agora-conversational-ai-engine-api
- description: The Agora Chat API provides scalable in-app messaging with one-to-one chat, group chat, chat rooms, threads, reactions, attachments, push notifications, and moderation. Built for community, social, cu
  name: Agora Chat API
  slug: agora-chat-api
- description: The Agora Interactive Whiteboard API embeds collaborative real-time digital whiteboards for drawing, annotation, presentation, PPT/PDF rendering, and shared cursor experiences. Designed for online edu
  name: Agora Interactive Whiteboard API
  slug: agora-interactive-whiteboard-api
- description: The Agora Cloud Recording API records voice, video, and interactive live streaming sessions to cloud storage (AWS S3, Azure Blob, Google Cloud Storage, Alibaba OSS, Qiniu, Tencent COS). Supports indiv
  name: Agora Cloud Recording API
  slug: agora-cloud-recording-api
- description: The Agora Real-Time Speech-to-Text API provides streaming transcription and real-time translation across multiple languages, with captions delivered into Agora RTC channels. Used for accessibility, li
  name: Agora Real-Time Speech-to-Text API
  slug: agora-real-time-speech-to-text-api
- description: The Agora Analytics API surfaces quality, performance, and usage metrics for all RTC, signaling, chat, and recording sessions. Provides call inspector, real-time dashboards, geographic performance, an
  name: Agora Analytics API
  slug: agora-analytics-api
- baseURL: https://dl.agora.io
  baseurl_source: declared
  description: Agora API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Agora API
  slug: agora-io-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/agora-io/capabilities/agora-io-capability-edges.yml
  title: Agora Business Capability Map
  type: CapabilityMap
  url: capabilities/agora-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/agora-io/authentication/agora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agora-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agora-io/plans/agora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agora-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agora-io/rules/agora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agora-io/vocabulary/agora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agora-io-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.agora.io/
- group: design
  href: https://artifacts.apis.io/agora-io/conformance/agora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agora-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agora-io/llms/agora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agora-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agora-io/mcp/agora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agora-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agora-io/well-known/agora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agora-io/hosts/agora-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agora-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agora-io/integrations/agora-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agora-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agora-io/vendors/agora-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agora-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://sso2.agora.io/en/signup?_.appid=new_website
- group: auth
  title: ''
  type: Security
  url: https://www.agora.io/kr/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.agora.io/en/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agora.io/llms/realtime-media-setup-service-and-credentials.txt
- group: auth
  href: https://artifacts.apis.io/agora-io/security/agora-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agora-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AgoraIO/openai-realtime-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AgoraIO/openai-realtime-python/releases
- group: auth
  href: https://artifacts.apis.io/agora-io/security/agora-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agora-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agora-io/security/agora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agora.io
- group: start
  title: ''
  type: Portal
  url: https://docs.agora.io/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agora.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agora.io/en/api-reference
- group: start
  title: ''
  type: Console
  url: https://console.agora.io/
- group: start
  title: ''
  type: Signup
  url: https://sso.agora.io/en/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agora.io/en/pricing/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.agora.io/en/video-calling/get-started/authentication-workflow
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agora.io/
- group: company
  title: ''
  type: Blog
  url: https://www.agora.io/en/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.agora.io/en/video-calling/overview/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgoraIO
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgoraIO-Community
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgoraIO-Extensions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgoraIO-Solutions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgoraIO-Usecase
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/agora.io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AgoraIO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agora.io/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agora.io/en/privacy-policy/
- group: build
  title: ''
  type: SDKs
  url: https://docs.agora.io/en/sdks
- group: build
  title: ''
  type: CLI
  url: https://github.com/AgoraIO/cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AgoraIO/AgoraRtcEngine_iOS
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AgoraIO/React-Native-SDK
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AgoraIO/agora-rtc-web
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AgoraIO-Community/Agora-Flutter-Quickstart
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AgoraIO/agora-react-native-rtm
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/API-Examples
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/openai-realtime-python
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/skills
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/Tools
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/Docs-Source
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/Agora-RESTful-Service
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AgoraIO/Agora-WordPress
- group: commercial
  href: https://artifacts.apis.io/agora-io/terms/agora-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agora-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agora-io/privacy/agora-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agora-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agora-io/eligibility/agora-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agora-io-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio/agentic-evals
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/Gemini-Agora-Voice-Agents-Python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/OpenAI-Agora-Voice-Agents-Python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/cartesia-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/murf-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/deepgram-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/All-Voice-Agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-extensions/agent-infra
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/convoai-jev-vad
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agoraio-community/Conversational-AI-Demo
coverage:
  checked: '2026-12-06'
  detail: Provider docs are HTML pages without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.agora.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Agora is a real-time engagement platform providing ultra-low latency voice, video, signaling, chat, interactive whiteboard, cloud recording, real-time speech-to-text, and conversational AI infrastructure for human-to-human and human-to-AI interactions. The platform powers approximately 80 billion communication minutes monthly across 3+ billion devices, serving 1,800+ organizations including Whatnot, The Sandbox, Education First, Talkspace, HTC Vive, and Unity Technologies.
features:
- description: Sub-200ms global latency for responsive real-time voice, video, and signaling on a software-defined real-time network spanning 200+ data centers across 200+ countries.
  name: Ultra-Low Latency
- description: Five-nines uptime guarantee with 24/7 monitoring and incident response across the global Agora SD-RTN network.
  name: 99.999% Uptime SLA
- description: Deep-learning audio enhancement that isolates human speech and removes background noise, keyboard clicks, and ambient interference.
  name: AI Noise Suppression
- description: Positional audio rendering that places voices in 3D space for immersive social, gaming, and virtual world experiences.
  name: 3D Spatial Audio
- description: Real-time avatar animation synchronized to speech audio, enabling generative video personas for AI agents and human speakers.
  name: Live Avatar Synthesis
- description: Streaming speech-to-text and live cross-language translation delivered into RTC channels as captions.
  name: Real-Time Transcription and Translation
- description: First-party SDKs for iOS, Android, Web, Windows, macOS, Linux, Unity, Unreal Engine, Flutter, React Native, Electron, and embedded devices.
  name: Cross-Platform SDKs
- description: SOC 2 Type II, GDPR, HIPAA, and regional residency support for regulated workloads.
  name: Enterprise Compliance
- description: Drop-in UI Kit and visual App Builder that let teams launch RTE experiences without writing custom signaling or media plumbing.
  name: No-Code App Builder and UI Kits
image: https://www.agora.io/favicon.ico
integrations:
- description: Reference integration combining Agora's RTC layer with OpenAI's Realtime API for voice agents, published as openai-realtime-python.
  name: OpenAI Realtime API
- description: Conversational AI Engine integration with Claude models for natural-language voice agents and enterprise assistants.
  name: Anthropic Claude
- description: Cloud Recording targets for video, audio, and composite session archives across major cloud storage providers.
  name: AWS, Azure, Google Cloud Storage
- description: Additional regional cloud storage targets for recording and content delivery in APAC.
  name: Alibaba OSS, Qiniu, Tencent COS
- description: Official Agora Video for WordPress plugin for embedding live broadcast and video conferencing in posts and pages.
  name: WordPress
- description: CRM and helpdesk integrations for contact center and customer engagement workflows.
  name: Salesforce, HubSpot, Zendesk
- description: Embedded Agora SDKs that run inside WeChat Mini Program runtimes for China-market deployments.
  name: WeChat Mini Programs
- description: Native engine plugins for in-game voice, video, and signaling.
  name: Unity and Unreal Engine
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agora.io over HTTP; 4 tools listed.
  name: Agora MCP Server
  slug: agora-io
modified: '2026-05-25'
name: Agora
nav: Providers
network: true
overview: 'Agora is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real-Time Engagement, Voice, Video, Signaling, and Conversational AI.


  The Agora catalog on APIs.io includes 1 Spectral governance ruleset.


  Agora''s developer surface includes authentication, signup flow, getting-started guide, developer portal, documentation, API reference, developer console, and 64 more developer resources.'
plans:
- name: Agora Plans Pricing
  plan_count: 19
  slug: agora-io-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Agora API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: agora-io-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 17.9
      score: 36.7
      weight: 0.15
    base: 53.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 85.5
    discoverability: 81.7
    operational_transparency: 42.9
  previous_composite: 56.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agora-io/agora-io-2026-06-20T170349.png
security:
- kind: authentication
  name: Agora Authentication
  slug: agora-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agora Domain Security
  slug: agora-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agora Vulnerability Disclosure
  slug: agora-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Agora Trust Center
  slug: agora-io-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 2
skills:
- name: agora-io-create-group-and-add-members
  slug: agora-io-create-group-and-add-members
  url: https://artifacts.apis.io/agora-io/skills/agora-io-create-group-and-add-members.md
- name: agora-io-webhooks-reset-and-stream
  slug: agora-io-webhooks-reset-and-stream
  url: https://artifacts.apis.io/agora-io/skills/agora-io-webhooks-reset-and-stream.md
slug: agora-io
solutions:
- description: Unified voice, video, signaling, chat, recording, and analytics for any human-to-human interactive experience.
  name: Real-Time Engagement Platform
- description: End-to-end stack for building voice AI agents with avatar, ASR, LLM, TTS, and noise suppression provided as a managed pipeline.
  name: Conversational AI Platform
- description: One-to-many and interactive many-to-many live streaming with CDN egress and recording.
  name: Live Streaming and Broadcast
- description: Optimized SDKs for low-resource devices and embedded systems.
  name: Embedded and IoT RTE
tags:
- Real-Time Engagement
- Voice
- Video
- Signaling
- Conversational AI
- Streaming
- Chat
- Cloud Recording
- WebRTC
- Communications Platform
- Real-Time
use_cases:
- description: HIPAA-aligned video visits, secure messaging, and AI-assisted clinical workflows between patients and providers.
  name: Telehealth and Remote Care
- description: Interactive live streams with co-host promotion, shoppable overlays, and real-time engagement for marketplaces like Whatnot.
  name: Live Shopping and Commerce
- description: Virtual classrooms, breakout rooms, shared whiteboards, and recorded lessons used by Education First and global learning platforms.
  name: Online Education and EdTech
- description: Proximity voice, team chat, and 3D spatial audio for multiplayer games, metaverse platforms like The Sandbox, and VR experiences on HTC Vive.
  name: Real-Time Gaming and Virtual Worlds
- description: Drop-in audio rooms, fan engagement broadcasts, watch parties, and creator livestreams.
  name: Media, Entertainment, and Social Audio
- description: Voice, video, and chat support channels with recording, transcription, and AI agent escalation.
  name: Customer Support and Contact Center
- description: LLM-powered phone and in-app voice agents with sub-second latency, used for sales, support, and companion applications.
  name: Conversational AI Voice Agents
- description: Low-bandwidth, low-power voice and video for doorbells, intercoms, robotics, and connected devices.
  name: IoT and Embedded Communications
website: https://www.agora.io
---
