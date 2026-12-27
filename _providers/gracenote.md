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
  - sandbox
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Gracenote Agentic Access
  operation_count: 311
  slug: gracenote-agentic-access
  summary_line: 311 operations · 45 acting
api_count: 5
apis:
- description: The Gracenote OnConnect API delivers TV and video data including schedules, programs, celebrities, sports, images, and station lineups. Designed for mobile apps, connected TVs, EPGs, and streaming exp
  name: Gracenote OnConnect API
  slug: onconnect-api
- description: The Gracenote OnConnect Data API provides extended metadata for TV, movies, celebrities, and sports. It is designed for connected experiences and mobile applications that need rich entertainment data,
  name: Gracenote OnConnect Data API
  slug: onconnect-data-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Celebrities API from Gracenote — 2 operation(s) for celebrities.
  name: Gracenote Celebrities API
  phrasing_intents:
  - id: getV11CelebsByPersonId
    intent: Get a celebrity's details
    question: What are the details of a celebrity by their person ID?
  - id: getV11CelebsByPersonIdAirings
    intent: List a celebrity's airings over a period
    question: What TV shows has a celebrity appeared on over the next 14 days?
  - id: getV11CelebsTalkShowAirings
    intent: List celebrities on talk shows
    question: Which celebrities are appearing on talk shows on a given lineup?
  - id: getV11CelebsByPersonIdImages
    intent: Get all images of a celebrity
    question: Where can I get every photo of a celebrity?
  - id: searchCelebrities
    intent: Search celebrities by name
    question: How do I find a celebrity by name?
  - id: getCelebrity
    intent: Get a celebrity's details by celeb ID
    question: Where can I pull up the profile of a celebrity using their celebId?
  phrasing_ops: 6
  slug: gracenote-celebrities-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Lineups API from Gracenote — 4 operation(s) for lineups.
  name: Gracenote Lineups API
  phrasing_intents:
  - id: getV11Lineups
    intent: Find TV lineups by postal code
    question: Which TV lineups are available in a given postal code?
  - id: getV11LineupsByLineupId
    intent: Get details of a lineup
    question: What are the details of a specific TV lineup?
  - id: getV11LineupsByLineupIdChannels
    intent: List a lineup's channels and positions
    question: Which stations and channel positions make up a lineup?
  - id: getV11LineupsByLineupIdGrid
    intent: Get a lineup's TV schedule grid
    question: What shows are airing on a lineup's channels over a date range?
  - id: searchLineups
    intent: Search TV lineups by name or postal code
    question: How do I find a TV lineup by name in a postal code?
  - id: getLineup
    intent: Get details of a lineup
    question: What does a TV lineup contain?
  - id: getLineupChannels
    intent: List a lineup's channels
    question: Which channels are in a TV lineup?
  - id: getLineupGrid
    intent: Get a lineup's TV schedule grid
    question: What's on a lineup's channels this week?
  phrasing_ops: 9
  slug: gracenote-lineups-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Movies API from Gracenote — 2 operation(s) for movies.
  name: Gracenote Movies API
  phrasing_intents:
  - id: searchMovies
    intent: Search movies by title or year
    question: How do I find a movie by its title?
  - id: getMovie
    intent: Get a movie's details
    question: What are the details of a specific movie?
  phrasing_ops: 2
  slug: gracenote-movies-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Programs API from Gracenote — 2 operation(s) for programs.
  name: Gracenote Programs API
  phrasing_intents:
  - id: getV11ProgramsNewShowAirings
    intent: List new shows airing on a lineup
    question: Which new TV shows are airing on a cable lineup this week?
  - id: getV11ProgramsSearch
    intent: Search programs by keyword
    question: How do I find a movie or TV show by title or cast?
  - id: getV11ProgramsByTmsId
    intent: Get a program's details by TMS ID
    question: What are the details of a movie or TV show by its TMS ID?
  - id: getV11ProgramsByTmsIdAirings
    intent: List airings of a program
    question: When will a specific show air on a lineup?
  - id: getV11ProgramsNewShowsLastWeek
    intent: List shows that aired last week
    question: Which new shows aired in the past week?
  - id: getV11ProgramsAdvancePlanner
    intent: List notable future TV programming
    question: What notable TV programming is coming up in the next month?
  - id: getV11ProgramsByResourceIdImages
    intent: List all images for a program
    question: Where can I get every image available for a movie or TV show?
  - id: getV11ProgramsGenres
    intent: List program genres
    question: What genres can I search programs by?
  phrasing_ops: 11
  slug: gracenote-programs-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Series API from Gracenote — 2 operation(s) for series.
  name: Gracenote Series API
  phrasing_intents:
  - id: getV11SeriesBySeriesId
    intent: Get a series' metadata
    question: What is the full metadata for a TV series?
  - id: getV11SeriesBySeriesIdAirings
    intent: List a series' airings
    question: When does a series air on a given lineup?
  - id: getV11SeriesBySeriesIdEpisodes
    intent: List a series' episodes
    question: What episodes are in a series?
  - id: getSeries
    intent: Get a series by ID
    question: Can I look up a series by its ID?
  - id: getSeriesEpisodes
    intent: List episodes of a series
    question: Can I list all episodes of a series?
  phrasing_ops: 5
  slug: gracenote-series-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Sports API from Gracenote — 2 operation(s) for sports.
  name: Gracenote Sports API
  phrasing_intents:
  - id: getV11SportsBySportsIdEventsAirings
    intent: List live sports events airing on a lineup
    question: Which live sports events are airing on a TV lineup right now?
  - id: getV11SportsBySportsId
    intent: Get sports with optional organizations
    question: What organizations are associated with a given sport?
  - id: getV11SportsBySportsIdNonEventsAirings
    intent: List sports non-events airing on a lineup
    question: Which sports talk shows and taped events are airing on a lineup?
  - id: getV11SportsUniversities
    intent: List all universities
    question: Which universities are in the sports database?
  - id: getV11SportsOrganizationsByOrganizationId
    intent: List teams in an organization
    question: Which teams belong to a sports organization like the NBA?
  - id: getV11SportsUniversitiesByUniversityId
    intent: List teams at a university
    question: Which teams play for a given university?
  - id: getV11SportsTeamsByTeamBrandId
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: getV11SportsTeamsByTeamBrandIdAirings
    intent: List a team's airings on a lineup
    question: When is a particular team airing on a TV lineup?
  phrasing_ops: 28
  slug: gracenote-sports-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Stations API from Gracenote — 3 operation(s) for stations.
  name: Gracenote Stations API
  phrasing_intents:
  - id: getV11StationsSearch
    intent: Search TV stations by name or call sign
    question: How do I find TV stations whose call sign or name matches a word?
  - id: getV11StationsByStationId
    intent: Get details for one TV station
    question: What are the details of a single TV station?
  - id: getV11StationsByStationIdAirings
    intent: Get a TV station's airings schedule
    question: What shows are airing on a station over the next 14 days?
  - id: searchStations
    intent: Search stations by call sign
    question: How do I find a station by its call sign?
  - id: getStation
    intent: Get a station's details
    question: What details are returned for a single station?
  - id: getStationAirings
    intent: Get a station's program airings
    question: What is airing on a station today?
  phrasing_ops: 6
  slug: gracenote-stations-api
