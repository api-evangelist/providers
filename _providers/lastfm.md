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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Last.fm Agentic Access
  operation_count: 59
  slug: lastfm-agentic-access
  summary_line: 59 operations · 12 acting
api_count: 2
apis:
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Album metadata, tagging, and search.
  name: Last.fm Album API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call a read method on the single endpoint
    question: How do I call any read method on the single Last.fm endpoint?
  - id: invokeWriteMethod
    intent: Score a loved track
    question: How do I mark a track as loved for a user?
  - id: albumAddTags
    intent: Tag an album with user tags
    question: How do I tag an album with my own tags?
  - id: albumGetInfo
    intent: Get an album's metadata and tracklist
    question: What are the tracklist and metadata for an album?
  - id: albumGetTags
    intent: Get the tags a user applied to an album
    question: What tags has a particular user given an album?
  - id: albumGetTopTags
    intent: Get the most popular album tags
    question: What are the most popular tags for an album?
  - id: albumRemoveTag
    intent: Remove a user's tag from an album
    question: How do I remove one of my tags from an album?
  - id: albumSearch
    intent: Search albums by name
    question: How do I find an album by its name?
  phrasing_ops: 8
  slug: lastfm-album-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Artist metadata, similarity, tagging, top albums/tracks, and search.
  name: Last.fm Artist API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call a read method on the single dispatch endpoint
    question: How do I call any Last.fm read method through the single dispatch endpoint?
  - id: invokeWriteMethod
    intent: Send authenticated write requests to Last.fm
    question: How do I scrobble a track to my Last.fm account?
  - id: artistAddTags
    intent: Tag an artist with user tags
    question: How do I tag an artist with my own tags?
  - id: artistGetCorrection
    intent: Find the canonical artist name for a misspelling
    question: How do I fix a misspelled artist name with Last.fm corrections?
  - id: artistGetInfo
    intent: Get an artist's biography and listener counts
    question: What is the biography and listener count for an artist?
  - id: artistGetSimilar
    intent: Find artists similar to a given artist
    question: Which artists are similar to a given artist?
  - id: artistGetTags
    intent: Get the tags a user applied to an artist
    question: What tags has a particular user applied to an artist?
  - id: artistGetTopAlbums
    intent: Get an artist's most popular albums
    question: What are the most popular albums by an artist?
  phrasing_ops: 12
  slug: lastfm-artist-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Token, session, and mobile session acquisition for authenticated calls.
  name: Last.fm Auth API
  phrasing_intents:
  - id: invokeWriteMethod
    intent: Send a signed write request to the web services endpoint
    question: How do I send a scrobble or love request to the web services endpoint?
  - id: authGetMobileSession
    intent: Get a mobile session key
    question: How do I get a session key for a mobile app login?
  - id: authGetSession
    intent: Exchange an auth token for a session key
    question: How do I turn an authorized token into a session key?
  - id: authGetToken
    intent: Get an unauthorized auth token
    question: How do I start the authentication flow by getting a request token?
  phrasing_ops: 4
  slug: lastfm-auth-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Global top artists, tags, and tracks.
  name: Last.fm Chart API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call any chart read method
    question: How do I get the top artists chart for a country?
  - id: chartGetTopArtists
    intent: Get the top artists chart
    question: Who are the most played artists on Last.fm right now?
  - id: chartGetTopTags
    intent: Get the top tags chart
    question: What are the most used tags on Last.fm?
  - id: chartGetTopTracks
    intent: Get the top tracks chart
    question: What are the most played tracks on Last.fm?
  phrasing_ops: 4
  slug: lastfm-chart-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Country-level top artists and tracks.
  name: Last.fm Geo API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Look up a music or artist record
    question: What are the top tracks for a particular artist?
  - id: geoGetTopArtists
    intent: Get a country's most popular artists
    question: Who are the most popular artists in a given country?
  - id: geoGetTopTracks
    intent: Get a country's most popular tracks
    question: What tracks were most played in a country last week?
  phrasing_ops: 3
  slug: lastfm-geo-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: A user's scrobbled artist library.
  name: Last.fm Library API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call any read method via the single endpoint
    question: How do I look up a track's info through the single dispatch endpoint?
  - id: libraryGetArtists
    intent: List a user's library artists
    question: Which artists does a user have in their library, with play counts?
  phrasing_ops: 2
  slug: lastfm-library-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Tag metadata, similar tags, top albums/artists/tracks, and chart history.
  name: Last.fm Tag API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call any Last.fm read method
    question: How do I look up an album's info with the Last.fm API?
  - id: tagGetInfo
    intent: Get metadata for a tag
    question: What does a particular tag mean on Last.fm?
  - id: tagGetSimilar
    intent: Find tags similar to one
    question: Which tags are most similar to rock?
  - id: tagGetTopAlbums
    intent: List top albums tagged with a term
    question: What are the most tagged albums for a given tag?
  - id: tagGetTopArtists
    intent: List top artists tagged with a term
    question: Which artists are most tagged with a given term?
  - id: tagGetTopTags
    intent: List the most popular global tags
    question: What are the most popular tags on Last.fm right now?
  - id: tagGetTopTracks
    intent: List top tracks tagged with a term
    question: What are the most tagged tracks for a given tag?
  - id: tagGetWeeklyChartList
    intent: List weekly charts available for a tag
    question: Which weekly charts exist for a tag?
  phrasing_ops: 8
  slug: lastfm-tag-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: Track metadata, scrobbling, love/unlove, tagging, search.
  name: Last.fm Track API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call any read method on the single dispatch endpoint
    question: How do I look up a track's metadata using the single read endpoint?
  - id: invokeWriteMethod
    intent: Call any write method on the single dispatch endpoint
    question: How do I scrobble a track using the single write dispatch endpoint?
  - id: trackAddTags
    intent: Tag a track with user-supplied tags
    question: How do I tag a track with my own tags?
  - id: trackGetCorrection
    intent: Check if a track name has a canonical correction
    question: Is there a canonical track name for a misspelled track?
  - id: trackGetInfo
    intent: Get metadata for a track
    question: What is the album, play count and user play count for a track?
  - id: trackGetSimilar
    intent: Get tracks similar to a track
    question: Which tracks are most similar to a given track?
  - id: trackGetTags
    intent: Get a user's tags on a track
    question: Which tags has a particular user applied to a track?
  - id: trackGetTopTags
    intent: Get the most popular tags for a track
    question: What are the most popular tags for a track?
  phrasing_ops: 14
  slug: lastfm-track-api
