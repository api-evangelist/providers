---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Artlist Agentic Access
  operation_count: 5
  slug: artlist-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- description: Hosted Model Context Protocol server for the Artlist Enterprise API documentation. Exposes a single anonymous read-only tool, searchDocs, that searches developer.artlist.io and returns documentation p
  name: Artlist Developer Docs MCP Server
  slug: docs-mcp
- baseURL: https://business.artlist.io/search/v1
  baseurl_source: declared
  description: The album API from Artlist — 1 operation(s) for album.
  name: Artlist Album API
  phrasing_intents:
  - id: album-controller-get-album
    intent: Get an album
    question: How do I look up an album by its ID?
  phrasing_ops: 1
  slug: artlist-album-api
- baseURL: https://business.artlist.io/search/v1
  baseurl_source: declared
  description: The artist API from Artlist — 1 operation(s) for artist.
  name: Artlist Artist API
  phrasing_intents:
  - id: artist-controller-get-artist
    intent: Look up an artist by ID
    question: How do I look up an artist's profile by their ID?
  phrasing_ops: 1
  slug: artlist-artist-api
- baseURL: https://business.artlist.io/search/v1
  baseurl_source: declared
  description: The downloadable API from Artlist — 1 operation(s) for downloadable.
  name: Artlist Downloadable API
  phrasing_intents:
  - id: downloadable-controller-get-downloadable-url
    intent: Get a download URL for a song
    question: How do I get a download link for a song?
  phrasing_ops: 1
  slug: artlist-downloadable-api
- baseURL: https://business.artlist.io/search/v1
  baseurl_source: declared
  description: The song API from Artlist — 2 operation(s) for song.
  name: Artlist Song API
  phrasing_intents:
  - id: song-controller-get-song
    intent: Get one song by ID
    question: How do I look up a single track's details by its ID?
  - id: song-controller-get-songs
    intent: Search songs
    question: How do I find music for a video by mood or genre?
  phrasing_ops: 2
  slug: artlist-song-api
artifact_total: 18
collections:
- collection_type: open
  name: Search Album API
  slug: open-artlist-album-api
- collection_type: open
  name: Search Artist API
  slug: open-artlist-artist-api
- collection_type: open
  name: Download Downloadable API
  slug: open-artlist-downloadable-api
- collection_type: open
  name: Search Song API
  slug: open-artlist-song-api
common:
- group: other
  href: https://artifacts.apis.io/artlist/capabilities/artlist-capability-edges.yml
  title: Artlist Business Capability Map
  type: CapabilityMap
  url: capabilities/artlist-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/artlist/overlays/artlist-download-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/artlist-download-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://artlist.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.artlist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.artlist.io/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developer.artlist.io/search/song/song-controller-get-songs
- group: start
  title: ''
  type: Console
  url: https://developer.artlist.io/search/song/song-controller-get-songs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.artlist.io/welcome
- group: operate
  title: ''
  type: Support
  url: https://help.artlist.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://artlist.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Artlist-LTD
- group: commercial
  title: ''
  type: Pricing
  url: https://artlist.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://artlist.io/start-now
- group: start
  title: ''
  type: Login
  url: https://artlist.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artlist.io/help-center/privacy-terms/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artlist.io/help-center/privacy-terms/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://help.artlist.io/hc/en-us/articles/29556821619101-Privacy-at-Artlist
- group: other
  title: ''
  type: Enterprise
  url: https://artlist.io/enterprise
- group: auth
  href: https://artifacts.apis.io/artlist/authentication/artlist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artlist-authentication.yml
- group: design
  href: https://artifacts.apis.io/artlist/conventions/artlist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artlist-conventions.yml
- group: operate
  href: https://artifacts.apis.io/artlist/rate-limits/artlist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artlist-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/artlist/errors/artlist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artlist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artlist/lifecycle/artlist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artlist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artlist/conformance/artlist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artlist-conformance.yml
