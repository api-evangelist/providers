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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 2
  name: Trakt Agentic Access
  operation_count: 89
  slug: trakt-agentic-access
  summary_line: 89 operations · 31 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Upcoming and recently aired schedules for shows, episodes, and movies.
  name: Trakt Calendars API
  phrasing_intents:
  - id: getAllShowsCalendar
    intent: Get all shows airing over a period
    question: Which TV shows air over the next week?
  - id: getAllMoviesCalendar
    intent: Get all movies released over a period
    question: Which movies are released over the next month?
  - id: getMyShowsCalendar
    intent: Get shows airing for my account
    question: What shows are airing for my account this week?
  phrasing_ops: 3
  slug: trakt-calendars-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Movie and show certification reference data.
  name: Trakt Certifications API
  phrasing_intents:
  - id: getCertifications
    intent: List movie or show ratings certifications
    question: What age ratings and content certifications exist for movies?
  phrasing_ops: 1
  slug: trakt-certifications-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Comment threads, replies, likes, reactions.
  name: Trakt Comments API
  phrasing_intents:
  - id: getComment
    intent: Get a comment or reply
    question: How do I read a comment or reply on a Trakt post?
  - id: updateComment
    intent: Edit a comment or reply
    question: How do I edit a comment I already posted?
  - id: deleteComment
    intent: Delete a comment or reply
    question: How do I delete a comment I posted?
  - id: likeComment
    intent: Like a comment
    question: How do I like a comment on a Trakt post?
  - id: removeCommentLike
    intent: Unlike a comment
    question: How do I remove my like from a comment?
  phrasing_ops: 5
  slug: trakt-comments-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Country reference data.
  name: Trakt Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries a show or movie is available in
    question: Which countries is a particular show available in?
  phrasing_ops: 1
  slug: trakt-countries-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Episode metadata, ratings, comments, watching.
  name: Trakt Episodes API
  phrasing_intents:
  - id: getEpisode
    intent: Get one episode of a show
    question: What are the details of a specific episode of a TV show?
  phrasing_ops: 1
  slug: trakt-episodes-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Genre reference data.
  name: Trakt Genres API
  phrasing_intents:
  - id: getGenres
    intent: List genres for movies or shows
    question: What movie genres does Trakt support?
  phrasing_ops: 1
  slug: trakt-genres-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Language reference data.
  name: Trakt Languages API
  phrasing_intents:
  - id: getLanguages
    intent: List languages for a media type
    question: Which languages can I use for a media type?
  phrasing_ops: 1
  slug: trakt-languages-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Trending, popular, and personal lists.
  name: Trakt Lists API
  phrasing_intents:
  - id: getTrendingLists
    intent: List trending public lists
    question: Which public Trakt lists are trending right now?
  - id: getPopularLists
    intent: List popular public lists
    question: Which public lists are most popular?
  phrasing_ops: 2
  slug: trakt-lists-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Movie metadata, trending, watched, anticipated, popular, ratings, related, people.
  name: Trakt Movies API
  phrasing_intents:
  - id: getTrendingMovies
    intent: List movies watched most in the last 24 hours
    question: Which movies had the most viewers in the last day?
  - id: getPopularMovies
    intent: List the most popular movies
    question: What movies are most popular right now?
  - id: getMostWatchedMovies
    intent: List the most-watched movies for a period
    question: Which movies were watched by the most unique users this week?
  - id: getAnticipatedMovies
    intent: List the most anticipated movies
    question: What movies are people most looking forward to?
  - id: getBoxOfficeMovies
    intent: List the top U.S. box office movies
    question: What were the top 10 grossing movies in the U.S. last weekend?
  - id: getMovie
    intent: Get a movie's details
    question: What are the details of a specific movie?
  - id: getMovieRatings
    intent: Get a movie's ratings and distribution
    question: What rating has a movie received, and how are the ratings distributed?
  - id: getMovieStats
    intent: Get a movie's stats
    question: How many people have watched, played, collected or voted for a movie?
  phrasing_ops: 11
  slug: trakt-movies-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Television network reference data.
  name: Trakt Networks API
  phrasing_intents:
  - id: getNetworks
    intent: List television networks
    question: Which TV networks are available to track?
  phrasing_ops: 1
  slug: trakt-networks-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Personal notes attached to media items.
  name: Trakt Notes API
  phrasing_intents:
  - id: createNote
    intent: Add a personal note to a media item
    question: How do I add a personal note to a movie or episode?
  - id: getNote
    intent: Get a personal note
    question: What does a personal note on a media item say?
  - id: updateNote
    intent: Edit a personal note
    question: Can I change the wording of a note I already wrote?
  - id: deleteNote
    intent: Delete a personal note
    question: How do I remove a note I no longer want?
  phrasing_ops: 4
  slug: trakt-notes-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Person metadata, filmography, lists.
  name: Trakt People API
  phrasing_intents:
  - id: getPerson
    intent: Get a person's details
    question: Who is a particular actor or director in Trakt?
  - id: getPersonMovies
    intent: List a person's movies
    question: Which movies has a particular person acted in or crewed?
  - id: getPersonShows
    intent: List a person's TV shows
    question: Which TV shows has a particular person acted in or crewed?
  phrasing_ops: 3
  slug: trakt-people-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Personalized recommendations for movies and shows.
  name: Trakt Recommendations API
  phrasing_intents:
  - id: getMovieRecommendations
    intent: Get personalized movie recommendations
    question: What new movies are recommended for me?
  - id: hideMovieRecommendation
    intent: Hide a movie recommendation
    question: How do I hide a movie I don't want recommended?
  - id: getShowRecommendations
    intent: Get personalized show recommendations
    question: What TV shows are recommended for me?
  phrasing_ops: 3
  slug: trakt-recommendations-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Start, pause, and stop scrobbles for movies and episodes.
  name: Trakt Scrobble API
  phrasing_intents:
  - id: scrobbleStart
    intent: Start scrobbling a movie or episode
    question: How do I tell Trakt a user started watching a movie or TV episode?
  - id: scrobblePause
    intent: Pause a scrobble
    question: How do I pause a scrobble when playback is paused?
  - id: scrobbleStop
    intent: Finish or stop a scrobble
    question: How do I mark a movie or episode as finished watching?
  phrasing_ops: 3
  slug: trakt-scrobble-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Text and ID lookup across movies, shows, episodes, people, lists.
  name: Trakt Search API
  phrasing_intents:
  - id: searchText
    intent: Search media by text
    question: How do I search movies, shows or people by name?
  - id: searchById
    intent: Look up media by ID
    question: How do I find a movie by its IMDB ID?
  phrasing_ops: 2
  slug: trakt-search-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Season-level metadata and episodes.
  name: Trakt Seasons API
  phrasing_intents:
  - id: getSeasonEpisodes
    intent: Get all episodes of one season
    question: What episodes are in a particular season of a show?
  phrasing_ops: 1
  slug: trakt-seasons-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Show metadata, trending, watched, anticipated, popular, progress, seasons, episodes.
  name: Trakt Shows API
  phrasing_intents:
  - id: getTrendingShows
    intent: List shows trending over the last 24 hours
    question: Which shows are trending right now?
  - id: getPopularShows
    intent: List the most popular shows
    question: What shows are most popular right now?
  - id: getMostWatchedShows
    intent: List the most-watched shows in a period
    question: Which shows did people watch the most in the last week?
  - id: getAnticipatedShows
    intent: List the most anticipated shows
    question: What shows are most anticipated by Trakt users?
  - id: getShow
    intent: Get a single show's details
    question: What are the details of a specific show?
  - id: getShowSeasons
    intent: List all seasons of a show
    question: How many seasons does a show have, and how many episodes per season?
  - id: getShowWatchedProgress
    intent: Get a user's watched progress on a show
    question: How far have I watched on a particular show?
  - id: getShowPeople
    intent: List the cast and crew of a show
    question: Who is on the cast and crew of a show?
  phrasing_ops: 8
  slug: trakt-shows-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Studio reference data.
  name: Trakt Studios API
  phrasing_intents:
  - id: getStudios
    intent: List production studios
    question: Which production studios are in the Trakt database?
  phrasing_ops: 1
  slug: trakt-studios-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: History, watchlist, ratings, favorites, collection, playback progress.
  name: Trakt Sync API
  phrasing_intents:
  - id: getLastActivities
    intent: Get last sync activity timestamps
    question: When did I last sync my watched history, collection and playback?
  - id: getPlaybackProgress
    intent: Get my playback progress
    question: Where am I in the episodes I paused?
  - id: removePlaybackItem
    intent: Remove a playback item
    question: How do I clear a paused episode from my playback list?
  - id: getCollectionMovies
    intent: List my collected movies
    question: Which movies have I collected?
  - id: getCollectionShows
    intent: List my collected shows
    question: Which TV shows have I collected?
  - id: addToCollection
    intent: Add items to my collection
    question: How do I add a movie or show to my collection?
  - id: removeFromCollection
    intent: Remove items from my collection
    question: How do I take a movie out of my collection?
  - id: getWatchedMovies
    intent: List my watched movies
    question: Which movies have I watched?
  phrasing_ops: 20
  slug: trakt-sync-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Profiles, settings, follows, friends, social activity, comments, watching.
  name: Trakt Users API
  phrasing_intents:
  - id: getUserSettings
    intent: Get my account and profile settings
    question: What account and profile settings do I have on Trakt?
  - id: getUserProfile
    intent: Get a user's profile
    question: What profile information is stored for a Trakt user?
  - id: getUserStats
    intent: Get a user's watch stats
    question: How many movies, shows and episodes has a user watched?
  - id: getUserWatching
    intent: See what a user is currently watching
    question: Is a user currently watching a movie or episode?
  - id: getUserFollowers
    intent: List who follows a user
    question: Who follows a particular Trakt user?
  - id: getUserFollowing
    intent: List who a user follows
    question: Which users does a given user follow?
  - id: getUserFriends
    intent: List a user's friends
    question: Who are the friends on a user's profile?
  - id: followUser
    intent: Follow another user
    question: How do I follow another Trakt user?
  phrasing_ops: 11
  slug: trakt-users-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Authorization Code and Device OAuth flows.
  name: Trakt O Auth API
  phrasing_intents:
  - id: generateDeviceCode
    intent: Start device authentication
    question: How do I start the device code flow for a TV app?
  - id: pollDeviceToken
    intent: Poll for the access token
    question: How do I check whether the user authorized my app on the device?
  - id: exchangeToken
    intent: Exchange an authorization code for a token
    question: How do I turn an OAuth authorization code into an access token?
  - id: revokeToken
    intent: Revoke an access token
    question: How do I revoke an access token when the user signs out?
  phrasing_ops: 4
  slug: trakt-oauth-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The awards API from Trakt, for awards.
  name: Trakt Awards API
  slug: trakt-awards-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The media API from Trakt, for media.
  name: Trakt Media API
  slug: trakt-media-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The smart_lists API from Trakt, for smart_lists.
  name: Trakt Smart Lists API
  slug: trakt-smart-lists-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The team API from Trakt, for team.
  name: Trakt Team API
  slug: trakt-team-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The watchnow API from Trakt, for watchnow.
  name: Trakt Watchnow API
  slug: trakt-watchnow-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: The younify API from Trakt, for younify.
  name: Trakt Younify API
  slug: trakt-younify-api