- description: A production remote Model Context Protocol server that grounds LLM responses in Gracenote's verified video metadata — more than 55 million titles plus continually updated viewing availability. Nine to
  name: Gracenote Video MCP Server
  slug: video-mcp-server
- description: A production remote Model Context Protocol server for live, upcoming and recent sports — eleven tools covering entity resolution, event discovery, match info, recaps, lineups, where-to-watch, team and
  name: Gracenote Sports MCP Server
  slug: sports-mcp-server
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: The AlbumEditions API from Gracenote — 4 operation(s) for albumeditions.
  name: Gracenote Album Editions API
  phrasing_intents:
  - id: getAlbumEditionsSearch
    intent: Search albums by name and artist
    question: How do I find an album by its name and the artist who released it?
  - id: getAlbumEditionsByIdType
    intent: Look up album editions by ID type
    question: How do I fetch album editions when I know their ID type?
  - id: getAlbumEditionsLookup
    intent: Look up album editions by ID
    question: How do I resolve a Gracenote album edition ID to its details?
  - id: getAlbumEditionsExplore
    intent: Explore album editions by artist or genre
    question: What's the newest album edition by a given artist?
  phrasing_ops: 4
  slug: gracenote-albumeditions-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: An Album Master groups all known Album Editions for a given logical release and provides a single, canonical view across those editions. Think of it as a "parent" that holds together the remastered ve
  name: Gracenote Album Masters API
  phrasing_intents:
  - id: getAlbumMastersExplore
    intent: Explore Album Masters
    question: How do I get an artist's discography without duplicate editions?
  phrasing_ops: 1
  slug: gracenote-albummasters-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: The Artists API from Gracenote — 4 operation(s) for artists.
  name: Gracenote Artists API
  phrasing_intents:
  - id: getArtistsSearch
    intent: Search artists by name
    question: How do I find an artist by name?
  - id: getArtistsByIdType
    intent: Look up artists by ID type
    question: How do I fetch an artist by Gracenote ID?
  - id: getArtistsLookup
    intent: Look up artists by ID (strict)
    question: How do I resolve artist IDs to artist records without duplicates?
  - id: getArtistsExplore
    intent: Explore popular artists
    question: Which artists are most consumed globally right now?
  phrasing_ops: 4
  slug: gracenote-artists-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Availability Day API from Gracenote — 1 operation(s) for availability day.
  name: Gracenote Availability Day API
  phrasing_intents:
  - id: getV1Availabilityday
    intent: Get TV schedule availability days
    question: Which channels have new schedule data available today?
  phrasing_ops: 1
  slug: gracenote-availability-day-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Availability Day Manifest API from Gracenote — 1 operation(s) for availability day manifest.
  name: Gracenote Availability Day Manifest API
  phrasing_intents:
  - id: getV1AvailabilitydayManifest
    intent: Get the availability day manifest
    question: Where do I get the availability day manifest for a schedule?
  phrasing_ops: 1
  slug: gracenote-availability-day-manifest-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The bulk API from Gracenote — 4 operation(s) for bulk.
  name: Gracenote Bulk API
  phrasing_intents:
  - id: queryMovieBatches
    intent: List bulk movie batches
    question: Which movie batches have I uploaded for bulk processing?
  - id: createMovieBatch
    intent: Create a bulk movie batch
    question: How do I upload a batch of movie data for bulk processing?
  - id: queryMovieBatch
    intent: Get a bulk movie batch
    question: What are the details of one movie batch?
  - id: queryShowBatches
    intent: List bulk show batches
    question: Which TV show batches have I uploaded?
  - id: createShowBatch
    intent: Create a bulk TV show batch
    question: How do I upload a batch of TV show data?
  - id: queryShowBatch
    intent: Get a bulk TV show batch
    question: What are the details of one TV show batch?
  phrasing_ops: 6
  slug: gracenote-bulk-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The catalog API from Gracenote — 3 operation(s) for catalog.
  name: Gracenote Catalog API
  phrasing_intents:
  - id: addProgramsToCatalog
    intent: Add presentations to a catalog
    question: How do I add presentations to a catalog using their catalog and presentation IDs?
  - id: removePresFromCatalog
    intent: Remove presentations from a catalog
    question: How do I take a presentation out of a catalog?
  - id: queryCatalogs
    intent: List catalogs
    question: Which catalogs exist?
  - id: updateCatalog
    intent: Update a catalog
    question: How do I change the languages or markets a catalog covers?
  - id: createCatalog
    intent: Create a catalog
    question: How do I create a new catalog?
  - id: getCatalog
    intent: Get a catalog
    question: What languages and markets does a catalog cover?
  - id: deleteCatalog
    intent: Delete a catalog
    question: How do I delete a catalog?
  phrasing_ops: 7
  slug: gracenote-catalog-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Catalog Item API from Gracenote — 1 operation(s) for catalog item.
  name: Gracenote Catalog Item API
  phrasing_intents:
  - id: getV1CatalogItem
    intent: Get catalog items changed since an update
    question: How do I pull TV schedule data changes since my last sync?
  phrasing_ops: 1
  slug: gracenote-catalog-item-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Catalog Manifest API from Gracenote — 1 operation(s) for catalog manifest.
  name: Gracenote Catalog Manifest API
  phrasing_intents:
  - id: getV1CatalogManifest
    intent: Get the TV schedule catalog manifest
    question: What catalog manifest did the entitlement deliver?
  phrasing_ops: 1
  slug: gracenote-catalog-manifest-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Classification Endpoints API from Gracenote — 2 operation(s) for classification endpoints.
  name: Gracenote Classification Endpoints API
  phrasing_intents:
  - id: ClassificationInfo
    intent: Look up a classification
    question: What does a given classification ID mean?
  - id: ResultsbyClassification
    intent: List results for a classification
    question: Which results belong to a classification?
  phrasing_ops: 2
  slug: gracenote-classification-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to curated content collections.
  name: Gracenote Collections API
  phrasing_intents:
  - id: getCollections
    intent: List curated content collections
    question: What curated collections are available for a content market?
  - id: getCollectionsByCollectionID
    intent: Get a curated collection
    question: How do I fetch one curated collection by its ID?
  phrasing_ops: 2
  slug: gracenote-collections-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Contributor API from Gracenote — 1 operation(s) for contributor.
  name: Gracenote Contributor API
  phrasing_intents:
  - id: getV1Contributor
    intent: Get contributor data for a schedule update
    question: How do I get the contributor records changed since my last update?
  phrasing_ops: 1
  slug: gracenote-contributor-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Controlled Vocabulary API from Gracenote — 1 operation(s) for controlled vocabulary.
  name: Gracenote Controlled Vocabulary API
  phrasing_intents:
  - id: getV1Cv
    intent: Get the controlled vocabulary for video data
    question: Where do I get the controlled vocabulary for TV schedule data?
  phrasing_ops: 1
  slug: gracenote-controlled-vocabulary-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Core On APIs API from Gracenote — 11 operation(s) for core on apis.
  name: Gracenote Core On APIs API
  phrasing_intents:
  - id: getV3Celebrities
    intent: Get celebrity data updates
    question: How do I pull celebrity updates since my last update?
  - id: getV3ControlledVocabulary
    intent: Get controlled vocabulary updates
    question: How do I get controlled vocabulary values since my last update?
  - id: getV3Lineups
    intent: Get lineup metadata updates
    question: How do I pull lineup metadata since my last update?
  - id: getV3Programs
    intent: Get program metadata updates
    question: How do I pull program metadata since my last update?
  - id: getV3ProgramAnnotations
    intent: Get program video descriptor updates
    question: How do I pull program video descriptor metadata since my last update?
  - id: getV3ProgramAvailabilities
    intent: Get program availability updates
    question: How do I pull program availability data since my last update?
  - id: getV3ProgramMappings
    intent: Get program mapping updates
    question: How do I pull program mappings since my last update?
  - id: getV3Schedules
    intent: Get television schedule updates
    question: How do I pull TV schedule data since my last update?
  phrasing_ops: 11
  slug: gracenote-core-on-apis-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Country API from Gracenote — 1 operation(s) for country.
  name: Gracenote Country API
  phrasing_intents:
  - id: getV1Country
    intent: Get country TV data for an update
    question: Which TV lineups and sources are available in a country?
  phrasing_ops: 1
  slug: gracenote-country-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints to be removed in a future release.
  name: Gracenote Deprecated API
  phrasing_intents:
  - id: getProgrambundles
    intent: List program bundles (deprecated)
    question: How do I get the program bundles for a content market using the older programbundles endpoint?
  - id: getProgramBundles
    intent: List program bundles (deprecated)
    question: Can I still fetch program bundles through the programBundles endpoint?
  - id: getAlbumEditions
    intent: Find an album edition by artist and recording
    question: How do I find a specific album edition by artist and recording name?
  - id: getAlbumEditionsByAlbumEditionID
    intent: Get an album edition by ID
    question: How do I fetch one album edition by its ID?
  phrasing_ops: 4
  slug: gracenote-deprecated-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: The descriptor correlation request enables the computation of Artist and Recording similarity by providing numerical values representing similarity or dissimilarity. These values can be used to inform
  name: Gracenote Descriptor Correlations API
  phrasing_intents:
  - id: getDescriptorCorrelationsLookup
    intent: Compare genre similarity
    question: How similar is Psychedelic Rock to Post-Modern Rock?
  phrasing_ops: 1
  slug: gracenote-descriptorcorrelations-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: Descriptor hierarchies provide structured access to Gracenote's comprehensive taxonomies of musical descriptors including GENRES, LANGUAGES, ORIGINS, ERAS, ARTISTTYPES, MOODS, STYLES, and TEMPOS. Each
  name: Gracenote Descriptor Hierarchies API
  phrasing_intents:
  - id: getDescriptorHierarchyLookup
    intent: Get a music descriptor taxonomy
    question: What genre and mood hierarchies does Gracenote offer?
  phrasing_ops: 1
  slug: gracenote-descriptorhierarchies-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Descriptors API from Gracenote — 1 operation(s) for descriptors.
  name: Gracenote Descriptors API
  phrasing_intents:
  - id: getDescriptorCorrelationsByDescriptorType
    intent: Calculate similarity between descriptors
    question: How similar are two genres or artists according to Gracenote?
  phrasing_ops: 1
  slug: gracenote-descriptors-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: Entitlements represent authorization levels, determining the specific data access granted to a user based on their API key. All valid API keys are provisioned with the 'base' package at least. API key
  name: Gracenote Entitlements API
  phrasing_intents:
  - id: getEntitlementsLookup
    intent: Look up entitlements for my API key
    question: Which entitlements are licensed to the API key in my header?
  phrasing_ops: 1
  slug: gracenote-entitlements-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to forthcoming features.
  name: Gracenote Experimental API
  phrasing_intents:
  - id: getTeamsResolution
    intent: Resolve a team name to a team ID
    question: How do I find the Nexus team ID for a sports team by its name?
  - id: getLeaguesResolution
    intent: Resolve a league name to a league ID
    question: How do I get the Nexus league ID for a sports league by name?
  - id: getConferencesResolution
    intent: Resolve a conference name to a conference ID
    question: How do I find the Nexus conference ID for a sports conference by name?
  - id: getDivisionsResolution
    intent: Resolve a division name to a division ID
    question: How do I get the Nexus division ID for a sports division by name?
  - id: getAlbumeditions
    intent: Find album editions matching an artist and album
    question: How do I find the album editions of an artist by album name?
  - id: getRecordings
    intent: Find a recording by artist and track name
    question: How do I find a recording by artist and track name?
  phrasing_ops: 6
  slug: gracenote-experimental-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The export API from Gracenote — 3 operation(s) for export.
  name: Gracenote Export API
  phrasing_intents:
  - id: getExports
    intent: List program exports in a source catalog
    question: Which program exports have been run in my source catalog?
  - id: createExport
    intent: Create a program export with filters
    question: How do I export programs matching certain filters?
  - id: getExportByGnID
    intent: Get a program export
    question: What are the details of one program export?
  - id: getBulkProgramsExportsByGnIDResults
    intent: Get the results of a program export
    question: Where do I find the program records produced by an export I already ran?
  phrasing_ops: 4
  slug: gracenote-export-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The General Endpoints API from Gracenote — 4 operation(s) for general endpoints.
  name: Gracenote General Endpoints API
  phrasing_intents:
  - id: Sports
    intent: List sports
    question: Which sports are available in the Global Sports Data lookup?
  - id: Series
    intent: Look up sports series
    question: What series and tournaments are available in the sports data?
  - id: Leagues
    intent: Look up sports leagues
    question: What leagues are available in the sports data?
  - id: ScheduleandResults
    intent: Get schedule and results
    question: What games were played between two dates?
  phrasing_ops: 4
  slug: gracenote-general-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The images API from Gracenote — 3 operation(s) for images.
  name: Gracenote Images API
  phrasing_intents:
  - id: searchImages
    intent: Search image resources
    question: Can I search images by aspect ratio or category?
  - id: createImage
    intent: Create an image resource
    question: How do I upload a new image for a movie or show?
  - id: queryImageByID
    intent: Get an image by its GN ID
    question: What details are stored on a single image?
  - id: updateImage
    intent: Update an existing image
    question: Can I change the URL or dimensions of an image I already uploaded?
  - id: deleteImage
    intent: Delete an image
    question: How do I remove an image I uploaded?
  - id: searchProgramImages
    intent: Search program-image mappings
    question: Which images are mapped to a particular movie or show?
  - id: mapProgramImages
    intent: Map an image to a program presentation
    question: How do I attach an existing image to a movie, show, season or episode in Gracenote?
  - id: unmapProgramImages
    intent: Remove an image-to-presentation mapping
    question: How do I delete the link between an image and a movie, show, season or episode?
  phrasing_ops: 8
  slug: gracenote-images-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Intermediate Endpoints API from Gracenote — 2 operation(s) for intermediate endpoints.
  name: Gracenote Intermediate Endpoints API
  phrasing_intents:
  - id: IntermediateInfo
    intent: Look up an intermediate ID
    question: What does a given intermediate ID represent in the sports data lookup?
  - id: ResultsbyIntermediate
    intent: List results for an intermediate ID
    question: What results are available for a given intermediate ID?
  phrasing_ops: 2
  slug: gracenote-intermediate-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The League Endpoints API from Gracenote — 12 operation(s) for league endpoints.
  name: Gracenote League Endpoints API
  phrasing_intents:
  - id: LeagueInfo
    intent: Get a league's details
    question: What are the details of a sports league?
  - id: LeagueSeasonsbyLeague
    intent: List a league's seasons
    question: Which seasons has a league played?
  - id: StructurebyLeague
    intent: Get a league's structure
    question: What is a league's structure?
  - id: ScheduleandResultsbyLeague
    intent: Get a league's schedule and results
    question: What games has a league played recently?
  - id: StandingsbyLeague
    intent: Get a league's standings
    question: What are the current standings of a league?
  - id: LeagueSeasonandOverallClassificationsbyLeague
    intent: Get league classifications
    question: What are the league and overall classifications for a league?
  - id: TeamsbyLeague
    intent: List a league's teams
    question: Which teams belong to a league?
  - id: TeamRosterbyLeagueandTeam
    intent: Get a team's roster
    question: Who are the players on a team?
  phrasing_ops: 12
  slug: gracenote-league-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The League Season Endpoints API from Gracenote — 9 operation(s) for league season endpoints.
  name: Gracenote League Season Endpoints API
  phrasing_intents:
  - id: LeagueSeasonInfo
    intent: Get a league season's details
    question: What are the start and end dates of a league season?
  - id: StructurebyLeagueSeason
    intent: Get a league season's structure
    question: How is a league season structured, like divisions and conferences?
  - id: StandingsbyLeagueSeason
    intent: Get a league season's standings
    question: What are the current standings in a league season?
  - id: LeagueSeasonandOverallClassificationsbyLeagueSeason
    intent: Get league and overall classifications
    question: What league and overall classifications exist for a season?
  - id: TeamsbyLeagueSeason
    intent: List teams in a league season
    question: Which teams are in a league season?
  - id: TeamRosterbyLeagueSeasonandTeam
    intent: Get a team's roster for a season
    question: Who are the players on a team in a league season?
  - id: StatsbyLeagueSeasonandTeam
    intent: Get a team's stats for a season
    question: What are a team's stats in a league season?
  - id: StatsbyLeagueSeasonandPerson
    intent: Get a player's stats for a league season
    question: What stats does a player have in a given league season?
  phrasing_ops: 9
  slug: gracenote-league-season-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Match Endpoints API from Gracenote — 7 operation(s) for match endpoints.
  name: Gracenote Match Endpoints API
  phrasing_intents:
  - id: MatchInfo
    intent: Get match information
    question: How do I get the details of a single match by its ID?
  - id: LineupsbyMatch
    intent: Get a match's lineups
    question: What starting lineups and substitutions did a match have?
  - id: ActionsbyMatch
    intent: List actions from a match
    question: Which shots, passes and saves happened in a match?
  - id: TeamStatsbyMatch
    intent: Get team statistics for a match
    question: What were the team stats for a match, like shots and possession?
  - id: PersonStatsbyMatch
    intent: Get player statistics for a match
    question: How did individual players perform in a match?
  - id: ClassificationsbyMatch
    intent: Get match classifications
    question: What classification did a match receive, like home, away or draw?
  - id: PreviousResultsbyMatch
    intent: Get previous results for a match
    question: What were the previous results of the teams in a match?
  phrasing_ops: 7
  slug: gracenote-match-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Media API from Gracenote — 1 operation(s) for media.
  name: Gracenote Media API
  phrasing_intents:
  - id: getV1Media
    intent: Get media objects changed since an update
    question: How do I get TV schedule data that changed since my last sync?
  phrasing_ops: 1
  slug: gracenote-media-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The movie-presentation API from Gracenote — 5 operation(s) for movie-presentation.
  name: Gracenote Movie Presentation API
  phrasing_intents:
  - id: createMoviePresentationWithVersion
    intent: Create a presentation under a movie version
    question: How do I create a movie presentation under a specific movie version?
  - id: mapMoviePresentationsToVersion
    intent: Map movie presentations to versions
    question: How do I assign movie presentations to their versions in the relaxed hierarchy?
  - id: deleteMoviePresentationToVersionMapping
    intent: Unmap a presentation from its version
    question: How do I make a presentation a relaxed presentation by removing its version link?
  - id: getMoviePresentations
    intent: Query movie presentations
    question: Which movie presentations exist for a given movie root?
  - id: createMoviePresentation
    intent: Create a movie presentation without a version
    question: How do I create a movie presentation that isn't tied to any version?
  - id: getMoviePresentation
    intent: Get a movie presentation
    question: What are the details of one movie presentation?
  - id: updateMoviePresentation
    intent: Update a movie presentation
    question: How do I change the title of an existing movie presentation?
  - id: deleteMoviePresentation
    intent: Delete a movie presentation
    question: How do I delete a movie presentation?
  phrasing_ops: 8
  slug: gracenote-movie-presentation-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The movie-root API from Gracenote — 2 operation(s) for movie-root.
  name: Gracenote Movie Root API
  phrasing_intents:
  - id: createMovieRoot
    intent: Create a movie root
    question: How do I create a movie root with a title and sub-type?
  - id: getMovieRoot
    intent: Look up a movie root by ID
    question: How do I fetch a movie's root using its Gracenote ID?
  - id: updateMovieRoot
    intent: Update a movie root
    question: How do I change the title of an existing movie root?
  - id: deleteMovieRoot
    intent: Delete a movie root and its versions
    question: How do I delete a movie root and all of its versions and presentations?
  phrasing_ops: 4
  slug: gracenote-movie-root-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The movie-version API from Gracenote — 3 operation(s) for movie-version.
  name: Gracenote Movie Version API
  phrasing_intents:
  - id: createMovieVersion
    intent: Create a movie version under a movie root
    question: How do I add a new version of a movie under its root ID?
  - id: getMovieVersions
    intent: Search movie versions
    question: Which versions exist for a given movie root?
  - id: getMovieVersion
    intent: Get a movie version
    question: What are the details of one movie version?
  - id: updateMovieVersion
    intent: Update a movie version
    question: How do I change the title of an existing movie version?
  - id: deleteMovieVersion
    intent: Delete a movie version
    question: How do I delete a movie version and its presentations?
  phrasing_ops: 5
  slug: gracenote-movie-version-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Movies in Theatres API from Gracenote — 6 operation(s) for movies in theatres.
  name: Gracenote Movies in Theatres API
  phrasing_intents:
  - id: getV11MoviesShowings
    intent: List movies playing in local theatres
    question: What movies are playing in theatres near me this week?
  - id: getV11Theatres
    intent: Find theatres near a location
    question: Which theatres are showing movies near a given zip code?
  - id: getV11TheatresByTheatreId
    intent: Get details for one theatre
    question: What are the details of a specific theatre?
  - id: getV11TheatresByTheatreIdShowings
    intent: Get showtimes at one theatre
    question: When is a movie playing at a specific theatre?
  - id: getV11MoviesByMovieIdShowings
    intent: Get showtimes for one movie
    question: Which theatres are showing a particular movie?
  - id: getV11MoviesFutureReleases
    intent: List movies coming out on a date
    question: What movies are coming out on a given release date?
  phrasing_ops: 6
  slug: gracenote-movies-in-theatres-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Movies on TV API from Gracenote — 3 operation(s) for movies on tv.
  name: Gracenote Movies on TV API
  phrasing_intents:
  - id: getV11MoviesAirings
    intent: List movies airing on a TV lineup
    question: Which movies are airing on a TV lineup over a given time period?
  - id: getV11MoviesByRootIdVersions
    intent: List versions of a movie
    question: What versions exist for a given movie?
  - id: getV11MoviesByRootIdAirings
    intent: List airings of a movie
    question: When is a specific movie airing on a TV lineup?
  phrasing_ops: 3
  slug: gracenote-movies-on-tv-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to music content.
  name: Gracenote Music API
  phrasing_intents:
  - id: getArtistsByArtistID
    intent: Get an artist's details by ID
    question: How do I look up a single artist's name and bio by their artist ID?
  - id: getAlbumeditionsByAlbumEditionID
    intent: Get an album edition's details by ID
    question: How do I fetch the details of one album edition by its ID?
  - id: getRecordingsByRecordingID
    intent: Get a recording's details by ID
    question: How do I look up one song's details by its recording ID?
  phrasing_ops: 3
  slug: gracenote-music-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: Retrieve social media links for movies and TV series.
  name: Gracenote Online Social API
  phrasing_intents:
  - id: getSocialLinks
    intent: Get social media links for a movie or TV series
    question: Where can I find the social media links for a movie or TV series?
  phrasing_ops: 1
  slug: gracenote-online-social-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: Retrieve online video availability and metadata for episodes, series, movies, and specials.
  name: Gracenote Online Video API
  phrasing_intents:
  - id: getSingleEpisode
    intent: Get information about one TV episode
    question: How do I look up a single TV episode by its TMS ID?
  - id: getMultipleEpisodes
    intent: Get information about several TV episodes
    question: Can I fetch details for a list of TV episodes in one call?
  - id: getSeries
    intent: Get information about a TV series
    question: How do I get the series details for a TV show?
  - id: getMovie
    intent: Get information about a movie
    question: How do I look up a movie by its TMS ID?
  - id: getSpecial
    intent: Get information about a TV special
    question: How do I get details for a TV special?
  phrasing_ops: 5
  slug: gracenote-online-video-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Overall Endpoints API from Gracenote — 4 operation(s) for overall endpoints.
  name: Gracenote Overall Endpoints API
  phrasing_intents:
  - id: OverallInfo
    intent: Get overall info for a race
    question: How do I get the overall classification for a race?
  - id: ResultsbyOverall
    intent: Get race results for an overall
    question: What were the results of a race overall?
  - id: ClassificationsbyOverall
    intent: Get classifications for an overall
    question: Which riders finished in the overall classification?
  - id: IntermediatesbyOverall
    intent: Get intermediate results for an overall
    question: What were the intermediate times for a race overall?
  phrasing_ops: 4
  slug: gracenote-overall-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Person Endpoints API from Gracenote — 1 operation(s) for person endpoints.
  name: Gracenote Person Endpoints API
  phrasing_intents:
  - id: PersonInfo
    intent: Look up a sports person
    question: How do I get a player's bio and stats from a person ID?
  phrasing_ops: 1
  slug: gracenote-person-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Phase Endpoints API from Gracenote — 4 operation(s) for phase endpoints.
  name: Gracenote Phase Endpoints API
  phrasing_intents:
  - id: PhaseInfo
    intent: Get a phase's details
    question: What are the details of a phase in the Global Sports Data lookup?
  - id: ResultsbyPhase
    intent: List results for a phase
    question: What were the results of a phase?
  - id: ClassificationsbyPhase
    intent: List classifications for a phase
    question: Which teams or players are classified in a phase?
  - id: IntermediatesbyPhase
    intent: List intermediate results for a phase
    question: What are the intermediate standings or results of a phase?
  phrasing_ops: 4
  slug: gracenote-phase-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to podcast metadata.
  name: Gracenote Podcasts API
  phrasing_intents:
  - id: getPodcastsByPodcastID
    intent: Get a podcast series
    question: How do I get the details of a podcast series by its ID?
  - id: getPodcastsByPodcastIDEpisodesByPodcastEpisodeID
    intent: Get one episode of a podcast
    question: How do I fetch a single episode of a podcast series?
  phrasing_ops: 2
  slug: gracenote-podcasts-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The program-summaries API from Gracenote — 1 operation(s) for program-summaries.
  name: Gracenote Program Summaries API
  phrasing_intents:
  - id: getProgramSummaries
    intent: List program summaries in a catalog
    question: Which programs are in a source's catalog?
  phrasing_ops: 1
  slug: gracenote-program-summaries-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The publish API from Gracenote — 2 operation(s) for publish.
  name: Gracenote Publish API
  phrasing_intents:
  - id: bulkPublishPresentations
    intent: Submit several presentations for publishing
    question: How do I publish many movies, shows or episodes in one request?
  - id: publishPresentation
    intent: Submit one presentation for publishing
    question: How do I publish a single movie or show by gnID?
  phrasing_ops: 2
  slug: gracenote-publish-api
