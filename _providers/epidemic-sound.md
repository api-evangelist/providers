---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Epidemic Sound Agentic Access
  operation_count: 47
  slug: epidemic-sound-agentic-access
  summary_line: 47 operations · 14 acting
api_count: 2
apis:
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: These endpoints allows your application to upload assets such as images or audio.
  name: Epidemic Sound Assets API
  slug: epidemic-sound-assets-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: Endpoints for user authentication.
  name: Epidemic Sound Authentication API
  slug: epidemic-sound-authentication-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: These endpoints are in beta.
  name: Epidemic Sound Beta API
  slug: epidemic-sound-beta-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: These endpoints will allow you to explore the Epidemic Sound library. You can display tracks grouped in curated playlists, moods or genres or use search to get tracks by any term.
  name: Epidemic Sound Browse & search API
  slug: epidemic-sound-browse-search-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: These endpoints will allow you to report how tracks are used in your application.
  name: Epidemic Sound Reporting API
  slug: epidemic-sound-reporting-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: Endpoints for managing safelisting licenses. Allows partners to create, list, update, and delete licenses for channels and videos on behalf of their end users.
  name: Epidemic Sound Safelisting API
  slug: epidemic-sound-safelisting-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: Endpoints to get sound effect specific information. These endpoints allow you to build a UI to browse and search for sound effects.
  name: Epidemic Sound Effects API
  slug: epidemic-sound-sound-effects-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: Endpoints to get track specific information.
  name: Epidemic Sound Tracks API
  slug: epidemic-sound-tracks-api
- baseURL: https://partner-content-api.epidemicsound.com
  baseurl_source: declared
  description: These endpoints allows your application to get user specific information such as liked sounds.
  name: Epidemic Sound Users API
  slug: epidemic-sound-users-api
artifact_total: 88
collections:
- collection_type: open
  name: Partner Content Assets API
  slug: open-epidemic-sound-assets-api
- collection_type: open
  name: Partner Content Assets Authentication API
  slug: open-epidemic-sound-authentication-api
- collection_type: open
  name: Partner Content Assets Beta API
  slug: open-epidemic-sound-beta-api
- collection_type: open
  name: Partner Content Assets Browse & search API
  slug: open-epidemic-sound-browse-search-api
- collection_type: open
  name: Partner Content API
  slug: open-epidemic-sound-partner-content-api
- collection_type: open
  name: Partner Content Assets Reporting API
  slug: open-epidemic-sound-reporting-api
- collection_type: open
  name: Partner Content Assets Safelisting API
  slug: open-epidemic-sound-safelisting-api
- collection_type: open
  name: Partner Content Assets Sound effects API
  slug: open-epidemic-sound-sound-effects-api
- collection_type: open
  name: Partner Content Assets Tracks API
  slug: open-epidemic-sound-tracks-api
- collection_type: open
  name: Partner Content Assets Users API
  slug: open-epidemic-sound-users-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epidemicsound.com/policy/v2/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.epidemicsound.com/docs/getting-started/
- group: design
  href: https://artifacts.apis.io/epidemic-sound/rules/epidemic-sound-rules.yml
  title: ''
  type: Spectral
  url: rules/epidemic-sound-rules.yml
- group: design
  href: https://artifacts.apis.io/epidemic-sound/json-ld/epidemic-sound-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epidemic-sound-context.jsonld
- group: design
  href: https://artifacts.apis.io/epidemic-sound/vocabulary/epidemic-sound-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epidemic-sound-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/epidemic-sound/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/epidemic-sound/data-model/epidemic-sound-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epidemic-sound-data-model.yml
- group: design
  href: https://artifacts.apis.io/epidemic-sound/conventions/epidemic-sound-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epidemic-sound-conventions.yml
- group: design
  href: https://artifacts.apis.io/epidemic-sound/errors/epidemic-sound-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epidemic-sound-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epidemic-sound/conformance/epidemic-sound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epidemic-sound-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epidemic-sound/llms/epidemic-sound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epidemic-sound-llms.txt
- group: agent
  href: https://artifacts.apis.io/epidemic-sound/mcp/epidemic-sound-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epidemic-sound-mcp.yml
