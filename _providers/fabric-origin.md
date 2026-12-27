---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fabric Origin Agentic Access
  operation_count: 121
  slug: fabric-origin-agentic-access
  summary_line: 121 operations · 4 acting
api_count: 14
apis:
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Entertainment API ingests and serves metadata for movies, television shows, and games, including identifiers used to retrieve associated videos and images from sibling APIs. Responses are availabl
  name: Fabric Origin Entertainment API
  phrasing_intents:
  - id: SearchEntertainmentSearch_Get
    intent: Search entertainment programs
    question: What shows were released in a given year range?
  - id: SearchEntertainmentSearch_Post
    intent: Search movies, shows, seasons, episodes and games
    question: Can I search movies, shows, seasons, episodes and games with many filters in one request body?
  - id: SearchEntertainmentAutoCompleteAutocomplete_Get
    intent: Autocomplete entertainment titles
    question: Can I get autocomplete suggestions for a TV show title as I type?
  - id: SearchEntertainmentAutoCompleteTitleAutocompleteTitle_Get
    intent: Autocomplete entertainment title suggestions
    question: How do I get autocomplete suggestions for a TV show title starting with a letter?
  - id: GetCelebrityIvaRatingsCelebrityRatings_Get
    intent: List celebrity ratings
    question: Where can I see the celebrity ratings IVA publishes?
  - id: GetEpisodeChangeHistoryChangesEpisodesHistory_Get
    intent: List changed episode IDs
    question: Which episodes have been updated since a given date?
  - id: GetEpisodeChangeHistoryWithEntityChangesEpisodesHistoryWithEntity_Get
    intent: List changed episode IDs with entity details
    question: What specific fields changed on each episode?
  - id: GetMovieChangeHistoryChangesMoviesHistory_Get
    intent: List changed movie IDs
    question: Which movies were added or changed since a given date?
  phrasing_ops: 23
  slug: entertainment-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Celebrity API serves metadata about celebrities, including actors, directors, and other entertainment industry figures, with cross references to titles served by the Entertainment API.
  name: Fabric Origin Celebrity API
  phrasing_intents:
  - id: GetCelebrityRankedRankedSearch_Get
    intent: Find a celebrity by name ranked
    question: How do I find a celebrity whose name starts with a letter and is ranked?
  - id: SearchCelebritySearch_Get
    intent: Search celebrities by name or face details
    question: How do I find a celebrity by name in a specific culture?
  - id: SearchCelebritySearch_Post
    intent: Search celebrities with a POST body
    question: Can I send a list of celebrity IDs in a POST body to search?
  phrasing_ops: 3
  slug: celebrity-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Video API generates playable links for trailers and other video assets using video identifiers returned from the Entertainment API, allowing customers to embed Fabric Origin video content into the
  name: Fabric Origin Video API
  phrasing_intents:
  - id: GetClosedCaptionClosedCaptionsVideoId_Get
    intent: Download a video's closed caption file
    question: Can I get the WebVTT captions for a video?
  - id: GetVideoGetVideoId_Get
    intent: Get a signed URL to stream a video
    question: How do I stream a movie or episode video to a player?
  phrasing_ops: 2
  slug: video-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Image API provides access to images hosted on Fabric Origin's servers, including posters, stills, and promotional artwork referenced from the Entertainment and Celebrity APIs. Customers are encour
  name: Fabric Origin Image API
  phrasing_intents:
  - id: GetImageRedirectFilePathRedirect_Get
    intent: Get a redirect to an image file
    question: How do I get a download link for an image file?
  - id: GetImageBatchBatch_Post
    intent: Get several images by file path
    question: Can I fetch a batch of image files in one request?
  - id: GetScreenCaptureBatchScreenCapturesBatch_Post
    intent: Get screen capture images by file path
    question: Can I fetch a batch of screen capture images by path?
  - id: GetScreenCaptureRedirectScreenCapturesRedirect_Get
    intent: Get a redirect to a screen capture
    question: How do I get a download link for a video screen capture?
  phrasing_ops: 4
  slug: image-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Entertainment API from Fabric Origin — 14 operation(s) for entertainment.
  name: Fabric Origin Entertainment API
  phrasing_intents:
  - id: SearchEntertainmentSearch_Get
    intent: Search entertainment programs
    question: What shows were released in a given year range?
  - id: SearchEntertainmentSearch_Post
    intent: Search movies, shows, seasons, episodes and games
    question: Can I search movies, shows, seasons, episodes and games with many filters in one request body?
  - id: SearchEntertainmentAutoCompleteAutocomplete_Get
    intent: Autocomplete entertainment titles
    question: Can I get autocomplete suggestions for a TV show title as I type?
  - id: SearchEntertainmentAutoCompleteTitleAutocompleteTitle_Get
    intent: Autocomplete entertainment title suggestions
    question: How do I get autocomplete suggestions for a TV show title starting with a letter?
  - id: GetCelebrityIvaRatingsCelebrityRatings_Get
    intent: List celebrity ratings
    question: Where can I see the celebrity ratings IVA publishes?
  - id: GetEpisodeChangeHistoryChangesEpisodesHistory_Get
    intent: List changed episode IDs
    question: Which episodes have been updated since a given date?
  - id: GetEpisodeChangeHistoryWithEntityChangesEpisodesHistoryWithEntity_Get
    intent: List changed episode IDs with entity details
    question: What specific fields changed on each episode?
  - id: GetMovieChangeHistoryChangesMoviesHistory_Get
    intent: List changed movie IDs
    question: Which movies were added or changed since a given date?
  phrasing_ops: 23
  slug: fabric-origin-entertainment-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Images API from Fabric Origin — 4 operation(s) for images.
  name: Fabric Origin Images API
  phrasing_intents:
  - id: GetImageRedirectFilePathRedirect_Get
    intent: Get a redirect to an image file
    question: How do I get a download link for an image file?
  - id: GetImageBatchBatch_Post
    intent: Get several images by file path
    question: Can I fetch a batch of image files in one request?
  - id: GetScreenCaptureBatchScreenCapturesBatch_Post
    intent: Get screen capture images by file path
    question: Can I fetch a batch of screen capture images by path?
  - id: GetScreenCaptureRedirectScreenCapturesRedirect_Get
    intent: Get a redirect to a screen capture
    question: How do I get a download link for a video screen capture?
  phrasing_ops: 4
  slug: fabric-origin-images-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The Videos API from Fabric Origin — 2 operation(s) for videos.
  name: Fabric Origin Videos API
  phrasing_intents:
  - id: GetClosedCaptionClosedCaptionsVideoId_Get
    intent: Download a video's closed caption file
    question: Can I get the WebVTT captions for a video?
  - id: GetVideoGetVideoId_Get
    intent: Get a signed URL to stream a video
    question: How do I stream a movie or episode video to a player?
  phrasing_ops: 2
  slug: fabric-origin-videos-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: Theatrical showtimes and ticketing — geolocation lookup, nearby theaters, movies playing, and showtime groupings by date, theater, format and amenities, linked back to Origin title identifiers.
  name: Fabric Origin Fandango API
  phrasing_intents:
  - id: GetFandangoGeoLocationCityGeoLocationByCity_Get
    intent: Get a city's geo-location
    question: What latitude and longitude does Fandango return for a city?
  - id: GetFandangoGeoLocationPostalCodeGeoLocationByPostalCode_Get
    intent: Get a postal code's geo-location
    question: What coordinates are tied to a postal code?
  - id: GetFandangoMovieDisplayDatesMoviedisplay-dates_Get
    intent: Get display dates for a movie near a location
    question: Which dates is a movie playing near a zip code?
  - id: GetFandangoMovieShowtimeGroupingsMovieshowtime-groupings_Get
    intent: Get a movie's showtimes grouped by date and theater
    question: Which theaters are showing a movie on each date?
  - id: GetFandangoMovieByIdMovieById_Get
    intent: Get a movie
    question: What are the details of a movie by its ID?
  - id: GetFandangoMoviesMovies_Get
    intent: Search movies in theaters or coming soon
    question: What new movies are coming out soon?
  - id: GetFandangoShowtimeByIdShowtimeById_Get
    intent: Get a showtime by its ID
    question: What are the details of a single showtime?
  - id: GetFandangoShowtimesShowtimes_Get
    intent: Get showtimes for a theater or movie
    question: What showtimes are playing at a theater today?
  phrasing_ops: 12
  slug: fandango-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: Metascores and Metacritic reviews for movies and TV, keyed on Origin identifiers.
  name: Fabric Origin Metacritic API
  phrasing_intents:
  - id: GetMetacriticMovieMovieId_Get
    intent: Get a movie's Metacritic score
    question: What is the Metacritic score for a movie?
  - id: GetMetacriticTvTVId_Get
    intent: Get a TV show's Metacritic score
    question: What is the Metacritic score for a TV show?
  phrasing_ops: 2
  slug: metacritic-api
