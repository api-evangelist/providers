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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 0
  name: TIDAL Agentic Access
  operation_count: 325
  slug: tidal-agentic-access
  summary_line: 325 operations · 93 acting
api_count: 8
apis:
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: Create, read, update, delete, and reorder TIDAL playlists. Manage playlist items, cover art, owners, and editorial vs. user-created classifications. Requires playlists.read and playlists.write scopes.
  name: TIDAL Playlists API
  phrasing_intents:
  - id: getPlaylists
    intent: List playlists
    question: Which playlists are available to me?
  - id: postPlaylists
    intent: Create a playlist
    question: How do I create a new playlist?
  - id: deletePlaylistsById
    intent: Delete a playlist
    question: How do I delete a playlist?
  - id: getPlaylistsById
    intent: Get a playlist
    question: What are the details of one playlist?
  - id: patchPlaylistsById
    intent: Update a playlist
    question: How do I rename or edit a playlist?
  - id: deletePlaylistsByIdRelationshipsCollaboratorProfiles
    intent: Remove collaborators from a playlist
    question: How do I remove collaborators from a playlist?
  - id: getPlaylistsByIdRelationshipsCollaboratorProfiles
    intent: List a playlist's collaborator profiles
    question: Who are the profile collaborators on a playlist?
  - id: postPlaylistsByIdRelationshipsCollaboratorProfiles
    intent: Add collaborators to a playlist
    question: How do I add collaborators to a playlist?
  phrasing_ops: 17
  slug: tidal-playlists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: User account management surface. Read user profile and country, manage accepted terms, list registered installations and clients, submit user reports, and request data exports for GDPR/CCPA compliance
  name: TIDAL Users API
  phrasing_intents:
  - id: getUsersById
    intent: Get a single user
    question: How do I look up one user by id?
  phrasing_ops: 1
  slug: tidal-users-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The acceptedTerms API from TIDAL — 3 operation(s) for acceptedterms.
  name: TIDAL Accepted Terms API
  phrasing_intents:
  - id: getAcceptedTerms
    intent: List accepted terms
    question: Which terms has a user accepted?
  - id: postAcceptedTerms
    intent: Accept new terms
    question: How do I record that a user accepted new terms?
  - id: getAcceptedTermsByIdRelationshipsOwners
    intent: List owners of accepted terms
    question: Who owns a given accepted terms record?
  - id: getAcceptedTermsByIdRelationshipsTerms
    intent: Get the terms behind an accepted record
    question: Which terms does an accepted terms record cover?
  phrasing_ops: 4
  slug: tidal-acceptedterms-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The albums API from TIDAL — 15 operation(s) for albums.
  name: TIDAL Albums API
  phrasing_intents:
  - id: getAlbums
    intent: Search the music catalog for albums
    question: How do I find new albums released in a country?
  - id: postAlbums
    intent: Create an album in the music catalog
    question: How do I add a new album to the music catalog?
  - id: deleteAlbumsById
    intent: Delete an album from the music catalog
    question: How do I remove an album from the music catalog?
  - id: getAlbumsById
    intent: Get an album by id
    question: How do I look up one album by its id?
  - id: patchAlbumsById
    intent: Update an album in the music catalog
    question: How do I edit an existing album's details?
  - id: getAlbumsByIdRelationshipsAlbumStatistics
    intent: Get an album's statistics
    question: How many plays has an album had?
  - id: getAlbumsByIdRelationshipsArtists
    intent: List an album's artists
    question: Who are the artists on an album?
  - id: getAlbumsByIdRelationshipsCoverArt
    intent: List an album's cover art
    question: What cover art is available for an album?
  phrasing_ops: 20
  slug: tidal-albums-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The albumStatistics API from TIDAL — 3 operation(s) for albumstatistics.
  name: TIDAL Album Statistics API
  phrasing_intents:
  - id: getAlbumStatistics
    intent: Get statistics for several albums
    question: How do I get play and stream statistics for a list of albums?
  - id: getAlbumStatisticsById
    intent: Get statistics for one album
    question: What are the statistics for a single album?
  - id: getAlbumStatisticsByIdRelationshipsOwners
    intent: List the owners of an album
    question: Who owns a particular album?
  phrasing_ops: 3
  slug: tidal-albumstatistics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The appreciations API from TIDAL — 1 operation(s) for appreciations.
  name: TIDAL Appreciations API
  phrasing_intents:
  - id: postAppreciations
    intent: Appreciate an artist or track
    question: How do I send an appreciation to an artist I love?
  phrasing_ops: 1
  slug: tidal-appreciations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistBiographies API from TIDAL — 3 operation(s) for artistbiographies.
  name: TIDAL Artist Biographies API
  phrasing_intents:
  - id: getArtistBiographies
    intent: List artist biographies
    question: Can I get short biographies for several artists at once?
  - id: getArtistBiographiesById
    intent: Get an artist biography
    question: What does the biography say about a particular artist?
  - id: patchArtistBiographiesById
    intent: Update an artist biography
    question: Can I edit an artist biography?
  - id: getArtistBiographiesByIdRelationshipsOwners
    intent: List owners of an artist biography
    question: Who owns the rights to an artist biography?
  phrasing_ops: 4
  slug: tidal-artistbiographies-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistClaims API from TIDAL — 5 operation(s) for artistclaims.
  name: TIDAL Artist Claims API
  phrasing_intents:
  - id: getArtistClaims
    intent: List artist claims
    question: Which artist claims have I made?
  - id: postArtistClaims
    intent: Claim an artist profile
    question: How do I claim an artist profile on TIDAL?
  - id: deleteArtistClaimsById
    intent: Delete an artist claim
    question: How do I remove an artist claim I no longer need?
  - id: getArtistClaimsById
    intent: Get an artist claim
    question: What are the details of one artist claim?
  - id: patchArtistClaimsById
    intent: Update an artist claim
    question: Can I edit an existing artist claim?
  - id: getArtistClaimsByIdRelationshipsAcceptedArtists
    intent: List artists accepted on a claim
    question: Which artists have accepted an artist claim?
  - id: patchArtistClaimsByIdRelationshipsAcceptedArtists
    intent: Accept artists on a claim
    question: How do I accept new artists on an artist claim?
  - id: getArtistClaimsByIdRelationshipsOwners
    intent: List owners of an artist claim
    question: Who owns an artist claim?
  phrasing_ops: 9
  slug: tidal-artistclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistRoles API from TIDAL — 2 operation(s) for artistroles.
  name: TIDAL Artist Roles API
  phrasing_intents:
  - id: getArtistRoles
    intent: List artist roles
    question: Which roles do artists have on tracks, like lead vocals or backing vocals?
  - id: getArtistRolesById
    intent: Get an artist role
    question: What does a single artist role record include?
  phrasing_ops: 2
  slug: tidal-artistroles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artists API from TIDAL — 14 operation(s) for artists.
  name: TIDAL Artists API
  phrasing_intents:
  - id: getArtists
    intent: Find artists by handle or country
    question: How do I find an artist by their handle, like Jay-Z?
  - id: postArtists
    intent: Create an artist
    question: How do I add a new artist to the catalog?
  - id: getArtistsById
    intent: Get an artist's profile
    question: What are the details of a single artist?
  - id: patchArtistsById
    intent: Update an artist
    question: How do I edit an existing artist record?
  - id: getArtistsByIdRelationshipsAlbums
    intent: List an artist's albums
    question: Which albums does an artist have?
  - id: getArtistsByIdRelationshipsBiography
    intent: Get an artist's biography
    question: What is an artist's biography?
  - id: getArtistsByIdRelationshipsFollowers
    intent: List who follows an artist
    question: Who follows an artist?
  - id: deleteArtistsByIdRelationshipsFollowing
    intent: Unfollow an artist
    question: How do I unfollow an artist?
  phrasing_ops: 19
  slug: tidal-artists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artworks API from TIDAL — 3 operation(s) for artworks.
  name: TIDAL Artworks API
  phrasing_intents:
  - id: getArtworks
    intent: List artworks
    question: Which album covers and artwork are available in a given country?
  - id: postArtworks
    intent: Create an artwork
    question: How do I upload a new album cover or artwork?
  - id: getArtworksById
    intent: Get an artwork
    question: What are the details of one artwork?
  - id: getArtworksByIdRelationshipsOwners
    intent: List an artwork's owners
    question: Who owns a particular artwork?
  phrasing_ops: 4
  slug: tidal-artworks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The clients API from TIDAL — 3 operation(s) for clients.
  name: TIDAL Clients API
  phrasing_intents:
  - id: getClients
    intent: List OAuth clients
    question: Which OAuth clients are registered in TIDAL?
  - id: postClients
    intent: Create an OAuth client
    question: How do I register a new OAuth client?
  - id: deleteClientsById
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client?
  - id: getClientsById
    intent: Get an OAuth client
    question: What are the details of one OAuth client?
  - id: patchClientsById
    intent: Update an OAuth client
    question: Can I rename or update an existing OAuth client?
  - id: getClientsByIdRelationshipsOwners
    intent: List owners of an OAuth client
    question: Who owns a given OAuth client?
  phrasing_ops: 6
  slug: tidal-clients-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The comments API from TIDAL — 5 operation(s) for comments.
  name: TIDAL Comments API
  phrasing_intents:
  - id: getComments
    intent: List comments on a subject
    question: Can I list comments on an album or track?
  - id: postComments
    intent: Post a comment
    question: How do I post a comment on a track?
  - id: deleteCommentsById
    intent: Delete a comment
    question: How do I delete a comment I posted?
  - id: getCommentsById
    intent: Get a comment
    question: Can I read one comment by its ID?
  - id: patchCommentsById
    intent: Edit a comment
    question: Can I edit a comment I already posted?
  - id: getCommentsByIdRelationshipsOwnerProfiles
    intent: Get the owner profiles of a comment
    question: Who owns the profiles behind a comment?
  - id: getCommentsByIdRelationshipsOwners
    intent: Get the owners of a comment
    question: Which user accounts are the owners of a comment?
  - id: getCommentsByIdRelationshipsParentComment
    intent: Get the parent comment of a reply
    question: Which comment is a reply to?
  phrasing_ops: 8
  slug: tidal-comments-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The contentClaims API from TIDAL — 5 operation(s) for contentclaims.
  name: TIDAL Content Claims API
  phrasing_intents:
  - id: getContentClaims
    intent: List content claims
    question: Which songs or tracks have content claims filed against them?
  - id: postContentClaims
    intent: File a content claim
    question: How do I claim ownership of a track on TIDAL?
  - id: getContentClaimsById
    intent: Get a content claim
    question: Who is claiming a specific track and what is the claim status?
  - id: getContentClaimsByIdRelationshipsClaimedResource
    intent: Get the claimed resource of a claim
    question: Which track does a given content claim cover?
  - id: getContentClaimsByIdRelationshipsClaimingArtist
    intent: Get the artist claiming a track
    question: Which artist filed a given content claim?
  - id: getContentClaimsByIdRelationshipsOwners
    intent: List owners of a content claim
    question: Who owns a content claim?
  phrasing_ops: 6
  slug: tidal-contentclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The credits API from TIDAL — 4 operation(s) for credits.
  name: TIDAL Credits API
  phrasing_intents:
  - id: getCredits
    intent: List credits
    question: Which credits are available in the TIDAL catalog?
  - id: getCreditsById
    intent: Get a credit
    question: Who is credited on a particular track?
  - id: getCreditsByIdRelationshipsArtist
    intent: Get a credit's artist
    question: Which artist is credited on a track?
  - id: getCreditsByIdRelationshipsCategory
    intent: Get a credit's category
    question: What category is a credit in?
  phrasing_ops: 4
  slug: tidal-credits-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The downloads API from TIDAL — 3 operation(s) for downloads.
  name: TIDAL Downloads API
  phrasing_intents:
  - id: getDownloads
    intent: List offline downloads
    question: Which tracks have I downloaded for offline listening?
  - id: getDownloadsById
    intent: Get one offline download
    question: What are the details of a specific download?
  - id: getDownloadsByIdRelationshipsOwners
    intent: List owners of a download
    question: Who owns a particular download?
  phrasing_ops: 3
  slug: tidal-downloads-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The dspSharingLinks API from TIDAL — 2 operation(s) for dspsharinglinks.
  name: TIDAL Dsp Sharing Links API
  phrasing_intents:
  - id: getDspSharingLinks
    intent: List DSP sharing links
    question: Which tracks, albums or artists have DSP sharing links?
  - id: getDspSharingLinksByIdRelationshipsSubject
    intent: Get the subject of a DSP sharing link
    question: What track or album is a DSP sharing link attached to?
  phrasing_ops: 2
  slug: tidal-dspsharinglinks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The dynamicPages API from TIDAL — 3 operation(s) for dynamicpages.
  name: TIDAL Dynamic Pages API
  phrasing_intents:
  - id: getDynamicPages
    intent: Get personalized recommendation pages
    question: What daily mix or discovery mix is recommended for me?
  - id: getDynamicPagesByIdRelationshipsDynamicModules
    intent: Get the modules of a recommendation page
    question: Which modules make up a particular recommendation page?
  - id: getDynamicPagesByIdRelationshipsSubject
    intent: Get the subject of a recommendation page
    question: What artist or album is a recommendation page about?
  phrasing_ops: 3
  slug: tidal-dynamicpages-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The genres API from TIDAL — 2 operation(s) for genres.
  name: TIDAL Genres API
  phrasing_intents:
  - id: getGenres
    intent: Browse music genres
    question: What music genres are available on TIDAL?
  - id: getGenresById
    intent: Get a music genre
    question: What are the details of one music genre?
  phrasing_ops: 2
  slug: tidal-genres-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The installations API from TIDAL — 4 operation(s) for installations.
  name: TIDAL Installations API
  phrasing_intents:
  - id: getInstallations
    intent: List music installations
    question: Which music installations exist on my account?
  - id: postInstallations
    intent: Create a music installation
    question: How do I register a new music installation?
  - id: getInstallationsById
    intent: Get a music installation
    question: What are the details of one music installation?
  - id: deleteInstallationsByIdRelationshipsOfflineInventory
    intent: Remove items from an installation's offline library
    question: How do I remove tracks from an installation's offline library?
  - id: getInstallationsByIdRelationshipsOfflineInventory
    intent: List offline music items
    question: Which tracks, videos or albums are offline on an installation?
  - id: postInstallationsByIdRelationshipsOfflineInventory
    intent: Add items to an installation's offline library
    question: How do I add tracks to an installation's offline library?
  - id: getInstallationsByIdRelationshipsOwners
    intent: List owners of an installation
    question: Who owns a music installation?
  phrasing_ops: 7
  slug: tidal-installations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The lyrics API from TIDAL — 4 operation(s) for lyrics.
  name: TIDAL Lyrics API
  phrasing_intents:
  - id: getLyrics
    intent: Look up several lyrics
    question: Can I fetch the lyrics for several tracks in one request?
  - id: postLyrics
    intent: Add a new lyric
    question: How do I add a new lyric to the catalog?
  - id: deleteLyricsById
    intent: Delete a lyric
    question: How do I remove a lyric from the catalog?
  - id: getLyricsById
    intent: Get one lyric
    question: What are the details of a single lyric?
  - id: patchLyricsById
    intent: Update a lyric
    question: Can I fix the words of an existing lyric?
  - id: getLyricsByIdRelationshipsOwners
    intent: List a lyric's owners
    question: Who owns a given lyric?
  - id: getLyricsByIdRelationshipsTrack
    intent: Get a lyric's track
    question: Which track does a lyric belong to?
  phrasing_ops: 7
  slug: tidal-lyrics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The manualArtistClaims API from TIDAL — 1 operation(s) for manualartistclaims.
  name: TIDAL Manual Artist Claims API
  phrasing_intents:
  - id: postManualArtistClaims
    intent: Create a manual artist claim
    question: How do I manually claim an artist on TIDAL?
  phrasing_ops: 1
  slug: tidal-manualartistclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The offlineTasks API from TIDAL — 5 operation(s) for offlinetasks.
  name: TIDAL Offline Tasks API
  phrasing_intents:
  - id: getOfflineTasks
    intent: List offline tasks
    question: Which tracks are queued for offline playback on my device?
  - id: getOfflineTasksById
    intent: Get an offline task
    question: What is the status of one offline task?
  - id: patchOfflineTasksById
    intent: Update an offline task
    question: How do I change the status of an offline task?
  - id: getOfflineTasksByIdRelationshipsCollection
    intent: Get the collection of an offline task
    question: Which collection does an offline task belong to?
  - id: getOfflineTasksByIdRelationshipsItem
    intent: Get the item of an offline task
    question: Which track is an offline task for?
  - id: getOfflineTasksByIdRelationshipsOwners
    intent: List owners of an offline task
    question: Who owns an offline task?
  phrasing_ops: 6
  slug: tidal-offlinetasks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The playQueues API from TIDAL — 6 operation(s) for playqueues.
  name: TIDAL Play Queues API
  phrasing_intents:
  - id: getPlayQueues
    intent: List play queues
    question: Which play queues do I have saved?
  - id: postPlayQueues
    intent: Create a play queue
    question: How do I create a new play queue?
  - id: deletePlayQueuesById
    intent: Delete a play queue
    question: How do I delete a play queue I no longer need?
  - id: getPlayQueuesById
    intent: Get a play queue
    question: What tracks are in a specific play queue?
  - id: patchPlayQueuesById
    intent: Update a play queue
    question: Can I rename or edit an existing play queue?
  - id: getPlayQueuesByIdRelationshipsCurrent
    intent: Get the current track of a play queue
    question: Which track is currently playing in a play queue?
  - id: patchPlayQueuesByIdRelationshipsCurrent
    intent: Set the current track of a play queue
    question: How do I make a specific track the current one in a play queue?
  - id: deletePlayQueuesByIdRelationshipsFuture
    intent: Remove tracks from a play queue's future
    question: How do I remove tracks from a play queue's future list?
  phrasing_ops: 13
  slug: tidal-playqueues-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The priceConfigurations API from TIDAL — 2 operation(s) for priceconfigurations.
  name: TIDAL Price Configurations API
  phrasing_intents:
  - id: getPriceConfigurations
    intent: List price configurations
    question: Which price configurations are set up for my in-app purchases?
  - id: postPriceConfigurations
    intent: Create a price configuration
    question: How do I add a new price configuration for a product?
  - id: getPriceConfigurationsById
    intent: Get one price configuration
    question: What are the settings of a specific price configuration?
  phrasing_ops: 3
  slug: tidal-priceconfigurations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providerOwners API from TIDAL — 3 operation(s) for providerowners.
  name: TIDAL Provider Owners API
  phrasing_intents:
  - id: getProviderOwners
    intent: List provider owners
    question: Which provider owners are set up in TIDAL?
  - id: getProviderOwnersByIdRelationshipsOwners
    intent: List owners of a provider owner
    question: Who are the owners linked to a provider owner?
  - id: getProviderOwnersByIdRelationshipsProvider
    intent: Get the provider of a provider owner
    question: Which provider is a provider owner linked to?
  phrasing_ops: 3
  slug: tidal-providerowners-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providerProductInfos API from TIDAL — 3 operation(s) for providerproductinfos.
  name: TIDAL Provider Product Infos API
  phrasing_intents:
  - id: getProviderProductInfos
    intent: Look up a product by barcode
    question: Can I find a product in the catalog by its barcode?
  - id: getProviderProductInfosByIdRelationshipsProvider
    intent: Get the content provider of a product
    question: Which content provider owns a given product?
  - id: getProviderProductInfosByIdRelationshipsSubject
    intent: Get the subject of a product
    question: What subject is a product info linked to?
  phrasing_ops: 3
  slug: tidal-providerproductinfos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providers API from TIDAL — 2 operation(s) for providers.
  name: TIDAL Providers API
  phrasing_intents:
  - id: getProviders
    intent: List music providers
    question: Which music providers are available in TIDAL?
  - id: getProvidersById
    intent: Get a music provider
    question: How do I look up one music provider by ID?
  phrasing_ops: 2
  slug: tidal-providers-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The purchases API from TIDAL — 3 operation(s) for purchases.
  name: TIDAL Purchases API
  phrasing_intents:
  - id: getPurchases
    intent: List a user's purchases
    question: Which albums or tracks has a user bought?
  - id: getPurchasesByIdRelationshipsOwners
    intent: List owners of a purchase
    question: Who owns a given purchase?
  - id: getPurchasesByIdRelationshipsSubject
    intent: Get the purchased content of a purchase
    question: What album or track did a purchase buy?
  phrasing_ops: 3
  slug: tidal-purchases-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The reactions API from TIDAL — 4 operation(s) for reactions.
  name: TIDAL Reactions API
  phrasing_intents:
  - id: getReactions
    intent: List reactions on content
    question: How do I see all the reactions on an album or track?
  - id: postReactions
    intent: React to content
    question: How do I like or react to a track or playlist?
  - id: deleteReactionsById
    intent: Remove a reaction
    question: How do I undo a reaction I already posted?
  - id: getReactionsByIdRelationshipsOwnerProfiles
    intent: Get the owner profiles of a reaction
    question: Which user profiles posted a given reaction?
  - id: getReactionsByIdRelationshipsOwners
    intent: Get the owners of a reaction
    question: Who owns a particular reaction?
  phrasing_ops: 5
  slug: tidal-reactions-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The savedShares API from TIDAL — 1 operation(s) for savedshares.
  name: TIDAL Saved Shares API
  phrasing_intents:
  - id: postSavedShares
    intent: Save a social share
    question: How do I save a share I posted to TIDAL?
  phrasing_ops: 1
  slug: tidal-savedshares-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The searchHistoryEntries API from TIDAL — 2 operation(s) for searchhistoryentries.
  name: TIDAL Search History Entries API
  phrasing_intents:
  - id: getSearchHistoryEntries
    intent: List my search history
    question: What have I searched for recently?
  - id: deleteSearchHistoryEntriesById
    intent: Delete one search history entry
    question: How do I clear a single search from my history?
  phrasing_ops: 2
  slug: tidal-searchhistoryentries-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The shares API from TIDAL — 4 operation(s) for shares.
  name: TIDAL Shares API
  phrasing_intents:
  - id: getShares
    intent: List shares
    question: Which shares have been shared across TIDAL?
  - id: postShares
    intent: Create a share
    question: How do I share an album or track with a friend?
  - id: getSharesById
    intent: Get a share
    question: What are the details of one share?
  - id: getSharesByIdRelationshipsOwners
    intent: List owners of a share
    question: Who owns a given share?
  - id: getSharesByIdRelationshipsSharedResources
    intent: List resources a share points to
    question: Which album, track or playlist does a share point to?
  phrasing_ops: 5
  slug: tidal-shares-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The squareConnections API from TIDAL — 2 operation(s) for squareconnections.
  name: TIDAL Square Connections API
  phrasing_intents:
  - id: postSquareConnections
    intent: Connect a Square account
    question: How do I connect my Square account to TIDAL?
  - id: getSquareConnectionsById
    intent: Get a Square connection
    question: Which Square account is connected to my TIDAL account?
  phrasing_ops: 2
  slug: tidal-squareconnections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The stripeConnections API from TIDAL — 2 operation(s) for stripeconnections.
  name: TIDAL Stripe Connections API
  phrasing_intents:
  - id: getStripeConnections
    intent: List Stripe connections
    question: Which Stripe connections are set up for my account?
  - id: postStripeConnections
    intent: Connect a Stripe account
    question: How do I connect my Stripe account to TIDAL?
  - id: getStripeConnectionsByIdRelationshipsOwners
    intent: List owners of a Stripe connection
    question: Who owns a particular Stripe connection?
  phrasing_ops: 3
  slug: tidal-stripeconnections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The stripeDashboardLinks API from TIDAL — 2 operation(s) for stripedashboardlinks.
  name: TIDAL Stripe Dashboard Links API
  phrasing_intents:
  - id: getStripeDashboardLinks
    intent: Get Stripe dashboard links
    question: How do I get the Stripe dashboard links for my account?
  - id: getStripeDashboardLinksByIdRelationshipsOwners
    intent: Get owners of a Stripe dashboard link
    question: Who owns a particular Stripe dashboard link?
  phrasing_ops: 2
  slug: tidal-stripedashboardlinks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The temporaryUserTokens API from TIDAL — 3 operation(s) for temporaryusertokens.
  name: TIDAL Temporary User Tokens API
  phrasing_intents:
  - id: postTemporaryUserTokens
    intent: Create a temporary user token
    question: How do I get a temporary token for a user to access the music catalog?
  - id: getTemporaryUserTokensById
    intent: Get a temporary user token
    question: What are the details of a temporary user token?
  - id: getTemporaryUserTokensByIdRelationshipsOwners
    intent: List owners of a temporary user token
    question: Who owns a temporary user token?
  phrasing_ops: 3
  slug: tidal-temporaryusertokens-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The terms API from TIDAL — 2 operation(s) for terms.
  name: TIDAL Terms API
  phrasing_intents:
  - id: getTerms
    intent: List terms of service
    question: What terms of service apply in a given country?
  - id: getTermsById
    intent: Get a terms of service document
    question: How do I fetch one terms document by its id?
  phrasing_ops: 2
  slug: tidal-terms-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackFiles API from TIDAL — 1 operation(s) for trackfiles.
  name: TIDAL Track Files API
  phrasing_intents:
  - id: getTrackFilesById
    intent: Get a track file for playback
    question: How do I get the audio file for a track to play it?
  phrasing_ops: 1
  slug: tidal-trackfiles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackManifests API from TIDAL — 1 operation(s) for trackmanifests.
  name: TIDAL Track Manifests API
  phrasing_intents:
  - id: getTrackManifestsById
    intent: Get a track manifest for playback
    question: How do I get the manifest for a TIDAL track so the player can decrypt it?
  phrasing_ops: 1
  slug: tidal-trackmanifests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The tracks API from TIDAL — 20 operation(s) for tracks.
  name: TIDAL Tracks API
  phrasing_intents:
  - id: getTracks
    intent: Search tracks by ISRC or filter
    question: How do I find a track from its ISRC?
  - id: postTracks
    intent: Create a track
    question: How do I add a new track to the catalog?
  - id: deleteTracksById
    intent: Delete a track
    question: How do I remove a track from the catalog?
  - id: getTracksById
    intent: Get a track
    question: What are the details of a single track?
  - id: patchTracksById
    intent: Update a track
    question: How do I edit an existing track?
  - id: getTracksByIdRelationshipsAlbums
    intent: List albums a track belongs to
    question: Which albums is a track part of?
  - id: patchTracksByIdRelationshipsAlbums
    intent: Change a track's albums
    question: How do I add or remove albums from a track?
  - id: getTracksByIdRelationshipsArtists
    intent: List artists on a track
    question: Who are the artists credited on a track?
  phrasing_ops: 24
  slug: tidal-tracks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The tracksMetadataStatus API from TIDAL — 2 operation(s) for tracksmetadatastatus.
  name: TIDAL Tracks Metadata Status API
  phrasing_intents:
  - id: getTracksMetadataStatus
    intent: Check the metadata status of tracks
    question: Which tracks have metadata missing or incomplete?
  - id: getTracksMetadataStatusById
    intent: Get one track's metadata status
    question: Is a specific track's metadata ready?
  phrasing_ops: 2
  slug: tidal-tracksmetadatastatus-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackSourceFiles API from TIDAL — 3 operation(s) for tracksourcefiles.
  name: TIDAL Track Source Files API
  phrasing_intents:
  - id: getTrackSourceFiles
    intent: List track source files
    question: Which source files are available for a track?
  - id: postTrackSourceFiles
    intent: Upload a track source file
    question: How do I upload a master recording for a track?
  - id: getTrackSourceFilesById
    intent: Get a track source file
    question: What details are stored for one track source file?
  - id: getTrackSourceFilesByIdRelationshipsOwners
    intent: List owners of a track source file
    question: Who owns a track source file?
  phrasing_ops: 4
  slug: tidal-tracksourcefiles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackStatistics API from TIDAL — 3 operation(s) for trackstatistics.
  name: TIDAL Track Statistics API
  phrasing_intents:
  - id: getTrackStatistics
    intent: Get statistics for several tracks
    question: How do I get play counts for a list of tracks?
  - id: getTrackStatisticsById
    intent: Get statistics for one track
    question: How many plays has a specific track had?
  - id: getTrackStatisticsByIdRelationshipsOwners
    intent: List the owners of a track's statistics
    question: Who owns the statistics record for a track?
  phrasing_ops: 3
  slug: tidal-trackstatistics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The usageRules API from TIDAL — 2 operation(s) for usagerules.
  name: TIDAL Usage Rules API
  phrasing_intents:
  - id: getUsageRules
    intent: List playback usage rules
    question: Which usage rules apply to a given user or device?
  - id: postUsageRules
    intent: Create a playback usage rule
    question: How do I create a new rule that limits how users play tracks?
  - id: getUsageRulesById
    intent: Get one playback usage rule
    question: What does a particular usage rule say about playback?
  phrasing_ops: 3
  slug: tidal-usagerules-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionAlbums API from TIDAL — 3 operation(s) for usercollectionalbums.
  name: TIDAL User Collection Albums API
  phrasing_intents:
  - id: getUserCollectionAlbumsById
    intent: Get a user collection album
    question: How do I look up one saved album collection?
  - id: deleteUserCollectionAlbumsByIdRelationshipsItems
    intent: Remove items from a user collection album
    question: How do I remove tracks from a saved album collection?
  - id: getUserCollectionAlbumsByIdRelationshipsItems
    intent: List items in a user collection album
    question: What tracks or albums are in a user collection album?
  - id: postUserCollectionAlbumsByIdRelationshipsItems
    intent: Add items to a user collection album
    question: How do I add tracks to a saved album collection?
  - id: getUserCollectionAlbumsByIdRelationshipsOwners
    intent: List owners of a user collection album
    question: Who owns a saved album collection?
  phrasing_ops: 5
  slug: tidal-usercollectionalbums-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionArtists API from TIDAL — 3 operation(s) for usercollectionartists.
  name: TIDAL User Collection Artists API
  phrasing_intents:
  - id: getUserCollectionArtistsById
    intent: Get a user collection artist
    question: How do I look up one of my saved artists?
  - id: deleteUserCollectionArtistsByIdRelationshipsItems
    intent: Remove items from a user collection artist
    question: How do I remove tracks from a saved artist collection?
  - id: getUserCollectionArtistsByIdRelationshipsItems
    intent: List items in a user collection artist
    question: Which tracks or albums are in a saved artist collection?
  - id: postUserCollectionArtistsByIdRelationshipsItems
    intent: Add items to a user collection artist
    question: How do I add tracks to a saved artist collection?
  - id: getUserCollectionArtistsByIdRelationshipsOwners
    intent: List owners of a user collection artist
    question: Who owns a saved artist collection?
  phrasing_ops: 5
  slug: tidal-usercollectionartists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionFolders API from TIDAL — 4 operation(s) for usercollectionfolders.
  name: TIDAL User Collection Folders API
  phrasing_intents:
  - id: getUserCollectionFolders
    intent: List my saved collection folders
    question: Which folders have I saved in my collection?
  - id: postUserCollectionFolders
    intent: Create a collection folder
    question: How do I create a new folder in my saved collection?
  - id: deleteUserCollectionFoldersById
    intent: Delete a collection folder
    question: How do I remove a folder from my collection?
  - id: getUserCollectionFoldersById
    intent: Get one collection folder
    question: What's in a specific collection folder?
  - id: patchUserCollectionFoldersById
    intent: Rename or update a collection folder
    question: Can I rename a folder in my collection?
  - id: deleteUserCollectionFoldersByIdRelationshipsItems
    intent: Remove items from a collection folder
    question: How do I take tracks out of a folder in my collection?
  - id: getUserCollectionFoldersByIdRelationshipsItems
    intent: List the items in a collection folder
    question: What tracks or playlists are in a particular collection folder?
  - id: postUserCollectionFoldersByIdRelationshipsItems
    intent: Add items to a collection folder
    question: How do I add tracks to a folder in my collection?
  phrasing_ops: 9
  slug: tidal-usercollectionfolders-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionPlaylists API from TIDAL — 3 operation(s) for usercollectionplaylists.
  name: TIDAL User Collection Playlists API
  phrasing_intents:
  - id: getUserCollectionPlaylistsById
    intent: Get a user collection playlist
    question: How do I fetch one of my saved playlists?
  - id: deleteUserCollectionPlaylistsByIdRelationshipsItems
    intent: Remove items from a user collection playlist
    question: How do I remove tracks from a saved playlist?
  - id: getUserCollectionPlaylistsByIdRelationshipsItems
    intent: List the items in a user collection playlist
    question: What tracks are in one of my saved playlists?
  - id: postUserCollectionPlaylistsByIdRelationshipsItems
    intent: Add items to a user collection playlist
    question: How do I add tracks to one of my saved playlists?
  - id: getUserCollectionPlaylistsByIdRelationshipsOwners
    intent: List the owners of a user collection playlist
    question: Who owns a playlist in my collection?
  phrasing_ops: 5
  slug: tidal-usercollectionplaylists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollections API from TIDAL — 7 operation(s) for usercollections.
  name: TIDAL User Collections API
  phrasing_intents:
  - id: getUserCollectionsById
    intent: Get a user collection (deprecated)
    question: Can I still fetch a user collection by id with the old endpoint?
  - id: deleteUserCollectionsByIdRelationshipsAlbums
    intent: Remove an album from a saved collection
    question: How do I take an album off a user's saved collection list?
  - id: getUserCollectionsByIdRelationshipsAlbums
    intent: List albums in a user collection (deprecated)
    question: Can I still get the albums inside a user collection with the old endpoint?
  - id: postUserCollectionsByIdRelationshipsAlbums
    intent: Add albums to a user collection (deprecated)
    question: Can I still add albums to a user collection with the old endpoint?
  - id: deleteUserCollectionsByIdRelationshipsArtists
    intent: Remove artists from a saved collection
    question: How do I take artists off a user's saved collection?
  - id: getUserCollectionsByIdRelationshipsArtists
    intent: List artists in a saved collection
    question: Which artists does a user's saved collection contain?
  - id: postUserCollectionsByIdRelationshipsArtists
    intent: Add artists to a saved collection
    question: How do I add artists to a user's saved collection?
  - id: getUserCollectionsByIdRelationshipsOwners
    intent: List owners of a user collection
    question: Who owns a given user collection?
  phrasing_ops: 17
  slug: tidal-usercollections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionSaveForLaters API from TIDAL — 3 operation(s) for usercollectionsaveforlaters.
  name: TIDAL User Collection Save For Laters API
  phrasing_intents:
  - id: getUserCollectionSaveForLatersById
    intent: Get one save-for-later collection
    question: What is in one of my save-for-later collections?
  - id: deleteUserCollectionSaveForLatersByIdRelationshipsItems
    intent: Remove items from a save-for-later collection
    question: How do I remove tracks from a save-for-later list?
  - id: getUserCollectionSaveForLatersByIdRelationshipsItems
    intent: List items in a save-for-later collection
    question: Which tracks or albums are in a particular save-for-later list?
  - id: postUserCollectionSaveForLatersByIdRelationshipsItems
    intent: Add items to a save-for-later collection
    question: How do I add tracks to a save-for-later list?
  - id: getUserCollectionSaveForLatersByIdRelationshipsOwners
    intent: List owners of a save-for-later collection
    question: Who owns a given save-for-later collection?
  phrasing_ops: 5
  slug: tidal-usercollectionsaveforlaters-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionTracks API from TIDAL — 4 operation(s) for usercollectiontracks.
  name: TIDAL User Collection Tracks API
  phrasing_intents:
  - id: getUserCollectionTracks
    intent: List tracks in my saved collection
    question: Which tracks are in my saved collection?
  - id: getUserCollectionTracksById
    intent: Get a saved collection
    question: What is in a particular saved collection?
  - id: deleteUserCollectionTracksByIdRelationshipsItems
    intent: Remove tracks from a saved collection
    question: How do I remove tracks from a saved collection?
  - id: getUserCollectionTracksByIdRelationshipsItems
    intent: List the tracks in a saved collection
    question: Which tracks are inside a saved collection?
  - id: postUserCollectionTracksByIdRelationshipsItems
    intent: Add tracks to a saved collection
    question: How do I add tracks to a saved collection?
  - id: getUserCollectionTracksByIdRelationshipsOwners
    intent: List the owners of a saved collection
    question: Who owns a saved collection?
  phrasing_ops: 6
  slug: tidal-usercollectiontracks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionVideos API from TIDAL — 3 operation(s) for usercollectionvideos.
  name: TIDAL User Collection Videos API
  phrasing_intents:
  - id: getUserCollectionVideosById
    intent: Get a user collection video
    question: Can I fetch a single saved video collection?
  - id: deleteUserCollectionVideosByIdRelationshipsItems
    intent: Remove videos from a user collection video
    question: Can I remove videos from a saved video collection?
  - id: getUserCollectionVideosByIdRelationshipsItems
    intent: List items in a user collection video
    question: Which videos are in a user collection video?
  - id: postUserCollectionVideosByIdRelationshipsItems
    intent: Add videos to a user collection video
    question: How do I add videos to a saved video collection?
  - id: getUserCollectionVideosByIdRelationshipsOwners
    intent: List owners of a user collection video
    question: Who owns a user collection video?
  phrasing_ops: 5
  slug: tidal-usercollectionvideos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDailyMixes API from TIDAL — 2 operation(s) for userdailymixes.
  name: TIDAL User Daily Mixes API
  phrasing_intents:
  - id: getUserDailyMixesById
    intent: Get a user's daily mix
    question: What songs are in my daily mix?
  - id: getUserDailyMixesByIdRelationshipsItems
    intent: List the songs in a daily mix
    question: Which tracks are in a daily mix?
  phrasing_ops: 2
  slug: tidal-userdailymixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDataExportRequests API from TIDAL — 1 operation(s) for userdataexportrequests.
  name: TIDAL User Data Export Requests API
  phrasing_intents:
  - id: postUserDataExportRequests
    intent: Request a user data export
    question: How do I download all my personal data from TIDAL?
  phrasing_ops: 1
  slug: tidal-userdataexportrequests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDiscoveryMixes API from TIDAL — 2 operation(s) for userdiscoverymixes.
  name: TIDAL User Discovery Mixes API
  phrasing_intents:
  - id: getUserDiscoveryMixesById
    intent: Get a user discovery mix
    question: How do I fetch a user's personalized discovery mix?
  - id: getUserDiscoveryMixesByIdRelationshipsItems
    intent: List the tracks in a discovery mix
    question: Which tracks are in a user's discovery mix?
  phrasing_ops: 2
  slug: tidal-userdiscoverymixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userNewReleaseMixes API from TIDAL — 2 operation(s) for usernewreleasemixes.
  name: TIDAL User New Release Mixes API
  phrasing_intents:
  - id: getUserNewReleaseMixesById
    intent: Get a user's new release mix
    question: How do I fetch the new release mix a user has saved?
  - id: getUserNewReleaseMixesByIdRelationshipsItems
    intent: List songs in a user's new release mix
    question: Which tracks are in a user's new release mix?
  phrasing_ops: 2
  slug: tidal-usernewreleasemixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userOfflineMixes API from TIDAL — 2 operation(s) for userofflinemixes.
  name: TIDAL User Offline Mixes API
  phrasing_intents:
  - id: getUserOfflineMixesById
    intent: Get a user's offline mix
    question: How do I fetch one of my offline mixes by id?
  - id: getUserOfflineMixesByIdRelationshipsItems
    intent: List the tracks in an offline mix
    question: Which tracks are in a user's offline mix?
  phrasing_ops: 2
  slug: tidal-userofflinemixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The videoManifests API from TIDAL — 1 operation(s) for videomanifests.
  name: TIDAL Video Manifests API
  phrasing_intents:
  - id: getVideoManifestsById
    intent: Get a video manifest
    question: How do I get the manifest for a video to play it?
  phrasing_ops: 1
  slug: tidal-videomanifests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The videos API from TIDAL — 11 operation(s) for videos.
  name: TIDAL Videos API
  phrasing_intents:
  - id: getVideos
    intent: Search videos
    question: How do I find music videos by ISRC?
  - id: getVideosById
    intent: Get a video
    question: What are the details of one music video?
  - id: getVideosByIdRelationshipsAlbums
    intent: List albums a video is on
    question: Which albums is a given music video on?
  - id: getVideosByIdRelationshipsArtists
    intent: List artists on a video
    question: Who are the artists credited on a music video?
  - id: getVideosByIdRelationshipsCredits
    intent: Get the credits for a music video
    question: Who is credited on a music video, like director or choreographer?
  - id: getVideosByIdRelationshipsProviders
    intent: List video providers
    question: Which music video providers carry a given video?
  - id: getVideosByIdRelationshipsReplacement
    intent: Get a video's replacement
    question: Is there a replacement video for a given video?
  - id: getVideosByIdRelationshipsSimilarVideos
    intent: List similar videos
    question: What videos are similar to a given music video?
  phrasing_ops: 11
  slug: tidal-videos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The User Reports API from TIDAL — 1 operation(s) for user reports.
  name: TIDAL User Reports API
  phrasing_intents:
  - id: postUserReports
    intent: Report a user to TIDAL
    question: How do I report a user for violating TIDAL's terms?
  phrasing_ops: 1
  slug: tidal-user-reports-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: declared
  description: The Dynamic Modules API from TIDAL, for dynamic modules.
  name: TIDAL Dynamic Modules API
  phrasing_intents:
  - id: getDynamicModules
    intent: Get a user's dynamic recommendation modules
    question: What daily mixes and editorial modules does a user see on their home screen?
  - id: getDynamicModulesByIdRelationshipsItems
    intent: Get the items in a dynamic module
    question: Which tracks are in a particular daily mix?
  phrasing_ops: 2
  slug: tidal-dynamic-modules-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: declared
  description: The Search Results API from TIDAL, for search results.
  name: TIDAL Search Results API
  phrasing_intents:
  - id: getSearchResultsById
    intent: Get a search result by query
    question: What does a search result for a given query string contain?
  - id: getSearchResultsByIdRelationshipsAlbums
    intent: List albums for a search result
    question: Which albums match a search result?
  - id: getSearchResultsByIdRelationshipsArtists
    intent: List artists for a search result
    question: Which artists come up for a search query?
  - id: getSearchResultsByIdRelationshipsPlaylists
    intent: List playlists for a search result
    question: Which playlists match a search query?
  - id: getSearchResultsByIdRelationshipsTopHits
    intent: List top hits for a search result
    question: What are the top hits for a search query?
  - id: getSearchResultsByIdRelationshipsTracks
    intent: List tracks for a search result
    question: Which tracks match a search result?
  - id: getSearchResultsByIdRelationshipsVideos
    intent: List videos for a search result
    question: Which videos match a search query?
  phrasing_ops: 7
  slug: tidal-search-results-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: declared
  description: The Search Suggestions API from TIDAL, for search suggestions.
  name: TIDAL Search Suggestions API
  phrasing_intents:
  - id: getSearchSuggestionsById
    intent: Get a search suggestion by query
    question: What does a search suggestion return for a query like 'Coldplay'?
  - id: getSearchSuggestionsByIdRelationshipsDirectHits
    intent: List a suggestion's matching results
    question: Which albums and tracks match a search suggestion?
  - id: getSearchSuggestionsByIdRelationshipsHistory
    intent: List a suggestion's search history
    question: What has a user searched for before when typing a suggestion?
  phrasing_ops: 3
  slug: tidal-search-suggestions-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: declared
  description: The User Recommendations API from TIDAL, for user recommendations.
  name: TIDAL User Recommendations API
  phrasing_intents:
  - id: getUserRecommendationsById
    intent: Get a user's recommendations (deprecated)
    question: How do I fetch a user's recommendations through the deprecated userRecommendations endpoint?
  - id: getUserRecommendationsByIdRelationshipsDiscoveryMixes
    intent: Get discovery mixes from user recommendations (deprecated)
    question: How do I get a user's discovery mixes through the deprecated recommendations endpoint?
  - id: getUserRecommendationsByIdRelationshipsMyMixes
    intent: Get daily mixes from user recommendations (deprecated)
    question: How do I get a user's daily mixes through the deprecated userRecommendations endpoint?
  - id: getUserRecommendationsByIdRelationshipsNewArrivalMixes
    intent: Get new release mixes from user recommendations (deprecated)
    question: How do I get a user's new release mixes through the deprecated userRecommendations endpoint?
  - id: getUserRecommendationsByIdRelationshipsOfflineMixes
    intent: Get a user's offline mix recommendations
    question: How do I list a user's saved offline mix recommendations?
  phrasing_ops: 5
  slug: tidal-user-recommendations-api
