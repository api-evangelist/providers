---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 130
  human_in_the_loop: 9
  name: Plex Agentic Access
  operation_count: 258
  slug: plex-agentic-access
  summary_line: 258 operations · 130 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: 'The plex.tv cloud API that issues and refreshes the credentials every Plex Media Server call depends on: PIN-based device linking, JWK public-key registration, nonce issuance, device-JWT exchange for '
  name: Plex Account and Authentication API
  slug: plex-account-api
- description: A first-party remote Model Context Protocol server operated by Plex at https://plex.tv/internal/mcp. It advertises RFC 9728 protected-resource metadata, RFC 8414 authorization-server metadata and Open
  name: Plex MCP Server
  slug: plex-mcp-server
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Activities provide a way to monitor and control asynchronous operations on the server. In order to receive real-time updates for activities, a client would normally subscribe via either EventSource or
  name: Plex Activities API
  phrasing_intents:
  - id: activitiesGetSlash
    intent: List all activities on the server
    question: What is currently playing on the server right now?
  - id: activitiesDeleteActivity
    intent: Cancel a running activity
    question: How do I stop a playback that is still running?
  phrasing_ops: 2
  slug: plex-activities-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: 'The butler is responsible for running periodic tasks. Some tasks run daily, others every few days, and some weekly. These includes database maintenance, metadata updating, thumbnail generation, media '
  name: Plex Butler API
  phrasing_intents:
  - id: butlerGetSlash
    intent: List Butler tasks and their schedules
    question: Which Butler tasks are scheduled and when do they run?
  - id: butlerPostSlash
    intent: Start all Butler tasks now
    question: Can I kick off all Butler tasks manually?
  - id: butlerDeleteSlash
    intent: Stop and clear all Butler tasks
    question: How do I stop every running Butler task and clear the queue?
  - id: butlerPostTask
    intent: Start one Butler task
    question: Can I start a single Butler task by name?
  - id: butlerDeleteTask
    intent: Stop or clear one Butler task
    question: How do I stop a Butler task that is already running?
  phrasing_ops: 5
  slug: plex-butler-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The Collections API from Plex — 1 operation(s) for collections.
  name: Plex Collections API
  phrasing_intents:
  - id: libraryCollectionPostSlash
    intent: Create a collection in a library
    question: How do I create a collection of movies in a library?
  phrasing_ops: 1
  slug: plex-collections-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The actual content of the media provider
  name: Plex Content API
  phrasing_intents:
  - id: libraryCollectionCollectionGetComposite
    intent: Get a collection's composite image
    question: How do I get the cover image a smart collection builds from its items?
  - id: libraryCollectionCollectionGetItems
    intent: List the items in a collection
    question: Which items are in a particular smart collection?
  - id: libraryMetadataGetSlash
    intent: Get metadata for library items
    question: How do I look up one or more library items by their IDs?
  - id: librarySectionGetAll
    intent: List items in a library section
    question: How do I list every item in a library section?
  - id: librarySectionGetAllLeaves
    intent: List leaves in a section
    question: How do I get every episode in a show section?
  - id: librarySectionGetArts
    intent: Get artwork for a library section
    question: How do I get the artwork of a library section?
  - id: librarySectionGetAlbums
    intent: List albums in a music section
    question: How do I list all albums in a music library section?
  - id: librarySectionGetCategories
    intent: List categories in a library section
    question: How do I see the categories a library section is split into?
  phrasing_ops: 13
  slug: plex-content-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Media grabbers provide ways for media to be obtained for a given protocol. The simplest ones are `stream` and `download`. More complex grabbers can have associated devices Network tuners can present t
  name: Plex Devices API
  phrasing_intents:
  - id: mediaGrabberGetSlash
    intent: List grabbers
    question: Which grabbers are available to my media server?
  - id: mediaGrabberGetDevices
    intent: List devices
    question: Which devices are present on my server?
  - id: mediaGrabberPostDevices
    intent: Add a device to a grabber
    question: How do I add a new device to an existing grabber?
  - id: mediaGrabberPostDeviceDiscover
    intent: Tell grabbers to discover devices
    question: How do I trigger grabbers to discover new devices?
  - id: mediaGrabberDevicesDeviceGetSlash
    intent: Get a device's details
    question: What are the details of a specific device?
  - id: mediaGrabberDevicesDeviceDeleteSlash
    intent: Remove a device
    question: How do I remove a device and its channel mappings?
  - id: mediaGrabberDevicesDevicePutSlash
    intent: Enable or disable a device
    question: How do I turn a device on or off?
  - id: mediaGrabberDevicesDevicePutChannelmap
    intent: Set a device's channel mapping
    question: How do I map a device's channels to lineup VCNs?
  phrasing_ops: 13
  slug: plex-devices-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The Download Queue API from Plex — 8 operation(s) for download queue.
  name: Plex Download Queue API
  phrasing_intents:
  - id: downloadQueuePost
    intent: Get or create a download queue
    question: How do I create a download queue for a client?
  - id: downloadQueueGetQueue
    intent: Get a download queue
    question: What is in a download queue?
  - id: downloadQueuePostQueueAdd
    intent: Add items to a download queue
    question: How do I add a movie to a download queue?
  - id: downloadQueueGetQueueItemItemMedia
    intent: Get the media of a queue item
    question: What media file does a download queue item point to?
  - id: downloadQueueGetQueueItemItemDecision
    intent: Get the decision for a queue item
    question: What decision did the server make for a download queue item?
  - id: downloadQueueGetQueueItems
    intent: List items in a download queue
    question: Which items are in a download queue?
  - id: downloadQueueGetQueueItemsItem
    intent: Get one item in a download queue
    question: What are the details of a single item in a download queue?
  - id: downloadQueueDeleteQueueItemsItem
    intent: Remove an item from a download queue
    question: How do I remove a movie from a download queue?
  phrasing_ops: 9
  slug: plex-download-queue-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The DVR provides means to watch and record live TV. This section of endpoints describes how to setup the DVR itself
  name: Plex DV Rs API
  phrasing_intents:
  - id: livetvDvrGetSlash
    intent: List DVRs
    question: Which DVRs are available for live TV recording?
  - id: livetvDvrPostSlash
    intent: Create a DVR
    question: How do I set up a new DVR for live TV recordings?
  - id: livetvDvrGetDVR
    intent: Get a DVR
    question: What are the details of one DVR?
  - id: livetvDvrDeleteDVR
    intent: Delete a DVR
    question: How do I remove a DVR I no longer use?
  - id: livetvDvrPostChannelsChannelTune
    intent: Tune a DVR to a channel
    question: How do I change the channel a DVR is tuned to?
  - id: livetvDvrPutDvrDevice
    intent: Add a device to a DVR
    question: How do I attach a tuner device to an existing DVR?
  - id: livetvDvrDeleteDvrDevice
    intent: Remove a device from a DVR
    question: How do I detach a device from a DVR?
  - id: livetvDvrPutLineup
    intent: Add a lineup to a DVR
    question: How do I add a TV lineup to a DVR?
  phrasing_ops: 12
  slug: plex-dvrs-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The EPG (Electronic Program Guide) is responsible for obtaining metadata for what is airing on each channel and when
  name: Plex EPG API
  phrasing_intents:
  - id: livetvEpgGetChannelmap
    intent: Compute the best channel map for a lineup
    question: How do I get the best channel map for a TV lineup on my device?
  - id: livetvEpgGetChannels
    intent: List channels for a TV lineup
    question: Which channels are in a TV lineup?
  - id: livetvEpgGetCountries
    intent: List countries with EPG data
    question: In which countries is EPG data available?
  - id: livetvEpgGetCountriesCountryLineups
    intent: Find TV lineups for a postal code
    question: Which TV lineups are available in a given postal code?
  - id: livetvEpgGetCountriesCountryRegions
    intent: List regions for a country
    question: What regions does an EPG provider cover in a country?
  - id: livetvEpgGetCountriesCountryRegionsRegionLineups
    intent: List TV lineups for a region
    question: Which TV lineups are available in a region?
  - id: livetvEpgGetLanguages
    intent: List languages for EPG data
    question: Which languages is EPG data available in?
  - id: livetvEpgGetLineup
    intent: Compute the best lineup for a device
    question: How do I get the best TV lineup for my device?
  phrasing_ops: 13
  slug: plex-epg-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The server can notify clients in real-time of a wide range of events, from library scanning, to preferences being modified, to changes to media, and many other things. This is also the mechanism by wh
  name: Plex Events API
  phrasing_intents:
  - id: eventsourceGetSlash
    intent: Subscribe to event source notifications
    question: How do I stream Plex events over event source?
  - id: websocketGetSlash
    intent: Connect to the WebSocket event stream
    question: Can I get Plex events pushed over a WebSocket?
  phrasing_ops: 2
  slug: plex-events-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: General endpoints for basic PMS operation not specific to any media provider
  name: Plex General API
  phrasing_intents:
  - id: getSlash
    intent: Get information about the PMS
    question: What is the version and setup of this Plex Media Server?
  - id: getIdentity
    intent: Get the PMS identity
    question: Which identity does this server use?
  - id: securityGetResources
    intent: Get connection details for a source
    question: How do I get connection details and a transient token for a cloud media source?
  - id: securityPostToken
    intent: Get a temporary token
    question: How do I get a temporary token with the same access level as my current token?
  phrasing_ops: 4
  slug: plex-general-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The hubs within a media provider
  name: Plex Hubs API
  phrasing_intents:
  - id: hubsGetSlash
    intent: List the global hub sections
    question: What global hub sections are available on my Plex Media Server?
  - id: hubsGetItems
    intent: List the items in a hub
    question: What items are in a particular hub?
  - id: hubsGetContinueWatching
    intent: Get the continue watching hub
    question: What shows are on my continue watching hub?
  - id: hubsGetPromoted
    intent: Get the promoted hubs
    question: Which hubs are promoted to the home screen?
  - id: hubsGetMetadataMetadata
    intent: Get section hubs for a metadata item
    question: What hubs are available for a specific music section?
  - id: hubsGetMetadataMetadataRelated
    intent: Get hubs for a related metadata item
    question: What hubs are related to a given metadata item?
  - id: hubsGetMetadataMetadataPostplay
    intent: Get hubs to show after a media item finishes
    question: What hubs should play after a media item finishes?
  - id: hubsGetSection
    intent: Get the hubs for a media section
    question: What hubs are in a particular media section?
  phrasing_ops: 14
  slug: plex-hubs-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Library endpoints which are outside of the Media Provider API. Typically this is manipulation of the library (adding/removing sections, modifying preferences, etc).
  name: Plex Library API
  phrasing_intents:
  - id: libraryGetAll
    intent: List all items in the library
    question: How do I get every item in my media library?
  - id: libraryDeleteCaches
    intent: Clear library hub caches
    question: How do I force Plex to rebuild its hub caches?
  - id: libraryPutCleanBundles
    intent: Clean unused media bundles
    question: How do I remove bundles that no longer point to any media?
  - id: libraryPostFile
    intent: Ingest a file as a transient item
    question: How do I add a movie or episode to the library without a library section?
  - id: libraryGetMatches
    intent: Match external content to library items
    question: How do I find the library item that matches an external movie or show?
  - id: libraryGetMediaMediaChapterImagesChapter
    intent: Get a chapter thumbnail image
    question: How do I fetch a single chapter thumbnail for a movie?
  - id: libraryMetadataPutSlash
    intent: Edit a metadata item
    question: How do I change the title or year of a movie in the library?
  - id: libraryMetadataDeleteSlash
    intent: Delete a metadata item and its media
    question: How do I remove a movie from the library and delete its file?
  phrasing_ops: 84
  slug: plex-library-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Endpoints for manipulating collections. In addition to these endpoints, `/library/collections/:collectionId/X` will be rerouted to `/library/metadata/:collectionId/X` and respond to those endpoints as
  name: Plex Library Collections API
  phrasing_intents:
  - id: libraryCollectionCollectionPutItems
    intent: Add items to a collection
    question: How do I add a movie to a collection by its URI?
  - id: libraryCollectionCollectionPutItemsItem
    intent: Remove an item from a collection
    question: How do I take a movie out of a collection?
  - id: libraryCollectionCollectionPutItemsItemMove
    intent: Reorder an item in a collection
    question: How do I move a movie to the top of a collection?
  phrasing_ops: 3
  slug: plex-library-collections-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Endpoints for manipulating playlists.
  name: Plex Library Playlists API
  phrasing_intents:
  - id: playlistPostSlash
    intent: Create a playlist
    question: How do I create a new playlist in Plex?
  - id: playlistDeletePlaylist
    intent: Delete a playlist
    question: How do I delete a playlist?
  - id: playlistPutPlaylist
    intent: Edit a playlist's metadata
    question: Can I edit the name and description of an existing playlist?
  - id: playlistDeleteItems
    intent: Clear a dumb playlist
    question: How do I clear all items from a dumb playlist?
  - id: playlistPutItems
    intent: Add items to a playlist
    question: How do I add media to a playlist?
  - id: playlistGetItemsGenerator
    intent: Get a smart playlist generator
    question: What does a particular generator in my smart playlist look like?
  - id: playlistDeleteItemsGenerator
    intent: Remove a smart playlist generator
    question: How do I remove a generator from a smart playlist?
  - id: playlistPutItemsGenerator
    intent: Modify a smart playlist generator
    question: How do I change the rules of a smart playlist generator?
  phrasing_ops: 13
  slug: plex-library-playlists-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: LiveTV contains the playback sessions of a channel from a DVR device
  name: Plex Live TV API
  phrasing_intents:
  - id: livetvSessionsGetSlash
    intent: List live TV sessions
    question: Which live TV sessions are currently running?
  - id: livetvSessionsGetSession
    intent: Get a live TV session
    question: Is there a way to see what's currently playing on a live TV session?
  - id: livetvSessionsGetSessionConsumerIndex
    intent: Get a live TV playlist index
    question: How do I get the playlist index for a live TV session?
  - id: livetvSessionsGetSessionConsumerSegment
    intent: Get a live TV segment
    question: How do I fetch one segment of a live TV session?
  phrasing_ops: 4
  slug: plex-live-tv-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Logging mechanism to allow clients to log to the server
  name: Plex Log API
  phrasing_intents:
  - id: logPutSlash
    intent: Write a single-line log message to the server
    question: How do I log a one-line error or warning to the Plex Media Server?
  - id: logPostSlash
    intent: Send a multi-line log block to the server
    question: Can I send several log lines in one request to the server?
  - id: logPostPapertrail
    intent: Send server logs to Papertrail for a time
    question: How do I forward Plex Media Server logs to Papertrail for a set number of minutes?
  phrasing_ops: 3
  slug: plex-log-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The Metadata Agents API from Plex — 5 operation(s) for metadata agents.
  name: Plex Metadata Agents API
  phrasing_intents:
  - id: getMetadataAgentProviders
    intent: List metadata agent providers
    question: Which metadata agents can I register on my server?
  - id: postMetadataAgentProviders
    intent: Register a metadata agent provider
    question: How do I add a new metadata agent provider to my server?
  - id: getMetadataAgentProvider
    intent: Get a metadata agent provider
    question: What URI and details does a registered metadata agent provider have?
  - id: putMetadataAgentProvider
    intent: Change a metadata agent provider's URI
    question: Can I point an existing metadata agent provider at a new URI?
  - id: deleteMetadataAgentProvider
    intent: Delete a metadata agent provider
    question: How do I remove a metadata agent provider I no longer use?
  - id: getMetadataAgentProviderGroups
    intent: List metadata agent provider groups
    question: What metadata agent groups are configured on my server?
  - id: postMetadataAgentProviderGroups
    intent: Create a metadata agent provider group
    question: How do I create a new metadata agent group?
  - id: getMetadataAgentProviderGroup
    intent: Get a metadata agent provider group
    question: What is a metadata agent provider group?
  phrasing_ops: 12
  slug: plex-metadata-agents-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The playqueue feature within a media provider A play queue represents the current list of media for playback. Although queues are persisted by the server, they should be regarded by the user as a fair
  name: Plex Play Queue API
  phrasing_intents:
  - id: playQueuePostSlash
    intent: Create a play queue
    question: How do I queue up a playlist for a device?
  - id: playQueueQueueGetSlash
    intent: Get a play queue
    question: What's in a device's play queue right now?
  - id: playQueueQueuePutSlash
    intent: Add a generator or playlist to a queue
    question: How do I add a party mode generator to a play queue?
  - id: playQueueQueueDeleteItems
    intent: Clear a play queue
    question: How do I clear every item out of a play queue?
  - id: playQueueQueueDeleteItemsItem
    intent: Remove one item from a queue
    question: How do I take a single movie out of a device's play queue?
  - id: playQueueQueuePutItemsMove
    intent: Move an item in a play queue
    question: How do I move an item to the top of a play queue?
  - id: playQueuePlayQueueReset
    intent: Reset a play queue
    question: How do I make the current item the first in a play queue?
  - id: playQueueQueuePutItemsShuffle
    intent: Shuffle a play queue
    question: How do I shuffle the items in a play queue?
  phrasing_ops: 9
  slug: plex-play-queue-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The playlist feature within a media provider Playlists are ordered collections of media. They can be dumb (just a list of media) or smart (based on a media query, such as "all albums from 2017"). They
  name: Plex Playlist API
  phrasing_intents:
  - id: playlistGetSlash
    intent: List playlists and folders
    question: What playlists and playlist folders does a user have?
  - id: playlistGetPlaylist
    intent: Get a playlist's details
    question: How do I get the metadata for one playlist?
  - id: playlistGetItems
    intent: List the items in a playlist
    question: What movies or episodes are in a playlist?
  phrasing_ops: 3
  slug: plex-playlist-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The Preferences API from Plex — 2 operation(s) for preferences.
  name: Plex Preferences API
  phrasing_intents:
  - id: preferencesGetSlash
    intent: List all preferences
    question: What preferences are set on my Plex server?
  - id: preferencesPutSlash
    intent: Set preferences
    question: How do I change a server preference over the API?
  - id: preferencesGetGet
    intent: Get one preference value
    question: What is the value of a single preference?
  phrasing_ops: 3
  slug: plex-preferences-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: 'Media providers are the starting points for the entire Plex Media Server media library API. It defines the paths for the groups of endpoints. The `/media/providers` should be the only hard-coded path '
  name: Plex Provider API
  phrasing_intents:
  - id: getMediaProviders
    intent: List media providers
    question: Which media providers are registered on my server?
  - id: postMediaProviders
    intent: Add a media provider
    question: How do I register a new media provider with my server?
  - id: postMediaProvidersRefresh
    intent: Refresh media providers
    question: How do I reload the features of all media providers?
  - id: deleteMediaProvider
    intent: Delete a media provider
    question: How do I remove a media provider from the server?
  phrasing_ops: 4
  slug: plex-provider-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The rate feature within a media provider
  name: Plex Rate API
  phrasing_intents:
  - id: putRate
    intent: Rate a media item
    question: How do I give a movie a star rating through the API?
  phrasing_ops: 1
  slug: plex-rate-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The search feature within a media provider
  name: Plex Search API
  phrasing_intents:
  - id: hubsGetSearch
    intent: Search media across all libraries
    question: How do I search for a movie or TV show across every library at once?
  - id: hubsSearchGetVoice
    intent: Search with voice input
    question: How do I search for a title when I'm not sure how it's spelled?
  phrasing_ops: 2
  slug: plex-search-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The status endpoints give you information about current playbacks, play history, and even terminating sessions.
  name: Plex Status API
  phrasing_intents:
  - id: statusGetSlash
    intent: List current playbacks on the server
    question: Which media is currently playing on my Plex server?
  - id: statusGetBackground
    intent: List background tasks
    question: What background tasks are running on the server?
  - id: statusGetHistoryAll
    intent: List playback history
    question: Who has watched what on my server recently?
  - id: statusGetHistory
    intent: Get one playback history item
    question: Can I look up a single playback history entry by its id?
  - id: statusDeleteHistory
    intent: Delete a playback history item
    question: Can I remove a single playback history entry?
  - id: statusPostTerminate
    intent: Terminate a playback session
    question: How do I kick a user off a playback session?
  phrasing_ops: 6
  slug: plex-status-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Subscriptions determine which media will be recorded and the criteria for selecting an airing when multiple are available
  name: Plex Subscriptions API
  phrasing_intents:
  - id: mediaGrabberDeleteOperationsOperation
    intent: Cancel a media grab
    question: How do I cancel a recording grab that's in conflict?
  - id: mediaSubscriptionsGetSlash
    intent: List media subscriptions
    question: Which media subscriptions are set up on my server?
  - id: mediaSubscriptionsPostSlash
    intent: Create a media subscription
    question: How do I subscribe to a show so it records automatically?
  - id: mediaSubscriptionsPostProcess
    intent: Process all media subscriptions
    question: How do I kick off processing all my media subscriptions at once?
  - id: mediaSubscriptionsGetSubscription
    intent: Get a media subscription
    question: What are the preferences of one media subscription?
  - id: mediaSubscriptionsDeleteSubscription
    intent: Delete a media subscription
    question: How do I delete a media subscription and all its grabs?
  - id: mediaSubscriptionsPutSubscription
    intent: Edit a media subscription's preferences
    question: How do I change the preferences of an existing media subscription?
  - id: mediaSubscriptionsPutSubscriptionMove
    intent: Re-order a media subscription
    question: How do I change the priority of a media subscription?
  phrasing_ops: 10
  slug: plex-subscriptions-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The actions feature within a media provider
  name: Plex Timeline API
  phrasing_intents:
  - id: putScrobble
    intent: Mark a media item as played
    question: How do I tell Plex a movie or show is played without adding it to view history?
  - id: timelinePostSlash
    intent: Report media playback progress
    question: How often should a client report playback progress for a media item?
  - id: putUnscrobble
    intent: Mark a media item as unplayed
    question: How do I clear the played state of a media item?
  phrasing_ops: 3
  slug: plex-timeline-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: The Transcoder API from Plex — 5 operation(s) for transcoder.
  name: Plex Transcoder API
  phrasing_intents:
  - id: imageTranscode
    intent: Transcode a photo or image
    question: How do I resize a photo on Plex before streaming it?
  - id: transcodeDecision
    intent: Decide how to stream media to a client
    question: Should the server direct play, direct stream or transcode this video?
  - id: transcodeFallback
    intent: Force a transcoder fallback
    question: How do I force a HEVC video to fall back to h.264 for a client?
  - id: transcodeStart
    intent: Start a transcoding session
    question: How do I start a transcoding session for a video stream?
  - id: transcodeSubtitles
    intent: Transcode only the subtitle stream
    question: How do I transcode just the subtitles of a video without re-encoding the video?
  phrasing_ops: 5
  slug: plex-transcoder-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: Service provided to compute UltraBlur colors and images.
  name: Plex Ultra Blur API
  phrasing_intents:
  - id: ultraBlurGetColors
    intent: Extract colors for an UltraBlur image
    question: How do I get the four colors an UltraBlur image is built from?
  - id: ultraBlurGetImage
    intent: Generate an UltraBlur image
    question: How do I generate a blurred UltraBlur image from four colors?
  phrasing_ops: 2
  slug: plex-ultrablur-api