- description: The Origin Studio metadata management API — records, record lifecycles, fields, datasets, media, credits, contributors, data deliveries, data ingress, background jobs, audit, tenants and users. Follow
  name: Origin Studio Production API
  slug: origin-studio-api
- description: A hosted Model Context Protocol server over Origin Studio — metadata records, catalog operations and availability. Streamable HTTP on the root path, OAuth 2.0 with mandatory PKCE, acting as its own au
  name: Origin Studio MCP Server
  slug: origin-studio-mcp
- description: A hosted Model Context Protocol server over Origin Insights streaming market intelligence — availability, demand, TVOD pricing, subscription plans, platforms, supply, coming-soon and pre-built reports
  name: Origin Insights MCP Server
  slug: origin-insights-mcp
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The analytics API from Fabric Origin — 1 operation(s) for analytics.
  name: Fabric Origin Analytics API
  phrasing_intents:
  - id: GetGBUsageGBUsage_Get
    intent: Get GB usage by date and tag
    question: How many gigabytes did I use last month?
  phrasing_ops: 1
  slug: fabric-origin-analytics-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The common API from Fabric Origin — 39 operation(s) for common.
  name: Fabric Origin Common API
  phrasing_intents:
  - id: GetBasedOnCharacteristicsBasedOn_Get
    intent: List characteristic types for the Based On
    question: What characteristic types are available for the Based On?
  - id: GetFilmingLocationsCharacteristicsFilmingLocations_Get
    intent: List characteristic types for the Filming Location
    question: What characteristic types are available for the Filming Location?
  - id: GetMoodAndToneCharacteristicsMoodAndTone_Get
    intent: List characteristic types for Mood and Tone
    question: What characteristic types are available for Mood and Tone?
  - id: GetNarrativeLocationsCharacteristicsNarrativeLocations_Get
    intent: List characteristic types for Narrative Location
    question: What characteristic types are available for the Narrative Location?
  - id: GetSettingAndContextCharacteristicsSettingAndContext_Get
    intent: List characteristic types for Setting and Context
    question: What characteristic types are available for the Setting and Context?
  - id: GetSubjectAndTropeCharacteristicsSubjectAndTrope_Get
    intent: List characteristic types for Subject and Trope
    question: What characteristic types are available for the Subject and Trope?
  - id: GetDbCollectionItemsCollectionsCollectionIdItems_Get
    intent: List items in a collection
    question: What items are in a collection?
  - id: GetCollectionChildrenCollectionsChildren_Get
    intent: List child collections of a collection
    question: Which collections are children of a given collection?
  phrasing_ops: 40
  slug: fabric-origin-common-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The commonsense API from Fabric Origin — 2 operation(s) for commonsense.
  name: Fabric Origin Commonsense API
  phrasing_intents:
  - id: GetCommonSenseMovieMovieId_Get
    intent: Get Common Sense ratings for a movie
    question: What age rating and content notes does Common Sense Media give a movie?
  - id: GetCommonSenseMovieMovieId_Post
    intent: Get Common Sense ratings for a movie (POST)
    question: Can I fetch a movie's Common Sense rating with a POST body?
  - id: GetCommonSenseTVTVId_Get
    intent: Get Common Sense ratings for a TV program
    question: What age rating and content notes does Common Sense Media give a TV show?
  - id: GetCommonSenseTVTVId_Post
    intent: Get Common Sense ratings for a TV program (POST)
    question: Can I fetch a TV program's Common Sense rating with a POST body?
  phrasing_ops: 4
  slug: fabric-origin-commonsense-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The katchmedia API from Fabric Origin — 1 operation(s) for katchmedia.
  name: Fabric Origin Katchmedia API
  phrasing_intents:
  - id: GetKatchProgramMetaDataMetaData_Get
    intent: Get metadata for a Katch program
    question: What metadata is stored for a Katch program by its origin ID?
  phrasing_ops: 1
  slug: fabric-origin-katchmedia-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The rabbitrecommendations API from Fabric Origin — 1 operation(s) for rabbitrecommendations.
  name: Fabric Origin Rabbitrecommendations API
  phrasing_intents:
  - id: GetXroadMediaRecommendationsrecommendations_Get
    intent: Get entertainment program recommendations
    question: Can I get movie recommendations based on a film I liked?
  phrasing_ops: 1
  slug: fabric-origin-rabbitrecommendations-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The rev API from Fabric Origin — 3 operation(s) for rev.
  name: Fabric Origin Rev API
  phrasing_intents:
  - id: GetRevCaptionAttachmentContentIdAttachmentsTypecontent_Get
    intent: Get caption text for an order
    question: How do I download the caption text for a Rev caption order?
  - id: CreateRevCaptionOrderOrders_Post
    intent: Order captions for videos
    question: How do I order captions for a video?
  - id: GetRevCaptionsOrdersAll_Get
    intent: List caption orders
    question: Which caption orders have I placed?
  phrasing_ops: 3
  slug: fabric-origin-rev-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The rottentomatoes API from Fabric Origin — 4 operation(s) for rottentomatoes.
  name: Fabric Origin Rottentomatoes API
  phrasing_intents:
  - id: GetRottenTomatoesEpisodeEpisode_Get
    intent: Get Rotten Tomatoes scores for an episode
    question: What is the Rotten Tomatoes score for a specific episode?
  - id: GetRottenTomatoesMovieMovie_Get
    intent: Get Rotten Tomatoes scores for a movie
    question: What is the Rotten Tomatoes score for a movie?
  - id: GetRottenTomatoesSeasonSeason_Get
    intent: Get Rotten Tomatoes scores for a season
    question: What is the Rotten Tomatoes score for a TV season?
  - id: GetRottenTomatoesShowShow_Get
    intent: Get Rotten Tomatoes scores for a TV show
    question: What is the Rotten Tomatoes score for a TV show?
  phrasing_ops: 4
  slug: fabric-origin-rottentomatoes-api