- baseURL: https://api.gmd.music.gracenote.com/v3
  baseurl_source: declared
  description: The Recordings API from Gracenote — 4 operation(s) for recordings.
  name: Gracenote Recordings API
  phrasing_intents:
  - id: getRecordingsSearch
    intent: Search recordings by name and artist
    question: How do I find a recording by its name and the artist who performed it?
  - id: getRecordingsByIdType
    intent: Look up recordings by ID type
    question: How do I fetch recordings when I already know their ID type?
  - id: getRecordingsLookup
    intent: Look up recordings by ID with strict matching
    question: How do I look up a recording by ISRC and get a 404 if it's not found?
  - id: getRecordingsExplore
    intent: Explore recordings by artist, genre or mood
    question: What are the most consumed recordings globally over the past year?
  phrasing_ops: 4
  slug: gracenote-recordings-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to content search.
  name: Gracenote Search API
  phrasing_intents:
  - id: getSearch
    intent: Search podcasts, episodes and video content
    question: How do I find a movie or TV show by title?
  phrasing_ops: 1
  slug: gracenote-search-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Series Endpoints API from Gracenote — 3 operation(s) for series endpoints.
  name: Gracenote Series Endpoints API
  phrasing_intents:
  - id: SeriesInfo
    intent: Get a series' basic info
    question: What are the basic details of a sports series?
  - id: LeagueOverviewbySeries
    intent: Get a league overview for a series
    question: Which league does a series belong to?
  - id: SeriesSeasonsbySeries
    intent: List the seasons of a series
    question: What seasons has a series played?
  phrasing_ops: 3
  slug: gracenote-series-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Series Season Endpoints API from Gracenote — 2 operation(s) for series season endpoints.
  name: Gracenote Series Season Endpoints API
  phrasing_intents:
  - id: SeriesSeasonInfo
    intent: Get a series season's info
    question: What are the details of a series season?
  - id: LeagueOverviewbySeriesSeason
    intent: Get a league overview for a series season
    question: How do I get the league overview for a series season?
  phrasing_ops: 2
  slug: gracenote-series-season-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The show-episode API from Gracenote — 3 operation(s) for show-episode.
  name: Gracenote Show Episode API
  phrasing_intents:
  - id: createShowEpisode
    intent: Add an episode to a show season
    question: How do I add a new episode to a show season?
  - id: searchShowEpisodes
    intent: Find episodes of a show season
    question: Which episodes exist for a given show season?
  - id: getShowEpisode
    intent: Get one episode by ID
    question: What are the details of a single show episode?
  - id: updateShowEpisode
    intent: Update an episode's details
    question: How do I change the title or release date of an existing episode?
  - id: deleteShowEpisode
    intent: Delete a show episode
    question: How do I remove an episode from a show season?
  phrasing_ops: 5
  slug: gracenote-show-episode-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The show-presentation API from Gracenote — 5 operation(s) for show-presentation.
  name: Gracenote Show Presentation API
  phrasing_intents:
  - id: createShowPresentation
    intent: Create a show presentation under a show version
    question: How do I create a show presentation that belongs to a show version?
  - id: mapShowPresentationsToVersion
    intent: Map show presentations to versions
    question: How do I attach show presentations to their versions in bulk?
  - id: deleteShowPresentationToVersionMapping
    intent: Remove a presentation's version mapping
    question: How do I make a presentation a relaxed presentation without a version parent?
  - id: getShowPresentations
    intent: Find show presentations by filter
    question: Which show presentations belong to a particular show root?
  - id: createShowPresentationWithoutVersion
    intent: Create a presentation without a show version
    question: How do I create a show presentation that isn't linked to any show version?
  - id: getShowPresentation
    intent: Get a show presentation
    question: What are the details of one show presentation?
  - id: updateShowPresentation
    intent: Update a show presentation
    question: How do I change the cast or crew of an existing presentation?
  - id: deleteShowPresentation
    intent: Delete a show presentation and its children
    question: How do I delete a show presentation along with all its seasons and episodes?
  phrasing_ops: 8
  slug: gracenote-show-presentation-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The show-root API from Gracenote — 2 operation(s) for show-root.
  name: Gracenote Show Root API
  phrasing_intents:
  - id: createShowRoot
    intent: Create a show root
    question: How do I create a show root for a TV program?
  - id: getShowRoot
    intent: Get a show root
    question: What title and sub-type does a show root have?
  - id: updateShowRoot
    intent: Update a show root
    question: Can I change the title of an existing show root?
  - id: deleteShowRoot
    intent: Delete a show root
    question: What happens to seasons and episodes when I delete a show root?
  phrasing_ops: 4
  slug: gracenote-show-root-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The show-season API from Gracenote — 3 operation(s) for show-season.
  name: Gracenote Show Season API
  phrasing_intents:
  - id: createShowSeason
    intent: Create a season of a show presentation
    question: How do I add a season to a show presentation?
  - id: searchShowSeasons
    intent: Search seasons of a show presentation
    question: Which seasons exist for a show presentation?
  - id: getShowSeason
    intent: Get a season of a show presentation
    question: What are the details of one season of a show presentation?
  - id: updateShowSeason
    intent: Update a season of a show presentation
    question: How do I change the cast or crew of a show season?
  - id: deleteShowSeason
    intent: Delete a season of a show presentation
    question: What happens to a show season's episodes when I delete it?
  phrasing_ops: 5
  slug: gracenote-show-season-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The show-version API from Gracenote — 3 operation(s) for show-version.
  name: Gracenote Show Version API
  phrasing_intents:
  - id: createShowVersion
    intent: Create a version of a show
    question: How do I register a new version of a TV show under its show root?
  - id: getShowVersions
    intent: Search show versions
    question: Which versions exist across all shows?
  - id: getShowVersion
    intent: Get a show version
    question: What are the details of one show version?
  - id: updateShowVersion
    intent: Update a show version
    question: How do I change the title of an existing show version?
  - id: deleteShowVersion
    intent: Delete a show version
    question: How do I remove a show version and everything under it?
  phrasing_ops: 5
  slug: gracenote-show-version-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The SourcePrograms APIs API from Gracenote — 1 operation(s) for sourceprograms apis.
  name: Gracenote SourcePrograms APIs API
  phrasing_intents:
  - id: getV3SourcePrograms
    intent: Get source program metadata updates
    question: How do I get the source program metadata changed since a given update ID?
  phrasing_ops: 1
  slug: gracenote-sourceprograms-apis-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Sources API from Gracenote — 1 operation(s) for sources.
  name: Gracenote Sources API
  phrasing_intents:
  - id: getV1Sources
    intent: Get source objects for schedule data
    question: How do I pull the TV schedule source objects changed since a given update ID?
  phrasing_ops: 1
  slug: gracenote-sources-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Sport Endpoints API from Gracenote — 4 operation(s) for sport endpoints.
  name: Gracenote Sport Endpoints API
  phrasing_intents:
  - id: SportInfo
    intent: Get information about a sport
    question: What are the details of a given sport?
  - id: SeriesbySport
    intent: List series in a sport
    question: Which series are played in a sport?
  - id: LeaguesbySport
    intent: List leagues in a sport
    question: What leagues exist in a sport?
  - id: ScheduleandResultsbySport
    intent: Get a sport's schedule and results
    question: What games and results are scheduled for a sport?
  phrasing_ops: 4
  slug: gracenote-sport-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Sports APIs API from Gracenote — 7 operation(s) for sports apis.
  name: Gracenote Sports APIs API
  phrasing_intents:
  - id: getV3Organizations
    intent: Get conference and team organizations
    question: Which conferences and teams are in the sports database?
  - id: getV3Teams
    intent: Get team updates or metadata
    question: How do I get the latest team data?
  - id: getV3Universities
    intent: Get university data
    question: What university data is available?
  - id: getV3Venues
    intent: Get venue updates or metadata
    question: How do I get the latest venue data?
  - id: getV3Sports
    intent: Get sport updates or metadata
    question: What sports are in the database?
  - id: getV3SportsEvents
    intent: Get sports event updates or metadata
    question: How do I get the latest sports event data?
  - id: getV3SportsSchedules
    intent: Get sports event schedules
    question: How do I get sports event schedules by league and date?
  phrasing_ops: 7
  slug: gracenote-sports-apis-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Team Endpoints API from Gracenote — 4 operation(s) for team endpoints.
  name: Gracenote Team Endpoints API
  phrasing_intents:
  - id: TeamInfo
    intent: Get a team's profile
    question: What is the name, city and league of a team?
  - id: ScheduleandResultsbyTeam
    intent: Get a team's schedule and results
    question: When does a team play next and what were their results?
  - id: PreviousResultsbyTeam
    intent: Get a team's previous results
    question: What did a team win or lose in past seasons?
  - id: LeagueandLeagueSeasonsbyTeam
    intent: Get a team's league and seasons
    question: Which league has a team played in and in which seasons?
  phrasing_ops: 4
  slug: gracenote-team-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Tier, Conference and Division Endpoints API from Gracenote — 14 operation(s) for tier, conference and division endpoints.
  name: Gracenote Tier, Conference and Division Endpoints API
  phrasing_intents:
  - id: TierInfo
    intent: Look up a league tier
    question: What teams and standings belong to a particular tier?
  - id: ConferenceInfo
    intent: Look up a conference
    question: Which teams are in a given conference?
  - id: DivisionInfo
    intent: Look up a division
    question: What teams play in a particular division?
  - id: TiersbyLeague
    intent: List a league's tiers
    question: What tiers make up a league?
  - id: TiersbyLeagueSeason
    intent: List a league season's tiers
    question: Which tiers existed in a past league season?
  - id: ScheduleandResultsbyLeagueandTier
    intent: Get a league tier's schedule and results
    question: What games did a league tier play between two dates?
  - id: ScheduleandResultsbyLeagueandConference
    intent: Get a conference's scores in a time range
    question: How do I get the schedule and results for a conference over a date range?
  - id: ScheduleandResultsbyLeagueandDivision
    intent: Get a league division's schedule and results
    question: How do I get the schedule and results for a division in a league over a date range?
  phrasing_ops: 14
  slug: gracenote-tier-conference-and-division-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Tracks API from Gracenote — 1 operation(s) for tracks.
  name: Gracenote Tracks API
  phrasing_intents:
  - id: getTracksByIdType
    intent: Look up tracks by ID type
    question: Can I look up a track by ISRC or UPC using its ID type?
  phrasing_ops: 1
  slug: gracenote-tracks-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Update Endpoints API from Gracenote — 13 operation(s) for update endpoints.
  name: Gracenote Update Endpoints API
  phrasing_intents:
  - id: getTvSportsDataSports
    intent: Get the sports list
    question: What sports does the sports data update include?
  - id: getTvSportsDataDisciplines
    intent: Get the sport disciplines list
    question: Which disciplines belong to each sport?
  - id: getTvSportsDataEvents
    intent: Get the sports events list
    question: What matches and league seasons are included in the events list?
  - id: getTvSportsDataOrganizations
    intent: Get the sports organizations list
    question: Which teams, leagues and divisions are in the organizations list?
  - id: getTvSportsDataPersons
    intent: Get the people list
    question: Who are the players and officials in the people list?
  - id: getTvSportsDataVenues
    intent: Get the sports venues list
    question: Which stadiums and arenas are in the venues list?
  - id: getTvSportsDataEventParticipants
    intent: Get event participants and stats
    question: Which teams, players and venues took part in each event, with their stats?
  - id: getTvSportsDataEventClassifications
    intent: Get event classifications
    question: What classifications exist for sports events?
  phrasing_ops: 13
  slug: gracenote-update-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Venue Endpoints API from Gracenote — 1 operation(s) for venue endpoints.
  name: Gracenote Venue Endpoints API
  phrasing_intents:
  - id: VenueInfo
    intent: Look up a venue
    question: What are the details of a sports venue?
  phrasing_ops: 1
  slug: gracenote-venue-endpoints-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to video program content.
  name: Gracenote Video API
  phrasing_intents:
  - id: getProgramsByProgramID
    intent: Get a program by its ID
    question: How do I fetch the details of one program by its program ID?
  phrasing_ops: 1
  slug: gracenote-video-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Video Descriptors Taxonomy Items API from Gracenote — 1 operation(s) for video descriptors taxonomy items.
  name: Gracenote Video Descriptors Taxonomy Items API
  phrasing_intents:
  - id: getV1Videodescriptortaxonomyitems
    intent: Get the video descriptor taxonomy
    question: What video descriptor types exist in the taxonomy?
  phrasing_ops: 1
  slug: gracenote-video-descriptors-taxonomy-items-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Video Popularity API from Gracenote — 1 operation(s) for video popularity.
  name: Gracenote Video Popularity API
  phrasing_intents:
  - id: getV1VideoPopularity
    intent: Get video popularity scores
    question: How popular are TV shows and movies right now?
  phrasing_ops: 1
  slug: gracenote-video-popularity-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The vocabulary API from Gracenote — 1 operation(s) for vocabulary.
  name: Gracenote Vocabulary API
  phrasing_intents:
  - id: getVocabulary
    intent: Get the Gracenote vocabulary
    question: What vocabulary lists does Gracenote provide?
  phrasing_ops: 1
  slug: gracenote-vocabulary-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: API endpoints related to radio station metadata.
  name: Gracenote Radio Stations API
  phrasing_intents:
  - id: getRadiostations
    intent: Find local radio stations by location
    question: Which FM radio stations are near my current location?
  - id: getRadiostationsByRadioStationID
    intent: Get one radio station by ID
    question: What are the details of a specific radio station?
  phrasing_ops: 2
  slug: gracenote-radio-stations-api