- baseURL: https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
  baseurl_source: declared
  description: This describes the API for searching and applying updates to the Plex Media Server. Updates to the status can be observed via the Event API.
  name: Plex Updater API
  phrasing_intents:
  - id: updaterGetStatus
    intent: Check the update status of the server
    question: Is the server currently updating?
  - id: updaterPutCheck
    intent: Check for and optionally download updates
    question: How do I check for new server updates?
  - id: updaterPutApply
    intent: Apply downloaded updates
    question: How do I apply the updates that were downloaded?
  phrasing_ops: 3
  slug: plex-updater-api
artifact_total: 73
asyncapis:
- description: ''
  name: Plex Webhooks
  slug: plex-webhooks
collections:
- collection_type: open
  name: Plex Media Server Activities API
  slug: open-plex-activities-api
- collection_type: open
  name: Plex Media Server Butler API
  slug: open-plex-butler-api
- collection_type: open
  name: Plex Media Server Collections API
  slug: open-plex-collections-api
- collection_type: open
  name: Plex Media Server Content API
  slug: open-plex-content-api
- collection_type: open
  name: Plex Media Server Devices API
  slug: open-plex-devices-api
- collection_type: open
  name: Plex Media Server Download Queue API
  slug: open-plex-download-queue-api
- collection_type: open
  name: Plex Media Server DV Rs API
  slug: open-plex-dvrs-api