- baseURL: https://api.origin.fabricdata.com
  baseurl_source: declared
  description: The tvgrid API from Fabric Origin — 21 operation(s) for tvgrid.
  name: Fabric Origin Tvgrid API
  phrasing_intents:
  - id: GetTvMediaMovieGenresgenresmovies_Get
    intent: List movie genres
    question: What movie genres does the TV Grid API support?
  - id: GetTvMediaShowGenresgenresshows_Get
    intent: List TV show genres
    question: What TV show genres does the TV Grid service support?
  - id: GetTvMediaSportGenresgenressports_Get
    intent: List sports genres
    question: What sports genres are available?
  - id: GetTvMediaLeaguesleagues_Get
    intent: List sports leagues
    question: Which sports leagues can I pull scores for?
  - id: GetTvMediaLeagueListingsleaguesLeagueIDlistings_Get
    intent: List a league's listings
    question: What games and events are scheduled for a sports league?
  - id: GetTvMediaTeamsleaguesLeagueIDteams_Get
    intent: List teams in a league
    question: Which teams belong to a given sports league?
  - id: GetTvMediaLineupsByPostalCodelineups_Get
    intent: Find TV lineups by postal code
    question: Which TV lineups are available in a given postal code?
  - id: GetTvMediaLineupByIDlineupsLineupID_Get
    intent: Get a TV lineup by ID
    question: What channels and stations are in a specific TV lineup?
  phrasing_ops: 21
  slug: fabric-origin-tvgrid-api