- baseURL: https://data.tmsapi.com/v1.1
  baseurl_source: declared
  description: The Publications API from Gracenote — 1 operation(s) for publications.
  name: Gracenote Publications API
  phrasing_intents:
  - id: getPublications
    intent: List program publications
    question: Which program publications are ready to publish?
  phrasing_ops: 1
  slug: gracenote-publications-api
artifact_total: 99
collections:
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities API
  slug: open-gracenote-celebrities-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Lineups API
  slug: open-gracenote-lineups-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Movies API
  slug: open-gracenote-movies-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Programs API
  slug: open-gracenote-programs-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Series API
  slug: open-gracenote-series-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Sports API
  slug: open-gracenote-sports-api
- collection_type: open
  name: Gracenote OnConnect TMS Celebrities Stations API
  slug: open-gracenote-stations-api
- collection_type: open
  name: Gracenote OnConnect TMS API
  slug: open-gracenote
common:
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-on-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-on-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-onconnect-lookup-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-onconnect-lookup-apis-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gracenote/skills/gracenote-tv-listings-with-onconnect.md
  title: ''
  type: AgentSkill
  url: skills/gracenote-tv-listings-with-onconnect.md
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-gvd-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-gvd-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-gn-ids-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-gn-ids-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gracenote/skills/gracenote-publish-a-movie-to-gn-ids.md
  title: ''
  type: AgentSkill
  url: skills/gracenote-publish-a-movie-to-gn-ids.md
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-gmd-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-gmd-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-gmd-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-gmd-api-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-nexus-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-nexus-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-global-sports-data-lookup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-global-sports-data-lookup-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gracenote/skills/gracenote-sports-schedule-and-standings.md
  title: ''
  type: AgentSkill
  url: skills/gracenote-sports-schedule-and-standings.md
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-global-sports-data-update-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-global-sports-data-update-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/overlays/gracenote-online-video-social-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gracenote-online-video-social-apis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gracenote/capabilities/gracenote-capability-edges.yml
  title: Gracenote Business Capability Map
  type: CapabilityMap
  url: capabilities/gracenote-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gracenote/agentic-access/gracenote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gracenote-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gracenote/security/gracenote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gracenote-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gracenote/authentication/gracenote-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gracenote-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gracenote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gracenote