- collection_type: open
  name: Plex Media Server EPG API
  slug: open-plex-epg-api
- collection_type: open
  name: Plex Media Server Events API
  slug: open-plex-events-api
- collection_type: open
  name: Plex Media Server General API
  slug: open-plex-general-api
- collection_type: open
  name: Plex Media Server Hubs API
  slug: open-plex-hubs-api
- collection_type: open
  name: Plex Media Server Library API
  slug: open-plex-library-api
- collection_type: open
  name: Plex Media Server Library Collections API
  slug: open-plex-library-collections-api
- collection_type: open
  name: Plex Media Server Library Playlists API
  slug: open-plex-library-playlists-api
- collection_type: open
  name: Plex Media Server Live TV API
  slug: open-plex-live-tv-api
- collection_type: open
  name: Plex Media Server Log API
  slug: open-plex-log-api
- collection_type: open
  name: Plex Media Server Metadata Agents API
  slug: open-plex-metadata-agents-api
- collection_type: open
  name: Plex Media Server Play Queue API
  slug: open-plex-play-queue-api
- collection_type: open
  name: Plex Media Server Playlist API
  slug: open-plex-playlist-api
- collection_type: open
  name: Plex Media Server Preferences API
  slug: open-plex-preferences-api
- collection_type: open
  name: Plex Media Server Provider API
  slug: open-plex-provider-api
