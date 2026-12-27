---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Deezer Agentic Access
  operation_count: 41
  slug: deezer-agentic-access
  summary_line: 41 operations · 3 acting
api_count: 1
apis:
- description: Public REST API covering /track, /album, /artist, /playlist, /chart, /search, /genre, /radio, /user, and /editorial. Public endpoints (catalog, search) are unauthenticated and return JSON; user-scoped
  name: Deezer API
  slug: platform
- baseURL: https://api.deezer.com
  baseurl_source: declared
  description: The Album API from Deezer — 2 operation(s) for album.
  name: Deezer Album API
  phrasing_intents:
  - id: getAlbumById
    intent: Get an album
    question: How do I look up one album by its ID?
  - id: getAlbumByIdTracks
    intent: List the tracks on an album
    question: Which songs are on a particular album?
  phrasing_ops: 2
  slug: deezer-album-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Artist API from Deezer — 6 operation(s) for artist.
  name: Deezer Artist API
  phrasing_intents:
  - id: getArtistById
    intent: Get an artist's profile
    question: Who is a particular artist on Deezer?
  - id: getArtistByIdTop
    intent: Get an artist's top tracks
    question: What are the most popular songs by an artist?
  - id: getArtistByIdAlbums
    intent: List an artist's albums
    question: Which albums has an artist released?
  - id: getArtistByIdRelated
    intent: List artists related to an artist
    question: Which artists are similar to a given one?
  - id: getArtistByIdRadio
    intent: Get a radio station for an artist
    question: Can I create a radio station that plays only an artist?
  - id: getArtistByIdPlaylists
    intent: List playlists featuring an artist
    question: Which playlists include a particular artist?
  phrasing_ops: 6
  slug: deezer-artist-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Chart API from Deezer — 5 operation(s) for chart.
  name: Deezer Chart API
  phrasing_intents:
  - id: getChart
    intent: Get the global music chart
    question: What are the top tracks, albums and artists worldwide right now?
  - id: getChartByGenreId
    intent: Get the chart for one genre
    question: Which tracks are trending in a specific genre?
  - id: getChartByGenreIdTracks
    intent: Get the top tracks in a genre
    question: What are the most played tracks in a given genre?
  - id: getChartByGenreIdAlbums
    intent: Get the top albums in a genre
    question: Which albums are leading in a particular genre?
  - id: getChartByGenreIdArtists
    intent: Get the top artists in a genre
    question: Who are the most popular artists in a given genre?
  phrasing_ops: 5
  slug: deezer-chart-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Editorial API from Deezer — 3 operation(s) for editorial.
  name: Deezer Editorial API
  phrasing_intents:
  - id: getEditorial
    intent: List editorial sections
    question: What editorial sections does Deezer publish?
  - id: getEditorialById
    intent: Get an editorial section
    question: What does a specific editorial section contain?
  - id: getEditorialByIdReleases
    intent: List releases in an editorial section
    question: Which new releases are featured in an editorial section?
  phrasing_ops: 3
  slug: deezer-editorial-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Genre API from Deezer — 3 operation(s) for genre.
  name: Deezer Genre API
  phrasing_intents:
  - id: getGenre
    intent: List music genres
    question: What music genres does Deezer offer?
  - id: getGenreById
    intent: Get a music genre
    question: How do I look up one genre by its ID?
  - id: getGenreByIdArtists
    intent: List artists in a genre
    question: Which artists belong to a particular genre?
  phrasing_ops: 3
  slug: deezer-genre-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Infos API from Deezer — 1 operation(s) for infos.
  name: Deezer Infos API
  phrasing_intents:
  - id: getInfos
    intent: Get country, hosting and pop-the-flow info
    question: Which country is the Deezer service hosted in?
  phrasing_ops: 1
  slug: deezer-infos-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  description: The Playlist API from Deezer — 2 operation(s) for playlist.
  name: Deezer Playlist API
  phrasing_intents:
  - id: getPlaylistById
    intent: Get a public playlist
    question: How do I fetch a public playlist by its ID?
  - id: getPlaylistByIdTracks
    intent: List the tracks in a playlist
    question: Which songs are in a public playlist?
  - id: postPlaylistByIdTracks
    intent: Add songs to a playlist
    question: How do I add songs to a playlist I own?
  - id: deletePlaylistByIdTracks
    intent: Remove songs from a playlist
    question: How do I remove songs from a playlist I own?
  phrasing_ops: 4
  slug: deezer-playlist-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Radio API from Deezer — 3 operation(s) for radio.
  name: Deezer Radio API
  phrasing_intents:
  - id: getRadio
    intent: List radio stations
    question: What radio stations does Deezer offer?
  - id: getRadioById
    intent: Get a radio station
    question: What is the station behind a given radio ID?
  - id: getRadioByIdTracks
    intent: List tracks on a radio station
    question: Which tracks play on a particular radio station?
  phrasing_ops: 3
  slug: deezer-radio-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  description: The Search API from Deezer — 5 operation(s) for search.
  name: Deezer Search API
  phrasing_intents:
  - id: getSearch
    intent: Search the whole music catalog
    question: How do I search for songs, artists and albums across the whole Deezer catalog?
  - id: getSearchAlbum
    intent: Search albums
    question: Can I search for albums by title?
  - id: getSearchArtist
    intent: Search artists
    question: How do I find an artist by name?
  - id: getSearchPlaylist
    intent: Search playlists
    question: Can I search for playlists by name?
  - id: getSearchTrack
    intent: Search for tracks by keyword
    question: Which songs can I find by typing a keyword into the Deezer search?
  phrasing_ops: 5
  slug: deezer-search-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Track API from Deezer — 1 operation(s) for track.
  name: Deezer Track API
  phrasing_intents:
  - id: getTrackById
    intent: Get a track by ID
    question: How do I look up a song by its track ID?
  phrasing_ops: 1
  slug: deezer-track-api