arazzos:
- description: Read an album, enumerate its items, then resolve the first track and its artist.
  name: TIDAL Album Tracklist Explorer
  slug: tidal-album-tracklist-workflow
- description: Resolve an artist, then walk their albums, top tracks, and similar artists.
  name: TIDAL Artist Discography Explorer
  slug: tidal-artist-discography-workflow
- description: Read the user's saved tracks, then enrich the first track with its catalog detail.
  name: TIDAL Browse Collection Tracks
  slug: tidal-browse-collection-tracks-workflow
- description: Create a new playlist, then add a track to its items relationship.
  name: TIDAL Create Playlist and Add Tracks
  slug: tidal-create-playlist-and-add-tracks-workflow
- description: Read the user's discovery mix, enumerate its items, then resolve the first track.
  name: TIDAL Discovery Mix Tracks
  slug: tidal-discovery-mix-tracks-workflow
- description: Search for a track, confirm it, then add it to the user's collection.
  name: TIDAL Search and Save Track to Collection
  slug: tidal-search-and-save-track-to-collection-workflow
- description: Run a catalog search, pick a matching track, then resolve that track and its album.
  name: TIDAL Search to Track and Album
  slug: tidal-search-to-track-album-workflow
- description: Resolve a track by ISRC, confirm it, then fetch its playback manifest.
  name: TIDAL Track Playback Manifest
  slug: tidal-track-playback-manifest-workflow