- collection_type: open
  name: Plex Media Server Rate API
  slug: open-plex-rate-api
- collection_type: open
  name: Plex Media Server Search API
  slug: open-plex-search-api
- collection_type: open
  name: Plex Media Server Status API
  slug: open-plex-status-api
- collection_type: open
  name: Plex Media Server Subscriptions API
  slug: open-plex-subscriptions-api
- collection_type: open
  name: Plex Media Server Timeline API
  slug: open-plex-timeline-api
- collection_type: open
  name: Plex Media Server Transcoder API
  slug: open-plex-transcoder-api
- collection_type: open
  name: Plex Media Server Ultra Blur API
  slug: open-plex-ultrablur-api
- collection_type: open
  name: Plex Media Server Updater API
  slug: open-plex-updater-api
common:
- group: other
  href: https://artifacts.apis.io/plex/capabilities/plex-capability-edges.yml
  title: Plex Business Capability Map
  type: CapabilityMap
  url: capabilities/plex-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.plex.tv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.plex.tv/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.plex.tv/pms/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.plex.tv/pms/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.plex.tv/pms/#section/API-Info/Authenticating-with-Plex
- group: operate
  title: ''
  type: Support
  url: https://support.plex.tv/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.plex.tv/
- group: operate
  title: ''
  type: Community
  url: https://forums.plex.tv/
