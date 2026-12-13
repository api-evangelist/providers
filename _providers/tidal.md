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
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-12'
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
  slug: tidal-playlists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: User account management surface. Read user profile and country, manage accepted terms, list registered installations and clients, submit user reports, and request data exports for GDPR/CCPA compliance
  name: TIDAL Users API
  slug: tidal-users-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The acceptedTerms API from TIDAL — 3 operation(s) for acceptedterms.
  name: TIDAL Accepted Terms API
  slug: tidal-acceptedterms-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The albums API from TIDAL — 15 operation(s) for albums.
  name: TIDAL Albums API
  slug: tidal-albums-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The albumStatistics API from TIDAL — 3 operation(s) for albumstatistics.
  name: TIDAL Album Statistics API
  slug: tidal-albumstatistics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The appreciations API from TIDAL — 1 operation(s) for appreciations.
  name: TIDAL Appreciations API
  slug: tidal-appreciations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistBiographies API from TIDAL — 3 operation(s) for artistbiographies.
  name: TIDAL Artist Biographies API
  slug: tidal-artistbiographies-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistClaims API from TIDAL — 5 operation(s) for artistclaims.
  name: TIDAL Artist Claims API
  slug: tidal-artistclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artistRoles API from TIDAL — 2 operation(s) for artistroles.
  name: TIDAL Artist Roles API
  slug: tidal-artistroles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artists API from TIDAL — 14 operation(s) for artists.
  name: TIDAL Artists API
  slug: tidal-artists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The artworks API from TIDAL — 3 operation(s) for artworks.
  name: TIDAL Artworks API
  slug: tidal-artworks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The clients API from TIDAL — 3 operation(s) for clients.
  name: TIDAL Clients API
  slug: tidal-clients-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The comments API from TIDAL — 5 operation(s) for comments.
  name: TIDAL Comments API
  slug: tidal-comments-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The contentClaims API from TIDAL — 5 operation(s) for contentclaims.
  name: TIDAL Content Claims API
  slug: tidal-contentclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The credits API from TIDAL — 4 operation(s) for credits.
  name: TIDAL Credits API
  slug: tidal-credits-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The downloads API from TIDAL — 3 operation(s) for downloads.
  name: TIDAL Downloads API
  slug: tidal-downloads-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The dspSharingLinks API from TIDAL — 2 operation(s) for dspsharinglinks.
  name: TIDAL Dsp Sharing Links API
  slug: tidal-dspsharinglinks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The dynamicPages API from TIDAL — 3 operation(s) for dynamicpages.
  name: TIDAL Dynamic Pages API
  slug: tidal-dynamicpages-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The genres API from TIDAL — 2 operation(s) for genres.
  name: TIDAL Genres API
  slug: tidal-genres-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The installations API from TIDAL — 4 operation(s) for installations.
  name: TIDAL Installations API
  slug: tidal-installations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The lyrics API from TIDAL — 4 operation(s) for lyrics.
  name: TIDAL Lyrics API
  slug: tidal-lyrics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The manualArtistClaims API from TIDAL — 1 operation(s) for manualartistclaims.
  name: TIDAL Manual Artist Claims API
  slug: tidal-manualartistclaims-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The offlineTasks API from TIDAL — 5 operation(s) for offlinetasks.
  name: TIDAL Offline Tasks API
  slug: tidal-offlinetasks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The playQueues API from TIDAL — 6 operation(s) for playqueues.
  name: TIDAL Play Queues API
  slug: tidal-playqueues-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The priceConfigurations API from TIDAL — 2 operation(s) for priceconfigurations.
  name: TIDAL Price Configurations API
  slug: tidal-priceconfigurations-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providerOwners API from TIDAL — 3 operation(s) for providerowners.
  name: TIDAL Provider Owners API
  slug: tidal-providerowners-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providerProductInfos API from TIDAL — 3 operation(s) for providerproductinfos.
  name: TIDAL Provider Product Infos API
  slug: tidal-providerproductinfos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The providers API from TIDAL — 2 operation(s) for providers.
  name: TIDAL Providers API
  slug: tidal-providers-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The purchases API from TIDAL — 3 operation(s) for purchases.
  name: TIDAL Purchases API
  slug: tidal-purchases-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The reactions API from TIDAL — 4 operation(s) for reactions.
  name: TIDAL Reactions API
  slug: tidal-reactions-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The savedShares API from TIDAL — 1 operation(s) for savedshares.
  name: TIDAL Saved Shares API
  slug: tidal-savedshares-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The searchHistoryEntries API from TIDAL — 2 operation(s) for searchhistoryentries.
  name: TIDAL Search History Entries API
  slug: tidal-searchhistoryentries-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The shares API from TIDAL — 4 operation(s) for shares.
  name: TIDAL Shares API
  slug: tidal-shares-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The squareConnections API from TIDAL — 2 operation(s) for squareconnections.
  name: TIDAL Square Connections API
  slug: tidal-squareconnections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The stripeConnections API from TIDAL — 2 operation(s) for stripeconnections.
  name: TIDAL Stripe Connections API
  slug: tidal-stripeconnections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The stripeDashboardLinks API from TIDAL — 2 operation(s) for stripedashboardlinks.
  name: TIDAL Stripe Dashboard Links API
  slug: tidal-stripedashboardlinks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The temporaryUserTokens API from TIDAL — 3 operation(s) for temporaryusertokens.
  name: TIDAL Temporary User Tokens API
  slug: tidal-temporaryusertokens-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The terms API from TIDAL — 2 operation(s) for terms.
  name: TIDAL Terms API
  slug: tidal-terms-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackFiles API from TIDAL — 1 operation(s) for trackfiles.
  name: TIDAL Track Files API
  slug: tidal-trackfiles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackManifests API from TIDAL — 1 operation(s) for trackmanifests.
  name: TIDAL Track Manifests API
  slug: tidal-trackmanifests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The tracks API from TIDAL — 20 operation(s) for tracks.
  name: TIDAL Tracks API
  slug: tidal-tracks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The tracksMetadataStatus API from TIDAL — 2 operation(s) for tracksmetadatastatus.
  name: TIDAL Tracks Metadata Status API
  slug: tidal-tracksmetadatastatus-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackSourceFiles API from TIDAL — 3 operation(s) for tracksourcefiles.
  name: TIDAL Track Source Files API
  slug: tidal-tracksourcefiles-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The trackStatistics API from TIDAL — 3 operation(s) for trackstatistics.
  name: TIDAL Track Statistics API
  slug: tidal-trackstatistics-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The usageRules API from TIDAL — 2 operation(s) for usagerules.
  name: TIDAL Usage Rules API
  slug: tidal-usagerules-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionAlbums API from TIDAL — 3 operation(s) for usercollectionalbums.
  name: TIDAL User Collection Albums API
  slug: tidal-usercollectionalbums-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionArtists API from TIDAL — 3 operation(s) for usercollectionartists.
  name: TIDAL User Collection Artists API
  slug: tidal-usercollectionartists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionFolders API from TIDAL — 4 operation(s) for usercollectionfolders.
  name: TIDAL User Collection Folders API
  slug: tidal-usercollectionfolders-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionPlaylists API from TIDAL — 3 operation(s) for usercollectionplaylists.
  name: TIDAL User Collection Playlists API
  slug: tidal-usercollectionplaylists-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollections API from TIDAL — 7 operation(s) for usercollections.
  name: TIDAL User Collections API
  slug: tidal-usercollections-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionSaveForLaters API from TIDAL — 3 operation(s) for usercollectionsaveforlaters.
  name: TIDAL User Collection Save For Laters API
  slug: tidal-usercollectionsaveforlaters-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionTracks API from TIDAL — 4 operation(s) for usercollectiontracks.
  name: TIDAL User Collection Tracks API
  slug: tidal-usercollectiontracks-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userCollectionVideos API from TIDAL — 3 operation(s) for usercollectionvideos.
  name: TIDAL User Collection Videos API
  slug: tidal-usercollectionvideos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDailyMixes API from TIDAL — 2 operation(s) for userdailymixes.
  name: TIDAL User Daily Mixes API
  slug: tidal-userdailymixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDataExportRequests API from TIDAL — 1 operation(s) for userdataexportrequests.
  name: TIDAL User Data Export Requests API
  slug: tidal-userdataexportrequests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userDiscoveryMixes API from TIDAL — 2 operation(s) for userdiscoverymixes.
  name: TIDAL User Discovery Mixes API
  slug: tidal-userdiscoverymixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userNewReleaseMixes API from TIDAL — 2 operation(s) for usernewreleasemixes.
  name: TIDAL User New Release Mixes API
  slug: tidal-usernewreleasemixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The userOfflineMixes API from TIDAL — 2 operation(s) for userofflinemixes.
  name: TIDAL User Offline Mixes API
  slug: tidal-userofflinemixes-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The videoManifests API from TIDAL — 1 operation(s) for videomanifests.
  name: TIDAL Video Manifests API
  slug: tidal-videomanifests-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The videos API from TIDAL — 11 operation(s) for videos.
  name: TIDAL Videos API
  slug: tidal-videos-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The User Reports API from TIDAL — 1 operation(s) for user reports.
  name: TIDAL User Reports API
  slug: tidal-user-reports-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The Dynamic Modules API from TIDAL — 2 operation(s) for dynamic modules.
  name: TIDAL Dynamic Modules API
  slug: tidal-dynamic-modules-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The Search Results API from TIDAL — 7 operation(s) for search results.
  name: TIDAL Search Results API
  slug: tidal-search-results-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The Search Suggestions API from TIDAL — 3 operation(s) for search suggestions.
  name: TIDAL Search Suggestions API
  slug: tidal-search-suggestions-api