- baseURL: https://api.trakt.tv
  baseurl_source: declared
  description: Lightweight social "now watching" check-ins.
  name: Trakt Check In API
  phrasing_intents:
  - id: createCheckin
    intent: Check into a movie or episode
    question: How do I check in to a movie or TV episode on Trakt?
  - id: deleteCheckin
    intent: Delete all active check-ins
    question: How do I clear my active check-ins?
  phrasing_ops: 2
  slug: trakt-check-in-api
artifact_total: 133
collections:
- collection_type: postman
  name: Trakt Calendars API
  slug: postman-trakt-calendars-api
- collection_type: postman
  name: Trakt Calendars Certifications API
  slug: postman-trakt-certifications-api
- collection_type: postman
  name: Trakt Calendars Checkin API
  slug: postman-trakt-checkin-api
- collection_type: postman
  name: Trakt Calendars Comments API
  slug: postman-trakt-comments-api
- collection_type: postman
  name: Trakt Calendars Countries API
  slug: postman-trakt-countries-api
- collection_type: postman
  name: Trakt Calendars Episodes API
  slug: postman-trakt-episodes-api
- collection_type: postman
  name: Trakt Calendars Genres API
  slug: postman-trakt-genres-api
- collection_type: postman
  name: Trakt Calendars Languages API
  slug: postman-trakt-languages-api
