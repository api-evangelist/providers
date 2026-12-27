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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: EchoWave Agentic Access
  operation_count: 36
  slug: echowave-io-agentic-access
  summary_line: 36 operations · 21 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the EchoWave editing, voice, subtitle, clip, template and render surface as tools, authorized with OAuth (api:read / api:write) or an API key.
  name: EchoWave Video MCP
  slug: echowave-video-mcp
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Account information and settings.
  name: EchoWave Account API
  slug: echowave-io-account-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: AI Clips — turn a long video into ranked, speaker-aware-reframed short clips.
  name: EchoWave Clips API
  slug: echowave-io-clips-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Import or upload media files (video, audio, image).
  name: EchoWave Media API
  slug: echowave-io-media-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Create and manage video projects.
  name: EchoWave Projects API
  slug: echowave-io-projects-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Queue and track video render jobs.
  name: EchoWave Renders API
  slug: echowave-io-renders-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Add, update and remove segments within a project timeline.
  name: EchoWave Segments API
  slug: echowave-io-segments-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: API health and status checks.
  name: EchoWave Status API
  slug: echowave-io-status-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Search and browse stock photo resources.
  name: EchoWave Stock API
  slug: echowave-io-stock-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Transcription and translation of audio tracks.
  name: EchoWave Subtitles API
  slug: echowave-io-subtitles-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: Reusable video templates with fillable placeholders — single renders and batch renders.
  name: EchoWave Templates API
  slug: echowave-io-templates-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: One-shot media processing tools (trim, crop, compress, etc.).
  name: EchoWave Tools API
  slug: echowave-io-tools-api
- baseURL: https://echowave.io
  baseurl_source: declared
  description: AI voice presets, voice clones, and text-to-speech generation.
  name: EchoWave Voices API
  slug: echowave-io-voices-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/echowave-io/agentic-access/echowave-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/echowave-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/echowave-io/plans/echowave-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echowave-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/rules/echowave-io-rules.yml
  title: ''
  type: Spectral
  url: rules/echowave-io-rules.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/json-ld/echowave-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/echowave-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/echowave-io/vocabulary/echowave-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/echowave-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/echowave-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/data-model/echowave-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echowave-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/echowave-io/changelog/echowave-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/echowave-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/conventions/echowave-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echowave-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://echowave.io/security/
- group: auth
  title: ''
  type: Security
  url: https://echowave.io/security/
- group: design
  href: https://artifacts.apis.io/echowave-io/lifecycle/echowave-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/echowave-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/errors/echowave-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/echowave-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/echowave-io/conformance/echowave-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echowave-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/echowave-io/overlays/echowave-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/echowave-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/echowave-io/llms/echowave-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echowave-io-llms.txt
- group: other
  href: https://artifacts.apis.io/echowave-io/a2a/echowave-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/echowave-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/echowave-io/mcp/echowave-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/echowave-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/echowave-io/well-known/echowave-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/echowave-io-security.txt
- group: agent
  href: https://artifacts.apis.io/echowave-io/well-known/echowave-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echowave-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/echowave-io/hosts/echowave-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/echowave-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/echowave-io/integrations/echowave-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/echowave-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/echowave-io/vendors/echowave-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/echowave-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.echowave.io/
- group: auth
  href: https://artifacts.apis.io/echowave-io/scopes/echowave-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/echowave-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/echowave-io/authentication/echowave-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echowave-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/echowave-io/security/echowave-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/echowave-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/echowave-io/security/echowave-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echowave-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echowave-io/security/echowave-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echowave-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echowave.io/
- group: docs
  title: ''
  type: Documentation
  url: https://echowave.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://echowave.io/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://echowave.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://echowave.io/changelog/
- group: start
  title: ''
  type: Login
  url: https://app.echowave.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://echowave.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echowave.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echowave.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://echowave.io/support/
- group: company
  title: ''
  type: Newsroom
  url: https://echowave.io/press/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://echowave.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://echowave.io/security/
created: '2026-12-24'
description: EchoWave is an online video and audio editor operated by Lemon Vault LLC (Albuquerque, New Mexico) that also exposes its editing engine to developers and AI agents. The EchoWave REST API and the remote EchoWave Video MCP server let applications create projects, import media, place text, video, audio and subtitle segments on a timeline, generate AI voice-over and voice clones, transcribe and translate subtitles, turn long recordings into ranked short clips, fill and batch-render templates, run one-shot media tools such as trim, crop and compress, and queue MP4 renders. Access uses an API key or OAuth 2.1 with PKCE.
image: https://echowave.io/og/home.jpg?v=17caa5444474
json_schemas:
- name: Account
  property_count: 10
  slug: echowave-io-account
- name: BatchStatus
  property_count: 9
  slug: echowave-io-batch-status
- name: ClipCandidate
  property_count: 21
  slug: echowave-io-clip-candidate
- name: ClipJob
  property_count: 11
  slug: echowave-io-clip-job
- name: Render
  property_count: 11
  slug: echowave-io-render
- name: Segment
  property_count: 36
  slug: echowave-io-segment
jsonld:
- class_count: 40
  name: Echowave Io Context
  property_count: 158
  slug: echowave-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at echowave.io over streamable HTTP requiring OAuth; 31 tools listed.
  name: EchoWave Video MCP
  slug: echowave
modified: '2026-12-25'
name: EchoWave
nav: Providers
network: true
overview: 'EchoWave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Clips API, Media API, and 10 more. Tagged areas include Company, Video Editing, Video Rendering, Audio, and Subtitles.


  The EchoWave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EchoWave''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 35 more developer resources.'
plans:
- name: EchoWave Plans Pricing
  plan_count: 4
  slug: echowave-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: EchoWave Rate Limits
  slug: echowave-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: EchoWave API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: echowave-io-rules
scopes:
- name: EchoWave Scopes
  scope_count: 2
  slug: echowave-io-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.48
      facet: regulatory
      mean: 17.9
      score: 54.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 81.0
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 54.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EchoWave Authentication
  slug: echowave-io-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: EchoWave Domain Security
  slug: echowave-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EchoWave Vulnerability Disclosure
  slug: echowave-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EchoWave Trust Center
  slug: echowave-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 3
skills:
- name: batch-render-from-template
  slug: echowave-io-batch-render-from-template
  url: https://artifacts.apis.io/echowave-io/skills/echowave-io-batch-render-from-template.md
- name: generate-short-clips
  slug: echowave-io-generate-short-clips
  url: https://artifacts.apis.io/echowave-io/skills/echowave-io-generate-short-clips.md
- name: render-a-video
  slug: echowave-io-render-a-video
  url: https://artifacts.apis.io/echowave-io/skills/echowave-io-render-a-video.md
slug: echowave-io
tags:
- Company
- Video Editing
- Video Rendering
- Audio
- Subtitles
- Text-to-Speech
- MCP
- AI Video
website: https://echowave.io/
---