- group: company
  title: ''
  type: Website
  url: https://www.gracenote.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.tmsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devportal.gracenote.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tmsapi.com/Getting_Started
- group: operate
  title: ''
  type: Support
  url: https://www.gracenote.com/support/
- group: other
  title: ''
  type: Products
  url: https://www.gracenote.com/products/
- group: other
  title: ''
  type: Parent
  url: https://www.nielsen.com/
- group: company
  title: ''
  type: Blog
  url: https://gracenote.com/insights/
- group: agent
  href: https://artifacts.apis.io/gracenote/mcp/gracenote-mcp.yml
  title: Gracenote Video + Sports MCP Servers
  type: MCPServer
  url: mcp/gracenote-mcp.yml
- group: build
  href: https://artifacts.apis.io/gracenote/mcp/gracenote-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gracenote-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gracenote/well-known/gracenote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gracenote-well-known.yml
- group: agent
  href: https://artifacts.apis.io/gracenote/llms/gracenote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gracenote-llms.txt
- group: agent
  href: https://artifacts.apis.io/gracenote/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gracenote/conventions/gracenote-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gracenote-conventions.yml
- group: design
  href: https://artifacts.apis.io/gracenote/errors/gracenote-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gracenote-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gracenote/lifecycle/gracenote-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gracenote-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gracenote/lifecycle/gracenote-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gracenote-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gracenote/changelog/gracenote-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gracenote-changelog.yml