- group: company
  title: ''
  type: Blog
  url: https://www.plex.tv/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plexinc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plex.tv/plans/
- group: start
  title: ''
  type: SignUp
  url: https://www.plex.tv/sign-up/
- group: start
  title: ''
  type: Login
  url: https://app.plex.tv/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plex.tv/about/privacy-legal/plex-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plex.tv/about/privacy-legal/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plex.tv/
- group: other
  title: ''
  type: Downloads
  url: https://www.plex.tv/media-server-downloads/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/plex_stock/
- group: docs
  href: https://artifacts.apis.io/plex/openapi/_original/plex-media-server-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/plex-media-server-openapi.json
- group: other
  href: https://artifacts.apis.io/plex/overlays/plex-media-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plex-media-server-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/plex/authentication/plex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plex/scopes/plex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plex-scopes.yml
- group: agent
  href: https://artifacts.apis.io/plex/well-known/plex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/plex/well-known/plex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plex-security.txt
- group: auth
  title: ''
  type: Security
  url: https://support.plex.tv/articles/reporting-security-issues/
- group: auth
  href: https://artifacts.apis.io/plex/security/plex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plex/security/plex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/plex/mcp/plex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plex-mcp.yml
- group: build
  href: https://artifacts.apis.io/plex/mcp/plex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/plex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plex/llms/plex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plex-llms.txt