- group: agent
  href: https://artifacts.apis.io/epidemic-sound/well-known/epidemic-sound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epidemic-sound-well-known.yml
- group: other
  href: https://artifacts.apis.io/epidemic-sound/hosts/epidemic-sound-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epidemic-sound-hosts.yml
- group: build
  href: https://artifacts.apis.io/epidemic-sound/integrations/epidemic-sound-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/epidemic-sound-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/epidemic-sound/vendors/epidemic-sound-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epidemic-sound-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.epidemicsound.com/login/?referrer=https%3A%2F%2Fwww.epidemicsound.com%2F
- group: other
  href: https://artifacts.apis.io/epidemic-sound/capabilities/epidemic-sound-capability-edges.yml
  title: Epidemic Sound Business Capability Map
  type: CapabilityMap
  url: capabilities/epidemic-sound-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/epidemic-sound/agentic-access/epidemic-sound-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epidemic-sound-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/epidemic-sound/security/epidemic-sound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epidemic-sound-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/epidemic-sound/authentication/epidemic-sound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epidemic-sound-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.epidemicsound.com
- group: start
  title: Music API for Developers & Platforms
  type: Portal
  url: https://www.epidemicsound.com/business/developers/
- group: start
  title: Epidemic Sound Connect Developer Portal
  type: Portal
  url: https://developers.epidemicsound.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.epidemicsound.com/docs/
- group: docs
  title: Partner Content API Reference
  type: Documentation
  url: https://developers.epidemicsound.com/docs/api-reference/
- group: docs
  title: Guides
  type: Documentation
  url: https://developers.epidemicsound.com/docs/guides
- group: docs
  title: ''
  type: SwaggerUI
  url: https://partner-content-api.epidemicsound.com/swagger
- group: docs
  title: ''
  type: OpenAPI
  url: https://partner-content-api.epidemicsound.com/docs/spec.json
- group: docs
  title: Epidemic Sound MCP Server (Beta)
  type: Documentation
  url: https://developers.epidemicsound.com/docs/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.epidemicsound.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/epidemic-sound/plans/epidemic-sound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epidemic-sound-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epidemic-sound/rate-limits/epidemic-sound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epidemic-sound-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epidemic-sound/finops/epidemic-sound-finops.yml
  title: ''
  type: FinOps
  url: finops/epidemic-sound-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.epidemicsound.com/blog/
- group: company
  title: Learn how the Epidemic Sound API works
  type: Blog
  url: https://www.epidemicsound.com/blog/epidemic-sound-api/
- group: company
  title: ''
  type: Careers
  url: https://www.epidemicsound.com/careers/
- group: company
  title: ''
  type: About
  url: https://www.epidemicsound.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.epidemicsound.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epidemicsound
- group: build
  title: Partner Content API Demo (iOS, Swift)
  type: SDKs
  url: https://github.com/epidemicsound/partner-content-api-demo-ios
- group: build
  title: Homebrew tap (internal tooling)
  type: SDKs
  url: https://github.com/epidemicsound/homebrew-epidemicsound
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epidemic-sound
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/epidemicsound
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@EpidemicSound
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/epidemicsound/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/epidemicsound
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@epidemicsound
coverage:
  checked: '2026-12-08'
  detail: GraphQL endpoint https://api.epidemicsound.com/v1/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.epidemicsound.com/v1/graphql
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Epidemic Sound is a Stockholm-based royalty-free music and sound effects licensing platform for video creators, businesses, and platforms. The catalog includes 55,000+ tracks across 390 genres, 250,000+ sound effects, stems and instrumental versions, all under an all-inclusive license that covers mechanical, sync, and public performance rights globally. The Partner Content API ("Epidemic Sound Connect") exposes the full catalog and Epidemic Sound's AI-powered soundtracking tools — Soundmatch (video-to-music recommendation), semantic search, similar-track and similar-section lookup, image-based matching, beat detection, HLS streaming previews, AI voiceover generation, and the new track-versions endpoint that adapts a recording to a target duration while preserving musical structure. An official Model Context Protocol (MCP) server (beta) makes the same catalog and tools available to AI agents at https://www.epidemicsound.com/a/mcp-service/mcp. Access to the Partner API is gated
  behind a partnership agreement; once signed, partner engineers receive credentials via the Developer Portal and authenticate using API Key, Partner Token, or Epidemic Sound Connect (OAuth 2.0).