- baseURL: https://ws.audioscrobbler.com/2.0
  baseurl_source: declared
  description: User profile, friends, listening history, top entities, and weekly charts.
  name: Last.fm User API
  phrasing_intents:
  - id: invokeReadMethod
    intent: Call any read method on the single endpoint
    question: How do I look up a track's info through the single dispatch endpoint?
  - id: userGetFriends
    intent: List a user's friends
    question: Who are the friends of a Last.fm user?
  - id: userGetInfo
    intent: Get a user's profile information
    question: What profile info is stored for a Last.fm user?
  - id: userGetLovedTracks
    intent: List a user's loved tracks
    question: Which tracks has a user marked as loved?
  - id: userGetPersonalTags
    intent: Get a user's personal tags
    question: What personal tags has a user given to an artist?
  - id: userGetRecentTracks
    intent: List a user's recent tracks
    question: What is the most recently played track on a user's profile?
  - id: userGetTopAlbums
    intent: List a user's top albums
    question: Which albums has a user listened to most?
  - id: userGetTopArtists
    intent: List a user's top artists
    question: Who are the top artists a user has listened to?
  phrasing_ops: 14
  slug: lastfm-user-api
arazzos:
- description: Search for an album, resolve its full info and tracklist, then surface the community tags that define its genre.
  name: Last.fm Album Genre Profile
  slug: lastfm-album-genre-profile-workflow
- description: Search for an artist by name, resolve full metadata, then surface their top tracks and similar artists.
  name: Last.fm Artist Discovery
  slug: lastfm-artist-discovery-workflow