artifact_total: 37
asyncapis:
- description: ''
  name: Fabric Origin Events Webhooks
  slug: fabric-origin-events-webhooks
collections:
- collection_type: open
  name: Fabric Origin Data APIs Entertainment API
  slug: open-fabric-origin-entertainment-api
- collection_type: open
  name: Fabric Origin Data APIs Entertainment Images API
  slug: open-fabric-origin-images-api
- collection_type: open
  name: Fabric Origin Data APIs Entertainment Videos API
  slug: open-fabric-origin-videos-api
- collection_type: open
  name: Fabric Origin Entertainment Data APIs
  slug: open-fabric-origin
common:
- group: other
  href: https://artifacts.apis.io/fabric-origin/capabilities/fabric-origin-capability-edges.yml
  title: Fabric Origin Business Capability Map
  type: CapabilityMap
  url: capabilities/fabric-origin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fabric-origin/agentic-access/fabric-origin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fabric-origin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fabric-origin/security/fabric-origin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabric-origin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fabric-origin/authentication/fabric-origin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fabric-origin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fabricdata.com/
- group: other
  title: ''
  type: Knowledge Base
  url: https://knowledgebase.fabricdata.com/origin
- group: other
  title: ''
  type: Solutions
  url: https://knowledgebase.fabricdata.com/origin/solutions
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.origin.fabricdata.com/portal/login
- group: docs
  title: ''
  type: Documentation
  url: https://knowledgebase.fabricdata.com/origin/apis-all/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledgebase.fabricdata.com/origin
