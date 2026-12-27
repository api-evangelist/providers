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
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Spotify Agentic Access
  operation_count: 96
  slug: spotify-agentic-access
  summary_line: 96 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Albums API from Spotify — 7 operation(s) for albums.
  name: Spotify Albums API
  phrasing_intents:
  - id: get-an-album
    intent: Get an album's details
    question: How do I look up one album's tracks and release date?
  - id: get-multiple-albums
    intent: Get several albums at once
    question: Can I fetch details for many albums in one call?
  - id: get-an-albums-tracks
    intent: List an album's tracks
    question: How do I get every track on an album?
  - id: get-users-saved-albums
    intent: List my saved albums
    question: Which albums have I saved to my library?
  - id: save-albums-user
    intent: Save albums to my library
    question: How do I add albums to my library?
  - id: remove-albums-user
    intent: Remove albums from my library
    question: How do I take albums out of my library?
  - id: check-users-saved-albums
    intent: Check if albums are in my library
    question: Is a particular album already saved in my library?
  - id: get-new-releases
    intent: List new album releases
    question: What new albums are featured on Spotify right now?
  phrasing_ops: 8
  slug: spotify-albums-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Artists API from Spotify — 7 operation(s) for artists.
  name: Spotify Artists API
  phrasing_intents:
  - id: get-an-artist
    intent: Get an artist's profile
    question: What are the details of a single artist by their Spotify ID?
  - id: get-multiple-artists
    intent: Get several artists at once
    question: Can I fetch profiles for several artists in one request?
  - id: get-an-artists-albums
    intent: List an artist's albums
    question: Which albums has an artist released?
  - id: get-an-artists-top-tracks
    intent: Get an artist's top tracks by country
    question: What are the most popular tracks of an artist in a given country?
  - id: get-an-artists-related-artists
    intent: Find artists similar to one
    question: Which artists are similar to a given artist?
  phrasing_ops: 5
  slug: spotify-artists-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Audiobooks API from Spotify — 5 operation(s) for audiobooks.
  name: Spotify Audiobooks API
  phrasing_intents:
  - id: get-an-audiobook
    intent: Get an audiobook
    question: What is the title and narrator of a specific audiobook?
  - id: get-multiple-audiobooks
    intent: Get several audiobooks
    question: Can I fetch several audiobooks by their IDs at once?
  - id: get-audiobook-chapters
    intent: Get an audiobook's chapters
    question: What chapters does an audiobook have?
  - id: get-users-saved-audiobooks
    intent: List my saved audiobooks
    question: Which audiobooks have I saved to my library?
  - id: save-audiobooks-user
    intent: Save audiobooks to my library
    question: How do I add audiobooks to my library?
  - id: remove-audiobooks-user
    intent: Remove audiobooks from my library
    question: How do I remove audiobooks from my library?
  - id: check-users-saved-audiobooks
    intent: Check which audiobooks I've saved
    question: Have I already saved these audiobooks to my library?
  phrasing_ops: 7
  slug: spotify-audiobooks-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Categories API from Spotify — 3 operation(s) for categories.
  name: Spotify Categories API
  phrasing_intents:
  - id: get-categories
    intent: List browse categories
    question: What categories are used to tag playlists and albums in the Spotify player?
  - id: get-a-category
    intent: Get one browse category
    question: How do I get the details of a single browse category?
  phrasing_ops: 2
  slug: spotify-categories-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Chapters API from Spotify — 3 operation(s) for chapters.
  name: Spotify Chapters API
  phrasing_intents:
  - id: get-a-chapter
    intent: Get one audiobook chapter
    question: Can I look up a single audiobook chapter by its ID?
  - id: get-several-chapters
    intent: Get several audiobook chapters
    question: Can I fetch several audiobook chapters at once?
  phrasing_ops: 2
  slug: spotify-chapters-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Episodes API from Spotify — 5 operation(s) for episodes.
  name: Spotify Episodes API
  phrasing_intents:
  - id: get-an-episode
    intent: Get one episode's details
    question: How do I get the details of a single podcast episode by its ID?
  - id: get-multiple-episodes
    intent: Get several episodes' details
    question: How do I fetch the details of several podcast episodes at once?
  - id: get-users-saved-episodes
    intent: List my saved episodes
    question: Which podcast episodes have I saved to my library?
  - id: save-episodes-user
    intent: Save episodes to my library
    question: How do I save a podcast episode to my library?
  - id: remove-episodes-user
    intent: Remove episodes from my library
    question: How do I remove a saved episode from my library?
  - id: check-users-saved-episodes
    intent: Check which episodes I've saved
    question: Is a particular episode already in my saved episodes?
  phrasing_ops: 6
  slug: spotify-episodes-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Genres API from Spotify — 1 operation(s) for genres.
  name: Spotify Genres API
  phrasing_intents:
  - id: get-recommendation-genres
    intent: List genres usable in recommendations
    question: Which music genres can I use as seeds when getting personalized recommendations?
  phrasing_ops: 1
  slug: spotify-genres-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Library API from Spotify — 18 operation(s) for library.
  name: Spotify Library API
  phrasing_intents:
  - id: save-library-items
    intent: Save tracks or albums to my library
    question: How do I save a playlist to my library?
  - id: remove-library-items
    intent: Remove items from my library
    question: How do I remove a playlist from my library?
  - id: check-library-contains
    intent: Check which items are in my library
    question: Is a particular track already in my library?
  phrasing_ops: 3
  slug: spotify-library-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Markets API from Spotify — 1 operation(s) for markets.
  name: Spotify Markets API
  phrasing_intents:
  - id: get-available-markets
    intent: List markets where Spotify is available
    question: In which countries is Spotify available?
  phrasing_ops: 1
  slug: spotify-markets-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Player API from Spotify — 13 operation(s) for player.
  name: Spotify Player API
  phrasing_intents:
  - id: get-information-about-the-users-current-playback
    intent: Get the user's current playback state
    question: Which track or episode is the user currently playing?
  - id: transfer-a-users-playback
    intent: Transfer playback to a device
    question: How do I move playback to another device?
  - id: get-a-users-available-devices
    intent: List devices the user can play on
    question: Which Spotify Connect devices can I play music on?
  - id: get-the-users-currently-playing-track
    intent: Get the track being played
    question: What song is currently playing on my account?
  - id: start-a-users-playback
    intent: Start or resume playback
    question: How do I start a playlist or album on my active device?
  - id: pause-a-users-playback
    intent: Pause playback
    question: How do I pause the music on my active device?
  - id: skip-users-playback-to-next-track
    intent: Skip to the next track
    question: How do I skip to the next song in the queue?
  - id: skip-users-playback-to-previous-track
    intent: Skip to the previous track
    question: How do I go back to the previous song?
  phrasing_ops: 15
  slug: spotify-player-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Playlists API from Spotify — 10 operation(s) for playlists.
  name: Spotify Playlists API
  phrasing_intents:
  - id: get-playlist
    intent: Get a playlist
    question: How do I fetch the tracks in a playlist?
  - id: change-playlist-details
    intent: Rename or change a playlist's privacy
    question: How do I make my playlist public or private?
  - id: get-playlists-tracks
    intent: List a playlist's tracks (deprecated)
    question: How do I list the tracks in a playlist using the older deprecated call?
  - id: add-tracks-to-playlist
    intent: Add tracks to a playlist (deprecated)
    question: How do I add tracks to a playlist with the older deprecated call?
  - id: reorder-or-replace-playlists-tracks
    intent: Reorder or replace a playlist's tracks (deprecated)
    question: How do I reorder tracks in a playlist with the older deprecated call?
  - id: remove-tracks-playlist
    intent: Remove tracks from a playlist (deprecated)
    question: How do I remove tracks from a playlist with the older deprecated call?
  - id: get-playlists-items
    intent: Get a playlist's items
    question: How do I fetch the full details of a playlist's items?
  - id: add-items-to-playlist
    intent: Add items to a playlist
    question: How do I add tracks or episodes to a playlist?
  phrasing_ops: 18
  slug: spotify-playlists-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Search API from Spotify — 1 operation(s) for search.
  name: Spotify Search API
  phrasing_intents:
  - id: search
    intent: Search the Spotify catalog
    question: How do I find a song, album or artist by keyword?
  phrasing_ops: 1
  slug: spotify-search-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Shows API from Spotify — 5 operation(s) for shows.
  name: Spotify Shows API
  phrasing_intents:
  - id: get-a-show
    intent: Get a podcast show
    question: How do I get the details of one podcast show by its ID?
  - id: get-multiple-shows
    intent: Get several podcast shows
    question: How do I fetch details for several podcasts at once?
  - id: get-a-shows-episodes
    intent: List a podcast's episodes
    question: How do I list all episodes of a podcast?
  - id: get-users-saved-shows
    intent: List my saved podcasts
    question: Which podcasts have I saved to my library?
  - id: save-shows-user
    intent: Save podcasts to my library
    question: How do I save a podcast to my library?
  - id: remove-shows-user
    intent: Remove podcasts from my library
    question: How do I remove a podcast from my library?
  - id: check-users-saved-shows
    intent: Check which podcasts I've saved
    question: Is a particular podcast already in my library?
  phrasing_ops: 7
  slug: spotify-shows-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Tracks API from Spotify — 13 operation(s) for tracks.
  name: Spotify Tracks API
  phrasing_intents:
  - id: get-track
    intent: Get a track's catalog details
    question: How do I look up one song's name, artist and album from its Spotify ID?
  - id: get-several-tracks
    intent: Get several tracks' catalog details
    question: Can I fetch the name and artist of a batch of songs at once?
  - id: get-users-saved-tracks
    intent: List a user's saved songs
    question: Which songs have I saved to my library?
  - id: save-tracks-user
    intent: Save tracks to a user's library
    question: How do I add songs to my library?
  - id: remove-tracks-user
    intent: Remove tracks from a user's library
    question: How do I take songs out of my library?
  - id: check-users-saved-tracks
    intent: Check which tracks a user has saved
    question: Is a particular song already in my library?
  - id: get-several-audio-features
    intent: Get audio features for several tracks
    question: What tempo, energy and valence do a batch of songs have?
  - id: get-audio-features
    intent: Get one track's audio features
    question: How energetic and how loud is a single song?
  phrasing_ops: 10
  slug: spotify-tracks-api