- group: design
  href: https://artifacts.apis.io/plex/conformance/plex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plex-conformance.yml
- group: design
  href: https://artifacts.apis.io/plex/errors/plex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plex/lifecycle/plex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/plex/lifecycle/plex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plex/conventions/plex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/plex/changelog/plex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plex-changelog.yml
- group: design
  href: https://artifacts.apis.io/plex/data-model/plex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plex-data-model.yml
- group: design
  href: https://artifacts.apis.io/plex/asyncapi/plex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plex-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/plex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/plex/packages/plex-packages.yml
  title: ''
  type: Packages
  url: packages/plex-packages.yml
- group: agent
  href: https://artifacts.apis.io/plex/agentic-access/plex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plex-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plex/terms/plex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plex/privacy/plex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plex/eligibility/plex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plex/ai-preferences/plex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plex/data-license/plex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plex-data-license.yml
created: '2026-08-05'
description: Plex, Inc. is a personal-media and streaming company whose Plex Media Server organizes, transcodes and streams a user's own movies, TV, music and photos to Plex client apps on virtually every platform, alongside a free ad-supported live TV and on-demand catalog, Discover, Rentals, the Plexamp music player and the paid Plex Pass tier. In September 2025 Plex published official documentation for the Plex Media Server HTTP API for the first time — an OpenAPI 3.1 contract covering libraries, metadata, playlists, play queues, sessions, DVR/Live TV, transcoding and server administration — together with a new public-key JWT authentication flow on plex.tv, Plex Pass webhooks, and an OAuth-protected remote MCP server for agents.
image: https://www.plex.tv/wp-content/themes/plex/assets/img/plex-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at plex.tv over HTTP.
  name: Plex MCP Server
  slug: plex