- description: Read a music video, resolve its artist, and surface similar videos.
  name: TIDAL Video Explorer
  slug: tidal-video-explorer-workflow
artifact_total: 205
collections:
- collection_type: postman
  name: TIDAL Catalog API
  slug: postman-tidal-catalog-api
- collection_type: postman
  name: TIDAL Claims API
  slug: postman-tidal-claims-api
- collection_type: postman
  name: TIDAL Commerce API
  slug: postman-tidal-commerce-api
- collection_type: postman
  name: TIDAL Playback API
  slug: postman-tidal-playback-api
- collection_type: postman
  name: TIDAL Playlists API
  slug: postman-tidal-playlists-api
- collection_type: postman
  name: TIDAL Recommendations API
  slug: postman-tidal-recommendations-api
- collection_type: postman
  name: TIDAL Search API
  slug: postman-tidal-search-api
- collection_type: postman
  name: TIDAL Social API
  slug: postman-tidal-social-api
- collection_type: postman
  name: TIDAL User Collections API
  slug: postman-tidal-user-collections-api
- collection_type: postman
  name: TIDAL Users API
  slug: postman-tidal-users-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms API
  slug: open-tidal-acceptedterms-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms albums API
  slug: open-tidal-albums-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms albumStatistics API
  slug: open-tidal-albumstatistics-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms appreciations API
  slug: open-tidal-appreciations-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms artistBiographies API
  slug: open-tidal-artistbiographies-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms artistClaims API
  slug: open-tidal-artistclaims-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms artistRoles API
  slug: open-tidal-artistroles-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms artists API
  slug: open-tidal-artists-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms artworks API
  slug: open-tidal-artworks-api