- baseURL: https://api.spotify.com/v1
  baseurl_source: declared
  description: The Users API from Spotify — 8 operation(s) for users.
  name: Spotify Users API
  phrasing_intents:
  - id: get-current-users-profile
    intent: Get my own Spotify profile
    question: What is my Spotify username and display name?
  - id: get-users-top-artists-and-tracks
    intent: Get my top artists or tracks
    question: Which of my favorite artists have I listened to most recently?
  - id: get-users-profile
    intent: Get a user's public profile
    question: What public profile information is available for a Spotify user?
  - id: follow-playlist
    intent: Follow a playlist
    question: How do I follow a playlist so it shows up in my library?
  - id: unfollow-playlist
    intent: Unfollow a playlist
    question: How do I stop following a playlist?
  - id: get-followed
    intent: List followed artists
    question: Which artists am I currently following?
  - id: follow-artists-users
    intent: Follow artists or users
    question: How do I follow an artist or another user?
  - id: unfollow-artists-users
    intent: Unfollow artists or users
    question: How do I stop following an artist or user?
  phrasing_ops: 10
  slug: spotify-users-api
artifact_total: 62
collections:
- collection_type: postman
  name: Spotify Web Albums API
  slug: postman-spotify-albums-api
- collection_type: postman
  name: Spotify Web Albums Artists API
  slug: postman-spotify-artists-api