- collection_type: postman
  name: Trakt Calendars Lists API
  slug: postman-trakt-lists-api
- collection_type: postman
  name: Trakt Calendars Movies API
  slug: postman-trakt-movies-api
- collection_type: postman
  name: Trakt Calendars Networks API
  slug: postman-trakt-networks-api
- collection_type: postman
  name: Trakt Calendars Notes API
  slug: postman-trakt-notes-api
- collection_type: postman
  name: Trakt Calendars OAuth API
  slug: postman-trakt-oauth-api
- collection_type: postman
  name: Trakt Calendars People API
  slug: postman-trakt-people-api
- collection_type: postman
  name: Trakt Calendars Recommendations API
  slug: postman-trakt-recommendations-api
- collection_type: postman
  name: Trakt Calendars Scrobble API
  slug: postman-trakt-scrobble-api
- collection_type: postman
  name: Trakt Calendars Search API
  slug: postman-trakt-search-api
- collection_type: postman
  name: Trakt Calendars Seasons API
  slug: postman-trakt-seasons-api
- collection_type: postman
  name: Trakt Calendars Shows API
  slug: postman-trakt-shows-api
- collection_type: postman
  name: Trakt Calendars Studios API
  slug: postman-trakt-studios-api
- collection_type: postman
  name: Trakt Calendars Sync API
  slug: postman-trakt-sync-api