- description: Take the
  name: Last.fm Chart To Album Deep Dive
  slug: lastfm-chart-to-album-workflow
- description: Take a genre tag's top artist, branch into similar artists, and pull that artist's top tracks.
  name: Last.fm Genre Artist Explorer
  slug: lastfm-genre-artist-explorer-workflow
- description: Find the top artist in a country, resolve their full profile, and list their top albums.
  name: Last.fm Geo Artist Spotlight
  slug: lastfm-geo-artist-spotlight-workflow
- description: Read a user's loved tracks, resolve the latest one's full info, and surface the community tags that describe it.
  name: Last.fm Loved Tracks Insight
  slug: lastfm-loved-tracks-insight-workflow
- description: Read a user's most recent track, resolve its full info, and surface the community tags that describe it.
  name: Last.fm Now Playing Context
  slug: lastfm-now-playing-context-workflow
- description: Resolve a tag's metadata, pull its top tracks, and fetch full info for the leading track.
  name: Last.fm Tag To Track Deep Dive
  slug: lastfm-tag-to-track-workflow
- description: Search for a track, resolve its full info, and build a similar-tracks radio seed — branching when no match is found.
  name: Last.fm Track Radio Seed
  slug: lastfm-track-radio-workflow
- description: Read a user's profile, find their top artist for a period, and surface that artist's top tracks.
  name: Last.fm User Taste Profile
  slug: lastfm-user-taste-profile-workflow
artifact_total: 77
collections:
- collection_type: postman
  name: Last.fm Album API
  slug: postman-lastfm-album-api
- collection_type: postman
  name: Last.fm Web Services API (2.0)
  slug: postman-lastfm-openapi-original
- collection_type: open
  name: Last.fm Web Services API (2.0) Album API
  slug: open-lastfm-album-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Artist API
  slug: open-lastfm-artist-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Auth API
  slug: open-lastfm-auth-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Chart API
  slug: open-lastfm-chart-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Geo API
  slug: open-lastfm-geo-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Library API
  slug: open-lastfm-library-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Tag API
  slug: open-lastfm-tag-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album Track API
  slug: open-lastfm-track-api
- collection_type: open
  name: Last.fm Web Services API (2.0) Album User API
  slug: open-lastfm-user-api
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.last.fm/
- group: design
  href: https://artifacts.apis.io/lastfm/rules/lastfm-rules.yml
  title: ''
  type: Spectral
  url: rules/lastfm-rules.yml
- group: design
  href: https://artifacts.apis.io/lastfm/rules/lastfm-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lastfm-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/lastfm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lastfm/data-model/lastfm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lastfm-data-model.yml
- group: design
  href: https://artifacts.apis.io/lastfm/errors/lastfm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lastfm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lastfm/conformance/lastfm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lastfm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lastfm/llms/lastfm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastfm-llms.txt
- group: agent
  href: https://artifacts.apis.io/lastfm/well-known/lastfm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lastfm-well-known.yml
- group: other
  href: https://artifacts.apis.io/lastfm/hosts/lastfm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lastfm-hosts.yml
- group: build
  href: https://artifacts.apis.io/lastfm/integrations/lastfm-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lastfm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lastfm/vendors/lastfm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lastfm-vendors.yml
- group: build
  href: https://artifacts.apis.io/lastfm/packages/lastfm-packages.yml
  title: ''
  type: Packages
  url: packages/lastfm-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.last.fm/login