features:
- 55,000+ royalty-free music tracks across 390 genres
- 250,000+ sound effects across categorized collections
- Stems and instrumental versions included with every track
- All-inclusive licensing covering mechanical, sync, and public performance rights worldwide
- Semantic search by natural-language description
- Soundmatch — video-frame analysis returning mood-matched track recommendations
- Similar-track and similar-section discovery for seamless audio replacement
- Image-based track matching (`/v0/tracks/matching-image/{imageId}`)
- Beat detection for video-sync workflows (`/v0/tracks/{trackId}/beats`)
- HLS streaming previews with cookie-authenticated playback
- Track-versions generation (beta) — adapt a track to a target duration while preserving structure
- AI voiceover generation via the MCP server (browse artists, generate, status, download)
- Partner audio and image uploads for similarity / matching workflows
- Safelisting licenses for end-user YouTube/social channels
- Usage and analytics reporting endpoints for partner billing reconciliation
- Three authentication modes — ApiKey, Partner Token, Epidemic Sound Connect (OAuth 2.0)
- Official Model Context Protocol (MCP) server (Beta) at https://www.epidemicsound.com/a/mcp-service/mcp
- Audio delivered via Fastly's global CDN; API hosted in Europe
- Versioned API surface with `/v0/` path prefix
- 30-day-rotation API keys for programmatic MCP access
- Partnership-gated access; credentials provisioned via the Developer Portal
finops:
- has_sources: true
  method: generated
  name: Epidemic Sound Finops
  primary_unit: subscription-month
  service_category: Media and Content Licensing
  slug: epidemic-sound-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epidemic-sound.png
json_schemas:
- name: AccessTokenResponse
  property_count: 1
  slug: epidemic-sound-access-token-response
- name: AnalyticsReportRequest
  property_count: 1
  slug: epidemic-sound-analytics-report-request
- name: AnalyticsReportResponse
  property_count: 2
  slug: epidemic-sound-analytics-report-response
- name: CollectionPaginatedResponse
  property_count: 7
  slug: epidemic-sound-collection-paginated-response
- name: CollectionsPaginatedResponse
  property_count: 3
  slug: epidemic-sound-collections-paginated-response
- name: CreateSafelistingLicenseRequest
  property_count: 2
  slug: epidemic-sound-create-safelisting-license-request
- name: DownloadResponse
  property_count: 2
  slug: epidemic-sound-download-response
- name: GenreResponseWithChildren
  property_count: 6
  slug: epidemic-sound-genre-response-with-children
- name: GenresWithImagesPaginatedResponse
  property_count: 3
  slug: epidemic-sound-genres-with-images-paginated-response
- name: HighlightsResponse
  property_count: 1
  slug: epidemic-sound-highlights-response
- name: HLSDownloadResponse
  property_count: 2
  slug: epidemic-sound-hlsdownload-response
- name: MessageResponse
  property_count: 2
  slug: epidemic-sound-message-response
- name: MoodsPaginatedResponseWithImages
  property_count: 3
  slug: epidemic-sound-moods-paginated-response-with-images
- name: PaginatedSoundEffectsResponse
  property_count: 3
  slug: epidemic-sound-paginated-sound-effects-response
- name: PartnerAudioDeleteResponse
  property_count: 1
  slug: epidemic-sound-partner-audio-delete-response
- name: PartnerAudioResponse
  property_count: 3
  slug: epidemic-sound-partner-audio-response
- name: PartnerTokenRequest
  property_count: 2
  slug: epidemic-sound-partner-token-request
- name: SafelistingLicenseListResponse
  property_count: 4
  slug: epidemic-sound-safelisting-license-list-response
- name: SafelistingLicenseResponse
  property_count: 4
  slug: epidemic-sound-safelisting-license-response