- group: design
  href: https://artifacts.apis.io/gracenote/conformance/gracenote-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gracenote-conformance.yml
- group: design
  href: https://artifacts.apis.io/gracenote/data-model/gracenote-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gracenote-data-model.yml
- group: build
  href: https://artifacts.apis.io/gracenote/packages/gracenote-packages.yml
  title: ''
  type: Packages
  url: packages/gracenote-packages.yml
- group: build
  href: https://artifacts.apis.io/gracenote/packages/gracenote-packages.yml
  title: ''
  type: SDKs
  url: packages/gracenote-packages.yml
- group: start
  href: https://artifacts.apis.io/gracenote/sandbox/gracenote-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gracenote-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/gracenote/plans/gracenote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gracenote-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gracenote/rate-limits/gracenote-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gracenote-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gracenote/finops/gracenote-finops.yml
  title: ''
  type: FinOps
  url: finops/gracenote-finops.yml
- group: auth
  href: https://artifacts.apis.io/gracenote/security/gracenote-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gracenote-vulnerability-disclosure.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devportal.gracenote.com/
- group: docs
  title: ''
  type: APIReference
  url: https://devportal.gracenote.com/catalog
- group: start
  title: ''
  type: SignUp
  url: https://devportal.gracenote.com/register
- group: start
  title: ''
  type: Login
  url: https://devportal.gracenote.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gracenote.com/gracenote-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gracenote.com/gracenote-website-privacy-notice/