- baseURL: https://api.deezer.com
  baseurl_source: declared
  description: The User API from Deezer — 7 operation(s) for user.
  name: Deezer User API
  phrasing_intents:
  - id: getUserMe
    intent: Get the signed-in user
    question: Who am I signed in as on Deezer?
  - id: getUserById
    intent: Get a user profile by id
    question: Can I look up a Deezer user by their id?
  - id: getUserByIdPlaylists
    intent: List a user's playlists
    question: What playlists does a user have?
  - id: postUserByIdPlaylists
    intent: Create a playlist for a user
    question: How do I create a new playlist for a user?
  - id: getUserByIdTracks
    intent: List a user's favorite tracks
    question: Which tracks has a user favorited?
  - id: getUserByIdAlbums
    intent: List a user's favorite albums
    question: What albums has a user favorited?
  - id: getUserByIdArtists
    intent: List a user's favorite artists
    question: Which artists has a user favorited?
  - id: getUserByIdHistory
    intent: Get a user's listening history
    question: What has a user listened to recently?
  phrasing_ops: 8
  slug: deezer-user-api
artifact_total: 35
collections:
- collection_type: open
  name: Deezer Public Album API
  slug: open-deezer-album-api
- collection_type: open
  name: Deezer Public Album Artist API
  slug: open-deezer-artist-api
- collection_type: open
  name: Deezer Public Album Chart API
  slug: open-deezer-chart-api
- collection_type: open
  name: Deezer Public Album Editorial API
  slug: open-deezer-editorial-api
- collection_type: open
  name: Deezer Public Album Genre API
  slug: open-deezer-genre-api
- collection_type: open
  name: Deezer Public Album Infos API
  slug: open-deezer-infos-api
- collection_type: open
  name: Deezer Public Album Playlist API
  slug: open-deezer-playlist-api
- collection_type: open
  name: Deezer Public Album Radio API
  slug: open-deezer-radio-api
- collection_type: open
  name: Deezer Public Album Search API
  slug: open-deezer-search-api
- collection_type: open
  name: Deezer Public Album Track API
  slug: open-deezer-track-api
- collection_type: open
  name: Deezer Public Album User API
  slug: open-deezer-user-api
- collection_type: open
  name: Deezer Public API
  slug: open-deezer
common:
- group: auth
  title: ''
  type: Security
  url: https://yeswehack.com/programs/deezer-bug-bounty-program-2019
- group: auth
  href: https://artifacts.apis.io/deezer/well-known/deezer-api-yeswehack-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deezer-api-yeswehack-com-security.txt