- collection_type: postman
  name: Trakt Calendars Users API
  slug: postman-trakt-users-api
- collection_type: open
  name: Trakt Calendars API
  slug: open-trakt-calendars-api
- collection_type: open
  name: Trakt Calendars Certifications API
  slug: open-trakt-certifications-api
- collection_type: open
  name: Trakt Calendars Checkin API
  slug: open-trakt-checkin-api
- collection_type: open
  name: Trakt Calendars Comments API
  slug: open-trakt-comments-api
- collection_type: open
  name: Trakt Calendars Countries API
  slug: open-trakt-countries-api
- collection_type: open
  name: Trakt Calendars Episodes API
  slug: open-trakt-episodes-api
- collection_type: open
  name: Trakt Calendars Genres API
  slug: open-trakt-genres-api
- collection_type: open
  name: Trakt Calendars Languages API
  slug: open-trakt-languages-api
- collection_type: open
  name: Trakt Calendars Lists API
  slug: open-trakt-lists-api
- collection_type: open
  name: Trakt Calendars Movies API
  slug: open-trakt-movies-api
- collection_type: open
  name: Trakt Calendars Networks API
  slug: open-trakt-networks-api
- collection_type: open
  name: Trakt Calendars Notes API
  slug: open-trakt-notes-api
- collection_type: open
  name: Trakt Calendars OAuth API
  slug: open-trakt-oauth-api
- collection_type: open
  name: Trakt Calendars People API
  slug: open-trakt-people-api
- collection_type: open
  name: Trakt Calendars Recommendations API
  slug: open-trakt-recommendations-api
- collection_type: open
  name: Trakt Calendars Scrobble API
  slug: open-trakt-scrobble-api
- collection_type: open
  name: Trakt Calendars Search API
  slug: open-trakt-search-api
- collection_type: open
  name: Trakt Calendars Seasons API
  slug: open-trakt-seasons-api
- collection_type: open
  name: Trakt Calendars Shows API
  slug: open-trakt-shows-api
- collection_type: open
  name: Trakt Calendars Studios API
  slug: open-trakt-studios-api
- collection_type: open
  name: Trakt Calendars Sync API
  slug: open-trakt-sync-api
- collection_type: open
  name: Trakt Calendars Users API
  slug: open-trakt-users-api
- collection_type: open
  name: Trakt API
  slug: open-trakt
common:
- group: design
  href: https://artifacts.apis.io/trakt/rules/trakt-rules.yml
  title: ''
  type: Spectral
  url: rules/trakt-rules.yml
- group: design
  href: https://artifacts.apis.io/trakt/rules/trakt-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trakt-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/trakt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trakt/data-model/trakt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trakt-data-model.yml
- group: design
  href: https://artifacts.apis.io/trakt/conventions/trakt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trakt-conventions.yml
- group: design
  href: https://artifacts.apis.io/trakt/errors/trakt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trakt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trakt/conformance/trakt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trakt-conformance.yml
- group: other
  href: https://artifacts.apis.io/trakt/overlays/trakt-calendars-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trakt-calendars-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/trakt/well-known/trakt-authjs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trakt-authjs-security.txt
- group: agent
  href: https://artifacts.apis.io/trakt/well-known/trakt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trakt-well-known.yml