modified: '2026-08-05'
name: Plex
nav: Providers
network: true
overview: 'Plex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Activities API, Butler API, Collections API, and 28 more. Tagged areas include Company, Media, Streaming, Video, and Music.


  The Plex catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Plex''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Plex API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 14
  slug: plex-rules
scopes:
- name: Plex Scopes
  scope_count: 7
  slug: plex-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.18
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 63.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/plex/plex-2026-08-17T081305.png
security:
- kind: authentication
  name: Plex Authentication
  slug: plex-authentication
  summary_line: apiKey/jwt/oauth2 · 4 schemes
- kind: domain-security
  name: Plex Domain Security
  slug: plex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Plex Vulnerability Disclosure
  slug: plex-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Administer Plex server maintenance, scans and updates
  slug: plex-administer-server-maintenance
  url: https://artifacts.apis.io/plex/skills/plex-administer-server-maintenance.md
- name: Authenticate a new device with Plex using the JWT PIN flow
  slug: plex-authenticate-a-new-device
  url: https://artifacts.apis.io/plex/skills/plex-authenticate-a-new-device.md
- name: Connect to a Plex Media Server and browse its libraries
  slug: plex-connect-and-browse-libraries
  url: https://artifacts.apis.io/plex/skills/plex-connect-and-browse-libraries.md
- name: Monitor Plex playback sessions and playback history
  slug: plex-monitor-sessions-and-history
  url: https://artifacts.apis.io/plex/skills/plex-monitor-sessions-and-history.md
- name: Search a Plex server and build a playlist from the results
  slug: plex-search-and-build-a-playlist
  url: https://artifacts.apis.io/plex/skills/plex-search-and-build-a-playlist.md
slug: plex
tags:
- Company
- Media
- Streaming
- Video
- Music
- Media Server
- Entertainment
- Self-Hosted
- Personal Media
- Home Automation
website: https://www.plex.tv/
---