- group: auth
  href: https://artifacts.apis.io/deezer/well-known/deezer-yeswehack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deezer-yeswehack-security.txt
- group: design
  href: https://artifacts.apis.io/deezer/rules/deezer-rules.yml
  title: ''
  type: Spectral
  url: rules/deezer-rules.yml
- group: design
  href: https://artifacts.apis.io/deezer/vocabulary/deezer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deezer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deezer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deezer/conformance/deezer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deezer-conformance.yml
- group: other
  href: https://artifacts.apis.io/deezer/overlays/deezer-album-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deezer-album-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/deezer/well-known/deezer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deezer-security.txt
- group: agent
  href: https://artifacts.apis.io/deezer/well-known/deezer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deezer-well-known.yml
- group: other
  href: https://artifacts.apis.io/deezer/hosts/deezer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deezer-hosts.yml
- group: build
  href: https://artifacts.apis.io/deezer/integrations/deezer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deezer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deezer/vendors/deezer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deezer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deezer.com/legal/cgu
- group: operate
  title: ''
  type: Support
  url: https://support.deezer.com/hc/en-gb
- group: start
  title: ''
  type: Login
  url: https://account.deezer.com/en-us/login/
- group: other
  href: https://artifacts.apis.io/deezer/capabilities/deezer-capability-edges.yml
  title: Deezer Business Capability Map
  type: CapabilityMap
  url: capabilities/deezer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deezer/agentic-access/deezer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deezer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deezer/security/deezer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deezer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deezer/security/deezer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deezer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deezer/authentication/deezer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deezer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deezer/scopes/deezer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deezer-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deezer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deezer
- group: company
  title: ''
  type: Website
  url: https://www.deezer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.deezer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.deezer.com/api
- group: commercial
  href: https://artifacts.apis.io/deezer/plans/deezer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deezer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deezer/rate-limits/deezer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deezer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deezer/finops/deezer-finops.yml
  title: ''
  type: FinOps
  url: finops/deezer-finops.yml
coverage:
  checked: '2026-12-08'
  detail: API documentation requires login to accept terms before accessing any spec.
  evidence:
  - status: 200
    url: https://developers.deezer.com/api
  reason: auth-required
  state: gated
created: '2026-05-08'
description: Deezer is a worldwide music streaming platform offering on-demand access to millions of tracks, albums, playlists, and podcasts across diverse genres. Its public REST API enables developers to retrieve catalog data, search content, and manage user‑specific libraries, supporting operations such as fetching track details, browsing artist discographies, and exploring curated charts. While public endpoints are open, user‑scoped actions require OAuth 2.0 authentication, and the service provides generous free rate limits for integration and experimentation.
finops:
- has_sources: true
  method: generated
  name: Deezer Finops
  primary_unit: ''
  service_category: Music Streaming
  slug: deezer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deezer.png
layout: provider
modified: '2026-05-08'
name: Deezer
nav: Providers
network: true
overview: 'Deezer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Album API, Artist API, Chart API, and 9 more. Tagged areas include Music, Streaming, Audio, OAuth, and Catalog.


  The Deezer catalog on APIs.io includes 1 Spectral governance ruleset.


  Deezer''s developer surface includes support, authentication, documentation, and 27 more developer resources.'
plans:
- name: Deezer Plans Pricing
  plan_count: 2
  slug: deezer-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Deezer Rate Limits
  slug: deezer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Deezer API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: deezer-rules
scopes:
- name: Deezer Scopes
  scope_count: 7
  slug: deezer-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 47.0
    developer_ergonomics: 43.6
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deezer/deezer-2026-06-20T175819.png
security:
- kind: authentication
  name: Deezer Authentication
  slug: deezer-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Deezer Domain Security
  slug: deezer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deezer Vulnerability Disclosure
  slug: deezer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: deezer-add-tracks-to-playlist
  slug: deezer-add-tracks-to-playlist
  url: https://artifacts.apis.io/deezer/skills/deezer-add-tracks-to-playlist.md
- name: deezer-get-user-playlists
  slug: deezer-get-user-playlists
  url: https://artifacts.apis.io/deezer/skills/deezer-get-user-playlists.md
slug: deezer
tags:
- Music
- Streaming
- Audio
- OAuth
- Catalog
- Playlists
- Authentication
website: https://www.deezer.com/
---