- collection_type: open
  name: TIDAL Catalog API
  slug: open-tidal-catalog-api
- collection_type: open
  name: TIDAL Claims API
  slug: open-tidal-claims-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms clients API
  slug: open-tidal-clients-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms comments API
  slug: open-tidal-comments-api
- collection_type: open
  name: TIDAL Commerce API
  slug: open-tidal-commerce-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms contentClaims API
  slug: open-tidal-contentclaims-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms credits API
  slug: open-tidal-credits-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms downloads API
  slug: open-tidal-downloads-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms dspSharingLinks API
  slug: open-tidal-dspsharinglinks-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms dynamicModules API
  slug: open-tidal-dynamicmodules-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms dynamicPages API
  slug: open-tidal-dynamicpages-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms genres API
  slug: open-tidal-genres-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms installations API
  slug: open-tidal-installations-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms lyrics API
  slug: open-tidal-lyrics-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms manualArtistClaims API
  slug: open-tidal-manualartistclaims-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms offlineTasks API
  slug: open-tidal-offlinetasks-api
- collection_type: open
  name: TIDAL Playback API
  slug: open-tidal-playback-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms playlists API
  slug: open-tidal-playlists-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms playQueues API
  slug: open-tidal-playqueues-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms priceConfigurations API
  slug: open-tidal-priceconfigurations-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms providerOwners API
  slug: open-tidal-providerowners-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms providerProductInfos API
  slug: open-tidal-providerproductinfos-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms providers API
  slug: open-tidal-providers-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms purchases API
  slug: open-tidal-purchases-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms reactions API
  slug: open-tidal-reactions-api