- name: SoundEffectCategoriesResponse
  property_count: 3
  slug: epidemic-sound-sound-effect-categories-response
- name: SoundEffectCategoryWithRelativesResponse
  property_count: 5
  slug: epidemic-sound-sound-effect-category-with-relatives-response
- name: SoundEffectCollectionPaginatedResponse
  property_count: 6
  slug: epidemic-sound-sound-effect-collection-paginated-response
- name: SoundEffectCollectionsPaginatedResponse
  property_count: 3
  slug: epidemic-sound-sound-effect-collections-paginated-response
- name: TrackBeatsResponse
  property_count: 1
  slug: epidemic-sound-track-beats-response
- name: TrackEditsJobRequest
  property_count: 2
  slug: epidemic-sound-track-edits-job-request
- name: TrackEditsResponse
  property_count: 4
  slug: epidemic-sound-track-edits-response
- name: TrackParametersResponse
  property_count: 2
  slug: epidemic-sound-track-parameters-response
- name: TrackResponse
  property_count: 15
  slug: epidemic-sound-track-response
- name: TrackSectionPaginatedResponse
  property_count: 3
  slug: epidemic-sound-track-section-paginated-response
- name: TrackUsageRequest
  property_count: 4
  slug: epidemic-sound-track-usage-request
- name: TracksResponse
  property_count: 4
  slug: epidemic-sound-tracks-response
- name: UpdateSafelistingLicenseRequest
  property_count: 1
  slug: epidemic-sound-update-safelisting-license-request
- name: UploadUserImageResponse
  property_count: 2
  slug: epidemic-sound-upload-user-image-response
- name: UserInfo
  property_count: 4
  slug: epidemic-sound-user-info
- name: UserTokenRequest
  property_count: 1
  slug: epidemic-sound-user-token-request
jsonld:
- class_count: 69
  name: Epidemic Sound Context
  property_count: 102
  slug: epidemic-sound-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.epidemicsound.com over HTTP.
  name: Epidemic Sound MCP Server
  slug: epidemic-sound
modified: '2026-09-16'
name: Epidemic Sound
nav: Providers
network: true
overview: 'Epidemic Sound publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assets API, Authentication API, Beta API, and 6 more. Tagged areas include Music, Sound Effects, Royalty-Free Music, Audio, and Audio Licensing.


  The Epidemic Sound catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Epidemic Sound''s developer surface includes getting-started guide, authentication, developer portal, documentation, pricing, engineering blog, YouTube channel, and 41 more developer resources.'
plans:
- name: Epidemic Sound Plans Pricing
  plan_count: 5
  slug: epidemic-sound-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Epidemic Sound Rate Limits
  slug: epidemic-sound-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Epidemic Sound API Rules
  rule_count: 65
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 10
  slug: epidemic-sound-rules
scopes:
- name: Epidemic Sound Scopes
  scope_count: 0
  slug: epidemic-sound-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.7
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 77.8
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/epidemic-sound/epidemic-sound-2026-06-20T180755.png
security:
- kind: authentication
  name: Epidemic Sound Authentication
  slug: epidemic-sound-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Epidemic Sound Domain Security
  slug: epidemic-sound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: epidemic-sound-beta-track-version-workflow
  slug: epidemic-sound-beta-track-version-workflow
  url: https://artifacts.apis.io/epidemic-sound/skills/epidemic-sound-beta-track-version-workflow.md
- name: epidemic-sound-report-usage
  slug: epidemic-sound-report-usage
  url: https://artifacts.apis.io/epidemic-sound/skills/epidemic-sound-report-usage.md
- name: epidemic-sound-safelisting-manage-license
  slug: epidemic-sound-safelisting-manage-license
  url: https://artifacts.apis.io/epidemic-sound/skills/epidemic-sound-safelisting-manage-license.md
slug: epidemic-sound
tags:
- Music
- Sound Effects
- Royalty-Free Music
- Audio
- Audio Licensing
- Soundtracking
- Sync Licensing
- Creators
- Video
- AI Voiceover
- Semantic Search
- MCP
website: https://www.epidemicsound.com
---