- group: other
  href: https://artifacts.apis.io/trakt/hosts/trakt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trakt-hosts.yml
- group: build
  href: https://artifacts.apis.io/trakt/integrations/trakt-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trakt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trakt/vendors/trakt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trakt-vendors.yml
- group: build
  href: https://artifacts.apis.io/trakt/packages/trakt-packages.yml
  title: ''
  type: Packages
  url: packages/trakt-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trakt.tv/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.trakt.tv/apps
- group: auth
  href: https://artifacts.apis.io/trakt/scopes/trakt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trakt-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/trakt/finops/trakt-finops.yml
  title: ''
  type: FinOps
  url: finops/trakt-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trakt/trakt-api/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/trakt/trakt-api/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/trakt/trakt-api/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/trakt/trakt-api/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/trakt/overview
- group: agent
  href: https://artifacts.apis.io/trakt/agentic-access/trakt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trakt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trakt/security/trakt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trakt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trakt/authentication/trakt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trakt-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://trakt.tv
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trakt.tv/oauth/applications
- group: docs
  title: ''
  type: Documentation
  url: https://trakt.docs.apiary.io/
- group: start
  title: ''
  type: Signup
  url: https://trakt.tv/auth/join
- group: commercial
  title: ''
  type: Pricing
  url: https://trakt.tv/vip
- group: commercial
  href: https://artifacts.apis.io/trakt/plans/trakt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trakt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trakt/rate-limits/trakt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trakt-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trakt.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trakt.tv/privacy
- group: operate
  title: ''
  type: Support
  url: https://forums.trakt.tv
- group: operate
  title: ''
  type: FAQ
  url: https://forums.trakt.tv/c/questions-help/8
- group: company
  title: ''
  type: Blog
  url: https://blog.trakt.tv
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trakt.tv
- group: operate
  title: ''
  type: ChangeLog
  url: https://forums.trakt.tv/c/announcements/3
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trakt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/trakt/trakt-api
- group: design
  href: https://artifacts.apis.io/trakt/rules/trakt-rules.yml
  title: ''
  type: SpectralRules
  url: rules/trakt-rules.yml
- group: design
  href: https://artifacts.apis.io/trakt/json-ld/trakt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trakt-context.jsonld
- group: design
  href: https://artifacts.apis.io/trakt/vocabulary/trakt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trakt-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/trakt/finops/trakt-finops.yml
  title: ''
  type: Resources
  url: finops/trakt-finops.yml
- group: build
  title: trakt-api (TypeScript / Deno)
  type: SDKs
  url: https://github.com/trakt/trakt-api
- group: build
  title: PyTrakt (Python)
  type: SDKs
  url: https://github.com/moogar0880/PyTrakt
- group: build
  title: nodeless-trakt (JavaScript)
  type: SDKs
  url: https://github.com/trakt/nodeless-trakt
- group: build
  title: oauth2-trakt (PHP)
  type: SDKs
  url: https://github.com/Bogstag/oauth2-trakt
- group: build
  title: Auth.js Trakt provider
  type: SDKs
  url: https://authjs.dev/reference/core/providers/trakt
- group: build
  title: trakt-android (Official Android client)
  type: Tools
  url: https://github.com/trakt/trakt-android
- group: build
  title: trakt-apple (Official iOS / tvOS client)
  type: Tools
  url: https://github.com/trakt/trakt-apple
- group: build
  title: trakt-rippple (Open source iOS/iPadOS/macOS client)
  type: Tools
  url: https://github.com/trakt/trakt-rippple
- group: build
  title: Plex-Trakt-Scrobbler
  type: Tools
  url: https://github.com/trakt/Plex-Trakt-Scrobbler
- group: build
  title: Showly (Kotlin movie/TV manager)
  type: Tools
  url: https://github.com/trakt/showly
- group: build
  title: trakt-web
  type: Tools
  url: https://github.com/trakt/trakt-web
- group: build
  title: discord-presence (Rich presence for Trakt)
  type: Tools
  url: https://github.com/trakt/discord-presence
- group: build
  title: kud/mcp-trakt — community MCP server (36 tools)
  type: Tools
  url: https://github.com/kud/mcp-trakt
- group: build
  title: kofort9/trakt-mcp-go — community MCP server (Go)
  type: Tools
  url: https://github.com/kofort9/trakt-mcp-go