- collection_type: open
  name: TIDAL Recommendations API
  slug: open-tidal-recommendations-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms savedShares API
  slug: open-tidal-savedshares-api
- collection_type: open
  name: TIDAL Search API
  slug: open-tidal-search-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms searchHistoryEntries API
  slug: open-tidal-searchhistoryentries-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms searchResults API
  slug: open-tidal-searchresults-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms searchSuggestions API
  slug: open-tidal-searchsuggestions-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms shares API
  slug: open-tidal-shares-api
- collection_type: open
  name: TIDAL Social API
  slug: open-tidal-social-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms squareConnections API
  slug: open-tidal-squareconnections-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms stripeConnections API
  slug: open-tidal-stripeconnections-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms stripeDashboardLinks API
  slug: open-tidal-stripedashboardlinks-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms temporaryUserTokens API
  slug: open-tidal-temporaryusertokens-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms terms API
  slug: open-tidal-terms-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms trackFiles API
  slug: open-tidal-trackfiles-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms trackManifests API
  slug: open-tidal-trackmanifests-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms tracks API
  slug: open-tidal-tracks-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms tracksMetadataStatus API
  slug: open-tidal-tracksmetadatastatus-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms trackSourceFiles API
  slug: open-tidal-tracksourcefiles-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms trackStatistics API
  slug: open-tidal-trackstatistics-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms usageRules API
  slug: open-tidal-usagerules-api