- baseURL: https://openapi.tidal.com/v2
  baseurl_source: spec
  description: The User Recommendations API from TIDAL — 5 operation(s) for user recommendations.
  name: TIDAL User Recommendations API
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
artifact_total: 194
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
- group: company
  title: ''
  type: Website
  url: https://tidal.com
- group: other
  href: https://artifacts.apis.io/tidal/capabilities/tidal-capability-edges.yml
  title: ''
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
  title: ''
  type: Arazzo
  url: arazzo/tidal-album-tracklist-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-artist-discography-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-artist-discography-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-browse-collection-tracks-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-browse-collection-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-create-playlist-and-add-tracks-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-create-playlist-and-add-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-discovery-mix-tracks-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-discovery-mix-tracks-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-search-and-save-track-to-collection-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-search-and-save-track-to-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-search-to-track-album-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-search-to-track-album-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-track-playback-manifest-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/tidal-track-playback-manifest-workflow.yml
- group: design
  href: https://artifacts.apis.io/tidal/arazzo/tidal-video-explorer-workflow.yml
  title: ''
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
  title: ''
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-web
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-ios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tidal-music/tidal-sdk
- group: build
  title: ''
  type: Tools
  url: https://github.com/tidal-music/embed-player
- group: build
  title: ''
  type: Tools
  url: https://github.com/tidal-music/tidal-algorithmic-mixes
- group: build
  title: ''
  type: Tools
  url: https://github.com/tidal-music/networktime
- group: build
  title: ''
  type: Tools
  url: https://github.com/tidal-music/openapi-generator
- group: build
  title: ''
  type: Tools
  url: https://github.com/tidal-music/eslint-config-tidal
- group: operate
  title: ''
  type: Forums
  url: https://github.com/tidal-music/discussions
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tidal.com/documentation/open-source
- group: commercial
  title: ''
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
- name: TIDAL Playlist
  property_count: 4
  slug: tidal-playlist
- name: TIDAL Track
  property_count: 4
  slug: tidal-track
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


  TIDAL''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, engineering blog, tooling, and 42 more developer resources.'
plans:
- name: TIDAL Plans Pricing
  plan_count: 6
  slug: tidal-plans-pricing
random_paper: 22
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
  composite: 48.1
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
    base: 45.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.3
    catalog_earned_first_party: 0.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 68.7
    developer_ergonomics: 43.0
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 65
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
