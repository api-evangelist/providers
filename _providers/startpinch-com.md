---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Pinch Agentic Access
  operation_count: 23
  slug: startpinch-com-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- description: 'Real-time speech translation over WebSocket: create a session with an API key, open the returned ws_url, stream audio in and receive original and translated transcripts plus translated speech back, wi'
  name: Pinch Live Translation API
  slug: pinch-live-translation-api
- description: 'Remote MCP connector for dubbing videos and audio from Claude and other MCP clients: upload or submit media, check job status, fetch results, list supported languages, check wallet balance and manage '
  name: Pinch MCP Server
  slug: pinch-mcp-server
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: 'No-signup vocal removal, background music removal, voice isolation, 4-stem separation, clean MP4 remuxing (-14 LUFS), and lossless WAV stems. Host: https://pinch--separation-api.us-east.modal.run'
  name: Pinch Audio & Video Separation API
  slug: startpinch-com-audio-video-separation-api
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: 'Vocal removal, word-by-word lyric alignment, .LRC download, and 16:9 / 9:16 karaoke MP4 rendering. Host: https://pinch--video-subtitles-api.us-east.modal.run'
  name: Pinch Karaoke Video Maker API
  slug: startpinch-com-karaoke-video-maker-api
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: Authenticated real-time speech-to-speech and caption translation across 50+ languages ($0.02/min) via LiveKit sessions (POST /api/beta1/session) or direct streaming WebSocket (GET https://ws.startpinc
  name: Pinch Real-time Translation API
  slug: startpinch-com-real-time-translation-api
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: 'Automatic dead-air pause and spoken filler-word detection with tightened MP4/audio export and non-destructive .FCPXML / .EDL timeline generation. Host: https://pinch--video-subtitles-api.us-east.modal'
  name: Pinch Silence & Filler Remover API
  slug: startpinch-com-silence-filler-remover-api
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: 'Authenticated voice-transfer video dubbing across 10 languages ($0.50/min, or $1.00/min with lip sync; up to 60 min / 2 GB). Host: https://api.startpinch.com'
  name: Pinch Video Dubbing API
  slug: startpinch-com-video-dubbing-api
- baseURL: https://pinch--video-subtitles-api.us-east.modal.run
  baseurl_source: declared
  description: No-signup auto-subtitles, word-level timestamps, 2-4 word viral pacing, automatic filler-word ('um', 'uh') removal, 15-language bilingual translation, SRT/VTT export, and 9-style MP4 caption burn-in (
  name: Pinch Video Subtitles API
  slug: startpinch-com-video-subtitles-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/startpinch-com/agentic-access/startpinch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/startpinch-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/startpinch-com/rate-limits/startpinch-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/startpinch-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/startpinch-com/plans/startpinch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/startpinch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/rules/startpinch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/startpinch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/json-ld/startpinch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/startpinch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/startpinch-com/vocabulary/startpinch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/startpinch-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/startpinch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/data-model/startpinch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/startpinch-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/conventions/startpinch-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/startpinch-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/startpinch-com/scopes/startpinch-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/startpinch-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/lifecycle/startpinch-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/startpinch-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/errors/startpinch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/startpinch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/startpinch-com/conformance/startpinch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/startpinch-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/startpinch-com/overlays/startpinch-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/startpinch-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/startpinch-com/llms/startpinch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startpinch-com-llms.txt
- group: build
  href: https://artifacts.apis.io/startpinch-com/mcp/startpinch-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/startpinch-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/startpinch-com/mcp/startpinch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/startpinch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/startpinch-com/well-known/startpinch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/startpinch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/startpinch-com/hosts/startpinch-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/startpinch-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/startpinch-com/integrations/startpinch-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/startpinch-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/startpinch-com/vendors/startpinch-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/startpinch-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/startpinch-com/packages/startpinch-com-packages.yml
  title: ''
  type: SDKs
  url: packages/startpinch-com-packages.yml
- group: build
  href: https://artifacts.apis.io/startpinch-com/packages/startpinch-com-packages.yml
  title: ''
  type: Packages
  url: packages/startpinch-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/startpinch-com/authentication/startpinch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/startpinch-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/startpinch-com/security/startpinch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startpinch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://startpinch.com
- group: docs
  title: ''
  type: Documentation
  url: https://startpinch.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://startpinch.com/docs/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.startpinch.com/dashboard/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://startpinch.com/docs/dubbing-quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pinch-eng
- group: commercial
  title: ''
  type: Pricing
  url: https://startpinch.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://startpinch.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://startpinch.com/terms
- group: operate
  title: ''
  type: Support
  url: https://startpinch.com/docs/troubleshooting
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://startpinch.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://startpinch.com/privacy
created: '2026-12-23'
description: Pinch (Pinch Research; privacy policy entity Duo Labs Inc.) is a Y Combinator-backed real-time speech translation company building live translated phone calls (Pinch Calls), voice-cloned video dubbing with optional lip sync, a real-time speech-to-speech and captions translation API over WebSocket, meeting interpretation for Zoom, Teams and Meet, and browser-based audio separation, subtitle, silence-removal and karaoke tools. Developers get a bearer-token REST API at api.startpinch.com, a published OpenAPI 3.1 contract, and a remote OAuth-protected MCP connector for dubbing from Claude and other MCP clients.
image: https://startpinch.com/assets/images/share_image.webp
json_schemas:
- name: CreateJobRequest
  property_count: 4
  slug: startpinch-com-create-job-request
- name: CreateJobResponse
  property_count: 6
  slug: startpinch-com-create-job-response
- name: JobStatusResponse
  property_count: 12
  slug: startpinch-com-job-status-response
- name: KaraokeJobResponse
  property_count: 9
  slug: startpinch-com-karaoke-job-response
- name: SilenceJobResponse
  property_count: 10
  slug: startpinch-com-silence-job-response
- name: SubtitleJobResponse
  property_count: 13
  slug: startpinch-com-subtitle-job-response
jsonld:
- class_count: 20
  name: Startpinch Com Context
  property_count: 65
  slug: startpinch-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at portal.startpinch.com requiring OAuth; 11 tools listed.
  name: Pinch MCP Server
  slug: pinch-mcp-server
modified: '2026-12-23'
name: Pinch
nav: Providers
network: true
overview: 'Pinch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audio & Video Separation API, Karaoke Video Maker API, Real-time Translation API, and 5 more. Tagged areas include Company, Speech Translation, Video Dubbing, Real-Time Translation, and Voice AI.


  The Pinch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pinch''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 31 more developer resources.'
plans:
- name: Pinch Plans Pricing
  plan_count: 10
  slug: startpinch-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Pinch Rate Limits
  slug: startpinch-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pinch API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 6
  slug: startpinch-com-rules
scopes:
- name: Pinch Scopes
  scope_count: 3
  slug: startpinch-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.96
      facet: regulatory
      mean: 17.9
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pinch Authentication
  slug: startpinch-com-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Pinch Domain Security
  slug: startpinch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dub-a-video
  slug: startpinch-com-dub-a-video
  url: https://artifacts.apis.io/startpinch-com/skills/startpinch-com-dub-a-video.md
- name: live-translation-session
  slug: startpinch-com-live-translation-session
  url: https://artifacts.apis.io/startpinch-com/skills/startpinch-com-live-translation-session.md
- name: separate-audio-stems
  slug: startpinch-com-separate-audio-stems
  url: https://artifacts.apis.io/startpinch-com/skills/startpinch-com-separate-audio-stems.md
slug: startpinch-com
tags:
- Company
- Speech Translation
- Video Dubbing
- Real-Time Translation
- Voice AI
- Audio Processing
- Subtitles
- MCP
website: https://startpinch.com
---