- collection_type: open
  name: TIDAL User Collections API
  slug: open-tidal-user-collections-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionAlbums API
  slug: open-tidal-usercollectionalbums-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionArtists API
  slug: open-tidal-usercollectionartists-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionFolders API
  slug: open-tidal-usercollectionfolders-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionPlaylists API
  slug: open-tidal-usercollectionplaylists-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollections API
  slug: open-tidal-usercollections-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionSaveForLaters API
  slug: open-tidal-usercollectionsaveforlaters-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionTracks API
  slug: open-tidal-usercollectiontracks-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userCollectionVideos API
  slug: open-tidal-usercollectionvideos-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userDailyMixes API
  slug: open-tidal-userdailymixes-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userDataExportRequests API
  slug: open-tidal-userdataexportrequests-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userDiscoveryMixes API
  slug: open-tidal-userdiscoverymixes-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userNewReleaseMixes API
  slug: open-tidal-usernewreleasemixes-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userOfflineMixes API
  slug: open-tidal-userofflinemixes-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userRecommendations API
  slug: open-tidal-userrecommendations-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms userReports API
  slug: open-tidal-userreports-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms users API
  slug: open-tidal-users-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms videoManifests API
  slug: open-tidal-videomanifests-api
- collection_type: open
  name: TIDAL Catalog acceptedTerms videos API
  slug: open-tidal-videos-api