- group: docs
  title: ''
  type: APIReference
  url: https://knowledgebase.fabricdata.com/origin/apis-all
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledgebase.fabricdata.com/origin/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.fabricdata.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://developer.origin.fabricdata.com/portal/login
- group: operate
  title: ''
  type: Support
  url: https://metahive.atlassian.net/servicedesk/customer/portal/2
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.fabricdata.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fabricdata.com/trends
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fabricdata.com/pricing-models
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabricdata.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fabricdata.com/
- group: operate
  title: ''
  type: FAQ
  url: https://knowledgebase.fabricdata.com/origin/faq
- group: operate
  href: https://artifacts.apis.io/fabric-origin/changelog/fabric-origin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fabric-origin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/fabric-origin/llms/fabric-origin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabric-origin-llms.txt
- group: agent
  href: https://artifacts.apis.io/fabric-origin/mcp/fabric-origin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fabric-origin-mcp.yml
- group: build
  href: https://artifacts.apis.io/fabric-origin/mcp/fabric-origin-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fabric-origin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fabric-origin/well-known/fabric-origin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabric-origin-well-known.yml
- group: build
  href: https://artifacts.apis.io/fabric-origin/packages/fabric-origin-packages.yml
  title: ''
  type: Packages
  url: packages/fabric-origin-packages.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/conventions/fabric-origin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fabric-origin-conventions.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/conformance/fabric-origin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fabric-origin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fabric-origin/conformance/fabric-origin-conformance.yml
  title: ''
  type: Compliance
  url: conformance/fabric-origin-conformance.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/errors/fabric-origin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fabric-origin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/lifecycle/fabric-origin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fabric-origin-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fabric-origin/scopes/fabric-origin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fabric-origin-scopes.yml
- group: start
  href: https://artifacts.apis.io/fabric-origin/sandbox/fabric-origin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fabric-origin-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/data-model/fabric-origin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fabric-origin-data-model.yml