- collection_type: postman
  name: Spotify Web Albums Audiobooks API
  slug: postman-spotify-audiobooks-api
- collection_type: postman
  name: Spotify Web Albums Categories API
  slug: postman-spotify-categories-api
- collection_type: postman
  name: Spotify Web Albums Chapters API
  slug: postman-spotify-chapters-api
- collection_type: postman
  name: Spotify Web Albums Episodes API
  slug: postman-spotify-episodes-api
- collection_type: postman
  name: Spotify Web Albums Genres API
  slug: postman-spotify-genres-api
- collection_type: postman
  name: Spotify Web Albums Library API
  slug: postman-spotify-library-api
- collection_type: postman
  name: Spotify Web Albums Markets API
  slug: postman-spotify-markets-api
- collection_type: postman
  name: Spotify Web Albums Player API
  slug: postman-spotify-player-api
- collection_type: postman
  name: Spotify Web Albums Playlists API
  slug: postman-spotify-playlists-api
- collection_type: postman
  name: Spotify Web Albums Search API
  slug: postman-spotify-search-api
- collection_type: postman
  name: Spotify Web Albums Shows API
  slug: postman-spotify-shows-api
- collection_type: postman
  name: Spotify Web Albums Tracks API
  slug: postman-spotify-tracks-api