common:
- group: build
  href: https://artifacts.apis.io/tidal/packages/tidal-packages.yml
  title: ''
  type: Packages
  url: packages/tidal-packages.yml
- group: design
  href: https://artifacts.apis.io/tidal/conventions/tidal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tidal-conventions.yml
- group: design
  href: https://artifacts.apis.io/tidal/conventions/tidal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tidal-conventions.yml
- group: design
  href: https://artifacts.apis.io/tidal/rules/tidal-rules.yml
  title: ''
  type: Spectral
  url: rules/tidal-rules.yml
- group: design
  href: https://artifacts.apis.io/tidal/rules/tidal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tidal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tidal/vocabulary/tidal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tidal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tidal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tidal/data-model/tidal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tidal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tidal/security/tidal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tidal-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tidal/errors/tidal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tidal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tidal/conformance/tidal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tidal-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tidal/well-known/tidal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tidal-security.txt
- group: agent
  href: https://artifacts.apis.io/tidal/well-known/tidal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tidal-well-known.yml
- group: other
  href: https://artifacts.apis.io/tidal/hosts/tidal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tidal-hosts.yml
- group: build
  href: https://artifacts.apis.io/tidal/integrations/tidal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tidal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tidal/vendors/tidal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tidal-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://tidal.com
- group: other
  href: https://artifacts.apis.io/tidal/capabilities/tidal-capability-edges.yml
  title: TIDAL Business Capability Map
  type: CapabilityMap
  url: capabilities/tidal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tidal/agentic-access/tidal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tidal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tidal/security/tidal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tidal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tidal/security/tidal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tidal/authentication/tidal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tidal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tidal/scopes/tidal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tidal-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tidal/overview
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-album-tracklist-workflow.yml
  title: TIDAL Album Tracklist Explorer
  type: Arazzo
  url: arazzo/tidal-album-tracklist-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-artist-discography-workflow.yml
  title: TIDAL Artist Discography Explorer
  type: Arazzo
  url: arazzo/tidal-artist-discography-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-browse-collection-tracks-workflow.yml
  title: TIDAL Browse Collection Tracks
  type: Arazzo
  url: arazzo/tidal-browse-collection-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-create-playlist-and-add-tracks-workflow.yml
  title: TIDAL Create Playlist and Add Tracks
  type: Arazzo
  url: arazzo/tidal-create-playlist-and-add-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-discovery-mix-tracks-workflow.yml
  title: TIDAL Discovery Mix Tracks
  type: Arazzo
  url: arazzo/tidal-discovery-mix-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-search-and-save-track-to-collection-workflow.yml
  title: TIDAL Search and Save Track to Collection
  type: Arazzo
  url: arazzo/tidal-search-and-save-track-to-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-search-to-track-album-workflow.yml
  title: TIDAL Search to Track and Album
  type: Arazzo
  url: arazzo/tidal-search-to-track-album-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-track-playback-manifest-workflow.yml
  title: TIDAL Track Playback Manifest
  type: Arazzo
  url: arazzo/tidal-track-playback-manifest-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-video-explorer-workflow.yml
  title: TIDAL Video Explorer
  type: Arazzo
  url: arazzo/tidal-video-explorer-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://tidal.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://tidal-music.github.io/tidal-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tidal.com/documentation/api-sdk/api-sdk-quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://developer.tidal.com/documentation/api-sdk/api-sdk-authorization
- group: start
  title: ''
  type: Signup
  url: https://developer.tidal.com/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.tidal.com/documentation/guidelines/guidelines-developer-terms
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com/documentation/guidelines-developer-guidelines-2_0
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com/documentation/guidelines/guidelines-design-guidelines
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com/documentation/api-sdk/api-sdk-manage-apps
- group: company
  title: ''
  type: Blog
  url: https://developer.tidal.com/blog