- group: auth
  href: https://artifacts.apis.io/artlist/security/artlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artlist-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/artlist/well-known/artlist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artlist-well-known.yml
- group: other
  href: https://artifacts.apis.io/artlist/well-known/artlist-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/artlist-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/artlist/llms/artlist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artlist-llms.txt
- group: design
  href: https://artifacts.apis.io/artlist/data-model/artlist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artlist-data-model.yml
- group: build
  href: https://artifacts.apis.io/artlist/packages/artlist-packages.yml
  title: ''
  type: Packages
  url: packages/artlist-packages.yml
- group: agent
  href: https://artifacts.apis.io/artlist/agentic-access/artlist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/artlist-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/artlist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/artlist/mcp/artlist-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artlist-mcp.yml
- group: build
  href: https://artifacts.apis.io/artlist/mcp/artlist-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/artlist-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/artlist/terms/artlist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artlist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artlist/privacy/artlist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artlist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artlist/compliance/artlist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/artlist-compliance.yml
- group: other
  href: https://artifacts.apis.io/artlist/eligibility/artlist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artlist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/artlist/ai-preferences/artlist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/artlist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/artlist/data-license/artlist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/artlist-data-license.yml
created: '2026-08-02'
description: 'Artlist is a creative-assets platform for video creators, marketers and brands, licensing royalty-free music, sound effects, stock footage, video templates, LUTs and editing plugins alongside a generative AI toolkit. The Artlist Enterprise API, published at developer.artlist.io, opens the company''s music catalog to partner platforms: a Search API for songs, artists and albums with mood/genre/instrument category filters plus BPM, duration, vocal-type and free-text facets, and a Download API that mints signed MP3/WAV asset URLs for licensed assets. Access is OAuth 2.0 client-credentials against an Amazon Cognito authorization server with credentials issued by an account manager, and the developer portal publishes OpenAPI 3.1 definitions, an llms.txt index, an RFC 9727 /.well-known/api-catalog linkset and a hosted MCP server for documentation search.'
image: https://fdr-prod-docs-files-public.s3.us-east-1.amazonaws.com/artlist.docs.buildwithfern.com/55c8148c837879232b42a92524952487559fe4e81d1d81b61c162440bdbaf680/docs/assets/artlist-light.svg
layout: provider
mcp_servers:
- description: 'Artlist publishes a hosted, anonymous MCP server for its developer documentation. It is a docs-search server, not a wrapper over the Enterprise API itself: the single tool searches developer.artlist.i'
  name: Artlist MCP Server
  slug: artlist-developer-docs
modified: '2026-08-02'
name: Artlist
nav: Providers
network: true
overview: 'Artlist publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Album API, Artist API, Downloadable API, and 2 more. Tagged areas include Company, Music, Audio, Media, and Stock Media.


  The Artlist catalog on APIs.io includes 1 Spectral governance ruleset.


  Artlist''s developer surface includes documentation, API reference, developer console, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 3
  name: Artlist Rate Limits
  slug: artlist-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Artlist API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: artlist-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    base: 54.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.97
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 49.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 33.3
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/artlist/artlist-2026-08-07T161743.png
security:
- kind: authentication
  name: Artlist Authentication
  slug: artlist-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Artlist Domain Security
  slug: artlist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Find and download an Artlist track
  slug: artlist-find-and-download-a-track
  url: https://artifacts.apis.io/artlist/skills/artlist-find-and-download-a-track.md
- name: Resolve Artlist artist and album credits
  slug: artlist-resolve-artist-and-album-credits
  url: https://artifacts.apis.io/artlist/skills/artlist-resolve-artist-and-album-credits.md
- name: Score generated media with Artlist music
  slug: artlist-score-generated-media
  url: https://artifacts.apis.io/artlist/skills/artlist-score-generated-media.md
slug: artlist
tags:
- Company
- Music
- Audio
- Media
- Stock Media
- Content Licensing
- Creative Tools
- Search
- Generative AI
- Video
website: https://artlist.io/
---
