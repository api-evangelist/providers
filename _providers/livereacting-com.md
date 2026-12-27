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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: LiveReacting Agentic Access
  operation_count: 43
  slug: livereacting-com-agentic-access
  summary_line: 43 operations · 27 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Manage media files in your library. Upload, import, delete, and encode video, image, and audio files that can be used in your stream layers.
  name: LiveReacting Files API
  slug: livereacting-com-files-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Organize files into folders. Create and manage folders to organize your media library by type.
  name: LiveReacting Folders API
  slug: livereacting-com-folders-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: 'Manage layers within scenes. Layers are visual elements that make up your stream content. The API supports creating, reading, updating, and deleting layers of the following types: | Type | Description'
  name: LiveReacting Layers API
  slug: livereacting-com-layers-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Live stream control endpoints. Start, stop, schedule, and cancel live streams programmatically. **Important:** Plugin mode projects cannot be controlled via API - use the web interface.
  name: LiveReacting Live API
  slug: livereacting-com-live-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Control video and audio playback. Start and stop playback on `video`, `videoPlaylist`, and `audioPlaylist` layers. Changes are automatically synced to live streams when auto-sync is enabled.
  name: LiveReacting Playback API
  slug: livereacting-com-playback-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Project management endpoints. Projects contain the configuration for your live streams, including scenes, layers, and streaming destinations.
  name: LiveReacting Projects API
  slug: livereacting-com-projects-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Manage scenes within projects. Scenes are collections of layers that can be switched during a stream. Use the activate endpoint to switch scenes during a live broadcast.
  name: LiveReacting Scenes API
  slug: livereacting-com-scenes-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: View and validate your connected streaming accounts (YouTube channels, Facebook pages, custom RTMP endpoints, etc.). **Important:** Connecting new destinations and reconnecting expired or invalid ones
  name: LiveReacting Streaming Destinations API
  slug: livereacting-com-streaming-destinations-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: System and health endpoints. **Concurrent Streams:** Your plan determines how many streams can be active simultaneously. Check your plan limits before starting new streams.
  name: LiveReacting System API
  slug: livereacting-com-system-api
- baseURL: https://api.livereacting.com/v1/external
  baseurl_source: declared
  description: Workflow endpoints that orchestrate multiple operations in a single call. These endpoints combine common multi-step patterns into convenient single requests.
  name: LiveReacting Workflows API
  slug: livereacting-com-workflows-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/livereacting-com/capabilities/livereacting-com-capability-edges.yml
  title: LiveReacting Business Capability Map
  type: CapabilityMap
  url: capabilities/livereacting-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livereacting-com/agentic-access/livereacting-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livereacting-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/livereacting-com/plans/livereacting-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livereacting-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/rules/livereacting-com-rules.yml
  title: ''
  type: Spectral
  url: rules/livereacting-com-rules.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/json-ld/livereacting-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livereacting-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/livereacting-com/vocabulary/livereacting-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livereacting-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/livereacting-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/data-model/livereacting-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livereacting-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/conventions/livereacting-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livereacting-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/livereacting-com/authentication/livereacting-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livereacting-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/errors/livereacting-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livereacting-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livereacting-com/conformance/livereacting-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livereacting-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livereacting-com/llms/livereacting-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livereacting-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/livereacting-com/well-known/livereacting-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livereacting-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livereacting-com/hosts/livereacting-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livereacting-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livereacting-com/vendors/livereacting-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livereacting-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livereacting.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.livereacting.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.livereacting.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livereacting.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.livereacting.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.livereacting.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.livereacting.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.livereacting.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.livereacting.com/en/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.livereacting.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LiveReacting
- group: auth
  href: https://artifacts.apis.io/livereacting-com/security/livereacting-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livereacting-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livereacting.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livereacting/livereacting-mcp
created: '2026-11-17'
description: LiveReacting provides an interactive live streaming platform that enables users to create pre‑recorded, 24/7, or real‑time live streams with AI agents, multi‑streaming to platforms like YouTube and Twitch, and customizable overlays. The service offers tools for webinars, classes, product launches, and church services, with API access for automation and integration.
image: https://www.livereacting.com/landingNew/img/og-image-home-v2.jpg
json_schemas:
- name: AudioPlaylistLayerDetail
  property_count: 8
  slug: livereacting-com-audio-playlist-layer-detail
- name: CreateProjectRequest
  property_count: 10
  slug: livereacting-com-create-project-request
- name: File
  property_count: 14
  slug: livereacting-com-file
- name: ProjectDetail
  property_count: 21
  slug: livereacting-com-project-detail
- name: UpdateLayerRequest
  property_count: 6
  slug: livereacting-com-update-layer-request
- name: VideoPlaylistLayerDetail
  property_count: 8
  slug: livereacting-com-video-playlist-layer-detail
jsonld:
- class_count: 46
  name: Livereacting Com Context
  property_count: 99
  slug: livereacting-com-context
layout: provider
modified: '2026-11-17'
name: LiveReacting
nav: Providers
network: true
overview: 'LiveReacting publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Files API, Folders API, Layers API, and 7 more. Tagged areas include Live Streaming, Interactive, Artificial Intelligence, Video, and Software-as-a-Service.


  The LiveReacting catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LiveReacting''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: LiveReacting Plans Pricing
  plan_count: 4
  slug: livereacting-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: LiveReacting API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: livereacting-com-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livereacting-com/livereacting-com-2026-12-08T225008.png
security:
- kind: authentication
  name: LiveReacting Authentication
  slug: livereacting-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LiveReacting Domain Security
  slug: livereacting-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: livereacting-com-create-and-activate-scene
  slug: livereacting-com-create-and-activate-scene
  url: https://artifacts.apis.io/livereacting-com/skills/livereacting-com-create-and-activate-scene.md
- name: livereacting-com-create-and-retrieve-project
  slug: livereacting-com-create-and-retrieve-project
  url: https://artifacts.apis.io/livereacting-com/skills/livereacting-com-create-and-retrieve-project.md
- name: livereacting-com-go-live-session
  slug: livereacting-com-go-live-session
  url: https://artifacts.apis.io/livereacting-com/skills/livereacting-com-go-live-session.md
- name: livereacting-com-layer-crud
  slug: livereacting-com-layer-crud
  url: https://artifacts.apis.io/livereacting-com/skills/livereacting-com-layer-crud.md
- name: livereacting-com-stream-destinations-validate
  slug: livereacting-com-stream-destinations-validate
  url: https://artifacts.apis.io/livereacting-com/skills/livereacting-com-stream-destinations-validate.md
slug: livereacting-com
tags:
- Live Streaming
- Interactive
- Artificial Intelligence
- Video
- Software-as-a-Service
website: https://livereacting.com/
---