- collection_type: postman
  name: Spotify Web Albums Users API
  slug: postman-spotify-users-api
- collection_type: open
  name: Spotify Web Albums API
  slug: open-spotify-albums-api
- collection_type: open
  name: Spotify Web Albums Artists API
  slug: open-spotify-artists-api
- collection_type: open
  name: Spotify Web Albums Audiobooks API
  slug: open-spotify-audiobooks-api
- collection_type: open
  name: Spotify Web Albums Categories API
  slug: open-spotify-categories-api
- collection_type: open
  name: Spotify Web Albums Chapters API
  slug: open-spotify-chapters-api
- collection_type: open
  name: Spotify Web Albums Episodes API
  slug: open-spotify-episodes-api
- collection_type: open
  name: Spotify Web Albums Genres API
  slug: open-spotify-genres-api
- collection_type: open
  name: Spotify Web Albums Library API
  slug: open-spotify-library-api
- collection_type: open
  name: Spotify Web Albums Markets API
  slug: open-spotify-markets-api
- collection_type: open
  name: Spotify Web Albums Player API
  slug: open-spotify-player-api
- collection_type: open
  name: Spotify Web Albums Playlists API
  slug: open-spotify-playlists-api
- collection_type: open
  name: Spotify Web Albums Search API
  slug: open-spotify-search-api
- collection_type: open
  name: Spotify Web Albums Shows API
  slug: open-spotify-shows-api
- collection_type: open
  name: Spotify Web Albums Tracks API
  slug: open-spotify-tracks-api
- collection_type: open
  name: Spotify Web Albums Users API
  slug: open-spotify-users-api
common:
- group: operate
  href: https://artifacts.apis.io/spotify/rate-limits/spotify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spotify-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spotify/rules/spotify-rules.yml
  title: ''
  type: Spectral
  url: rules/spotify-rules.yml
- group: design
  href: https://artifacts.apis.io/spotify/rules/spotify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spotify-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/spotify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spotify/data-model/spotify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spotify-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spotify/changelog/spotify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spotify-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.spotify.com/bounty
- group: design
  href: https://artifacts.apis.io/spotify/errors/spotify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spotify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spotify/conformance/spotify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spotify-conformance.yml
- group: other
  href: https://artifacts.apis.io/spotify/overlays/spotify-albums-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotify-albums-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spotify/llms/spotify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotify-llms.txt
- group: auth
  href: https://artifacts.apis.io/spotify/well-known/spotify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spotify-security.txt
- group: agent
  href: https://artifacts.apis.io/spotify/well-known/spotify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spotify-well-known.yml
- group: other
  href: https://artifacts.apis.io/spotify/hosts/spotify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spotify-hosts.yml
- group: build
  href: https://artifacts.apis.io/spotify/integrations/spotify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spotify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spotify/vendors/spotify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spotify-vendors.yml
- group: build
  href: https://artifacts.apis.io/spotify/packages/spotify-packages.yml
  title: ''
  type: SDKs
  url: packages/spotify-packages.yml