created: '2026-03-16'
description: Gracenote, a Nielsen company, provides entertainment metadata, content recognition technology, and developer APIs for the TV, video, music, sports and automotive industries, powering content discovery, search and personalization across linear and streaming services worldwide. It publishes ten first-party OpenAPI 3.1.1 definitions covering 298 operations — TV schedules and program data (On API, OnConnect, GVD), the GN IDS content-submission API, global music data (GMD v2 and v3 Beta), automotive in-car entertainment (Nexus) and global sports data — plus two production Model Context Protocol servers for video and sports that ground LLM answers in Gracenote's verified metadata. Access is licensed through sales rather than self-serve.
finops:
- has_sources: true
  method: derived
  name: Gracenote Finops
  primary_unit: ''
  service_category: ''
  slug: gracenote-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gracenote.png
layout: provider
mcp_servers:
- description: Gracenote publishes two production, hosted Model Context Protocol servers — a Video MCP Server and a Sports MCP Server — that ground LLM responses in Gracenote's verified entertainment and sports meta
  name: Gracenote MCP Servers
  slug: gracenote-mcp-servers
modified: '2026-09-12'
name: Gracenote
nav: Providers
network: true
overview: 'Gracenote publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Celebrities API, Lineups API, Movies API, and 75 more. Tagged areas include Artificial Intelligence, Automotive, Content Metadata, Entertainment, and MCP.


  The Gracenote catalog on APIs.io includes 1 Spectral governance ruleset.


  Gracenote''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, changelog, sandbox, and 45 more developer resources.'
