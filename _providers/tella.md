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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 107
  human_in_the_loop: 0
  name: Tella Agentic Access
  operation_count: 194
  slug: tella-agentic-access
  summary_line: 194 operations · 107 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP that lets AI agents list, analyze, edit, export and publish Tella videos. Authenticated with OAuth 2.1 (or a personal API key as a Bearer toke
  name: Tella MCP Server
  slug: tella-mcp-server
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: The signed-in user, their workspace, its plan and agent credits, and their defaults for new videos
  name: Tella Account API
  slug: tella-account-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: 'Tella''s editor agent, working in a video: start a chat and follow it'
  name: Tella Agent chats API
  slug: tella-agent-chats-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: 'Viewing analytics for a video, a playlist or across the workspace: plays, watch time, retention, geography, referrers, and who watched'
  name: Tella Analytics API
  slug: tella-analytics-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Screen walkthroughs an agent films of a web page with no one recording. Takes are started and read over the MCP server
  name: Tella Auto Capture API
  slug: tella-auto-capture-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Personal, workspace, and default video backgrounds
  name: Tella Backgrounds API
  slug: tella-backgrounds-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Sections of a video
  name: Tella Clips API
  slug: tella-clips-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Where the workspace's AI credits came from and went, as Settings, Credit usage shows them
  name: Tella Credit usage API
  slug: tella-credit-usage-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: The workspace's Stripe invoices, as the billing portal under Settings, Plans & Billing shows them
  name: Tella Invoices API
  slug: tella-invoices-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Reusable media saved to a workspace, plus Tella's curated sound effect and background music catalogs — the same items the editor's media panels show
  name: Tella Library API
  slug: tella-library-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Sidebar groups for organizing playlists
  name: Tella Playlist Groups API
  slug: tella-playlist-groups-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Playlist operations
  name: Tella Playlists API
  slug: tella-playlists-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: The Sources API from Tella, for sources.
  name: Tella Sources API
  slug: tella-sources-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Tags for categorizing and filtering videos
  name: Tella Tags API
  slug: tella-tags-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Motion graphics documents a video plays live as a Tella Motion clip, overlay or b-roll, edited with the editor's own commands
  name: Tella Tella Motion API
  slug: tella-tella-motion-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: 'The signed-in user''s transcription language and dictionaries: their own and the workspace''s'
  name: Tella Transcription settings API
  slug: tella-transcription-settings-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Video operations
  name: Tella Videos API
  slug: tella-videos-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: AI voiceover lines and uploaded narrations laid over a video's footage, and the ElevenLabs voices lines are read in. Times are ms of the finished video; each AI line uses AI credits
  name: Tella Voiceovers API
  slug: tella-voiceovers-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: Webhook endpoint management
  name: Tella Webhooks API
  slug: tella-webhooks-api
- baseURL: https://api.tella.com
  baseurl_source: declared
  description: The people in the workspace and its pending invitations, as Settings, Members shows them
  name: Tella Workspace members API
  slug: tella-workspace-members-api
artifact_total: 43
asyncapis:
- description: ''
  name: Tella Webhooks
  slug: tella-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tella/overlays/tella-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tella-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tella/agentic-access/tella-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tella-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tella/rate-limits/tella-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tella-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tella/plans/tella-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tella-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tella/rules/tella-rules.yml
  title: ''
  type: Spectral
  url: rules/tella-rules.yml
- group: design
  href: https://artifacts.apis.io/tella/json-ld/tella-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tella-context.jsonld
- group: design
  href: https://artifacts.apis.io/tella/vocabulary/tella-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tella-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tella/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tella/asyncapi/tella-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tella-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tella/data-model/tella-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tella-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tella/changelog/tella-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tella-changelog.yml
- group: design
  href: https://artifacts.apis.io/tella/conventions/tella-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tella-conventions.yml
- group: design
  href: https://artifacts.apis.io/tella/conventions/tella-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tella-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tella.com/security
- group: operate
  title: ''
  type: Deprecation
  url: https://www.tella.com/docs/versioning
- group: design
  href: https://artifacts.apis.io/tella/lifecycle/tella-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tella-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tella/errors/tella-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tella-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tella/errors/tella-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tella-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tella/conformance/tella-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tella-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tella/llms/tella-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tella-llms.txt
- group: build
  href: https://artifacts.apis.io/tella/mcp/tella-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tella-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tella/mcp/tella-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tella-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tella/well-known/tella-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tella-well-known.yml
- group: other
  href: https://artifacts.apis.io/tella/hosts/tella-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tella-hosts.yml
- group: build
  href: https://artifacts.apis.io/tella/integrations/tella-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tella-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tella/vendors/tella-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tella-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tella/authentication/tella-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tella-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tella/security/tella-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tella-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tella/security/tella-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tella-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tella/security/tella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tella-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tella.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tella.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.tella.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tella.com/docs/api-reference/clips/list-clips-for-a-video
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tella.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.tella.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tella.com/docs/help/introduction/welcome
- group: company
  title: ''
  type: Blog
  url: https://www.tella.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tellahq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tella.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.tella.com/api/signup
- group: start
  title: ''
  type: Login
  url: https://www.tella.com/api/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tella.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tella.com/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tella.com/docs/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://www.tella.com/media
- group: auth
  title: ''
  type: Security
  url: https://www.tella.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tella.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tella.com/legal/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.tella.com/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.tella.com/legal/data-processing-agreement
- group: other
  title: ''
  type: Subprocessors
  url: https://www.tella.com/legal/data-processing-agreement
created: '2026-12-24'
description: 'Tella (Tella HQ Inc.) is AI video editing software with native screen recording: record your screen, camera, microphone and system audio, edit with AI, then share or export in up to 4K. Its public REST API at api.tella.com gives programmatic access to videos, clips, playlists, transcripts, chapters, thumbnails, voiceovers, Tella Motion documents, analytics and webhooks, and a remote MCP server at api.tella.com/mcp lets AI agents analyze and edit Tella videos over OAuth.'
image: https://www.tella.com/marketing-site/og-image.png
json_schemas:
- name: AddClipTextOverlayRequest
  property_count: 25
  slug: tella-add-clip-text-overlay-request
- name: CreateVideoRequest
  property_count: 44
  slug: tella-create-video-request
- name: PublishVideoRequest
  property_count: 11
  slug: tella-publish-video-request
- name: UpdateClipRequest
  property_count: 16
  slug: tella-update-clip-request
- name: UpdateClipTextOverlayRequest
  property_count: 26
  slug: tella-update-clip-text-overlay-request
- name: UpdateVideoRequest
  property_count: 48
  slug: tella-update-video-request
jsonld:
- class_count: 120
  name: Tella Context
  property_count: 213
  slug: tella-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tella.com requiring OAuth; 206 tools listed.
  name: Tella MCP server
  slug: tella-mcp-server
modified: '2026-12-24'
name: Tella
nav: Providers
network: true
overview: 'Tella publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Agent chats API, Analytics API, and 17 more. Tagged areas include Company, Video, Video Editing, Screen Recording, and Artificial Intelligence.


  The Tella catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tella''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 45 more developer resources.'
plans:
- name: Tella Plans Pricing
  plan_count: 3
  slug: tella-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Tella Rate Limits
  slug: tella-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Tella API Rules
  rule_count: 65
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 11
  slug: tella-rules
score:
  band: exemplar
  composite: 74.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.09
      facet: regulatory
      mean: 15.1
      score: 49.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 87.1
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tella Authentication
  slug: tella-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Tella Domain Security
  slug: tella-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tella Vulnerability Disclosure
  slug: tella-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Tella Trust Center
  slug: tella-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 6
skills:
- name: tella-clean-up-recording
  slug: tella-clean-up-recording
  url: https://artifacts.apis.io/tella/skills/tella-clean-up-recording.md
- name: tella-export-video
  slug: tella-export-video
  url: https://artifacts.apis.io/tella/skills/tella-export-video.md
- name: tella-manage-webhooks
  slug: tella-manage-webhooks
  url: https://artifacts.apis.io/tella/skills/tella-manage-webhooks.md
- name: tella-organize-playlists
  slug: tella-organize-playlists
  url: https://artifacts.apis.io/tella/skills/tella-organize-playlists.md
- name: tella-publish-to-social
  slug: tella-publish-to-social
  url: https://artifacts.apis.io/tella/skills/tella-publish-to-social.md
- name: tella-read-video-content
  slug: tella-read-video-content
  url: https://artifacts.apis.io/tella/skills/tella-read-video-content.md
slug: tella
tags:
- Company
- Video
- Video Editing
- Screen Recording
- Artificial Intelligence
- MCP
- Webhook
- Content Creation
website: https://tella.com
---