- group: company
  title: ''
  type: Blog
  url: https://tidal.com/magazine
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tidal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tidal.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tidal.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tidal-music
- group: build
  title: TIDAL SDK for Web (TypeScript)
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-web
- group: build
  title: TIDAL SDK for iOS (Swift)
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-ios
- group: build
  title: TIDAL SDK for Android (Kotlin)
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-android
- group: build
  title: TIDAL SDK (overview)
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk
- group: build
  title: TIDAL Embed Player
  type: Tools
  url: https://github.com/tidal-music/embed-player
- group: build
  title: TIDAL Algorithmic Mixes (Python)
  type: Tools
  url: https://github.com/tidal-music/tidal-algorithmic-mixes
- group: build
  title: networktime (SNTP client, Kotlin Multiplatform)
  type: Tools
  url: https://github.com/tidal-music/networktime
- group: build
  title: OpenAPI Generator (TIDAL fork)
  type: Tools
  url: https://github.com/tidal-music/openapi-generator
- group: build
  title: TIDAL ESLint Config
  type: Tools
  url: https://github.com/tidal-music/eslint-config-tidal
- group: operate
  title: TIDAL Developer Discussions
  type: Forums
  url: https://github.com/tidal-music/discussions
- group: docs
  title: Open source at TIDAL
  type: Documentation
  url: https://developer.tidal.com/documentation/open-source
- group: commercial
  title: Plans
  type: Plans
  url: https://tidal.com/pricing
- group: commercial
  href: https://artifacts.apis.io/tidal/plans/tidal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tidal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tidal/rate-limits/tidal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tidal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tidal/finops/tidal-finops.yml
  title: ''
  type: FinOps
  url: finops/tidal-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Tidal's public website provides only marketing pages and no developer API documentation.
  evidence:
  - status: 200
    url: https://tidal.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-05-25'
description: TIDAL is a high-fidelity music streaming service owned by Block (Square's parent, acquired 2021) offering HiRes Lossless FLAC audio up to 192 kHz / 24-bit and Dolby Atmos Music across a 100M+ track catalog. TIDAL's developer platform exposes a unified JSON:API web API at openapi.tidal.com/v2 covering catalog metadata, personalized recommendations, playlists, user collections, playback manifests, search, social features, creator commerce, and artist claims. Playback bytes are restricted to the official TIDAL Player SDK for Web, iOS, and Android. All APIs use OAuth 2.0 — Authorization Code with PKCE for user-context flows and Client Credentials for server-to-server use. TIDAL also operates the TIDAL Embed Player and the open-source tidal-music GitHub organization.
examples:
- key_count: 3
  name: TIDAL Create Playlist Example
  slug: tidal-create-playlist-example
- key_count: 2
  name: TIDAL Get Album Example
  slug: tidal-get-album-example
- key_count: 2
  name: TIDAL Search Example
  slug: tidal-search-example
- key_count: 2
  name: TIDAL Track Manifest Example
  slug: tidal-track-manifest-example
features:
- JSON:API-compliant catalog spanning albums, artists, tracks, videos, genres, lyrics, credits, and artwork
- HiRes Lossless audio (FLAC up to 192 kHz / 24-bit) and Dolby Atmos Music for premium tiers
- 100M+ track catalog with high-quality metadata, credits, and lyrics
- Personalized Daily Mixes, Discovery Mix, New Release Mix, and Offline Mix recommendations
- User Collections (My Collection) — albums, artists, playlists, tracks, videos, folders, save-for-later
- Playback via signed track and video manifests (HLS / DASH) restricted to the TIDAL Player SDK
- Search with personalized results, type-ahead suggestions, and per-user search history
- Social surface — shares, comments, reactions, appreciations, and DSP sharing deep-links
- Creator commerce — direct fan purchases, artist price configurations, Stripe and Square connections
- Artist platform — artist claims, content claims, and manual artist verification workflows
- OAuth 2.0 Authorization Code with PKCE (user-context) and Client Credentials (server-to-server)
- Granular OAuth scopes — collection.read/write, playlists.read/write, playback, recommendations.read, search.read/write, user.read, entitlements.read
- Official SDKs for Web (TypeScript), iOS (Swift), and Android (Kotlin)
- Embed Player for in-page TIDAL playback on third-party sites
- Open-source algorithmic mixes (Python) and OpenAPI generator fork
- JSON:API features — cursor pagination, sparse fieldsets, sort, filter, compound documents via `include`
- Single canonical OpenAPI spec aggregating 240+ paths and 320+ operations published at developer.tidal.com
finops:
- has_sources: true
  method: generated
  name: TIDAL Finops
  primary_unit: user
  service_category: Media and Entertainment
  slug: tidal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tidal.png
json_schemas:
- name: TIDAL Album
  property_count: 5
  slug: tidal-album
- name: TIDAL Artist
  property_count: 4
  slug: tidal-artist
- name: DynamicModules_Multi_Relationship_Data_Document
  property_count: 3
  slug: tidal-dynamic-modules-multi-relationship-data-document
- name: DynamicModules_Multi_Resource_Data_Document
  property_count: 3
  slug: tidal-dynamic-modules-multi-resource-data-document
- name: TIDAL Playlist
  property_count: 4
  slug: tidal-playlist
- name: SearchResults_Multi_Relationship_Data_Document
  property_count: 3
  slug: tidal-search-results-multi-relationship-data-document
- name: SearchResults_Single_Resource_Data_Document
  property_count: 3
  slug: tidal-search-results-single-resource-data-document
- name: SearchSuggestions_Multi_Relationship_Data_Document
  property_count: 3
  slug: tidal-search-suggestions-multi-relationship-data-document
- name: SearchSuggestions_Single_Resource_Data_Document
  property_count: 3
  slug: tidal-search-suggestions-single-resource-data-document
- name: TIDAL Track
  property_count: 4
  slug: tidal-track
- name: UserRecommendations_Multi_Relationship_Data_Document
  property_count: 3
  slug: tidal-user-recommendations-multi-relationship-data-document
- name: UserRecommendations_Single_Resource_Data_Document
  property_count: 3
  slug: tidal-user-recommendations-single-resource-data-document
- name: TIDAL User
  property_count: 4
  slug: tidal-user
jsonld:
- class_count: 0
  name: Tidal Context
  property_count: 18
  slug: tidal-context
layout: provider
modified: '2026-09-16'
name: TIDAL
nav: Providers
network: true
overview: 'TIDAL publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Playlists API, Users API, Accepted Terms API, and 62 more. Tagged areas include Music, Streaming, Hi-Fi, HiRes Lossless, and Audio.


  The TIDAL catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TIDAL''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, engineering blog, tooling, and 58 more developer resources.'
plans:
- name: TIDAL Plans Pricing
  plan_count: 6
  slug: tidal-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: TIDAL Rate Limits
  slug: tidal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TIDAL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tidal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends:
  - '@stoplight/spectral:oas'
  name: TIDAL API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: tidal-rules
scopes:
- name: TIDAL Scopes
  scope_count: 12
  slug: tidal-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 28.0
    contract_quality: 69.2
    developer_ergonomics: 49.3
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tidal/tidal-2026-06-20T195337.png
security:
- kind: authentication
  name: TIDAL Authentication
  slug: tidal-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: TIDAL Domain Security
  slug: tidal-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TIDAL Vulnerability Disclosure
  slug: tidal-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: tidal-create-share
  slug: tidal-create-share
  url: https://artifacts.apis.io/tidal/skills/tidal-create-share.md
- name: tidal-square-connections-create-and-retrieve
  slug: tidal-square-connections-create-and-retrieve
  url: https://artifacts.apis.io/tidal/skills/tidal-square-connections-create-and-retrieve.md
- name: tidal-stripe-connections-create-and-list
  slug: tidal-stripe-connections-create-and-list
  url: https://artifacts.apis.io/tidal/skills/tidal-stripe-connections-create-and-list.md
slug: tidal
tags:
- Music
- Streaming
- Hi-Fi
- HiRes Lossless
- Audio
- Block
- Square
website: https://tidal.com
---