plans:
- name: Gracenote Plans Pricing
  plan_count: 0
  slug: gracenote-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Gracenote Rate Limits
  slug: gracenote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Gracenote API Rules
  rule_count: 48
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 10
  slug: gracenote-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.75
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 21.4
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 18.9
      derived: 0
      marker_coverage: 0.0
      total: 74
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gracenote/gracenote-2026-06-20T182312.png
security:
- kind: authentication
  name: Gracenote Authentication
  slug: gracenote-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Gracenote Domain Security
  slug: gracenote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gracenote Vulnerability Disclosure
  slug: gracenote-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: gracenote-mcp-grounded-answers
  slug: gracenote-mcp-grounded-answers
  url: https://artifacts.apis.io/gracenote/skills/gracenote-mcp-grounded-answers.md
- name: gracenote-publish-a-movie-to-gn-ids
  slug: gracenote-publish-a-movie-to-gn-ids
  url: https://artifacts.apis.io/gracenote/skills/gracenote-publish-a-movie-to-gn-ids.md
- name: gracenote-sports-schedule-and-standings
  slug: gracenote-sports-schedule-and-standings
  url: https://artifacts.apis.io/gracenote/skills/gracenote-sports-schedule-and-standings.md
- name: gracenote-tv-listings-with-onconnect
  slug: gracenote-tv-listings-with-onconnect
  url: https://artifacts.apis.io/gracenote/skills/gracenote-tv-listings-with-onconnect.md
slug: gracenote
tags:
- Artificial Intelligence
- Automotive
- Content Metadata
- Entertainment
- MCP
- Music
- Nielsen
- Sports
- Sports Data
- Streaming
- Television
- Video
- Video Metadata
website: https://www.gracenote.com/
---