- group: build
  title: fab-codes/trakt-mcp-server — community MCP server
  type: Tools
  url: https://github.com/fab-codes/trakt-mcp-server
- group: build
  title: phhusson/trakt-mcp-server — community MCP server
  type: Tools
  url: https://github.com/phhusson/trakt-mcp-server
- group: build
  title: popcornemil/trakt-mcp — community MCP server
  type: Tools
  url: https://github.com/popcornemil/trakt-mcp
- group: build
  title: pipeworx-io/mcp-trakt — community MCP server
  type: Tools
  url: https://github.com/pipeworx-io/mcp-trakt
- group: commercial
  href: https://artifacts.apis.io/trakt/terms/trakt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trakt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trakt/privacy/trakt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trakt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trakt/eligibility/trakt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trakt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trakt/data-license/trakt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trakt-data-license.yml
created: '2026-05-28'
description: Trakt is the personal media database for movies and TV. Its API v2 (api.trakt.tv) exposes ~150 endpoints across movies, shows, seasons, episodes, people, search, lists, calendars, recommendations, comments, notes, scrobble, checkin, and full per-user sync (history, watchlist, ratings, collection, favorites, playback progress). Authentication is OAuth 2.0 via Authorization Code or Device flows. The platform powers the Trakt website, official Android/iOS apps, and a large third-party ecosystem of media-center plugins and trackers.
examples:
- key_count: 3
  name: Trakt Addtohistory Example
  slug: trakt-addToHistory-example
- key_count: 3
  name: Trakt Generatedevicecode Example
  slug: trakt-generateDeviceCode-example
- key_count: 3
  name: Trakt Getmovie Example
  slug: trakt-getMovie-example
- key_count: 3
  name: Trakt Getshowwatchedprogress Example
  slug: trakt-getShowWatchedProgress-example
- key_count: 3
  name: Trakt Gettrendingmovies Example
  slug: trakt-getTrendingMovies-example
- key_count: 3
  name: Trakt Polldevicetoken Example
  slug: trakt-pollDeviceToken-example
- key_count: 3
  name: Trakt Scrobblestart Example
  slug: trakt-scrobbleStart-example
- key_count: 3
  name: Trakt Searchtext Example
  slug: trakt-searchText-example
features:
- description: Movies, shows, seasons, episodes, people, studios, networks, certifications — all keyed by trakt/imdb/tmdb/tvdb ids.
  name: Comprehensive media catalog
- description: history, watchlist, collection, favorites, ratings, and playback progress with /sync/last_activities delta detection.
  name: Per-user sync
- description: Start/pause/stop API with 80% completion semantics, dedupe, and resume-from-pause via /sync/playback.
  name: Scrobble lifecycle
- description: /recommendations/movies and /recommendations/shows return tailored suggestions per-user with hide/dismiss support.
  name: Personalized recommendations
- description: Public (all) and personal (my) calendars for shows, new shows, season premieres, finales, and movie releases.
  name: Calendars
- description: trending, popular, anticipated, hot, box office, streaming for both movies and shows.
  name: Discovery surfaces
- description: Follow/unfollow, friends, social activity feeds, comments, replies, likes, reactions, sentiments.
  name: Social graph
- description: Trending and popular lists plus full CRUD for personal lists with sorting and item-level notes.
  name: Lists
- description: Attach private notes to movies, shows, seasons, episodes, people, or history items.
  name: Notes (VIP)
- description: Lightweight social "now watching" status that auto-expires after the runtime.
  name: Checkin
- description: Authorization Code flow for web/server apps and Device Code flow for TV/console/CLI apps.
  name: OAuth 2.0
finops:
- has_sources: false
  method: generated
  name: Trakt Finops
  primary_unit: ''
  service_category: ''
  slug: trakt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trakt.png
integrations:
- description: Trakt cross-references TMDB IDs and recommends TMDB as the upstream metadata source for media reports.
  name: TMDB
- description: All movies and many shows include their IMDB ID for downstream lookup.
  name: IMDB
- description: Shows and episodes include TVDB IDs for legacy media-center compatibility.
  name: TVDB
- description: /movies/{id}/watchnow/justwatch_links/{country} returns deep links into JustWatch for streaming availability.
  name: JustWatch
- description: Official Plex-Trakt-Scrobbler bridges Plex playback events to /scrobble.
  name: Plex
- description: Scrobble + checkin requests accept a sharing object that crossposts the activity.
  name: Twitter / Mastodon / Tumblr