- group: build
  href: https://artifacts.apis.io/spotify/packages/spotify-packages.yml
  title: ''
  type: Packages
  url: packages/spotify-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portal.spotify.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spotify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spotify.com`
- group: other
  href: https://artifacts.apis.io/spotify/capabilities/spotify-capability-edges.yml
  title: Spotify Business Capability Map
  type: CapabilityMap
  url: capabilities/spotify-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/spotify/plans/spotify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotify-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/spotify/finops/spotify-finops.yml
  title: ''
  type: FinOps
  url: finops/spotify-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotify.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spotify/overview
- group: agent
  href: https://artifacts.apis.io/spotify/agentic-access/spotify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spotify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spotify/security/spotify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spotify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spotify/security/spotify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spotify/authentication/spotify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spotify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spotify/scopes/spotify-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spotify-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spotify
- group: other
  title: ''
  type: Developer
  url: https://developer.spotify.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spotify.com/documentation/web-api/tutorials/getting-started
- group: auth
  title: ''
  type: Authorization
  url: https://developer.spotify.com/documentation/web-api/concepts/authorization
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.spotify.com/documentation/web-api/concepts/rate-limits
- group: auth
  title: ''
  type: Scopes
  url: https://developer.spotify.com/documentation/web-api/concepts/scopes
- group: operate
  title: ''
  type: Community
  url: https://developer.spotify.com/community
- group: other
  title: ''
  type: Embeds
  url: https://developer.spotify.com/documentation/embeds
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.spotify.com/terms
- group: start
  title: ''
  type: Login
  url: https://accounts.spotify.com/en/login
- group: operate
  title: ''
  type: Forums
  url: https://community.spotify.com/t5/Spotify-for-Developers/bd-p/Spotify_Developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.spotify.com/documentation/web-api/references/changes/february-2026
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.spotify.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://newsroom.spotify.com/feed/
- group: commercial
  href: https://artifacts.apis.io/spotify/terms/spotify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spotify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spotify/eligibility/spotify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spotify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spotify/ai-preferences/spotify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spotify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spotify/data-license/spotify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spotify-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spotify/portal-ai-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spotify/ads-agentic-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spotify/confidence-ai-plugins
created: '2023-11-15'
description: Spotify is the world's leading music streaming platform with 600M+ users and 100M+ tracks. The Spotify Web API enables developers to discover music and podcasts, manage Spotify libraries, control audio playback, access audio analysis, and build personalized music experiences. Authentication uses OAuth 2.0 with scopes for user-authorized access. The API underwent significant changes in February 2026 with new generic library endpoints and streamlined playlist management.
examples:
- key_count: 3
  name: Spotify Get Playback State Example
  slug: spotify-get-playback-state-example
- key_count: 3
  name: Spotify Search Tracks Example
  slug: spotify-search-tracks-example
finops:
- has_sources: false
  method: generated
  name: Spotify Finops
  primary_unit: request
  service_category: API
  slug: spotify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotify.png
json_schemas:
- name: Spotify Playlist
  property_count: 14
  slug: spotify-playlist
- name: Spotify Track
  property_count: 18
  slug: spotify-track
json_structures:
- name: Spotify Track Structure
  property_count: 0
  slug: spotify-track-structure
jsonld:
- class_count: 54
  name: Spotify Context
  property_count: 1
  slug: spotify-context
layout: provider
modified: '2026-05-30'
name: Spotify
nav: Providers
network: true
overview: 'Spotify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Albums API, Artists API, Audiobooks API, and 12 more. Tagged areas include Music, Audio, Streaming, Podcasts, and Playlists.


  The Spotify catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spotify''s developer surface includes changelog, documentation, authentication, getting-started guide, engineering blog, and 48 more developer resources.'
plans:
- name: Spotify Plans Pricing
  plan_count: 3
  slug: spotify-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Spotify Rate Limits
  slug: spotify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spotify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spotify-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Spotify API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 4
  slug: spotify-rules
scopes:
- name: Spotify Scopes
  scope_count: 19
  slug: spotify-scopes
  summary_line: 19 scopes · authorizationCode
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.99
  coverage:
    artifact_dirs: 45
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 45.5
    contract_quality: 77.9
    developer_ergonomics: 58.7
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spotify/spotify-2026-06-20T194353.png
security:
- kind: authentication
  name: Spotify Authentication
  slug: spotify-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Spotify Domain Security
  slug: spotify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spotify Vulnerability Disclosure
  slug: spotify-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: spotify-start-playback-set-volume
  slug: spotify-start-playback-set-volume
  url: https://artifacts.apis.io/spotify/skills/spotify-start-playback-set-volume.md
slug: spotify
tags:
- Music
- Audio
- Streaming
- Podcasts
- Playlists
- Spotify
website: https://www.spotify.com/
---