- group: design
  href: https://artifacts.apis.io/fabric-origin/asyncapi/fabric-origin-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fabric-origin-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fabric-origin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fabric-origin/plans/fabric-origin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fabric-origin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fabric-origin/rate-limits/fabric-origin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fabric-origin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fabric-origin/finops/fabric-origin-finops.yml
  title: ''
  type: FinOps
  url: finops/fabric-origin-finops.yml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-captions-translations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-captions-translations-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-celebrity-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-celebrity-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-common-metadata-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-common-metadata-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-common-sense-media-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-common-sense-media-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-entertainment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-entertainment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-fandango-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-fandango-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-images-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-images-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-katch-media-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-katch-media-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-metacritic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-metacritic-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-rabbit-recommendations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-rabbit-recommendations-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-rotten-tomatoes-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-rotten-tomatoes-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-tv-grid-online-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-tv-grid-online-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-video-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-video-analytics-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/overlays/fabric-origin-videos-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fabric-origin-videos-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fabric-origin/privacy/fabric-origin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabric-origin-privacy-policy.yml
created: '2025-03-01'
description: 'Fabric Origin is the entertainment metadata and market-intelligence arm of Fabric, the media software company formed from Xytech and IVA. Origin spans three products: Nexus, a family of 14 REST APIs serving movie, television, game and celebrity metadata plus images, trailers, TV listings, showtimes and licensed third-party ratings from Metacritic, Rotten Tomatoes, Common Sense Media and Katch; Studio, a JSON:API 1.1 metadata management platform with an SNS event surface; and Insights, streaming market intelligence across 1,000+ platforms and 249 countries. Fabric publishes machine-readable OpenAPI 3.1.1 for the whole Nexus surface, an llms.txt index at the company root, and two OAuth-governed hosted MCP servers — Origin Studio and Origin Insights — making it one of the more deliberately agent-ready entertainment-data providers in the catalog.'
finops:
- has_sources: true
  method: derived
  name: Fabric Origin Finops
  primary_unit: ''
  service_category: ''
  slug: fabric-origin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fabric-origin.png
layout: provider
mcp_servers:
- description: 'Fabric publishes two hosted Model Context Protocol servers inside the Origin product family: Origin Studio MCP (metadata records, catalog operations, availability) and Origin Insights MCP (streaming a'
  name: Fabric Origin MCP Servers
  slug: fabric-origin-mcp-servers
modified: '2026-09-07'
name: Fabric Origin
nav: Providers
network: true
overview: 'Fabric Origin publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Entertainment API, Celebrity API, Video API, and 17 more. Tagged areas include Entertainment, Metadata, Movies, Television, and Games.


  The Fabric Origin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fabric Origin''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 48 more developer resources.'
plans:
- name: Fabric Origin Plans Pricing
  plan_count: 1
  slug: fabric-origin-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Fabric Origin Rate Limits
  slug: fabric-origin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Fabric Origin API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: fabric-origin-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.84
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 51.5
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fabric-origin/fabric-origin-2026-06-20T181001.png
security:
- kind: authentication
  name: Fabric Origin Authentication
  slug: fabric-origin-authentication
  summary_line: apiKey/http/oauth2 · 0 schemes
- kind: domain-security
  name: Fabric Origin Domain Security
  slug: fabric-origin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: fabric-origin-catalog-change-tracking
  slug: fabric-origin-catalog-change-tracking
  url: https://artifacts.apis.io/fabric-origin/skills/fabric-origin-catalog-change-tracking.md
- name: fabric-origin-mcp-agent-access
  slug: fabric-origin-mcp-agent-access
  url: https://artifacts.apis.io/fabric-origin/skills/fabric-origin-mcp-agent-access.md
- name: fabric-origin-showtimes-and-ticketing
  slug: fabric-origin-showtimes-and-ticketing
  url: https://artifacts.apis.io/fabric-origin/skills/fabric-origin-showtimes-and-ticketing.md
- name: fabric-origin-title-lookup-and-enrichment
  slug: fabric-origin-title-lookup-and-enrichment
  url: https://artifacts.apis.io/fabric-origin/skills/fabric-origin-title-lookup-and-enrichment.md
slug: fabric-origin
tags:
- Entertainment
- Metadata
- Movies
- Television
- Games
- Celebrities
- Trailers
- Image
- TV Listings
- Market Intelligence
- Media
- MCP
website: https://www.fabricdata.com/
---