- description: Official trakt/discord-presence project surfaces Trakt activity as Discord rich presence.
  name: Discord
json_schemas:
- name: Trakt Episode
  property_count: 9
  slug: trakt-episode
- name: Trakt Movie
  property_count: 20
  slug: trakt-movie
- name: Trakt Scrobble Event
  property_count: 9
  slug: trakt-scrobble
- name: Trakt Show
  property_count: 19
  slug: trakt-show
- name: Trakt User Profile
  property_count: 13
  slug: trakt-user
json_structures:
- name: Trakt History Structure
  property_count: 0
  slug: trakt-history-structure
- name: Trakt Movie Structure
  property_count: 0
  slug: trakt-movie-structure
- name: Trakt Show Structure
  property_count: 0
  slug: trakt-show-structure
jsonld:
- class_count: 35
  name: Trakt Context
  property_count: 1
  slug: trakt-context
layout: provider
modified: '2026-05-30'
name: Trakt
nav: Providers
network: true
overview: 'Trakt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Calendars API, Certifications API, Comments API, and 25 more. Tagged areas include Video, Movies, Television, Media Tracking, and Scrobble.


  The Trakt catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trakt''s developer surface includes getting-started guide, API reference, authentication, documentation, signup flow, pricing, support, and 61 more developer resources.'
plans:
- name: Trakt Plans Pricing
  plan_count: 3
  slug: trakt-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Trakt Rate Limits
  slug: trakt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trakt — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: trakt-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Trakt API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: trakt-rules
scopes:
- name: Trakt Scopes
  scope_count: 1
  slug: trakt-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: base
      contribution: -1.44
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 65.9
    developer_ergonomics: 55.2
    discoverability: 76.8
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 40.0
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trakt/trakt-2026-06-20T195545.png
security:
- kind: authentication
  name: Trakt Authentication
  slug: trakt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trakt Domain Security
  slug: trakt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: trakt-episodes-watch-and-report
  slug: trakt-episodes-watch-and-report
  url: https://artifacts.apis.io/trakt/skills/trakt-episodes-watch-and-report.md
- name: trakt-follow-user
  slug: trakt-follow-user
  url: https://artifacts.apis.io/trakt/skills/trakt-follow-user.md
- name: trakt-movie-full-details
  slug: trakt-movie-full-details
  url: https://artifacts.apis.io/trakt/skills/trakt-movie-full-details.md
- name: trakt-shows-summary-and-ratings
  slug: trakt-shows-summary-and-ratings
  url: https://artifacts.apis.io/trakt/skills/trakt-shows-summary-and-ratings.md
- name: trakt-sync-add-to-watchlist
  slug: trakt-sync-add-to-watchlist
  url: https://artifacts.apis.io/trakt/skills/trakt-sync-add-to-watchlist.md
slug: trakt
solutions:
- description: Personal use with the 2026 limits — 250 watchlist items, 5 personal lists, 100k history items, 10k ratings, 100 notes.
  name: Free
- description: $30 first year, $60 renewal — 5000 watchlist items, 100 personal lists, watchlist notes, year-in-review reports, no ads.
  name: Trakt VIP
- description: $1500 lifetime support tier.
  name: Trakt VIP EP
- description: Approval-required for apps that monetize Trakt data or generate significant traffic — contact support via the Trakt forums.
  name: Commercial use
tags:
- Video
- Movies
- Television
- Media Tracking
- Scrobble
- Recommendations
- Social
- OAuth
- Public APIs
- Authentication
use_cases:
- description: Plex, Kodi, Jellyfin, and custom media centers report playback to /scrobble so a user's watch history stays accurate across devices.
  name: Media center scrobbling
- description: Mobile and web apps showing what a user has watched, what's next, and what's anticipated.
  name: Personal media tracker
- description: Apps that combine Trakt history with their own ranking to suggest the next thing to watch.
  name: Recommendation engines
- description: Cross-device watchlist with VIP-only note attachments per item.
  name: Watchlist management
- description: Subscribe to per-user calendars and surface upcoming episodes in third-party calendars or notifications.
  name: Calendar integrations
- description: Browse trending lists, follow other users, and comment on shows.
  name: Social discovery
- description: Multiple community MCP servers expose Trakt to LLM agents for "what should I watch next" workflows.
  name: AI agents / MCP
website: https://trakt.tv
---