- group: other
  href: https://artifacts.apis.io/lastfm/capabilities/lastfm-capability-edges.yml
  title: Last.fm Business Capability Map
  type: CapabilityMap
  url: capabilities/lastfm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lastfm/agentic-access/lastfm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lastfm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lastfm/security/lastfm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastfm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lastfm/authentication/lastfm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lastfm-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lastfm/overview
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-album-genre-profile-workflow.yml
  title: Last.fm Album Genre Profile
  type: Arazzo
  url: arazzo/lastfm-album-genre-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-artist-discovery-workflow.yml
  title: Last.fm Artist Discovery
  type: Arazzo
  url: arazzo/lastfm-artist-discovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-chart-to-album-workflow.yml
  title: Last.fm Chart To Album Deep Dive
  type: Arazzo
  url: arazzo/lastfm-chart-to-album-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-genre-artist-explorer-workflow.yml
  title: Last.fm Genre Artist Explorer
  type: Arazzo
  url: arazzo/lastfm-genre-artist-explorer-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-geo-artist-spotlight-workflow.yml
  title: Last.fm Geo Artist Spotlight
  type: Arazzo
  url: arazzo/lastfm-geo-artist-spotlight-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-loved-tracks-insight-workflow.yml
  title: Last.fm Loved Tracks Insight
  type: Arazzo
  url: arazzo/lastfm-loved-tracks-insight-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-now-playing-context-workflow.yml
  title: Last.fm Now Playing Context
  type: Arazzo
  url: arazzo/lastfm-now-playing-context-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-tag-to-track-workflow.yml
  title: Last.fm Tag To Track Deep Dive
  type: Arazzo
  url: arazzo/lastfm-tag-to-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-track-radio-workflow.yml
  title: Last.fm Track Radio Seed
  type: Arazzo
  url: arazzo/lastfm-track-radio-workflow.yml
- group: design
  href: https://artifacts.apis.io/lastfm/arazzo/lastfm-user-taste-profile-workflow.yml
  title: Last.fm User Taste Profile
  type: Arazzo
  url: arazzo/lastfm-user-taste-profile-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.last.fm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.last.fm/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.last.fm/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.last.fm/api/intro
- group: docs
  title: ''
  type: APIReference
  url: https://www.last.fm/api/intro
- group: auth
  title: ''
  type: Authentication
  url: https://www.last.fm/api/authentication
- group: start
  title: ''
  type: Signup
  url: https://www.last.fm/api/account/create
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.last.fm/api/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.last.fm/legal/privacy
- group: design
  title: ''
  type: ErrorCodes
  url: https://www.last.fm/api/errorcodes
- group: operate
  title: ''
  type: Support
  url: https://support.last.fm
- group: operate
  title: ''
  type: Contact
  url: mailto:partners@last.fm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lastfm
- group: commercial
  href: https://artifacts.apis.io/lastfm/plans/lastfm-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/lastfm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lastfm/rate-limits/lastfm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lastfm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lastfm/rules/lastfm-rules.yml
  title: ''
  type: SpectralRules
  url: rules/lastfm-rules.yml
- group: design
  href: https://artifacts.apis.io/lastfm/vocabulary/lastfm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lastfm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lastfm/json-ld/lastfm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lastfm-context.jsonld
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: Inflatable.Lastfm (.NET / NuGet) — portable C# client
  type: SDKs
  url: https://github.com/inflatablefriends/lastfm
- group: build
  title: feross/last-fm (JavaScript) — simple public-data client
  type: SDKs
  url: https://github.com/feross/last-fm
- group: build
  title: dandelionmood/php-lastfm (PHP) — dead-simple wrapper
  type: SDKs
  url: https://github.com/dandelionmood/php-lastfm
- group: build
  title: barryvanveen/lastfm (PHP + Laravel service provider)
  type: SDKs
  url: https://github.com/barryvanveen/lastfm
- group: build
  title: gordonbisnor/lastfm (Ruby) — Rails plugin
  type: SDKs
  url: https://github.com/gordonbisnor/lastfm
- group: build
  title: codegram/lastfm (Ruby) — broad method coverage
  type: SDKs
  url: https://github.com/codegram/lastfm
- group: build
  title: theorangewill/pylastfmapi (Python)
  type: SDKs
  url: https://github.com/theorangewill/pylastfmapi
- group: build
  title: jrichocean/Elixirfm (Elixir)
  type: SDKs
  url: https://github.com/jrichocean/Elixirfm
- group: build
  title: mihaiolteanu/lastfm (Common Lisp)
  type: SDKs
  url: https://github.com/mihaiolteanu/lastfm
- group: build
  title: supki/liblastfm (Haskell)
  type: SDKs
  url: https://github.com/supki/liblastfm
- group: build
  title: Nebulino/Scrobblenaut (Dart)
  type: SDKs
  url: https://github.com/Nebulino/Scrobblenaut
- group: build
  title: SHOEGAZEssb/Shoegaze.LastFM (modern C#)
  type: SDKs
  url: https://github.com/SHOEGAZEssb/Shoegaze.LastFM
- group: build
  title: mannuelf/lastfm-nodejs-client (TypeScript / Node.js)
  type: SDKs
  url: https://github.com/mannuelf/lastfm-nodejs-client
- group: build
  title: michaellavelle/spring-social-lastfm (Java / Spring Social)
  type: SDKs
  url: https://github.com/michaellavelle/spring-social-lastfm
- group: build
  title: ScrobblerContext — Last.fm MCP server (Swift, stdio MCP transport, search/library/scrobble)
  type: Tools
  url: https://github.com/tfmart/ScrobblerContext
- group: build
  title: lastfm-mcp — Cloudflare Workers MCP server with OAuth 2.0 for AI access to Last.fm listening data
  type: Tools
  url: https://github.com/rianvdm/lastfm-mcp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/last-fm
- group: other
  title: ''
  type: X
  url: https://x.com/lastfm
- group: operate
  title: ''
  type: StatusPage
  url: https://x.com/lastfmstatus
- group: commercial
  href: https://artifacts.apis.io/lastfm/plans/lastfm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lastfm-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/lastfm/finops/lastfm-finops.yml
  title: ''
  type: FinOps
  url: finops/lastfm-finops.yml
- group: commercial
  href: https://artifacts.apis.io/lastfm/terms/lastfm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastfm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastfm/privacy/lastfm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lastfm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lastfm/eligibility/lastfm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lastfm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lastfm/ai-preferences/lastfm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lastfm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lastfm/data-license/lastfm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lastfm-data-license.yml
created: '2026-05-28'
description: Last.fm is the long-running music recommendation, scrobbling, and music-data service operated by CBS Interactive. Its Web Services 2.0 API (the AudioScrobbler API at ws.audioscrobbler.com/2.0/) exposes catalog data (artists, albums, tracks, tags), charts, geo-listening data, user listening history (recent tracks, top tracks/albums/artists, weekly charts), and the Scrobbling 2.0 write surface (track.scrobble, track.updateNowPlaying, track.love). Every operation is dispatched through a single endpoint via the `method` parameter (e.g. `method=user.getRecentTracks`). Authentication uses an API key for reads and a signed (`api_sig`) session-key flow for writes. The API is free for non-commercial use; commercial use requires a separate agreement via partners@last.fm.
examples:
- key_count: 1
  name: Artist Getinfo Response
  slug: artist-getInfo-response
- key_count: 1
  name: Last.fm Album Getinfo Example
  slug: lastfm-album-getinfo-example
- key_count: 1
  name: Last.fm Artist Getinfo Example
  slug: lastfm-artist-getinfo-example
- key_count: 1
  name: Last.fm Chart Gettopartists Example
  slug: lastfm-chart-gettopartists-example
- key_count: 1
  name: Last.fm Track Getinfo Example
  slug: lastfm-track-getinfo-example
- key_count: 1
  name: Last.fm Track Scrobble Example
  slug: lastfm-track-scrobble-example
- key_count: 1
  name: Last.fm User Getrecenttracks Example
  slug: lastfm-user-getrecenttracks-example
- key_count: 14
  name: Track Scrobble Request
  slug: track-scrobble-request
- key_count: 1
  name: User Getrecenttracks Response
  slug: user-getRecentTracks-response
features:
- description: Comprehensive metadata for artists, albums, and tracks including biographies, images, tags, and similar items
  name: Music Metadata
- description: Track submission API (Scrobbling 2.0) for recording listening history from any client or device
  name: Scrobbling
- description: Access recent tracks, loved tracks, top artists, albums, and tracks for any user
  name: User Listening History
- description: Global and geographic top artists and tracks, plus tag-based and weekly user charts
  name: Music Charts
- description: Similar artist and track recommendations powered by Last.fm's social listening data
  name: Music Discovery
- description: Full-text search across the Last.fm music catalog for artists, albums, and tracks
  name: Artist and Track Search
- description: Browse music by community-applied tags to discover themed playlists and artists
  name: Tag Exploration
- description: Access user friends, listening comparisons, and shared music taste data
  name: User Social Data
finops:
- has_sources: false
  method: generated
  name: Last.fm Finops
  primary_unit: ''
  service_category: ''
  slug: lastfm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lastfm.png
json_schemas:
- name: Artist
  property_count: 10
  slug: artist
- name: Last.fm Album
  property_count: 11
  slug: lastfm-album
- name: Last.fm Artist
  property_count: 10
  slug: lastfm-artist
- name: Last.fm Tag
  property_count: 6
  slug: lastfm-tag
- name: Last.fm Track
  property_count: 15
  slug: lastfm-track
- name: Last.fm User
  property_count: 12
  slug: lastfm-user
- name: Scrobble
  property_count: 10
  slug: scrobble
- name: Track
  property_count: 13
  slug: track
json_structures:
- name: Last.fm Album Structure
  property_count: 11
  slug: lastfm-album-structure
- name: Last.fm Artist Structure
  property_count: 8
  slug: lastfm-artist-structure
- name: Last.fm Track Structure
  property_count: 12
  slug: lastfm-track-structure
jsonld:
- class_count: 27
  name: Lastfm Context
  property_count: 8
  slug: lastfm-context
layout: provider
modified: '2026-08-08'
name: Last.fm
nav: Providers
network: true
overview: 'Last.fm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Album API, Artist API, Auth API, and 6 more. Tagged areas include Music, Audio, Scrobbling, Recommendations, and Charts.


  The Last.fm catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Last.fm''s developer surface includes engineering blog, authentication, documentation, getting-started guide, API reference, signup flow, support, and 67 more developer resources.'
plans:
- name: Last.fm Plans Pricing
  plan_count: 2
  slug: lastfm-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Last.fm Rate Limits
  slug: lastfm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Last.fm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lastfm-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Last.fm API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 4
  slug: lastfm-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.31
  coverage:
    artifact_dirs: 44
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 68.3
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lastfm/lastfm-2026-06-20T184325.png
security:
- kind: authentication
  name: Last.fm Authentication
  slug: lastfm-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Last.fm Domain Security
  slug: lastfm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: lastfm-album-get-info
  slug: lastfm-album-get-info
  url: https://artifacts.apis.io/lastfm/skills/lastfm-album-get-info.md
- name: lastfm-artist-search-and-info
  slug: lastfm-artist-search-and-info
  url: https://artifacts.apis.io/lastfm/skills/lastfm-artist-search-and-info.md
- name: lastfm-auth-get-session
  slug: lastfm-auth-get-session
  url: https://artifacts.apis.io/lastfm/skills/lastfm-auth-get-session.md
- name: lastfm-track-love
  slug: lastfm-track-love
  url: https://artifacts.apis.io/lastfm/skills/lastfm-track-love.md
slug: lastfm
tags:
- Music
- Audio
- Scrobbling
- Recommendations
- Charts
- Public APIs
- Audio Scrobbler
use_cases:
- description: Record tracks played in music apps to Last.fm user profiles for history and recommendations
  name: Music Player Scrobbling
- description: Augment music catalogs with artist bios, album art, tags, and similar artist data
  name: Music Metadata Enrichment
- description: Display weekly, monthly, or all-time listening charts for users in applications
  name: Personalized Charts
- description: Power recommendation engines with similar artist and track data from Last.fm
  name: Music Discovery Features
- description: Show what friends are listening to and compare music tastes between users
  name: Social Listening
- description: Display top artists and tracks by country or region for localized music features
  name: Geographic Music Trends
website: https://www.last.fm
---
